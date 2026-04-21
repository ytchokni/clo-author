"""
Generate a synthetic panel dataset matching FDZ dimensions.

Target dimensions (from real 06a_ols_specification.log):
- ~800K person-month rows (with never-treated)
- ~130K unique persons
- 48 BAMF offices (b_app/bkz)
- ~400 counties (k_app)
- ~50 nationalities (nation)
- 37 calendar months (2015m7 to 2018m7 = months 666-702 in Stata)
- 12 duration months (time_since_app 0-11)
- ~11 treated offices, 37 never-treated
- Treatment timing: staggered across 2016-2018

FE structure to test:
- Spec 1: absorb(b_app k_app time_since_app#time#nation)
  -> 48 + 400 + 12x37x50 = ~22,648 FE groups
- Spec 2: absorb(b_app k_app#time time_since_app#time#nation)
  -> 48 + 400x37 + 22,200 = ~37,048 FE groups
- DiD:    absorb(b_app#nation k_app time_since_app#time#nation)
  -> 48x50 + 400 + 22,200 = ~25,000 FE groups

OPTIMIZED: Uses vectorized numpy/pandas operations instead of row-by-row loops.
"""
import numpy as np
import pandas as pd
import os

np.random.seed(42)

# === DIMENSIONS ===
N_PERSONS = 130_000
N_OFFICES = 48
N_COUNTIES = 400
N_NATIONS = 50
N_TREATED_OFFICES = 11
MIN_MONTH = 666     # 2015m7 in Stata monthly
MAX_MONTH = 702     # 2018m7
N_MONTHS = MAX_MONTH - MIN_MONTH + 1  # 37
MAX_DUR = 11
SAMPLE_YEARS = [2016, 2017, 2018]

OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
    '..', 'logs', 'next_transfer_out', 'testdata')

print("Generating FDZ-scale synthetic panel (vectorized)...")
print(f"Target: {N_PERSONS:,} persons, {N_OFFICES} offices, {N_COUNTIES} counties, {N_NATIONS} nations")

# === GENERATE PERSON-LEVEL ARRAYS (130K) ===
offices = np.arange(1, N_OFFICES + 1)
counties = np.arange(1001, 1001 + N_COUNTIES)
nations = np.arange(100, 100 + N_NATIONS)

person_office = np.random.choice(offices, N_PERSONS)
person_county = np.random.choice(counties, N_PERSONS)
person_nation = np.random.choice(nations, N_PERSONS)
person_gender = np.random.choice([1, 2], N_PERSONS, p=[0.65, 0.35])
person_famst  = np.random.choice([1, 2, 3, 4], N_PERSONS, p=[0.5, 0.3, 0.1, 0.1])
person_birthy = np.random.randint(1960, 2005, N_PERSONS)
person_under18 = (2017 - person_birthy < 18).astype(np.int8)

# Application month: allow room for MAX_DUR follow-up
app_months = np.random.randint(MIN_MONTH, MAX_MONTH - MAX_DUR, N_PERSONS)

# Duration: 1-12 months; each person contributes (dur+1) rows (months 0..dur)
durations = np.random.randint(1, MAX_DUR + 1, N_PERSONS)

# === TREATMENT ASSIGNMENT (person-level) ===
treated_offices = np.random.choice(offices, N_TREATED_OFFICES, replace=False)
treat_time_arr = np.zeros(N_OFFICES + 1, dtype=np.int32)  # index by office id
for i, off in enumerate(treated_offices):
    treat_time_arr[off] = MIN_MONTH + 6 + np.random.randint(0, 18)

is_treated = np.isin(person_office, treated_offices)  # (N_PERSONS,)
t_treat_person = treat_time_arr[person_office]         # (N_PERSONS,) — 0 for never-treated
nevertreat_person = (~is_treated).astype(np.int8)

# === EXPAND TO PERSON x MONTH PANEL (vectorized) ===
# Each person p contributes rows for time_since_app in 0..durations[p]
# We use np.repeat to replicate person-level data, then add within-person month index.

print("Expanding to person x month panel via np.repeat...")

# Number of rows per person = durations[p] + 1  (months 0 inclusive through dur inclusive)
n_rows_per_person = durations + 1          # shape (N_PERSONS,)
total_rows = n_rows_per_person.sum()
print(f"  Total rows: {total_rows:,}")

# Repeat person-level columns
rep = np.repeat(np.arange(N_PERSONS), n_rows_per_person)  # person index for each row

# time_since_app: for each person, sequence 0..dur
# Build with cumsum trick
offsets = np.zeros(total_rows, dtype=np.int32)
starts = np.concatenate([[0], n_rows_per_person[:-1].cumsum()])
offsets[starts] = 1
# Subtract 1 at start so cumsum gives 0-indexed within-person counter
# Actually: after np.cumsum, position within person block = cumsum(offsets) - 1
# simpler: build directly
time_since_app = np.arange(total_rows, dtype=np.int32)
time_since_app -= np.repeat(starts, n_rows_per_person)

# Expand scalar person-level arrays
b_app = person_office[rep].astype(np.int16)
k_app = person_county[rep].astype(np.int32)
nation = person_nation[rep].astype(np.int16)
p_geschl = person_gender[rep].astype(np.int8)
p_famst  = person_famst[rep].astype(np.int8)
birthy   = person_birthy[rep].astype(np.int16)
under18  = person_under18[rep]

ym_app_r = app_months[rep].astype(np.int32)
dur_r    = durations[rep].astype(np.int8)
ym_dec_r = (app_months + durations)[rep].astype(np.int32)

is_treated_r  = is_treated[rep]
t_treat_r     = t_treat_person[rep].astype(np.int32)
nevertreat_r  = nevertreat_person[rep]

# Calendar month
time_r = (ym_app_r + time_since_app).astype(np.int32)

# Stata year/month from Stata monthly t: t = (year-1960)*12 + (month-1)
year_r  = (time_r // 12 + 1960).astype(np.int16)
month_r = (time_r % 12 + 1).astype(np.int8)

# Event time (NaN for never-treated)
event_time = np.where(is_treated_r, time_r - t_treat_r, np.nan).astype(np.float32)

# County-level treatment: ~20% of counties (those where k_app % 5 == 0) if office treated
k_treat_flag = ((k_app % 5 == 0) & is_treated_r)
k_t_treat    = np.where(k_treat_flag, t_treat_r, 0).astype(np.int32)
k_event_time = np.where(k_t_treat > 0, time_r - k_t_treat, np.nan).astype(np.float32)

# Decision outcomes (vectorized)
is_dec_month = (time_r >= ym_dec_r)

# Base acceptance probability varies by nationality (same formula as original)
base_acc = 0.3 + 0.4 * ((nation % 10).astype(np.float32) / 10)
treat_eff = np.where(is_treated_r & (time_r >= t_treat_r) & is_dec_month, -0.015, 0.0)
noise = np.random.normal(0, 0.05, total_rows).astype(np.float32)
acc_prob = np.clip(base_acc + treat_eff + noise, 0.0, 1.0)

rand_draw = np.random.random(total_rows).astype(np.float32)
dec_acce = (is_dec_month & (rand_draw < acc_prob)).astype(np.int8)
dec_fluc = (dec_acce.astype(bool) & (np.random.random(total_rows) < 0.6)).astype(np.int8)
dec_reje = (is_dec_month & ~dec_acce.astype(bool)).astype(np.int8)

# Derived columns
age_app    = (2017 - birthy).astype(np.int16)
high_acce  = (base_acc > 0.5).astype(np.int8)
low_acce   = (~(base_acc > 0.5)).astype(np.int8)
s_mena     = (nation >= 140).astype(np.int8)
regions    = (k_app % 16 + 1).astype(np.int8)
dec_period = (time_r == ym_dec_r).astype(np.int8)
status     = np.where(is_dec_month, np.where(dec_acce, 1, 5), 0).astype(np.int8)

print("Building DataFrame...")
df = pd.DataFrame({
    'id_num':        (rep + 1).astype(np.int32),
    'bkz':           b_app,
    'b_app':         b_app,
    'k_app':         k_app.astype(np.int32),
    'b_app_ags':     k_app.astype(np.int32),
    'k_app_ags':     k_app.astype(np.int32),
    'nation':        nation,
    'p_staat1':      nation,
    'p_geschl':      p_geschl,
    'p_famst':       p_famst,
    'birthy':        birthy,
    'under18':       under18,
    'age_app':       age_app,
    'time':          time_r,
    'year':          year_r,
    'month':         month_r,
    'time_since_app': time_since_app.astype(np.int8),
    'duration':      dur_r,
    'ym_app':        ym_app_r,
    'ym_dec':        ym_dec_r,
    'dec_time':      ym_dec_r,
    'dec_acce':      dec_acce,
    'dec_acc':       dec_acce,
    'dec_fluc':      dec_fluc,
    'dec_subs':      np.zeros(total_rows, dtype=np.int8),
    'dec_verb':      np.zeros(total_rows, dtype=np.int8),
    'dec_reje':      dec_reje,
    't_treat':       t_treat_r,
    'event_time':    event_time,
    'k_event_time':  k_event_time,
    'k_t_treat':     k_t_treat,
    'nevertreat':    nevertreat_r,
    'treated':       is_treated_r.astype(np.int8),
    'same_county':   np.zeros(total_rows, dtype=np.int8),  # ~0 since different ranges
    'status':        status,
    's_mena':        s_mena,
    'high_acce':     high_acce,
    'low_acce':      low_acce,
    'high_fluc':     high_acce,
    'low_fluc':      low_acce,
    'regular_s':     np.ones(total_rows, dtype=np.int8),
    'regular_w':     np.ones(total_rows, dtype=np.int8),
    'regions':       regions,
    'dec_status':    status,
    'dec_period':    dec_period,
    'year_month':    time_r,
    'month_num':     time_since_app.astype(np.int8),
})

# === VERIFY DIMENSIONS ===
print(f"\n=== PANEL DIMENSIONS ===")
print(f"Rows:               {len(df):,}")
print(f"Persons (id_num):   {df['id_num'].nunique():,}")
print(f"Offices (b_app):    {df['b_app'].nunique()}")
print(f"Counties (k_app):   {df['k_app'].nunique()}")
print(f"Nations:            {df['nation'].nunique()}")
print(f"Calendar months:    {df['time'].nunique()}")
print(f"Duration range:     {df['time_since_app'].min()}-{df['time_since_app'].max()}")
print(f"Treated offices:    {df[df['nevertreat']==0]['b_app'].nunique()}")
print(f"Never-treated obs:  {(df['nevertreat']==1).sum():,}")
print(f"Treated obs:        {(df['nevertreat']==0).sum():,}")

# FE group counts
hz = df.groupby(['time_since_app', 'time', 'nation']).ngroups
kt = df.groupby(['k_app', 'time']).ngroups
bn = df.groupby(['b_app', 'nation']).ngroups
print(f"\n=== FE DIMENSIONS ===")
print(f"time_since_app#time#nation: {hz:,} groups")
print(f"k_app#time:                 {kt:,} groups")
print(f"b_app#nation:               {bn:,} groups")
print(f"Spec 1 total FE: ~{df['b_app'].nunique() + df['k_app'].nunique() + hz:,}")
print(f"Spec 2 total FE: ~{df['b_app'].nunique() + kt + hz:,}")

# === SAVE ===
os.makedirs(OUTPUT_DIR, exist_ok=True)
for dist in ['arson_10km', 'arson_25km', 'arson_50km', 'arson_cty']:
    path = os.path.join(OUTPUT_DIR, f'05_application_panel_{dist}.dta')
    df.to_stata(path, write_index=False)
    size_mb = os.path.getsize(path) / 1024 / 1024
    print(f"Saved: {path} ({size_mb:.1f} MB)")

# Save numerical IDs mapping
ids = pd.DataFrame({
    'id_num': np.arange(1, N_PERSONS + 1, dtype=np.int32),
})
ids.to_stata(os.path.join(OUTPUT_DIR, 'numerical_ids.dta'), write_index=False)
print(f"Saved: numerical_ids.dta")

print(f"\nDone! FDZ-scale panel ready for testing.")

# Economics Paper Writing Guide for Claude Code

> A comprehensive, actionable reference for writing applied economics papers.
> Synthesized from Keith Head's Introduction Formula, Marc Bellemare's Conclusion
> and "Middle Bits" Formulas, and Jesse Shapiro's Four Steps to an Applied Micro Paper.
>
> **Intended use:** Place this file in your Claude Code project root (as `CLAUDE.md`,
> or in a `/docs` folder referenced by your `CLAUDE.md`) so that Claude Code has
> access to these conventions whenever you ask it to draft, revise, or critique
> sections of your paper.

---

## Table of Contents

1. [The Shapiro Workflow: Four Steps to a First Draft](#1-the-shapiro-workflow-four-steps-to-a-first-draft)
2. [The Introduction (Head's Formula)](#2-the-introduction-heads-formula)
3. [Background Section (Optional)](#3-background-section-optional)
4. [Theoretical Framework](#4-theoretical-framework)
5. [Empirical Framework](#5-empirical-framework)
6. [Data and Descriptive Statistics](#6-data-and-descriptive-statistics)
7. [Results and Discussion](#7-results-and-discussion)
8. [The Conclusion (Bellemare's Formula)](#8-the-conclusion-bellemares-formula)
9. [The Abstract](#9-the-abstract)
10. [General Writing Principles](#10-general-writing-principles)
11. [Common Mistakes and Anti-Patterns](#11-common-mistakes-and-anti-patterns)
12. [Quick-Reference Checklists](#12-quick-reference-checklists)
13. [Claude Code Integration: Prompt Templates](#13-claude-code-integration-prompt-templates)
14. [Sources](#14-sources)

---

## 1. The Shapiro Workflow: Four Steps to a First Draft

Before diving into section-level formulas, internalize this high-level workflow from Jesse Shapiro. It governs the **order** in which you write and—critically—the relationship between the introduction and the body of the paper.

### Step 1: Aspirational Introduction

Write the introduction for the paper you *aspire* to write. You are allowed—encouraged, even—to fabricate plausible results at this stage.

**The critical test:** Ask yourself, *"If I write the paper outlined in this introduction, will I be happy with it?"*

- If yes → move to Step 2.
- If no → stay on Step 1. Revise the question, the framing, or the scope.

**Why this works:** If imaginary results don't excite you, real ones won't either. This step forces you to confront whether your project is worth doing *before* you sink months into the research. It also clarifies your thinking: what exactly would a satisfying answer look like?

**Practical advice:**
- Write this introduction using Head's formula (Section 2 below). Even at the aspirational stage, having the Hook → Question → Antecedents → Value-Added → Road Map structure forces you to articulate why anyone should care.
- Share this aspirational introduction with your advisor or a colleague. If they aren't intrigued, you have a framing problem or a project problem—better to discover that now.
- Don't spend weeks perfecting prose at this stage. The goal is to get the *logic* of the paper right: what's the question, what's the approach, what would the answer look like.

### Step 2: Research

Do the actual research: build datasets, run models, prove theorems, conduct experiments.

**The key discipline:** You will be tempted to work first on the most straightforward aspects of the project—the things you already know how to do. Resist this. Instead, **start by working on whatever aspect is least clear to you, or seems most likely to prevent you from achieving your goals.**

- If the identification strategy is the weak link, work on that first.
- If you're not sure the data exist or can be assembled, figure that out first.
- If there's a theoretical result you need but haven't proved, start there.

**Return frequently to the introduction.** The aspirational introduction is your compass. Every time you get lost in the weeds of the research, re-read it. Ask: *"Does what I'm doing right now serve the paper described in this introduction?"*

When you think you have your main findings in place, move to Step 3.

### Step 3: Robot

Write the body of the paper as if you were writing it for a robot. The robot has the following properties:

- **Linearity:** If the robot encounters a concept that has not yet been defined, it breaks. Every term, variable, and concept must be introduced before it is used. No forward references that assume the reader will figure it out later.
- **Clarity:** If the robot encounters a concept that does not make sense, it breaks. Ambiguous or hand-wavy statements cause errors. You must be precise.
- **Plainness:** The robot does not understand fancy talk and is not impressed by it. Do not use jargon to sound smart. Do not use elaborate sentence structures when simple ones will do. Write to communicate, not to impress.
- **Formality:** The robot has no problem with mathematics as long as it is correct. If something is best expressed formally, express it formally. Incorrect math causes the robot to break.
- **No persuasion:** Don't try to convince the robot you are right. Just state your assumptions, your methods, and your findings. The facts should speak for themselves. If they don't, the problem is with the research, not the writing.

**What happens during Step 3:** As you write, you will discover gaps in your analysis—places where the logic doesn't hold, where you need an additional robustness check, where the data need to be cleaned differently. These gaps send you back to Step 2. This is normal and expected. The act of writing for the robot is itself a research tool: it reveals what you actually know and don't know.

### Step 4: Contractual Introduction

Rewrite the introduction. It is no longer aspirational—it is now a **contract** between you and the reader.

**The contract:** The reader agrees to be excited about your paper and to invest the time to read it. In return, the paper must deliver exactly what the introduction promises. No more, no less.

**What happens during Step 4:** As you rewrite the introduction, you will find yourself wanting to claim things that your research does not actually deliver. When this happens, you have two choices:

1. **Weaken the claim** to match what the research delivers.
2. **Return to Steps 2–3** to do the additional research needed to support the claim.

When the paper delivers on a contract you are happy with, stop. This is your first draft.

**The relationship between Steps 1 and 4:** The aspirational introduction (Step 1) asks *"What paper do I want to write?"* The contractual introduction (Step 4) asks *"What paper did I actually write?"* The gap between them is where learning happens. A large gap doesn't mean you failed—it means you discovered something about the problem that you didn't know before.

---

## 2. The Introduction (Head's Formula)

The introduction is the most important part of your paper. It will be read more carefully than any other section. It determines whether the referee is inclined to accept or reject before they even reach your results. And it is vital for making sure *you* know what you are doing and why.

The introduction has **five components**. Each is typically one paragraph, though some may span two or three.

### 2.1 Hook (Paragraph 1)

**Purpose:** Attract the reader's interest by showing that this paper relates to something inherently interesting.

**What makes a topic interesting?** Some combination of the following:

- **Y matters:** When Y rises or falls, real people are hurt or helped. This is the most powerful hook for applied work. Connect the topic to human welfare, economic outcomes, or policy consequences. Be specific: don't just say "trade is important"—say "trade disruptions in 2020 left 40 million workers without access to imported inputs."

- **Y is puzzling:** The phenomenon defies easy explanation. Existing theories predict X, but we observe not-X. There is an anomaly, a paradox, or a surprising stylized fact that demands an explanation. This hook works especially well for papers that offer a new mechanism or theory.

- **Y is controversial:** Reasonable, informed people disagree about Y. Some argue one thing while others say another. This works well when your paper provides new evidence that can adjudicate between competing views. Name the debate explicitly.

- **Y is big or common:** Y is a large sector of the economy, a widespread social phenomenon, or an experience shared by many people. The service sector, traffic congestion, household debt, immigration—topics that are large in scope naturally attract interest because many people have a stake in understanding them.

**Combining hooks:** The best hooks combine multiple attributes. "Immigration is controversial (people disagree about its effects), it's big (affecting millions of workers), and the effects are puzzling (theory predicts wage declines but empirical evidence is mixed)" is more compelling than any single attribute alone.

**Length and style:** The hook should be 3–6 sentences. It should feel like the opening of a well-written magazine article or op-ed: specific, vivid, and grounded in real-world phenomena. Avoid starting with a platitude ("Since the dawn of civilization, trade has been important..."). Avoid starting with a definition ("Gravity models are models that...").

**Pitfalls to avoid:**

- **Bait and switch:** The hook promises an interesting topic but the paper delivers something else—in particular, something boring. Example: the hook talks about rising inequality but the paper is really about a minor econometric specification issue. The reader feels deceived.

- **"All my friends are doing it":** The hook presents no motivation for the topic other than that other people have written papers on it. "There is a large and growing literature on X" is not a hook—it's an admission that you haven't thought about *why* X matters. The fact that a literature exists doesn't explain why a non-specialist should care. Always anchor in the real world first, then connect to the literature.

- **The grandiose opening:** "Since time immemorial, humans have..." or "One of the most fundamental questions in economics is..." These openings are so vague they could apply to any paper. They signal that the author hasn't identified what's specifically interesting about their topic.

- **The data-driven opening:** "We use a new dataset from the Bureau of Labor Statistics..." Data is a means to an end, not a hook. Lead with the question or phenomenon, not the tool.

### 2.2 Research Question (Paragraphs 2–3)

**Purpose:** Tell the reader what this paper actually does. This is the transition from "here's an interesting topic" to "here's what I specifically contribute to understanding it."

**The trial analogy (from Head):** Think of this as the moment in a trial where, having detailed the crime (the hook), you now identify a specific perpetrator and promise to provide a persuasive case. The reader should come away with a clean research question that will have a more or less satisfactory answer by the end of the paper.

**Structure:** This typically takes 1–2 paragraphs.

- By the end of the first paragraph (i.e., paragraph 2 of the paper), or at the beginning of the second (paragraph 3 overall), you should have an explicit statement of the form: *"This paper asks whether..."* or *"In this paper, we estimate the effect of X on Y"* or *"We address the question of..."*

- State the question in terms the reader can understand from the hook alone—no jargon, no reference to specific econometric methods. The question should be expressible in plain language. "Does immigration reduce native wages?" is a research question. "We estimate a shift-share IV exploiting variation in historical settlement patterns" is a method—it belongs later.

- After stating the question, briefly preview the approach and key findings. The reader should know, in broad strokes, what you do and what you find. "Using administrative data from X, we find that Y has a Z effect on W. This effect is driven by [mechanism] and is robust to [key concern]."

**What makes a good research question:**

- It is specific enough to have a definitive answer.
- It is important enough that the answer matters.
- It connects to the hook: the question should feel like a natural response to the interesting phenomenon you just described.
- It is answerable with available data and methods (but you don't need to prove this yet).

**What makes a bad research question:**

- It is too broad: "What are the effects of trade?" (Which effects? On whom? When?)
- It is too narrow to be interesting: "What is the elasticity of substitution between Bulgarian and Romanian plumbers in the London labor market between 2004 and 2006?" (Who cares outside a very small circle?)
- It is disconnected from the hook: you hooked the reader with inequality but your question is about measurement error in survey data.

### 2.3 Antecedents (Paragraph 4, or part of Paragraphs 4–5)

**Purpose:** Identify the prior work that is critical for understanding the contribution this paper will make. This is your literature review—and in a journal paper, it should be compact.

**What to include:**

- The **5–7 closest studies** that form the intellectual narrative leading to your paper. These are the papers a reader *must* know about to understand why your contribution matters. They might include: the seminal paper that introduced the question; the paper that introduced the method you build on; the most recent and influential paper on the topic; papers that found conflicting results that you help resolve.

- For each paper, state in one sentence what it did and, implicitly or explicitly, what it *didn't* do. The gap between what the literature has done and what it hasn't done is the space your paper will fill.

**What to exclude:**

- Papers that are tangentially related but not essential to the narrative. Every paper you cite in the introduction should serve a purpose: either it motivates your question, it provides a method you build on, or it has a gap you fill. If a paper does none of these things, save it for a footnote.

- Exhaustive literature surveys. The introduction is not the place to demonstrate that you've read every paper on the topic. That's what the reference list and (if necessary) an online appendix are for.

**Tone:** Give credit where due, but establish that prior work is incomplete or deficient in some important way. Do this **without being insulting.** The authors of those prior papers may be your referees. Phrases like "Smith (2020) makes important progress on this question but is unable to address X due to data limitations" are both generous and honest. Phrases like "Smith (2020) ignores the obvious problem of X" are needlessly aggressive.

**No separate literature review section:** In a journal paper (as opposed to a thesis), there should be no standalone "Literature Review" section between the introduction and the body. The literature review is integrated into the Antecedents paragraph(s) of the introduction. If you feel you need a separate literature review, it's a sign that you're citing too many papers or that your narrative isn't tight enough.

### 2.4 Value-Added (Paragraph 5, or part of Paragraphs 4–6)

**Purpose:** Describe approximately **three contributions** this paper will make relative to the antecedents. This is the paragraph that convinces referees not to reject your paper.

**The distinction between Question and Value-Added:**

- The **research question** (Section 2.2) should be understandable simply from knowing the topic—from the hook. A reader who knows nothing about the academic literature should be able to understand what you're asking.
- The **contributions** should make sense only in light of the antecedents. They describe what you add *relative to what's already been done.* A reader needs to know the prior literature to appreciate why your contributions matter.

**Structure:** List approximately three contributions. More than three and the reader wonders if you're padding; fewer than three and the referee may wonder if there's enough here for a paper. For each contribution, be specific:

- **Bad:** "We contribute to the literature on immigration and wages." (How? This says nothing.)
- **Good:** "First, we provide the first estimates of the wage effect of immigration using employer-employee matched data, which allows us to control for firm-specific wage policies that confound prior estimates."

**Types of contributions:**

- **New data:** You use data that didn't exist before or hasn't been used for this question.
- **New method:** You apply a method that addresses an identification problem that prior work couldn't solve.
- **New question:** You ask a question that hasn't been asked, or reframe an old question in an illuminating way.
- **New mechanism:** You identify a mechanism that explains a previously puzzling finding.
- **Resolution of conflicting findings:** You explain why prior papers got different results.
- **Broader scope:** You extend results to a new context, time period, or population.

**Intertwining Antecedents and Value-Added:** Head notes that Antecedents and Value-Added may be intertwined rather than strictly sequential. A common and effective pattern is: "Smith (2020) finds X but cannot address Y [antecedent + gap]. We address Y by using Z [value-added]. Jones (2021) uses a similar approach but in a different context [antecedent]. We extend this to [context], which matters because [reason] [value-added]." Together, these paragraphs may span 2–3 paragraphs.

### 2.5 Road Map (Final paragraph of the introduction)

**Purpose:** Outline the organization of the rest of the paper.

**What to avoid:** Generic road maps that could apply to any paper. "Section 2 presents the model. Section 3 describes the data. Section 4 presents results. Section 5 concludes." This tells the reader nothing. Every paper has a model, data, results, and a conclusion. You've wasted their time.

**What to do instead:** Customize the road map to your specific project. Mention **pivotal landmarks**—specific problems, solutions, or results the reader will encounter along the way.

- **Good example:** "Section 2 develops a model of employer learning under imperfect information and derives a testable prediction linking experience profiles to employer switching. Section 3 describes our identification strategy, which exploits the staggered adoption of 'ban the box' legislation across states. Section 4 introduces the LEHD data and documents the key patterns in job-to-job transitions that motivate our approach. Section 5 presents the main results, showing that [key finding], and Section 6 explores heterogeneity by [dimensions]. Section 7 concludes."

**Keep it short.** After the hook, question, antecedents, and value-added, most readers are now eager to get to the substance. The road map is a courtesy, not a showcase. Two to four sentences is usually sufficient.

### 2.6 Meta-Advice on the Introduction

**Write the introduction first.** Then re-read and edit it every time you compose other parts of the paper. By the time you finish the paper, the introduction will have been revised more times than any other section. This serves two purposes:

1. **Quality:** The section that receives the most revision will be the highest quality. Since the introduction is the first thing readers (and referees) see, this is where quality matters most.

2. **Coherence:** Repeatedly revising the introduction as the paper evolves ensures that the introduction accurately reflects what the paper actually does. It prevents the common problem of an introduction that promises one paper while the body delivers another.

**If you can't write a good introduction, you may be writing the wrong paper.** This is Head's most important insight. The introduction isn't just packaging—it's a diagnostic. If you can't articulate why your topic is interesting, what your question is, how you improve on prior work, and what you find, that may be a sign that the project itself isn't well-conceived.

---

## 3. Background Section (Optional)

**When to include it:** Between the introduction and the theoretical framework, you may need a "Background" or "Institutional Context" section. This is especially important when you study:

- A specific legislative change or policy reform (e.g., a trade liberalization, a welfare reform, an immigration policy change)
- A policy whose institutional details are important for understanding the identification strategy
- A specific market with features that a general audience wouldn't know (common in IO papers)
- A specific historical event or context

**What to include:**

- The institutional details the reader needs to understand the research design
- Timeline of policy changes or events
- Specific rules, thresholds, or mechanisms that generate variation you exploit
- Why this particular context is suitable for studying your question

**What to exclude:**

- General background that any economist would know
- History that doesn't serve the identification strategy or interpretation of results

**This section can substitute for or complement the theoretical framework.** If the question is well-established (e.g., the effect of land rights on agricultural productivity), you may not need a theoretical framework at all—the background section might be sufficient to set up the empirical analysis.

---

## 4. Theoretical Framework

**When to include:** Not every paper needs a theoretical framework. If the question is old and the theory is well-documented, restating it adds length without adding value. Include a theoretical framework when:

- You introduce a new mechanism or prediction
- Existing theory is ambiguous about the sign or magnitude of the effect you study
- The mapping from theory to empirics is non-obvious and needs to be derived
- You need to discipline your empirical specification (the theory tells you which variables belong in the regression and why)

### 4.1 Primitives

**What to write:** Describe the fundamental building blocks of the model. What do preferences look like? What does the technology (production function, matching function, etc.) look like? What is the market structure?

**Practical guidance:** Be explicit about functional forms if they matter for your predictions. If they don't matter, keep things general. Introduce notation here that you will use throughout the paper, and be consistent.

### 4.2 Variables

Clearly distinguish between:

- **Choice variables** (theoretically endogenous): things agents optimize over. These are the left-hand side of first-order conditions.
- **Parameters** (theoretically exogenous): things that are taken as given by the agents in the model. These include prices (if agents are price-takers), policy variables, and structural parameters.

**Why this matters:** The distinction between choice variables and parameters maps directly onto the distinction between endogenous and exogenous variables in your empirical framework. Being sloppy here creates confusion later.

### 4.3 Assumptions

State every assumption explicitly. Group them by what they apply to:

- Assumptions about preferences/technology (e.g., "Preferences are CRRA with risk aversion parameter σ")
- Assumptions about choice variables (e.g., "Firms choose prices simultaneously in a one-shot game")
- Assumptions about parameters (e.g., "The tax rate τ is common knowledge")
- Assumptions about information (e.g., "Workers observe their own ability but firms do not")
- Assumptions about market structure (e.g., "Free entry drives profits to zero")

**Why explicit assumptions matter:** Every assumption is a potential objection. If assumptions are implicit, referees will discover them and feel deceived. If assumptions are explicit, referees can evaluate them openly. Transparency builds trust.

### 4.4 Maximization Problem

Write the objective function and the constraints. Write the Lagrangian if you use constrained optimization. Be explicit about what agents take as given when they optimize.

### 4.5 First-Order Conditions

Derive and present the first-order conditions. If the nature of the optimum is non-obvious (is it a maximum? a minimum? could there be corner solutions?), show second-order conditions as well.

**Practical tip:** Walk the reader through the economic intuition of the FOCs. What does each condition say in plain language? The math should be correct, but the economics should be transparent.

### 4.6 Testable Prediction

State the main testable prediction formally (as a proposition, lemma, or hypothesis). This is the linchpin of the paper: it connects the theory to the empirics.

**Critical requirement:** The testable prediction should **map one-to-one with the empirical framework.** If the theory predicts that ∂Y/∂X > 0 under certain conditions, the empirical framework should estimate the sign and magnitude of ∂Y/∂X under those conditions. If there isn't a clean mapping, either the theory or the empirics needs to be revised.

### 4.7 Proof

Prove the prediction. **Prefer simplicity over elegance.** If a proof by contradiction works and is three lines long, use it—don't write a proof by construction that takes a page just because it's more "complete." The goal is to convince the reader, not to show off mathematical technique.

Move complex or lengthy proofs to an appendix if they disrupt the flow of the paper.

### 4.8 Other Results and Proofs

There may be secondary results you can both derive theoretically and test empirically. These can enrich the paper by providing additional tests of the model's predictions.

**But be disciplined:** Generally, one paper should do one big thing. If the secondary results are distracting from the main contribution, save them for another paper or put them in an appendix.

---

## 5. Empirical Framework

### 5.1 Estimation Strategy

**What to specify:**

- **The equation(s) you will estimate.** Write them out explicitly. Define every variable in the equation. Use the same notation you used in the theoretical framework—the mapping should be seamless.

  Example:
  > We estimate the following equation:
  > Y_{ict} = β₀ + β₁ Treatment_{ct} + X'_{ict}γ + α_i + δ_t + ε_{ict}
  > where Y_{ict} is [outcome] for individual i in county c at time t, Treatment_{ct} is [treatment variable], X_{ict} is a vector of individual-level controls including [list], α_i are individual fixed effects, and δ_t are year fixed effects.

- **The estimator.** OLS? 2SLS? PPML? Maximum likelihood? GMM? Difference-in-differences? State it explicitly and justify the choice.

- **Standard errors.** How will you handle inference? Clustered at what level, and why? Heteroskedasticity-robust? Conley spatial HAC? The choice of standard errors is a research design decision—justify it. Common guidance: cluster at the level of treatment assignment.

- **The hypothesis test.** What is H₀ and H₁ for your main testable prediction? What does β₁ > 0 mean in economic terms? What would β₁ = 0 or β₁ < 0 mean?

- **Constructed variables.** If your outcome variable or variable of interest needs to be constructed (e.g., a Bartik shift-share instrument, a leave-one-out mean, a predicted probability from a first stage), describe the construction here.

**The one-to-one mapping:** There should be a clean, explicit connection between the main testable prediction from the theoretical framework and the coefficient(s) of interest in your estimating equation. The reader should never have to guess which coefficient tests which prediction.

### 5.2 Identification Strategy

**The ideal experiment:** Start by describing what the ideal dataset or experiment would look like to answer your research question. What would you do if you had a magic wand and could run any experiment you wanted?

Then describe **how close your actual approach comes to that ideal** and what prevents you from getting closer. This frames the rest of the identification discussion in terms of departures from the ideal rather than as a disembodied list of econometric techniques.

**Systematic threat assessment:** Then discuss, in turn, how your identification strategy addresses (or fails to address) each of the following threats:

1. **Unobserved heterogeneity (omitted variable bias):** What unobserved factors might be correlated with both your treatment and your outcome? How do fixed effects, control variables, or your research design address this? What residual unobserved heterogeneity might remain?

2. **Reverse causality / simultaneity:** Could causation run in the opposite direction? Could the outcome affect the treatment? How does your research design address this (e.g., timing of treatment, instrumental variables, regression discontinuity)?

3. **Measurement error:** Is your treatment variable measured with error? Is your outcome variable? What direction would classical measurement error bias your estimates? Could there be non-classical measurement error?

4. **SUTVA violations (spillovers/interference):** Does one observation's treatment status affect another observation's outcome? For example, if you're studying the effect of a job training program, does treating worker A affect the labor market outcomes of untreated worker B? If SUTVA violations are plausible, can you test for them?

**For each threat:** Be honest about what your design does and doesn't solve. Referees will identify unresolved threats regardless—it's better to acknowledge them yourself and explain why they're unlikely to drive your results than to pretend they don't exist.

---

## 6. Data and Descriptive Statistics

### 6.1 Data Description

Answer every one of these questions. Missing answers create suspicion.

- **Provenance:** When was the data collected? Where? By whom? Under what authority or funding? If the data are administrative, which agency collected them and for what purpose?
- **Purpose:** Why was the data originally collected? (The original purpose affects what variables are available and how they're measured.)
- **Sample selection:** How was the sample selected? Random sampling? Census? Convenience? What is the sampling frame? What is the population of interest, and how representative is the sample?
- **Data collection method:** Were people interviewed? Was it a phone survey, in-person interview, web questionnaire, administrative record? Who were the enumerators? Were they trained?
- **Sample size:** How many observations do you have? How does this compare to the population? What is the unit of observation (individual, household, firm, county-year)?
- **Attrition and missing data:** Do you lose observations? How many? Why? Is attrition systematically related to treatment or outcome variables? How do you handle missing values? If you impute, describe the imputation procedure.
- **Variable definitions:** What does each key variable measure, exactly? If a variable is a proxy for the concept you care about, say so explicitly. If a variable needed to be constructed from raw data (e.g., merging datasets, deflating nominal values, coding free-text responses), describe the construction.
- **Linking and merging:** If you merge multiple datasets, describe the merge process. What are the merge keys? What is the match rate? Are unmatched observations systematically different?

### 6.2 Descriptive Statistics

**Present the standard table:** means, standard deviations, min, max, N for all key variables.

**Tell a story:** Do not just write "Table 1 presents descriptive statistics. The mean of X is 4.2 and the standard deviation is 1.3. The mean of Y is..." This is mind-numbingly boring and adds nothing beyond what the reader can see in the table.

Instead, highlight patterns that matter for the paper:

- Are there notable features of the distribution (heavy tails, bunching, bimodality)?
- How does your sample compare to known population benchmarks?
- Are there patterns in the data that motivate your research design or foreshadow your results?
- Are there features that suggest potential problems (very small samples in some cells, extreme outliers)?

### 6.3 Balance Tests

**When to include:** Whenever you have a dichotomous or categorical treatment variable and are making causal claims.

**What to present:** Compare means of pre-treatment covariates between treatment and comparison groups. Show the difference and whether it is statistically significant.

**Why it matters:** If treatment and comparison groups differ along observable dimensions, they probably differ along unobservable dimensions too. Balance tests don't prove your design is valid (balance on observables doesn't guarantee balance on unobservables), but imbalance is a red flag.

**What to do when balance fails:** Don't pretend the imbalance isn't there. Discuss which variables are imbalanced, whether the imbalance is economically meaningful (statistical significance alone isn't enough—a difference of 0.1 years in age that is statistically significant with N = 1,000,000 probably doesn't matter), and how you address it (controls, matching, trimming, bounding exercises).

---

## 7. Results and Discussion

### 7.1 Preliminary (Nonparametric) Results

**Start with a picture.** An image is worth 1,000 words. Before showing any regression table, show the reader the raw relationship between your treatment and outcome.

**Types of preliminary figures:**

- **Two-way scatter with a regression line:** Plot the outcome against the treatment variable with a linear or nonparametric fit line. This works for continuous treatments.
- **Kernel density plots:** Show the distribution of the outcome for treatment vs. comparison groups. This lets the reader see whether the effect is a location shift, a scale change, or something more complex.
- **Event study figures:** Plot coefficients from an event study specification (leads and lags around treatment). This lets the reader assess pre-trends visually.
- **Binned scatter plots:** For large datasets where raw scatters are uninformative, show mean outcomes within bins of the treatment variable.
- **Maps:** If there is spatial variation in treatment, show it on a map.
- **Time series plots:** If there is temporal variation, show treatment and comparison groups over time.

**Why this matters:** Preliminary figures let the reader see for themselves that a relationship exists (or doesn't) before you present formal estimates. They also help the reader evaluate your parametric specification: if the relationship is obviously nonlinear but you run a linear regression, the reader will be skeptical.

### 7.2 Core (Parametric) Results

**This is the central test of your main testable prediction.** Present the key regression table(s) and walk the reader through the results.

**How to present results:**

- Start with the simplest specification (perhaps just the treatment variable and fixed effects) and build up to the full specification. This lets the reader see how the estimate changes as you add controls, which is informative about the role of confounders.
- Report point estimates, standard errors, and p-values or confidence intervals.
- Discuss the **economic magnitude** of the effects, not just statistical significance. A statistically significant coefficient that represents a 0.1% change in the outcome may not be economically meaningful. Translate your estimates into interpretable units.
- **Do not discuss every significant control variable** unless the sign or magnitude of a control is directly relevant to your main prediction. Readers don't care that age is positively correlated with income in your wage regression—that's expected and not your contribution.

### 7.3 Robustness Checks

**These are as important as your core results. Do not treat them as an afterthought.**

**What to include:**

- **Alternative specifications:** Different functional forms, different control variable sets, different fixed effects structures, different sample definitions.
- **Alternative estimators:** If your main results use OLS, show what happens with Poisson, Tobit, or whatever alternative is appropriate. If you use TWFE, show results from Callaway-Sant'Anna, Sun-Abraham, or de Chaisemartin-D'Haultfœuille.
- **Alternative standard errors:** Cluster at different levels. Show wild cluster bootstrap if the number of clusters is small.
- **Placebo tests:** Apply your research design to outcomes that shouldn't be affected by the treatment. If you find effects on placebos, your design is suspect.
- **Falsification tests:** Apply your research design to a period or population where the treatment didn't occur. You should find no effects.
- **Exclusion restriction tests (if IV):** Entertain specific potential violations of the exclusion restriction and test for them one by one.
- **Sensitivity analysis:** How sensitive are your results to the inclusion or exclusion of specific observations, time periods, or control variables? Oster (2019) bounds or similar methods can be informative.
- **Bounding exercises:** If you can't fully resolve a threat, bound the bias and show that your results survive plausible bounds.

**Volume:** You should have many robustness checks—more than will fit in the main text. Put the most important ones in the text and the rest in an appendix. A thick appendix of robustness checks signals to referees that you've been thorough and haven't cherry-picked your results.

### 7.4 Extensions

**Explore treatment heterogeneity:**

- Split the sample by relevant subgroups: men/women, urban/rural, by age, by income, by industry, by time period, by geography.
- Examine additional outcomes beyond your primary outcome.
- Investigate mechanisms: through what channel does the treatment affect the outcome? Can you provide evidence for or against specific mechanisms?

**Why extensions matter:** Heterogeneous effects are often more interesting and policy-relevant than average effects. Showing that a program helps women but not men, or helps in urban areas but not rural, provides richer insight than a single average treatment effect.

### 7.5 Limitations

**No empirical result is perfect.** Acknowledge the limitations of your work openly. This is not a sign of weakness—it is a sign of intellectual honesty and maturity.

**What to address:**

- **Internal validity limitations:** What threats to identification remain? What assumptions are you making that might be violated? How severe would the violation need to be to overturn your results?
- **External validity limitations:** Your results are estimated on a specific sample, in a specific context, during a specific time period. To what extent should readers expect these results to generalize? Where might they *not* generalize?
- **Common misinterpretations:** What are your results *not* saying? What mistakes might people make in interpreting them? Preemptively head off misinterpretations, especially if the topic is politically sensitive or policy-relevant.

**Placement:** Bellemare recommends including limitations both here (in the results section) and in the conclusion. The double emphasis is especially important for papers with policy relevance, where misinterpretation could have real consequences.

---

## 8. The Conclusion (Bellemare's Formula)

Many economics papers title their conclusion "Summary and Concluding Remarks," which reveals the basic structure. The conclusion has four components.

### 8.1 Summary

**The principle:** "Tell them what you're going to tell them (introduction), tell them (body), then tell them what you just told them (conclusion)."

**The challenge:** The summary is inherently tedious—you've just spent 40+ pages telling them. But it needs to be there, and it needs to be **different enough** from the abstract and the introduction. Note: it doesn't need to say something *new*; it just needs to be expressed differently enough that it doesn't feel like a copy-paste.

**How to make it work:** If possible, tell a story. Rather than mechanically restating your findings ("In Section 4, we found that β = 0.3..."), synthesize them into a narrative. What is the big picture that emerges from your results taken together? What is the one sentence you want the reader to remember a year from now?

### 8.2 Limitations (Repeated)

**Restate the limitations of your approach.** Even if you discussed them in the results section, state them again here. This is especially important because some readers will skip directly from the introduction to the conclusion, so they need to see the limitations in both places.

**Why the double emphasis:** You don't want anyone to interpret your results in ways they shouldn't be interpreted. Policy-makers, journalists, and other researchers may cite your paper based primarily on the introduction and conclusion. If limitations aren't in the conclusion, they may be missed entirely.

### 8.3 Implications for Policy

**Discuss what your results mean for real-world policy.** This is where you connect your academic findings back to the real-world motivation in your hook.

**Guidelines:**

- **Don't overclaim:** Don't make policy claims that aren't supported by your results. If you estimated the effect of X on Y, you can discuss what this implies for policies that affect X. You cannot (usually) make welfare statements without a full welfare analysis.
- **Back-of-the-envelope calculations:** Try to assess costs vs. benefits, even imperfectly. Your paper probably estimated only one side of the equation (usually benefits, sometimes costs, rarely both). A rough calculation is better than no calculation.
- **Winners and losers:** In 2–3 sentences, can you identify who benefits and who is harmed by a given policy implication? What about political feasibility? How easy or hard would implementation be?

**Not every paper has policy implications.** Some papers make purely technical or methodological points, or contribute to theory in ways that are only ancillary to policy. That's fine—just skip this component.

### 8.4 Implications for Future Research

**Your work is not perfect.** Acknowledge this honestly and point toward how future work could improve upon it.

**Directions to suggest:**

- **Theoretical extensions:** Could the theory be generalized? Could certain assumptions be relaxed? Could the model be extended to incorporate additional features?
- **Better identification:** Could future work achieve better causal identification? What data would be needed? What natural experiment hasn't happened yet but might?
- **External validity:** Even if your identification is perfect, your results come from one context. Could the same question be studied in other countries, time periods, or populations?
- **Setting up your next paper:** If you're writing a follow-up paper, this is a good place to set the stage.

**Caveat for readers searching for research ideas:** Bellemare wisely notes that ideas listed in conclusions are usually either (i) so difficult to execute that the authors didn't think it was worth pursuing them, or (ii) ideas the authors are already working on. This is why he tells students not to look for research ideas in others' conclusions.

---

## 9. The Abstract

The abstract is not covered explicitly in the four source documents, but it is essential and follows naturally from the same principles. Write it last, after the contractual introduction is finalized.

### Structure

The abstract should answer five questions in roughly five sentences:

1. **Why does this topic matter?** (Compressed hook—one sentence establishing importance, puzzle, or controversy)
2. **What does this paper do?** (Research question—one sentence stating the specific question)
3. **How does it do it?** (Method and data—one sentence on the approach, identification strategy, and data source)
4. **What does it find?** (Key results—one or two sentences with quantitative findings. Include magnitudes, not just signs.)
5. **Why do the findings matter?** (Implications—one sentence on what follows from the results for policy, theory, or understanding)

### Guidelines

- **Length:** Most journals impose limits (100–150 words is common). Be ruthless about cutting. Every word must earn its place.
- **Self-contained:** A reader who reads only the abstract should understand the paper's contribution. No citations, no undefined acronyms, no forward references to sections or tables.
- **Quantitative:** Include numbers. "We find a large effect" is less informative than "We find that a 10% increase in X reduces Y by 3.2 percentage points." The abstract is often the only thing people read—make it count.
- **No hedging:** The abstract is not the place for caveats. State your findings clearly and confidently. Save the caveats for the body and conclusion.
- **JEL codes and keywords:** Most journals require these. Choose JEL codes that will help people find your paper. Choose keywords that someone searching for your topic would use.

---

## 10. General Writing Principles

These principles are drawn from Shapiro's "robot" framework and general best practices in economic writing.

### 10.1 Linearity

Define before you use. Every concept, variable, term, and acronym must be introduced before it appears. If Section 4 uses a variable defined in Section 3, that's fine. If Section 2 uses a variable that won't be defined until Section 5, you have a linearity violation. The reader (robot) will break.

**Practical test:** Read your paper from beginning to end. Every time you encounter a term, ask: "Has this been defined yet?" If not, either define it now or move the first usage to after the definition.

**Common linearity violations:**
- Referencing a table or figure before it appears
- Using an acronym before defining it
- Discussing a variable before it's been introduced in the model or data section
- Mentioning a result before presenting the evidence
- Using jargon specific to a subfield without explaining it

### 10.2 Clarity

If a sentence can be misunderstood, it will be misunderstood. Avoid:

- **Ambiguous pronoun references:** "This shows that..." — what does "this" refer to? The previous sentence? The previous paragraph? The table? Rewrite to be specific: "The coefficient in Column 3 shows that..."
- **Imprecise language:** "The effect is large" — large relative to what? To the mean of the outcome? To the standard deviation? To a policy-relevant threshold? Always provide a benchmark.
- **Dangling modifiers:** "Using administrative data, the effect is estimated to be..." — who is using the data? "Using administrative data, we estimate the effect to be..."
- **Jargon without definition:** Even common econometric terms like "endogeneity" or "selection bias" should be explained in terms of what specifically might go wrong in your context.
- **Multi-clause sentences:** If a sentence has more than two clauses, it probably needs to be split. Each sentence should make one point.

### 10.3 Plainness

The goal of writing is to communicate ideas, not to demonstrate your vocabulary or signal sophistication. Prefer:

- Short sentences over long ones
- Common words over rare ones
- Active voice over passive voice ("We estimate..." not "It was estimated that...")
- Concrete nouns over abstract ones
- Specific language over general language

**The robot doesn't care if you sound smart.** It cares if your writing is correct, clear, and efficient. So do referees. A referee reading their 15th paper of the month will thank you for plain writing.

**Examples of unnecessary complexity:**

| Needlessly complex | Plain |
|---|---|
| "We utilize a difference-in-differences methodology" | "We use difference-in-differences" |
| "The aforementioned specification" | "This specification" / "Equation (3)" |
| "It is worth noting that..." | [Just note it. Delete the preamble.] |
| "A non-trivial fraction of the population" | "Many people" or "X% of the population" |
| "In order to" | "To" |
| "Due to the fact that" | "Because" |
| "At this point in time" | "Now" |
| "Prior to" | "Before" |

### 10.4 Formality

When an idea is best expressed mathematically, express it mathematically. But:

- Define all notation when it first appears
- Number all equations you reference later
- Explain the economic intuition of mathematical expressions in words
- Don't use math as a substitute for clear thinking—if the math is correct but the intuition is wrong, the paper is wrong
- Don't use math to obscure weak arguments. If the intuition doesn't survive translation into plain language, the math is hiding a problem.

### 10.5 No Persuasion in the Body

The body of the paper (Shapiro's "robot" section) should state assumptions, methods, and findings. It should **not** try to persuade the reader. The facts should speak for themselves. If they don't, the problem is with the research, not with the writing.

**What "no persuasion" means in practice:**

- Don't say "Our results convincingly demonstrate..." — just show the results and let the reader judge.
- Don't say "The strong and robust effect..." — report the coefficient, standard error, and let the reader assess strength.
- Don't dismiss concerns before the reader has had a chance to raise them: "One might worry about X, but this is not a concern because..." is defensive. Instead, present the evidence and let it address the concern.
- Don't use loaded language: "dramatically improved" → "increased by X%"; "merely suggestive" → "not statistically significant at conventional levels."

**Where persuasion belongs:** The introduction (where you argue for the importance of the question and the adequacy of your approach) and the conclusion (where you discuss implications). The body—theory, empirical framework, data, results—should be purely expository.

### 10.6 One Paper, One Big Thing

Your paper should make one major contribution. You may have secondary results, extensions, and robustness checks, but they should all orbit around a single central finding or argument. If your paper makes five equally important contributions, it probably should be five papers—or it needs a clearer hierarchy.

**How to test this:** Can you state your paper's main contribution in one sentence? If you can't, the paper may lack focus.

### 10.7 Paragraph Structure

Each paragraph should have one main point, expressed in a topic sentence near the beginning. The rest of the paragraph supports, elaborates, or qualifies that point. If you find a paragraph making two or more distinct points, split it.

**The "so what" test:** After every paragraph, ask "So what?" If the paragraph doesn't advance the paper's argument or contribute necessary information, cut it.

### 10.8 Transitions

Every paragraph should connect logically to the one before it. The reader should never wonder "why am I reading this now?" If the connection isn't obvious, add a transition sentence at the beginning of the paragraph.

---

## 11. Common Mistakes and Anti-Patterns

### Introduction Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Starting with "Since the dawn of time..." | Vague, generic, wastes the hook | Start with a specific, vivid fact or puzzle |
| "There is a large literature on X" as motivation | "All my friends are doing it" | Explain why X matters in the real world |
| Promising topic A, delivering topic B | Bait and switch | Align hook and research question |
| Citing 30 papers in the introduction | Not a literature review; readers lose the thread | Cite only the 5–7 closest antecedents |
| Listing contributions without specificity | "We contribute to the literature" says nothing | Name what each contribution is and why it matters |
| Generic road map | "Section 2 is the model, Section 3 is data..." | Mention specific landmarks of your paper |
| Not previewing results | Reader has no idea what you find until p. 25 | State key findings with magnitudes in the intro |
| Apologetic framing | "This paper attempts to..." / "We try to..." | Be confident: "This paper estimates..." / "We show..." |

### Theory Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Implicit assumptions | Referees discover them and feel deceived | State every assumption explicitly |
| No testable prediction | Theory doesn't connect to empirics | Derive at least one testable prediction |
| Prediction doesn't map to estimation | Gap between theory and empirical specification | Ensure one-to-one mapping |
| Over-elegant proofs | Obscure the logic, waste space | Prefer simple proofs; move complex ones to appendix |
| Theory section that's really a literature review | "Smith (2010) assumes... Jones (2015) extends..." | Present *your* model, cite others as needed |

### Empirical Framework Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| No identification discussion | Referee assumes you haven't thought about it | Address each threat explicitly |
| "Our results are robust" with 2 specifications | Not credible | Show many robustness checks, use appendix |
| Discussing every control variable | Tedious and distracting | Focus on the coefficient of interest |
| No preliminary figures | Jumping to regressions without context | Show the raw data relationship first |
| Ignoring measurement error | A real threat in almost all applied work | Discuss direction and magnitude of bias |
| Not stating the ideal experiment | Identification strategy feels ad hoc | Start with the ideal, then explain your approximation |
| Claiming causality without justification | Overstating what the evidence shows | Be precise about what your design identifies |

### Conclusion Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Copy-paste of abstract | Feels lazy; reader wonders why it exists | Rewrite in narrative form, tell a story |
| Policy claims not supported by results | Overclaiming undermines credibility | Limit claims to what the evidence supports |
| No limitations | Signals lack of awareness or dishonesty | Every paper has limitations; acknowledge them |
| No future research directions | Missed opportunity; feels incomplete | Point to 2–3 specific extensions |
| Conclusion that's 5 pages long | This is a summary, not a second body section | Keep it to 1–2 pages |

### General Writing Mistakes

| Mistake | Problem | Fix |
|---|---|---|
| Passive voice throughout | Obscures who did what; feels lifeless | "We estimate..." not "It was estimated..." |
| "It is important to note that..." | Verbal tic that adds nothing | Delete it. Just note the thing. |
| "Interestingly, ..." | Tells the reader how to feel | Let the reader decide what's interesting |
| Inconsistent notation | x in one section, X in another | Define once, use consistently |
| Undefined acronyms | Breaks linearity | Define at first use, every time |
| Paragraph-length sentences | Impossible to follow | One point per sentence, one idea per paragraph |

---

## 12. Quick-Reference Checklists

### Overall Paper Structure
```
[ ] Abstract
[ ] Introduction
[ ] Background / Institutional Context (if needed)
[ ] Theoretical Framework (if needed)
[ ] Empirical Framework
[ ] Data and Descriptive Statistics
[ ] Results and Discussion
[ ] Conclusion
[ ] References
[ ] Appendix (robustness checks, additional tables/figures, proofs)
```

### Introduction Checklist

- [ ] Hook establishes why the topic matters / is puzzling / is controversial / is big
- [ ] Hook is specific and vivid (not generic or platitude-laden)
- [ ] No bait-and-switch; no "everyone else studies this" motivation
- [ ] Clean research question stated explicitly ("This paper asks..." / "We estimate...")
- [ ] Research question is understandable without knowing the literature
- [ ] Approach and key findings briefly previewed (with magnitudes)
- [ ] Antecedents identify the 5–7 closest prior studies
- [ ] Clear intellectual narrative through the antecedents
- [ ] Prior work's gaps established respectfully
- [ ] ~3 specific contributions articulated relative to antecedents
- [ ] Each contribution says exactly what it is and why it matters
- [ ] Contributions make sense in light of antecedents (not just the topic)
- [ ] Road map is customized to this paper (not generic)
- [ ] No separate literature review section (integrated into intro)
- [ ] No apologetic framing ("attempts to," "tries to")
- [ ] Introduction has been revised with every draft of the paper

### Theory Checklist

- [ ] Primitives (preferences, technology) are explicit
- [ ] Choice variables vs. parameters are clearly distinguished
- [ ] All assumptions are stated explicitly
- [ ] Maximization problem and constraints are clear
- [ ] FOCs are derived (SOCs if needed)
- [ ] Economic intuition of FOCs is explained in words
- [ ] Main testable prediction is stated formally
- [ ] Prediction is proved (simply, not elegantly)
- [ ] Prediction maps one-to-one to empirical framework
- [ ] Notation is consistent with empirical framework
- [ ] Complex proofs are in the appendix

### Empirical Framework Checklist

- [ ] Estimating equation(s) written out with all variables defined
- [ ] Estimator named and justified
- [ ] Standard error treatment specified and justified
- [ ] Hypothesis test stated in economic and statistical terms
- [ ] Constructed variables described in detail
- [ ] Ideal experiment described clearly
- [ ] Actual approach compared to ideal
- [ ] Unobserved heterogeneity addressed (what's unobserved, how you deal with it)
- [ ] Reverse causality addressed (why direction is clear)
- [ ] Measurement error addressed (direction of bias)
- [ ] SUTVA violations considered (are there spillovers?)
- [ ] Honest about what design does and doesn't solve

### Data Checklist

- [ ] Provenance: when, where, why, by whom
- [ ] Sample selection and sampling frame described
- [ ] Data collection method described
- [ ] Sample size and unit of observation stated
- [ ] Comparison to population of interest
- [ ] Attrition and missing data documented and assessed for bias
- [ ] Imputation procedures described (if applicable)
- [ ] Variable construction and proxies explained
- [ ] Merge procedures and match rates described (if applicable)
- [ ] Descriptive statistics table included
- [ ] Descriptive statistics tell a story (not a boring enumeration)
- [ ] Balance tests included (if applicable)
- [ ] Imbalances discussed and addressed (if any)

### Results Checklist

- [ ] Preliminary visual evidence shown (scatter, event study, densities, maps)
- [ ] Figures are clear and self-contained (title, axis labels, legend)
- [ ] Core parametric results address main prediction
- [ ] Specifications build from simple to full
- [ ] Economic magnitude discussed (not just statistical significance)
- [ ] Results translated into interpretable units
- [ ] Robustness checks are extensive (many in appendix)
- [ ] Alternative specifications shown
- [ ] Alternative estimators shown
- [ ] Alternative SE treatments shown
- [ ] Placebo and falsification tests included
- [ ] Sensitivity analysis / bounding exercises included
- [ ] Extensions explore heterogeneity across relevant dimensions
- [ ] Mechanisms investigated where possible
- [ ] Limitations of internal validity stated
- [ ] Limitations of external validity stated
- [ ] Common misinterpretations preempted

### Conclusion Checklist

- [ ] Summary is narrative (not copy-paste of abstract or introduction)
- [ ] Summary captures the big picture, not just individual coefficients
- [ ] Limitations re-emphasized (especially for policy-relevant papers)
- [ ] Policy implications are supported by results (no overclaiming)
- [ ] Back-of-the-envelope cost-benefit if applicable
- [ ] Winners and losers identified (if applicable)
- [ ] Future research directions are specific and honest
- [ ] Conclusion is concise (1–2 pages, not a second body section)

### Process Checklist (Shapiro Workflow)

- [ ] Aspirational introduction written before research began
- [ ] Research prioritized hardest/riskiest aspects first
- [ ] Introduction used as compass throughout research
- [ ] Body written for the "robot" (linear, clear, plain, formal)
- [ ] No persuasion in the body—just assumptions, methods, findings
- [ ] Introduction rewritten as a contract the paper delivers on
- [ ] Claims in introduction match what the paper actually delivers
- [ ] Abstract written last
- [ ] Entire paper read aloud or by a non-specialist to catch unclear passages

---

## 13. Claude Code Integration: Prompt Templates

Place this file in your project root (or reference it from `CLAUDE.md`) so Claude Code automatically has access to these conventions. Below are prompt templates for common tasks.

### 13.1 Drafting an Introduction

```
Following Head's Introduction Formula in paper-writing-guide.md, draft an 
introduction for my paper. Here is the information you need:

HOOK: [Why the topic matters/is puzzling/is controversial/is big. Provide 
specific facts, statistics, or observations that make this vivid.]

RESEARCH QUESTION: [The specific question the paper answers. State it in 
plain language that a non-specialist could understand.]

APPROACH AND KEY FINDINGS: [Brief description of method, data source, and 
identification strategy. Summarize 2-3 key results with magnitudes.]

ANTECEDENTS: [The 3-7 most important prior papers. For each, state: 
(1) what they did, (2) what gap remains that our paper fills.]

VALUE-ADDED: [Three specific contributions relative to the antecedents. 
Each should be concrete enough that a referee can evaluate it.]

ROAD MAP: [List the sections of your paper with brief descriptions of 
what's notable in each—not generic "Section 2 presents the model."]

Write the introduction following the Hook → Question → Antecedents → 
Value-Added → Road Map structure. Each component should be roughly one 
paragraph (Antecedents and Value-Added may be intertwined across 2-3 
paragraphs). The total introduction should be 1.5-2 pages double-spaced.

Use active voice. Be confident ("This paper estimates..." not "This paper 
attempts to..."). Preview results with specific magnitudes.
```

### 13.2 Reviewing an Introduction

```
Review my introduction against Head's Introduction Formula from 
paper-writing-guide.md. For each of the five components, evaluate:

1. HOOK: 
   - Is it specific and vivid, or generic?
   - Does it establish why the topic matters/is puzzling/is controversial/is big?
   - Is there a bait-and-switch problem?
   - Is there an "all my friends are doing it" problem?
   - Could it apply to any paper (bad) or only to this one (good)?

2. RESEARCH QUESTION: 
   - Is there an explicit "This paper asks/estimates/studies..." sentence?
   - Is the question understandable without knowing the literature?
   - Are the approach and key findings previewed with magnitudes?
   - Is the question connected to the hook?

3. ANTECEDENTS: 
   - Are only the closest 5-7 papers cited?
   - Is there a clear intellectual narrative (not a list of summaries)?
   - Are gaps identified respectfully (not insultingly)?
   - Could any cited papers be removed without loss?

4. VALUE-ADDED: 
   - Are there ~3 specific contributions?
   - Is each contribution concrete (not just "we contribute to the literature")?
   - Are they articulated relative to the antecedents?
   - Would a referee find them convincing?

5. ROAD MAP: 
   - Is it customized to this paper?
   - Does it mention specific landmarks?
   - Is it concise?

For each component, rate it as Strong / Adequate / Needs Work and explain 
why. Then provide specific revision suggestions.
```

### 13.3 Drafting the Empirical Framework

```
Following Bellemare's Middle Bits Formula in paper-writing-guide.md, 
draft the Empirical Framework section. Here is the information:

ESTIMATION STRATEGY:
- Estimating equation: [Write it out with all variables]
- Variable definitions: [Define each variable in the equation]
- Estimator: [OLS/2SLS/PPML/etc. and justification]
- Standard errors: [Clustering level and justification]
- Hypothesis test: [What the coefficient of interest represents, H₀ and H₁]
- Constructed variables: [Any variables that need to be built, with method]

IDENTIFICATION STRATEGY:
- Ideal experiment: [What you'd do with unlimited resources and a magic wand]
- Actual approach: [What you actually do and why it approximates the ideal]
- Unobserved heterogeneity: [What's unobserved, how you address it, what remains]
- Reverse causality: [Why it might be a concern, how you address it]
- Measurement error: [In which variables, what direction of bias, how you address it]
- SUTVA: [Whether spillovers are plausible, how you test/address them]

Write for Shapiro's "robot": linear (define before use), clear (no 
ambiguity), plain (no jargon for jargon's sake), formal (math is fine 
if correct). State assumptions explicitly. Do not try to persuade—just 
describe the approach and let the reader evaluate.
```

### 13.4 Drafting the Data Section

```
Following Bellemare's Middle Bits Formula in paper-writing-guide.md, 
draft the Data and Descriptive Statistics section. Here is the information:

DATA SOURCE: [Name of dataset, who collected it, when, where, why, 
under what authority]
SAMPLE: [Selection criteria, sampling frame, sample size, unit of 
observation, how it compares to the population of interest]
KEY VARIABLES: [For each: name, exact definition, how measured/constructed, 
any proxy concerns, units]
ATTRITION/MISSING: [How many observations lost, why, whether attrition 
is systematic]
MERGING: [If applicable: what datasets merged, merge keys, match rates, 
whether unmatched obs are systematically different]
IMPUTATION: [If applicable: what was imputed, method, sensitivity to 
imputation choices]

For the descriptive statistics discussion: don't enumerate means from 
the table. Instead, tell a story about what the data look like—highlight 
patterns that matter for the paper, comparisons to population benchmarks, 
and any features that foreshadow results or raise concerns.
```

### 13.5 Drafting the Results Section

```
Following Bellemare's Middle Bits Formula in paper-writing-guide.md, 
draft the Results section. Here is the information:

PRELIMINARY FIGURES: [Describe the figures you've created—scatter plots, 
event studies, kernel densities, maps. What do they show?]

CORE RESULTS: [Main regression results. Provide: coefficient of interest, 
SE, significance level, sample size. Describe how specifications build 
from simple to full. What is the economic magnitude?]

ROBUSTNESS CHECKS: [List all robustness checks performed and their results. 
Which go in the text vs. appendix?]

EXTENSIONS: [Any heterogeneity analysis, mechanism tests, additional 
outcomes. What do they show?]

LIMITATIONS: [Internal validity concerns that remain, external validity 
limitations, potential misinterpretations to head off]

Write for the robot: report results plainly without trying to persuade. 
State magnitudes in interpretable units. Don't discuss control variables 
unless they're germane to the main prediction. Build specifications from 
simple to complex so the reader can see what controls change.
```

### 13.6 Drafting the Conclusion

```
Following Bellemare's Conclusion Formula in paper-writing-guide.md, 
draft a conclusion for my paper. Here is the information:

KEY FINDINGS: [Summarize 3-4 main results with magnitudes and context]

LIMITATIONS: [Internal validity concerns, external validity concerns, 
measurement issues, what the results don't say]

POLICY IMPLICATIONS: [What the results mean for policy. Who wins/loses? 
Political feasibility? Implementation difficulty? Back-of-the-envelope 
cost-benefit if possible. Don't overclaim.]

FUTURE RESEARCH: [2-3 specific directions: theoretical extensions, 
better identification strategies, replication in other contexts, 
data that would be needed]

Write the summary as a narrative—synthesize findings into a big picture, 
not a mechanical restatement. The conclusion should be 1-1.5 pages 
double-spaced. Emphasize limitations even if they were discussed in 
the results section.
```

### 13.7 Full Paper Review

```
Review my full paper against the checklists in paper-writing-guide.md. 
For each section, provide:

1. ASSESSMENT: What's working well
2. GAPS: What's missing (check against the relevant checklist)
3. FIXES: Specific suggestions for improvement with example text

Pay special attention to:
- Does the introduction's contract match what the paper delivers? 
  (Shapiro's Step 4 test)
- Does the theoretical prediction map one-to-one to the empirical spec?
- Are robustness checks sufficient for a top journal?
- Are limitations adequately acknowledged?
- Does the body satisfy the "robot" test: linear, clear, plain, formal?
- Is there any persuasion in the body that should be removed?
- Are there linearity violations (concepts used before defined)?
- Is the notation consistent throughout?

Review in order: Introduction → Theory → Empirics → Data → Results → 
Conclusion. Then provide a summary of the 3 highest-priority revisions.
```

### 13.8 Prose Editing ("Robot" Test)

```
Edit the following section to satisfy Shapiro's "robot" test from 
paper-writing-guide.md. Check for:

- LINEARITY: Flag any concept, variable, or acronym used before defined. 
  Suggest where to add definitions or how to reorder.
- CLARITY: Flag ambiguous sentences, vague pronoun references ("this 
  shows..."), imprecise language ("the effect is large"). Provide 
  specific rewrites.
- PLAINNESS: Flag unnecessarily complex sentences, jargon that could 
  be simplified, passive voice, verbal tics ("it is important to note 
  that," "interestingly"). Provide plain alternatives.
- FORMALITY: Flag informal language or incorrect mathematics.
- PERSUASION: Flag any sentence in the body that tries to convince 
  rather than state. ("Our results convincingly demonstrate..." → 
  "The estimate in Column 3 is..."). The body should present 
  assumptions, methods, and findings neutrally.

For each issue found, provide:
(a) the original text
(b) the specific problem
(c) a revised version
```

### 13.9 Strengthening Identification Discussion

```
Review my identification strategy section against paper-writing-guide.md. 
For each of the four threats, evaluate:

1. UNOBSERVED HETEROGENEITY: 
   - Do I name specific plausible omitted variables?
   - Do I explain how my design addresses each one?
   - Do I acknowledge what unobserved heterogeneity might remain?

2. REVERSE CAUSALITY: 
   - Do I explain the specific reverse causality story?
   - Do I explain why my design rules it out (timing, instrument, etc.)?
   - Is the argument convincing?

3. MEASUREMENT ERROR: 
   - Do I discuss measurement error in both treatment and outcome?
   - Do I state the likely direction of bias (attenuation? other?)?
   - Is there non-classical measurement error I should worry about?

4. SUTVA: 
   - Do I consider specific spillover channels?
   - Do I discuss whether spillovers would bias my estimates up or down?
   - Can I test for spillovers?

For each threat that isn't adequately addressed, draft specific text I 
should add, following the "robot" writing principles (linear, clear, 
plain, formal, no persuasion).
```

### 13.10 Writing the Abstract

```
Following the abstract guidelines in paper-writing-guide.md, draft an 
abstract for my paper. Answer these five questions in roughly five sentences:

1. WHY DOES THIS TOPIC MATTER? [Hook in one sentence]
2. WHAT DOES THIS PAPER DO? [Research question in one sentence]
3. HOW? [Method, data, identification in one sentence]
4. WHAT DOES IT FIND? [Key results with magnitudes in 1-2 sentences]
5. WHY DO THE FINDINGS MATTER? [Implications in one sentence]

Target length: [journal's word limit, typically 100-150 words]. Be 
quantitative (include numbers). Be confident (no hedging). Be 
self-contained (no citations, no undefined acronyms, no references 
to sections or tables). Every word must earn its place.
```

---

## 14. Sources

- **Keith Head**, "The Introduction Formula," UBC Sauder School of Business.
  [https://blogs.ubc.ca/khead/research/research-advice/formula](https://blogs.ubc.ca/khead/research/research-advice/formula)

- **Marc Bellemare**, "The Conclusion Formula," October 2016.
  [https://marcfbellemare.com/wordpress/12060](https://marcfbellemare.com/wordpress/12060)

- **Marc Bellemare**, "Between the Introduction and the Conclusion: The 'Middle Bits' Formula for Applied Papers," January 2018.
  [https://marcfbellemare.com/wordpress/12797](https://marcfbellemare.com/wordpress/12797)

- **Jesse Shapiro**, "Four Steps to an Applied Micro Paper," Brown University / Harvard.
  [https://shapiro.scholars.harvard.edu/notes-and-lectures](https://shapiro.scholars.harvard.edu/notes-and-lectures)

### Supplementary References (mentioned in the source texts)

- **Deirdre McCloskey**, *Economical Writing*, 1999.
- **John Cochrane**, "Writing Tips for PhD Students," 2005.
- **William Thomson**, *A Guide for the Young Economist*.
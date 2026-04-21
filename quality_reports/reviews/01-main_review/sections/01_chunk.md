% [WHY THIS SETTING]
The German asylum system is well-suited to isolate this channel. First, asylum policy is determined at the federal level, so local variation in approval rates reflects bureaucratic discretion rather than policy change. Second, applicants are quasi-randomly allocated across Germany through a centralized distribution system, limiting sorting. Third, geographic separation between applicants' residences and the 48 Federal Office branch offices that process their claims allows me to disentangle decision-maker exposure to local sentiment from any direct effects of violence on applicants themselves.

%=============================================================================
% ANTECEDENTS (2-3 paragraphs) - Organize around closest literatures
%=============================================================================

% [LITERATURE 1: Discretion responds to outgroup violence or random events]
A growing literature documents that decision-makers respond to external events, but focuses on two categories: \textit{outgroup-perpetrated violence} or \textit{random shocks}. \cite{shayo2011judicial} show that judges exhibit heightened ingroup bias following terrorist attacks---violence perpetrated by members of the outgroup. \cite{brodeur2019terrorism} find that the 9/11 attacks reduced asylum approval rates for Muslim applicants in the United States, again responding to outgroup violence. For random events, \cite{eren2018emotional} document that unexpected losses in local football games lead to harsher juvenile sentencing, while \cite{emeriau2024victim} shows that news of Mediterranean shipwrecks---tragic but exogenous events---increases asylum approval rates in France through empathy.

% [LITERATURE 2: What's missing - ingroup violence toward outgroup]
Absent from this literature is how decision-makers respond to \textit{ingroup violence directed at the outgroup}. When members of the majority population attack minorities, does this signal permissive social attitudes that encourage stricter bureaucratic treatment? Or does it trigger empathy for the targeted group? The distinction matters: outgroup-perpetrated violence may activate threat perceptions that justify harsher treatment, while ingroup violence against a vulnerable population could activate competing moral concerns.

% [LITERATURE 3: Far-right violence effects - political only]
Recent work on far-right political violence documents effects on voting behavior and political rhetoric \citep{sabet2025terrorism, jomni2024terrorist}, establishing that such violence shapes the top-down political channel. Separately, a large literature documents substantial variation in asylum decisions across individual adjudicators \citep{ramjinogales2007refugee, chen2022judicial}. Whether far-right violence also shapes bureaucratic decision-making---the bottom-up channel---remains unstudied.

%=============================================================================
% VALUE ADDED (2 paragraphs) - CRITICAL: The most important paragraphs for referees
%=============================================================================

% [SUBSTANTIVE CONTRIBUTION]
Unlike prior work that documents decision-maker responses to outgroup-perpetrated violence \citep{shayo2011judicial, brodeur2019terrorism} or random emotional shocks \citep{eren2018emotional}, I provide evidence that popular sentiment---as signaled by \textit{ingroup} violence against a vulnerable minority---shapes bureaucratic discretion. The finding that asylum offices respond to local anti-refugee hostility, independent of any policy change, establishes that the bottom-up channel operates empirically.

% [MECHANISMS]
I also present suggestive evidence on two competing responses to ingroup violence against minorities. The estimated effect is larger for attacks receiving substantial media coverage, suggestive of a \textit{compliance} channel where officers respond to salient signals of local anti-immigrant sentiment. However, severe attacks---those endangering human life---show a partial offsetting effect, though institutional responses, changed legal representation, and other explanations remain plausible. This pattern connects to research on how violent tactics can backfire by triggering moral outrage \citep{feinberg2020activist, wasow2020agenda}.

%=============================================================================
% RESULTS PREVIEW (3-4 paragraphs, 25-30% of intro!) - Per David Evans analysis
%=============================================================================

% [MAIN FINDING]
Using administrative data on approximately 130,000 asylum applicants processed by Federal Office for Migration and Refugees (BAMF) branch offices between 2016 and 2018, I find that \textbf{approval rates decline by 1.5--2.0 percentage points in months 6--7 following an arson attack within 25km of the processing office}---a 29--38\% decline relative to the baseline monthly approval rate of 5.2\%. Effects of similar magnitude persist in months 8--9 but are not individually statistically significant. The timing of effects is consistent with the institutional lag between asylum interviews---when officer discretion is exercised---and the recording of decisions.

% [ROBUSTNESS]
These results are robust across multiple specifications. Effects are similar when using alternative distance thresholds (same county, 10km) though less precisely estimated with smaller treatment radii. The pattern holds across different sample timeframes (restricting to decisions through 2016, 2017, or 2018). Effects persist when excluding applicants who reside in the same county as their processing office, indicating that results reflect changes in decision-maker behavior rather than applicant responses to local violence.

% [MECHANISMS]
I investigate mechanisms through two channels. First, I interact treatment effects with news coverage of attacks. The estimated effect is larger for attacks receiving substantial media coverage, compatible with an information channel where salience matters. Second, I examine attack severity. While the baseline effect is negative, more severe attacks (aggravated arson involving risk to life) show a partial offsetting effect at longer horizons---consistent with research showing extreme violence can backfire by activating sympathy for targets \citep{feinberg2020activist}.

% [HETEROGENEITY - optional paragraph]
Heterogeneity analyses indicate that effects are concentrated among applicants from majority nationalities (Syrian and Afghan), consistent with attacks triggering stronger responses toward the groups most associated with the refugee crisis---though the concentration may also reflect higher baseline approval rates among these applicants, which leaves more room for decline.

%=============================================================================
% ROADMAP (1 paragraph)
%=============================================================================

The remainder of this paper proceeds as follows. Section \ref{sec:theory} develops competing predictions from compliance and empathy channels. Section \ref{sec:back} explains why Germany's allocation system creates geographic separation between applicants and decision-makers. Section \ref{sec:data} describes the linked administrative and attack-level data. Section \ref{sec:emp} presents the event-study design around first attacks near each branch office and discusses threats to identification, including pre-trends. Section \ref{sec:res} reports the main results, tests for heterogeneity by origin region, and investigates news coverage and attack severity as mechanisms. Section \ref{sec:conc} concludes.
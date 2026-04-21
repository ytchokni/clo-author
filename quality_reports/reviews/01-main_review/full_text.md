\documentclass[12pt, a4paper]{article}
%------------------------------------------------------------------------------------------------------------------------------------ PACKAGES
\usepackage{amsmath, amsfonts, amsthm, amssymb, array, bm, bbm, booktabs, color, enumerate, mathrsfs, mdframed, mathtools, graphicx, longtable, lscape, mathabx, multirow, natbib, parskip, setspace, statmath, subfigure, tabularx, tikz, makecell, tcolorbox, soul}

%\usepackage[symbol]{footmisc}
%\renewcommand{\thefootnote}{\fnsymbol{footnote}}

\usepackage[backref, colorlinks=true, linkcolor=HSG, urlcolor=HSG, citecolor=HSG]{hyperref}
\usepackage[left=2.5cm, right=2.5cm, top=2.3cm, bottom=2.3cm]{geometry}
\usepackage[english]{babel}
\usepackage[ddmmyyyy]{datetime}
%\usepackage[tocflat]{tocstyle} % TOC Styles
\usepackage[mathscr]{euscript}
\usepackage{pgfplots}
\usepackage{textcomp}
\usepackage{eurosym}
\usepackage{chngcntr}
\tcbuselibrary{breakable}
\bibliographystyle{chicago}
% \setlength{\parindent}{20pt} % No spacing after breaks
\setlength{\parskip}{6pt}
\definecolor{HSG}{rgb}{0.18, 0.45, 0.28} % Customize color
\tcbset{colback=green!2.5!white}
\tcbsetforeverylayer{colframe=HSG!85!white}
\newcommand{\ssq}{\sigma^2}
\newcommand{\Cov}{\mathrm{Cov}}
%\newcommand{}{}
\newcommand{\nn}{\nonumber}
\newcommand{\mtxb}{\begin{bmatrix}}
\newcommand{\mtxe}{\end{bmatrix}}
\renewcommand{\E}{\mathbb{E}}
\newenvironment{myproof}[1][\proofname]{%
  \begin{proof}[#1]$ $\par\nobreak\ignorespaces
}{%
  \end{proof}
}
\newcommand{\var}{\mathbb{V}}
\newcommand{\R}{\mathbb{R}}
\newcommand{\N}{\mathbb{N}}
% Removed: \b and \t overrode built-in LaTeX commands and were unused
% \renewcommand{\b}{\beta}
% \renewcommand{\t}{\theta}
\newcommand{\e}{\epsilon}
\newcommand{\bhat}{\hat{\beta}}
\newcommand{\that}{\hat{\theta}}
\newcommand{\xxinv}{(X'X)^{-1}}
\addtolength{\jot}{10pt}
\pgfplotsset{compat=1.18}
\newtheorem{proposition}{Proposition}
\newcommand{\sym}[1]{\ifmmode^{#1}\else\(^{#1}\)\fi}

% ── Descriptive statistics placeholders (update when FDZ data arrives) ──
\newcommand{\descN}{[TBD]}              % Total descriptive sample N (was 173,126)
\newcommand{\descApprovalRate}{[TBD]}   % Overall approval rate (was 58\%)
\newcommand{\descRefugeeShare}{[TBD]}   % Refugee status share of positive (was 67\%)
\newcommand{\descRefugeeAll}{[TBD]}     % Refugee status share of all (was 39\%)
\newcommand{\descSubsidiaryShare}{[TBD]} % Subsidiary share of positive (was 31\%)
\newcommand{\descSubsidiaryAll}{[TBD]} % Subsidiary share of all (was 18\%)
\newcommand{\descAsylumShare}{[TBD]}    % Asylum share of positive (was ~2\%)
\newcommand{\descYearSixteenSeventeen}{[TBD]} % Share in 2016--2017 (was 62\%)
\newcommand{\descYearNineteen}{[TBD]}   % Share in 2019 (was 11\%)
\newcommand{\descArsonCount}{[TBD]}     % Total arson attacks 2015--2021 (was 266)

%------------------------------------------------------------------------------------------------------------------------------------ TITLE
\title{\vspace{-1cm}\textbf{
\Large{Political Violence and Bureaucratic Discretion: Evidence from German Asylum Decisions}
}

\author {
        \href{mailto:ytchokni@diw.de}{Yogam Tchokni\footnote{DIW Berlin, \href{mailto:ytchokni@diw.de}{ytchokni@diw.de}}}}}
\date{\today}

%------------------------------------------------------------------------------------------------------------------------------------ MAIN TEXT BODY
\begin{document}
\maketitle

% \begin{center}
% \textbf{PRELIMINARY VERSION. DO NOT CITE OR CIRCULATE.}
% \end{center}

\begin{abstract}
% STRUCTURE (per Bellemare): Hook → Question → Context/Method → Finding → Mechanism

% [HOOK: Why it matters]
Policy implementation depends on the people who carry it out. When implementers possess discretionary power, their decisions may respond to local conditions beyond what formal rules prescribe---yet whether popular sentiment systematically shapes bureaucratic discretion remains largely unexplored.
% [QUESTION]
I test this using German asylum decisions, where arson attacks against refugee accommodations provide salient, localized signals of anti-immigrant hostility.
% [CONTEXT + METHOD]
The setting offers three identification advantages: asylum policy is federally determined, applicants are quasi-randomly allocated, and geographic separation between residences and the 48 Federal Office branch offices isolates decision-maker exposure. Using administrative data on approximately 130,000 applicants (2016--2018), I compare offices exposed to a first nearby attack against not-yet-treated offices in an event-study design.
% [FINDING]
Approval rates decline by 1.5--2.0 percentage points---a 29--38\% decrease relative to baseline---in months 6--7 following an attack, timing consistent with the institutional lag between interviews and decisions.
% [MECHANISM]
The effect is larger for attacks with greater news coverage, but severe attacks show a partial and imprecisely estimated offset, consistent with competing compliance and empathy responses.

\end{abstract}

{\bf Keywords}: Bureaucratic Discretion, Popular Sentiment, Immigration, Political Violence, Asylum

{\bf JEL codes}: D73, J15, K37



\newpage
\fontsize{12}{18}\selectfont

\section{Introduction}

%=============================================================================
% HOOK (2 paragraphs) - Per Keith Head: grab reader's attention, relate to real world
%=============================================================================

% [HOOK 1: Lipsky insight - policy implementation depends on implementers]
Policy implementation depends on the people who carry it out. Across courts, welfare offices, and government agencies, public servants exercise substantial discretion within the boundaries of formal rules \citep{lipsky2010street}. This discretion shapes outcomes in consequential domains---judges determine sentences, case workers allocate benefits, and immigration officers decide asylum claims. When implementers possess such power, their decisions may respond not only to the merits of individual cases but also to the social and political conditions of the local environment in which they operate.

% [HOOK 2: Popular sentiment and discretion - underexplored]
Whether popular sentiment systematically shapes the exercise of bureaucratic discretion remains an open question. The canonical account of how public opinion affects policy runs through elected officials: voters signal preferences, politicians respond, and policy adjusts accordingly. But if local conditions also influence the implementers who apply these policies day-to-day, a \textit{bottom-up} channel exists through which sentiment shapes outcomes---independent of any top-down policy change. Despite the potential significance of this channel, direct evidence on whether signals of popular sentiment affect bureaucratic decision-making remains scarce.

%=============================================================================
% RESEARCH QUESTION (1 paragraph) - State explicitly
%=============================================================================

% [EXPLICIT QUESTION]
I test whether popular sentiment shapes bureaucratic discretion using German asylum decisions. Arson attacks against refugee accommodations---perpetrated by members of the majority population against a vulnerable minority---serve as salient, localized signals of anti-immigrant hostility. I ask: \textbf{when decision-makers observe such signals of local sentiment, do they adjust their exercise of discretion?}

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


%=============================================================================
%=============================================================================
\section{Conceptual Framework}\label{sec:theory}
%=============================================================================
%=============================================================================

% [FRAMING: Arson attacks as salience shocks]
To operationalize the general question---whether popular sentiment shapes bureaucratic discretion---I conceptualize arson attacks against refugee accommodations as salient events that increase the local visibility of anti-immigrant sentiment and social dissatisfaction. Such attacks signal that segments of the population hold strong anti-refugee views---views intense enough to motivate violent action. For asylum officers processing claims, these attacks may shift behavior through two opposing channels.

%-----------------------------------------------------------------------------
\subsection{Compliance Channel}
%-----------------------------------------------------------------------------

% [MECHANISM: Pressure → lower approvals]
The \textbf{compliance channel} predicts that arson attacks \textit{decrease} approval rates. Under this mechanism, attacks alter officers' perceptions of local public opinion, leading them to adjust decisions to appease perceived social tensions. Even if officers personally disagree with anti-refugee sentiment, awareness of local hostility may---consciously or unconsciously---shift their exercise of discretion toward stricter standards.

% [WHY THIS MIGHT OPERATE]
Several factors could drive compliance. Officers may experience social pressure from colleagues or acquaintances in the local community. They may perceive that stricter decisions are implicitly expected given the political climate. Or, following the logic of ``street-level bureaucracy'' \citep{lipsky2010street}, they may adjust behavior to reduce conflict with the populations they serve.

%-----------------------------------------------------------------------------
\subsection{Empathy Channel}
%-----------------------------------------------------------------------------

% [MECHANISM: Threat → higher approvals]
The \textbf{empathy channel} predicts that arson attacks \textit{increase} approval rates. Under this mechanism, attacks serve as salient reminders that refugees face genuine threats to their physical safety. Violence directed at refugee accommodations may evoke sympathy among decision-makers, leading them to view applicants more favorably.

% [CONNECTION TO VIOLENT PROTEST LITERATURE]
This channel connects to a broader literature on public responses to political violence. Research on social movements documents that extreme protest tactics frequently backfire: while violence may signal intensity of preferences, it also activates moral outrage and sympathy for targets \citep{feinberg2020activist, simpson2018violent}. \cite{wasow2020agenda} shows that violent versus nonviolent Black protests in the 1960s shifted public opinion and voting in opposite directions, with violence benefiting the opposition. \cite{chenoweth2011civil} document that nonviolent resistance campaigns are more effective than violent ones precisely because violence alienates potential supporters.

% [WHEN EMPATHY MIGHT DOMINATE]
The empathy channel may be particularly relevant for severe attacks that clearly endanger human life. Minor property damage may primarily signal political opposition, activating the compliance channel. But attacks that injure people or pose serious risk of harm shift the frame from ``refugees as burden'' to ``refugees as victims,'' activating empathy. This distinction mirrors the ``radical flank'' debate: \cite{haines1984black} argued that radical tactics can benefit moderate factions by making their demands seem reasonable, but subsequent work suggests this depends critically on whether violence harms people or property \citep{simpson2018violent}.

%-----------------------------------------------------------------------------
\subsection{Predictions}
%-----------------------------------------------------------------------------

% [TESTABLE PREDICTIONS]
The two channels generate opposing predictions about the sign of treatment effects:
\begin{itemize}
    \item If \textbf{compliance dominates}: Negative treatment effect (lower approval rates following attacks)
    \item If \textbf{empathy dominates}: Positive treatment effect (higher approval rates following attacks)
    \item If \textbf{both channels operate}: Net effect depends on relative magnitudes; may vary by attack characteristics
\end{itemize}

% [HETEROGENEITY PREDICTIONS]
I test for mechanism heterogeneity along two dimensions:
\begin{enumerate}
    \item \textbf{News coverage}: If the compliance channel operates through information about local sentiment, effects should be larger for attacks receiving more media coverage.
    \item \textbf{Attack severity}: If the empathy channel activates for threats to human life, severe attacks (aggravated arson, i.e., offenses under \S 306a/306b/308 StGB that endanger human life; see Section~\ref{sec:data}) should show different effects than minor property damage.
\end{enumerate}


%=============================================================================
%=============================================================================
\section{Institutional Setting}\label{sec:back}
%=============================================================================
%=============================================================================

% [PURPOSE: Describe institutional features essential for identification]
% Key elements: (1) quasi-random allocation, (2) geographic separation, (3) officer discretion

This section describes three institutional features of the German asylum system that are essential for the empirical strategy: the quasi-random allocation of applicants across Germany, the geographic separation between applicants and the offices that process their claims, and the discretionary power of decision-makers.

%-----------------------------------------------------------------------------
\subsection{Allocation System and Geographic Separation}\label{sec:process}
%-----------------------------------------------------------------------------

% [QUASI-RANDOM ALLOCATION]
Germany administers refugee arrivals through a centralized allocation system. Upon arrival, asylum seekers register at reception centers and are allocated to federal states via the EASY system (\textit{Erstverteilung der Asylbegehrenden}), which follows the Königsteiner Schlüssel---a formula weighted by each state's population and tax revenue. States then distribute individuals to municipalities based on housing availability. Allocation decisions are largely independent of individual refugee characteristics \citep{jaschke2022scared, aksoy2023first}.

% [GEOGRAPHIC SEPARATION - KEY FOR IDENTIFICATION]
\textbf{Geographic separation between applicants and decision-makers.} Following municipal assignment, applicants are directed to one of 48 BAMF branch offices for processing. These branch offices are often located in different counties than applicants' residences. In total, just 48 branch offices process claims for all 400 German counties. This geographic separation is central to the identification strategy: an arson attack occurring near a BAMF office affects the decision-makers at that office, but not applicants residing in distant counties who happen to be processed there.

%-----------------------------------------------------------------------------
\subsection{Decision Process and Officer Discretion}\label{sec:discretion}
%-----------------------------------------------------------------------------

% [INTERVIEW PROCESS]
Each applicant undergoes a personal interview conducted by an asylum officer (the ``decision-maker''). The interview forms the basis for assessing eligibility for protection. Officers have substantial discretion: they control the line of questioning, assess the credibility of testimony, and ultimately determine both whether to grant protection and what level of protection to award.

% [PROTECTION OUTCOMES]
Applicants may receive one of several outcomes: full refugee status under the Geneva Convention (three-year permit, immediate family reunification), subsidiary protection (one-year permit, restricted reunification), a deportation ban, or rejection. Rejected applicants may appeal to administrative courts. See Appendix Table \ref{tbl:protect_type} for detailed descriptions of protection levels.

% [VARIATION IN DISCRETION]
The degree of discretion varies by applicant origin. During 2016--2018, Syrian applicants were rarely rejected outright, though officers exercised discretion over whether to grant full refugee status or the less favorable subsidiary protection.\footnote{In 2016, only 167 of 266,866 Syrian applications were rejected, but only 165,754 received full protection status---the remainder received subsidiary protection, which restricts family reunification.} For applicants from other origins, officer discretion extends to the binary approval decision as well.


\section{Data and Measurement} \label{sec:data}

\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{Figures/arson_map.png}
\caption{Arson Attacks on Refugee Accommodations by County and Year}
\label{fig:arson_map}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Data from parliamentary interpellations (Kleine Anfragen) to the German federal government, compiled from Federal Criminal Police Office records. Counties are shaded by the number of arson attacks on refugee accommodations recorded in each year. The 2020--2023 panel aggregates the post-sample period for comparison.
\end{minipage}
\end{figure}






\subsection{Asylum Applications}
My main data source is the Central Register of Foreign Nationals (\textit{Ausländerzentralregister}, AZR), a nationwide administrative register that is centrally managed by a federal office. It contains personal data, nationality, residency status, and other legal matters such as asylum applications, for all non-German citizens residing in or having resided in the country. BAMF provides a 20\% random sample for research purposes \citep{gleiser2024azr}. The sample was drawn from the AZR on 31 December 2023. Entries from individuals who are deceased or have left the country are deleted after 10 years. Foreigners who attain citizenship are immediately removed from the data. The residence status history of refugees can be used to infer locations, points in time, and decisions in the asylum application process. The dataset also contains some socio-demographic information such as age, gender, country of origin, education, and previous employment. The dataset does not contain agent-level information on who processes applications. The records include basic demographic information, as well as the county of residence and the county of the Federal office branch where the application was processed.

I restrict the estimation sample to applications decided between 2016 and 2018. During 2015, the unprecedented volume of asylum applications led BAMF to adopt simplified approval procedures for several nationalities, including expedited written decisions without individual interviews. Since the identification strategy relies on officer discretion exercised at the personal interview, including 2015 decisions---most of which bypassed the discretionary stage---would dilute the sample with outcomes unaffected by local conditions. Treatment timing is computed over the full 2015--2021 interpellation window, so offices that experienced their first nearby arson attack in 2015 enter the sample as already treated.

Table \ref{tbl:desc_app} reports summary statistics of the applications in the sample. Most of the application decisions occurred in 2016 and 2017 (\descYearSixteenSeventeen); an additional \descYearNineteen{} of decisions fall in 2019, reflecting applications filed in late 2018 whose decisions were recorded the following year. A majority of applications (\descApprovalRate) received a positive outcome. The most common form of protection is refugee status as defined by the Geneva Convention, accounting for \descRefugeeShare{} of positive decisions (\descRefugeeAll{} of all applications), followed by subsidiary protection at \descSubsidiaryShare{} of positive decisions (\descSubsidiaryAll{} of all applications). Asylum for political refugees under Art.~16a of the Basic Law is very rarely granted (approximately \descAsylumShare). The largest group by country of origin is Syrian nationals. The descriptive sample comprises \descN{} applications; the event-study estimation sample is smaller (approximately 130,000 applicants) because it restricts to applications where the processing office can be linked to a treatment event window and excludes observations outside the event-study support.

\begin{table}[h]
    \centering
    \caption{Descriptive Statistics: Asylum Applications}
    \label{tbl:desc_app}
    \input{Tables/tbl_desc_appl}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Sample includes all asylum applications in the 20\% AZR random sample filed between 2016 and 2018. Year indicates the calendar year of the decision, not the filing date; applications filed in late 2018 may have decisions recorded in 2019. Protection type shares are conditional on receiving a positive decision. Source: 20\% random sample from the AZR.
\end{minipage}
\end{table}


\subsection{Attacks Against Refugees}
A key source of administrative data on anti-refugee violence comes from parliamentary interpellations (Kleine Anfragen) submitted to the German federal government. These interpellations are formal inquiries that require the government to provide detailed information on specific topics, in this case regarding attacks on refugee accommodations and asylum seekers.

The federal government compiles responses using data from the Federal Criminal Police Office (Bundeskriminalamt, BKA) through the Criminal Police Reporting Service for Politically Motivated Crime (Kriminalpolizeilicher Meldedienst in Fällen Politisch motivierter Kriminalität, KPMD-PMK). These reports provide comprehensive incident-level data on:

\begin{itemize}
    \item \textbf{Attacks on asylum accommodations}: Including both occupied facilities and those under construction
    \item \textbf{Attacks on asylum seekers}: Incidents targeting refugees in public spaces
    \item \textbf{Far-right protests}: Organized events at or near refugee facilities, including participant counts and organizing groups
\end{itemize}

Each incident is recorded with the date, location (city and state), the specific criminal offense, and the number of identified suspects.

I use quarterly interpellations covering 2015--2021, which provide the most systematic and comprehensive administrative record of anti-refugee violence during this period. The data capture \descArsonCount{} arson attacks on refugee accommodations. The full 2015--2021 window is used to determine the timing of each office's first nearby attack, ensuring that offices attacked before the 2016--2018 estimation sample are correctly classified as already treated. Figure~\ref{fig:arson_map} displays the geographic distribution of these attacks across German counties over time.

Data quality considerations: The interpellation data have several advantages over media-based compilations. First, they are based on official police reports rather than media coverage, reducing concerns about selective reporting. Second, they provide standardized legal classifications of offenses. However, the data reflect reported and classified crimes; incidents that go unreported or are not classified as politically motivated will not appear in these statistics.

\textbf{Arson offense classifications.} The data classify arson incidents according to the German Criminal Code (\textit{Strafgesetzbuch}, StGB). The relevant paragraphs include: \S 306 (simple arson, \textit{Brandstiftung}), which covers intentionally setting fire to property; \S 306a (aggravated arson, \textit{Schwere Brandstiftung}), which applies when fire endangers human life or involves occupied buildings; \S 306b (especially aggravated arson, \textit{Besonders schwere Brandstiftung}), which covers cases causing serious bodily harm; \S 306d (negligent arson, \textit{Fahrlässige Brandstiftung}); and \S 308 (causing an explosion, \textit{Herbeiführen einer Sprengstoffexplosion}). I construct an \textit{aggravated arson} indicator for attacks classified under \S 306a, \S 306b, or \S 308, representing offenses with higher potential risk to human life. This distinction allows me to examine whether the severity of attacks moderates their effect on asylum decisions.

\subsection{Asylum Process Durations and the Critical Role of the Interview}

The asylum application process in Germany consists of two primary stages: the period from application submission to the personal interview (\textit{Anhörung}), and the period from interview to final decision.

Appendix Figures \ref{fig:dur_application_interview} and \ref{fig:dur_total} display the total durations of asylum applications until a decision by the BAMF branch office between the fourth quarter of 2014 and the third quarter of 2018.

The interview serves as the primary opportunity for decision-makers to assess the credibility and substance of an asylum claim. During this meeting, officers evaluate the applicant's testimony, probe for inconsistencies, and form judgments about protection eligibility. While applications are filed and administrative processing occurs over extended periods, the interview represents the concentrated moment when subjective evaluation takes place. Events occurring close to this critical decision point are therefore most likely to influence officer judgments, whether through heightened threat perceptions following local violence or through increased empathy following humanitarian tragedies. \footnote{\cite{emeriau2023learning} uses interview dates to identify the timing of discretionary effects on asylum decisions.}


\subsection{County Characteristics}

I use the county-level vote share for the Alternative for Germany (AfD) in the 2017 federal election as a proxy for anti-immigrant sentiment. The AfD was founded in 2013 as a reaction to Eurozone bailouts but gradually evolved into an anti-immigration party, particularly after the 2015 refugee crisis, cementing its focus on nationalist and anti-immigration policies after a leadership change.

The data are merged with the asylum applications at the county level. Table \ref{tbl:desc_county} reports summary statistics at application level. On average, arson attacks in the county of residence occurred 0.17 times in the month prior to application, compared to 0.12 times in the county where the application was processed. AfD vote shares are also lower in branch office counties (10\% vs.\ 11\%), consistent with BAMF offices being located predominantly in larger, more urban counties where far-right vote shares tend to be lower.

\begin{table}[h]
    \centering
    \caption{Descriptive Statistics: County Characteristics}
    \label{tbl:desc_county}
    \input{Tables/tbl_desc_county}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: County-level variables merged with asylum applications at the county level. ``Resid'' refers to the applicant's county of residence; ``branch'' refers to the county of the BAMF branch office processing the application. AfD \% is the Alternative for Germany vote share in the 2017 federal election. L1M and L6M denote the number of arson attacks in the last 1 and 6 months, respectively. Statistics reported at the application level ($N$ = number of application-level observations). Source: AZR, parliamentary interpellations, federal election data.
\end{minipage}
\end{table}


\section{Empirical Strategy} \label{sec:emp}

% Structure: (1) Identification Strategy leads, (2) Estimation Strategy, (3) Threats
% Per Bellemare: Clearly separate what identifies the effect from how you estimate it

\subsection{Identification Strategy}\label{subsec:identification}

% KEY INSIGHT: Geographic separation isolates decision-maker effects from applicant effects

The identification strategy exploits a key institutional feature of the German asylum system: the geographic separation between decision-makers and applicants. While applicants reside in assigned counties across Germany, their cases are processed by one of 48 BAMF branch offices. This separation allows me to distinguish effects on decision-makers from effects on applicants themselves.

% Why geographic separation works:
% - Attacks near BAMF offices affect officers but not distant applicants
% - Attacks near applicant residences could affect both (confounder)
% - We focus on office-proximate attacks to get clean decision-maker effect

The core identification assumption is that arson attacks occurring near BAMF offices affect asylum outcomes \textit{only through their effect on decision-makers}. Because applicants reside elsewhere, attacks near processing centers are unlikely to directly affect applicant behavior, case preparation, or other factors that might independently influence outcomes. This geographic wedge provides the variation needed to estimate the effect of nearby political violence on bureaucratic decisions.

\paragraph{Treatment Definition.} A BAMF branch office is considered treated upon the first arson attack occurring within a 25km radius. I focus on first attacks to capture the initial institutional shock and avoid complications from cumulative exposure or dynamic treatment effects. This definition yields clear pre- and post-treatment periods for each office.

\subsection{Estimation Strategy}\label{subsec:estimation}

% Structure: (1) Panel structure, (2) Risk set definition, (3) Equation, (4) Fixed effects, (5) Clustering

\paragraph{Panel Structure and Outcome Definition.} I construct a person $\times$ month panel where each observation represents an applicant-month. The outcome $Y_{irdt}$ is a binary indicator equal to one if applicant $i$ receives a positive decision in calendar month $t$, at duration $\tau$ months since application, and zero otherwise. Applications leave the sample upon receiving any decision.

\paragraph{Sample Restrictions and Identifying Assumption.} The administrative data record only final outcomes; interview dates and whether a given positive outcome results from an initial officer determination or a subsequent successful appeal are not observed. I address this by restricting the analysis to decisions made within the first 12 months of application, which predominantly captures first-instance rulings rather than appeal outcomes. The timing of the asylum process makes this window appropriate: interviews occur on average 4--6 months after application, and initial decisions follow shortly thereafter, placing most first-instance rulings within the 12-month window. Appeals, by contrast, take substantially longer---parliamentary inquiries report that administrative court proceedings averaged 7.4 months in 2016, rising to 12.4 months in 2018, measured from the date of filing; since appeals are filed only after an initial rejection, they are unlikely to resolve within 12 months of the original application. Figure \ref{fig:asylum_cases} illustrates which outcomes are observed under this restriction.

This approach requires a specific identifying assumption: that treatment shifts the \textit{probability} of a positive initial decision, not the \textit{timing} of when that decision is issued. If arson attacks caused officers to defer positive initial decisions past month 12 rather than to issue negative ones within it, the two mechanisms would be observationally equivalent---a deferred approval and a timely rejection both produce zero approvals within the window. The plausibility of this assumption rests on the distinction between changing the content of a decision and strategically holding a file: the latter would require officers to consciously defer cases, a behavior less consistent with the caseload targets and processing pressures BAMF operated under during 2016--2018. I return to this assumption in the robustness section.

\begin{figure}[htbp]
\centering

\noindent
\begin{minipage}{\linewidth}
\raggedright
\textbf{(a) Case A: Observed Approval}\\[0.5em]
\includegraphics[width = \linewidth]{Figures/diagrams/application_case_1.pdf}
\end{minipage}

\vspace{2em}

\noindent
\begin{minipage}{\linewidth}
\raggedright
\textbf{(b) Case B: Observed Rejection}\\[0.5em]
\includegraphics[width = \linewidth]{Figures/diagrams/application_case_2.pdf}
\end{minipage}

\vspace{2em}

\noindent
\begin{minipage}{\linewidth}
\raggedright
\textbf{(c) Case C: Appeals Outcome}\\[0.5em]
\includegraphics[width = \linewidth]{Figures/diagrams/application_case_3.pdf}
\end{minipage}

\caption{Data Observability in Asylum Decision Processes}
\label{fig:asylum_cases}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Schematic illustration of three types of asylum application outcomes and their observability under the 12-month restriction. Case A: positive decision within 12 months (observed). Case B: negative decision within 12 months (observed as zero in outcome variable). Case C: appeal process extending beyond 12 months (applicant exits sample as censored). The 12-month window is designed to capture first-instance determinations while excluding most appeals.
\end{minipage}
\end{figure}


\paragraph{Event Study Specification.} Following \cite{miller2021medicaid}, I estimate an event-study specification comparing approval rates between treated and not-yet-treated offices. The comparison group consists of offices that have not yet experienced a first arson attack within 25\,km during the sample period. Offices that never experience treatment within the sample are included in the comparison group for all periods.

\begin{align}
    Y_{irdt} =  \sum_{\substack{k=-5 \\ k \neq -1}}^{10} \beta_k \cdot \mathbf{1}(t - T_{d} = k) + \gamma_r + \gamma_d + \delta_{t, \tau, n} + X_{i} \Gamma + \varepsilon_{irdt} \label{eq:eventstudy}
\end{align}

where $T_d$ denotes the calendar month of the first arson attack within 25\,km of branch office $d$, and $Y_{irdt}$ equals one if applicant $i$ from nation $n$, residing in county $r$ and processed by branch office $d$, receives a positive decision in month $t$, and zero otherwise. Here $t$ indexes calendar months and $\tau$ denotes months since application. Specifically, $\tau \equiv t - t_0^i$, where $t_0^i$ is the calendar month of applicant $i$'s application. Since $\tau$ is a deterministic function of $i$ and $t$, it is absorbed by the subscripts already present on $Y$. The coefficients $\beta_k$ capture the change in approval probability at event-time $k$ relative to the period immediately before treatment ($k = -1$). The event window spans $k \in \{-5, \ldots, -2, 0, \ldots, 10\}$, with $k = -1$ as the omitted reference period. The nationality dimension $n \equiv n(i)$, denoting applicant $i$'s nationality, enters through the fixed effect $\delta_{t, \tau, n}$ rather than as a separate subscript on $Y$. The error term $\varepsilon_{irdt}$ captures remaining unobserved determinants of approval.

\paragraph{Fixed Effects.} The model includes:
\begin{itemize}
    \item $\gamma_r$: Residence county fixed effects (absorb local conditions affecting applicants)
    \item $\gamma_d$: Branch office fixed effects (absorb time-invariant office characteristics)
    \item $\delta_{t, \tau, n}$: Calendar month $\times$ duration $\times$ nationality fixed effects (flexibly control for time-varying approval patterns by nationality and case duration)
\end{itemize}

\paragraph{Controls.} $X_i$ includes individual characteristics: gender, family status, birth year, and minor status, with coefficient vector $\Gamma$. Standard errors are clustered at the branch office level to account for correlation in decisions within offices. The 48 branch offices provide the identifying variation; the number of offices that experience a first arson attack within 25km during the sample period determines the effective treated cluster count.


\subsection{Threats to Identification}

\subsubsection{Allocation of Refugees}

My identification strategy leverages the quasi-random allocation of refugees across German counties. While certain counties specialize in processing applications from specific countries of origin, these specializations remain largely stable over time. The key identifying assumption is that the distribution of refugees across German regions does not systematically change in correlation with local anti-immigrant sentiment. Even if counties attempted to select applicants based on local attitudes, my specifications control for all refugee characteristics available for them to select on, including country of origin, gender, age, and family status.

One data limitation is the absence of agent-level information, which prevents me from controlling for individual civil servant fixed effects or compositional changes within BAMF branch offices. Consequently, I report effects at the branch office level. BAMF underwent substantial hiring during 2015--2017, meaning that staff composition changed considerably over the sample period. Without officer-level identifiers, I cannot separate behavioral change among incumbent officers from compositional effects of new hires. The direction of bias from new hires is ambiguous: newly hired officers may be more susceptible to local sentiment due to limited institutional socialization, or less susceptible due to recent training emphasizing procedural standards.

The final consideration involves data retention policies. Records are deleted after 10 years for deceased individuals or those who have left the country, as well as for naturalized citizens. My sample therefore suffers from survivorship bias: individuals who naturalized before 31 December 2023 are removed from the register and do not appear in the data. If treatment affects the probability of eventual naturalization---for example, by reducing protection rates and thereby delaying eligibility---this could introduce differential attrition. The magnitude of this concern is limited by the short window between treatment (2016--2018) and the data extraction date (2023), which leaves at most five to eight years for naturalization, but it cannot be fully excluded.

\paragraph{Balance Tests.} To examine whether applicant composition changes around treatment, I regress applicant characteristics on event-time dummies using the same specification as above. Figure~\ref{fig:balance} and Table~\ref{tab:balance} in the Appendix show that gender composition (single male) and Syrian nationality show no significant pre-trends. Regional composition (African, Middle Eastern, European shares) shows some significant coefficients in earlier pre-treatment periods, though these attenuate closer to the treatment date. Predicted approval rates---computed from pre-treatment or never-treated cell means---do not change around treatment (Table~\ref{tab:balance_predicted}), suggesting that any compositional shifts are absorbed by the calendar month$\times$duration$\times$nationality fixed effects in the main specification.

\paragraph{Exogeneity of Attack Timing.} The identifying assumption requires that the timing of first arson attacks near BAMF offices is uncorrelated with unobserved determinants of approval rates, conditional on the fixed effects. Arson attacks are not randomly assigned: they cluster in areas with rising anti-immigrant sentiment. The concern is that this sentiment independently affects officers through channels other than the attack---colleague conversations, local media tone, or community attitudes---making the attack a symptom rather than the cause. Three features of the design mitigate this concern. First, the calendar month $\times$ nationality $\times$ duration fixed effects absorb nationwide sentiment shifts. Second, branch office fixed effects absorb time-invariant local attitudes. Third, the residence county fixed effects ensure that local sentiment near applicants' homes does not confound the estimate. What remains unabsorbed is time-varying sentiment \textit{specific to the branch office's locality} that correlates with attack timing. I cannot fully rule out this threat. The event study's pre-treatment coefficients provide indirect evidence. In the baseline specification without residence county fixed effects, pre-treatment coefficients at months $-4$ and $-3$ are positive and borderline significant. Adding residence county fixed effects eliminates this pattern, suggesting that compositional differences across residence counties, rather than pre-existing trends in officer behavior, drive the baseline elevation. In the preferred specification, pre-treatment coefficients show no evidence against parallel trends, though the pre-treatment window is short and the test has limited power.

\paragraph{Spillover.} The event study design assumes that arson attacks near one BAMF branch office do not affect decisions at other offices. This assumption may be violated if officers learn about attacks through national media, internal BAMF communications, or professional networks. Such spillover would partially treat the comparison group and attenuate the estimated effects toward zero, making the estimates conservative. The mechanism results support this interpretation: effects are larger for attacks with greater news coverage, suggesting that information transmission matters. If national media coverage also reaches officers at distant offices, the true effect of localized violence exceeds the estimates reported here.

\paragraph{Institutional responses.} BAMF leadership may have responded to arson attacks with internal directives, changes in oversight intensity, or personnel reallocation---channels distinct from individual officer discretion. If such institutional responses systematically lowered approval rates at affected offices, the estimated effect would conflate individual behavioral change with top-down institutional reactions. Without access to internal BAMF communications or policy directives, I cannot separate these channels. The office-level analysis therefore captures the combined response of the institution and its officers to nearby violence.

\paragraph{Legal representation.} Arson attacks may trigger increased legal aid or NGO mobilization near affected areas, which could independently affect approval rates by improving case preparation. Since applicants reside in different counties from their processing offices, this channel would need to operate through the applicant's residence county rather than the office's locality. The residence county fixed effects in the preferred specification absorb time-invariant differences in legal support across applicant locations, but time-varying changes in legal mobilization triggered by nearby attacks remain a potential confound.

\section{Results} \label{sec:res}

Figure \ref{fig:event_arson} presents the event-study estimates. Approval rates decline in months 6--9 following an arson attack near the BAMF branch office, returning to baseline by month 10. The peak effect occurs in month 6, with a decline of 2.0 percentage points (significant at the 1\% level), followed by 1.5 percentage points in month 7 (significant at the 10\% level; Table~\ref{tab:event_study}, Column 2). Against a baseline monthly approval rate of 5.2\%, these represent relative declines of 29--38\%. Effects of similar magnitude persist in months 8--9 but are not individually statistically significant. The pattern for full refugee status is nearly identical (Figure~\ref{fig:event_arson}b). Pre-treatment coefficients in the preferred specification show no evidence against parallel trends, though the pre-treatment window is short and the test has limited power.

The onset of effects at months 6--9 is consistent with the interview-decision lag described in Section \ref{subsec:estimation}. Officers exercise discretion at the interview, which occurs approximately 4--6 months after application; the decision notice follows. An arson attack must therefore precede the interview to affect the outcome, making substantial effects in the first few months after treatment unlikely. As \cite{emeriau2023learning} notes, the interview is the moment at which officer discretion is highest. See the Appendix for further descriptives on timing between application, interview, and decision.

\begin{figure}[httb!]
\centering

\begin{minipage}{0.8\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_event_study_acce_nevertreated.png}
    \vspace{0.8em}
    \textbf{(a) Any Protection}
\end{minipage}
 \\
\begin{minipage}{0.8\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_event_study_full_nevertreated.png}
    \vspace{0.3em}
    \textbf{(b) Full Protection}

\end{minipage}

\caption{Event study: Effect of arson attacks on asylum approval rates. Coefficients show change in probability of receiving protection relative to the month before treatment ($k=-1$). Vertical bars indicate 95\% confidence intervals. Standard errors clustered at branch office level. Sample: approximately 130,000 applicants observed over 786,000 person-months, 2016--2018.}
\label{fig:event_arson}

\end{figure}

Table~\ref{tab:event_study} reports the corresponding point estimates and standard errors for the preferred specification (Column 2). In addition to the preferred specification with residence county fixed effects, I estimate a baseline specification without them and a specification restricted to applicants whose residence county differs from their processing office county. The latter directly addresses the concern that results reflect applicant-side responses to local violence rather than changes in decision-maker behavior.

\begin{table}[httb!]
    \centering
    \caption{Event study: Effect of arson attacks on asylum approval rates}
    \label{tab:event_study}
\input{Tables/table1_main_results}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Dependent variable: binary indicator equal to one if the applicant receives any form of protection in a given month. Coefficients represent the change in approval probability relative to the month before treatment ($k=-1$). Column (1): baseline specification with BAMF branch office and calendar month $\times$ duration $\times$ nationality fixed effects. Column (2): preferred specification adding residence county fixed effects. Column (3): restricted to applicants whose residence county differs from the branch office county. All specifications include demographic controls (gender, family status, birth year, minor status). Standard errors clustered at the BAMF branch office level in parentheses. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}

Table \ref{tab:main_results} summarizes the treatment effects across subgroups using collapsed difference-in-differences estimates, replacing the 12 post-treatment event-study coefficients with a single post-treatment indicator. The overall effect is a reduction of 0.9 percentage points in approval probability (s.e.\ $= 0.004$), relative to a baseline mean of 4.5\% in the collapsed sample (lower than the 5.2\% event-study mean due to the longer observation window and different sample composition)---equivalent to a 20\% decline in the monthly approval rate. The effect is heterogeneous: it is concentrated among applicants from majority nationalities ($-0.022$, s.e.\ $= 0.011$) and those with higher baseline approval probability ($-0.016$, s.e.\ $= 0.006$). No effect is detected for applicants with very low baseline approval probability, consistent with a floor effect. Figure~\ref{fig:split_samples} visualizes these patterns.

\begin{table}[httb!]
    \centering
\caption{Arson attacks and approval rates: Collapsed difference-in-differences estimates}
\label{tab:main_results}
\input{Tables/table_did_summary}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Dependent variable: binary indicator equal to one if the applicant receives any form of protection in a given month. Each row reports the coefficient on a post-treatment indicator from a separate regression estimated on the indicated subsample. All specifications include BAMF branch office, residence county, and calendar month $\times$ duration $\times$ nationality fixed effects, as well as demographic controls (gender, family status, birth year, minor status). Standard errors clustered at the BAMF branch office level in parentheses. Standard errors marked (.) indicate insufficient within-group variation for estimation. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}

\subsection{Robustness}

I assess the sensitivity of my main findings across several dimensions. First, I examine the sensitivity of my results to different observation timeframes. Table \ref{tab:robustness_timeframe} presents event study estimates when extending the sample to include 2015 decisions (the full 2015--2018 window) or restricting to earlier decision cutoffs (up to 2017 and 2016, respectively). The consistent patterns across these varying timeframes suggest that my findings are not driven by specific periods within my sample and are robust to including the 2015 decisions excluded from the baseline specification.

Second, I test the robustness of my results to alternative definitions of the treatment variable based on different distance thresholds for arson attacks. Table \ref{tab:robustness_distance} shows event study estimates using arson attacks defined within the same county as the BAMF office, within 10km, and within 25km. Effects are similar in size for the smaller thresholds but less precisely estimated.

Third, I discuss a key data limitation and the identifying assumption it entails. The administrative records report only final asylum outcomes; it is not possible to observe whether a positive decision results from an initial officer determination at interview or from a subsequent successful appeal. The 12-month window is designed to address this: since interviews occur roughly 4--6 months after application and initial decisions follow shortly thereafter, the window predominantly captures initial determinations, while appeal processes typically extend well beyond this horizon. A higher approval rate within the window therefore proxies for a higher initial approval rate.

This approach requires the assumption that treatment shifts the \textit{content} of initial decisions---the probability an officer approves at interview---rather than their \textit{timing}. If arson attacks caused officers to delay issuing initial decisions past month 12 rather than to issue negative ones within it, the two channels would be observationally equivalent: a delayed positive decision and a timely negative one both contribute zero approvals to the measured outcome. I cannot directly separate these using the available data.

Two arguments support the plausibility of the content assumption over the timing alternative. First, strategic deferral of individual cases would require officers to consciously hold files rather than simply decide them differently, which is a distinct behavioral mechanism less consistent with institutional incentives: BAMF offices operated under explicit processing targets and acute caseload pressure during the 2016--2018 surge. Second, if the estimates reflected timing shifts rather than content changes, extending the observation window should partially recover the effect as deferred approvals re-enter the sample. Panel B of Table \ref{tab:robustness_combined} reports estimates with observation windows of 18 and 24 months. The coefficients on months 6--9 are essentially unchanged across all three cutoffs. Timing shifts large enough to affect the 12-month estimate would largely resolve within 18 or 24 months; the stability of the estimates across windows is inconsistent with this mechanism.



\subsection{Heterogeneous Effects}

I examine heterogeneous effects by splitting the sample along demographic and geographic dimensions. Tables \ref{tab:split_demo} and \ref{tab:split_geo} report results across these dimensions, including MENA and Syrian applicants, gender, East Germany, far-right vote share, and news coverage intensity.

Figure \ref{fig:split_mena} shows the comparison between MENA and non-MENA applicants. The estimated treatment effect is substantially larger for MENA applicants, with effects concentrated in months 6--9 after the arson attack.

\begin{figure}[httb!]
\centering
\includegraphics[width=0.9\textwidth]{Figures/event_study/fig_interaction_s_mena_acce.png}
\caption{Heterogeneous effects: MENA vs Non-MENA applicants. Interaction coefficients from event study with MENA indicator. Dependent variable: any protection. Reference period: $k=-1$. All specifications include BAMF branch office, residence county, and calendar month $\times$ duration $\times$ nationality fixed effects. Standard errors clustered at branch office level. Vertical bars show 95\% confidence intervals.}
\label{fig:split_mena}
\end{figure}

\begin{figure}[htbp]
\centering
\includegraphics[width=0.85\textwidth]{Figures/event_study/fig_did_split_samples.png}
\caption{Heterogeneous Effects: Post-Treatment Effect by Subgroup. Each point shows the coefficient on a post-treatment indicator from a collapsed difference-in-differences regression on the indicated subsample. Dependent variable: any protection. Horizontal bars show 95\% confidence intervals. All specifications include BAMF branch office, residence county, and calendar month $\times$ duration $\times$ nationality fixed effects. Standard errors clustered at branch office level.}
\label{fig:split_samples}
\end{figure}

\subsection{Mechanisms}

I examine two potential mechanisms through which arson attacks may affect asylum decisions: news coverage salience and attack severity. The mechanism analysis uses the full estimation sample including all nationality groups, yielding a larger sample than the main specification reported in Table~\ref{tab:main_results}.

\textbf{News coverage.} To measure the salience of arson attacks, I identify news articles covering each attack using the GDELT Global Knowledge Graph, filtering by arson and refugee-related themes within a one-day window of each incident. I then calculate total readership as the sum of circulation figures for all newspapers reporting on the attack, using pre-treatment data from IVW (\textit{Informationsgemeinschaft zur Feststellung der Verbreitung von Werbeträgern}) Q4 2014. This ensures my measure captures potential exposure rather than post-attack changes in media behavior. Figure \ref{fig:news_event} presents interaction coefficients from an event study interacting event-time dummies with total readership. The negative interaction terms in the first three post-treatment bins (months 0--2, 3--5, and 6--8) suggest that the estimated effect is larger for attacks receiving substantial media coverage, consistent with---but not conclusively establishing---an information channel where media exposure amplifies the salience of anti-refugee sentiment. Appendix F provides details on the GDELT methodology.

\begin{figure}[httb!]
\centering
\begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_interaction_regul_s_acce.png}
    \textbf{(a) Any Protection}
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_interaction_regul_s_fluc.png}
    \textbf{(b) Full Protection}
\end{minipage}
\caption{News coverage interaction. Interaction coefficients from event study with above-median newspaper readership indicator. Reference period: $k=-1$. Standard errors clustered at branch office level. 95\% confidence intervals shown.}
\label{fig:news_event}
\end{figure}

\textbf{Attack severity.} I also examine whether the severity of attacks moderates the treatment effect. Using the criminal code classification from the interpellation data, I distinguish between simple arson (\S 306, \S 306d) and aggravated arson (\S 306a, \S 306b, \S 308), which involves greater risk to human life. Appendix Figure~\ref{fig:severity_event} shows the interaction coefficients: the interaction with the aggravated arson indicator is positive in months 9--11, suggesting that more severe attacks may trigger a countervailing response that partially offsets the negative effect at longer horizons, though individual interaction coefficients are imprecisely estimated. This pattern is consistent with research showing that extreme tactics can backfire: \cite{feinberg2020activist} and \cite{wasow2020agenda} document that violent protest tactics shift public sympathy toward targets rather than perpetrators. One possible interpretation is that attacks clearly endangering human life cross a threshold triggering backlash against perpetrators and sympathy for refugees.


\subsection{Limitations}

% Four main limitations to acknowledge

\paragraph{No officer-level data.} I observe decisions at the branch office level but cannot identify individual officers. As discussed in Section~\ref{subsec:identification}, BAMF's large-scale hiring during 2015--2017 means I cannot distinguish behavioral change among incumbent officers from compositional effects of new hires.

\paragraph{Interview dates unobserved.} The registry records only application and decision dates, not interview dates. Since discretion is exercised primarily during interviews \citep{emeriau2023learning}, I cannot precisely measure the treatment-relevant window. I address this by using duration since application as a proxy and restricting to 12-month decisions.

\paragraph{Appeals identification.} I observe only final outcomes, not whether decisions resulted from first-instance rulings or appeals. My 12-month restriction mitigates this concern, as appeals typically take longer, but some contamination may remain.

\paragraph{External validity.} My findings are specific to the German institutional context---centralized federal processing with geographic separation between officers and applicants. Countries with different asylum systems may exhibit different patterns of bureaucratic response to political violence.

\paragraph{Multiple testing.} The event-study specification tests approximately 15 event-time bins, and I examine multiple subsamples and interaction specifications. With this many comparisons, finding individually significant coefficients in some bins is expected by chance. I do not apply formal multiple testing corrections, as the economic interpretation relies on the joint pattern of coefficients---effects concentrated in months 6--9, consistent with the institutional lag between interviews and decisions---rather than on any individual coefficient's significance. Nonetheless, the possibility that the observed pattern reflects chance cannot be ruled out, particularly given the limited number of identifying clusters.


\newpage
\section{Conclusion}\label{sec:conc}

I provide evidence that popular sentiment---as signaled by far-right political violence---shapes bureaucratic discretion in the asylum process. The German asylum system assigns applicants to residences in one county but routes their cases to BAMF branch offices often located in a different county. This geographic separation makes it possible to distinguish the effect of localized violence on decision-makers from any direct effect on applicants. Arson attacks against refugee accommodations occurring within 25km of a branch office lead to a decline in approval rates of 1.5--2.0 percentage points in months 6--7 after the attack, with effects of similar magnitude persisting through month 9 and for both any protection and full refugee status. The delayed onset aligns with the institutional lag between asylum interviews---the stage at which officers exercise discretion---and the recording of decisions. The effect is concentrated among applicants from majority nationalities (Syrian and Afghan), the groups most visibly associated with the refugee crisis. Attacks receiving greater news coverage produce larger estimated effects, while severe attacks that endanger human life show a partial and imprecisely estimated offset at longer horizons.

Several limitations warrant emphasis. The administrative data do not identify individual officers, so I cannot distinguish behavioral change among existing officers from compositional shifts in staffing---a distinction that matters given BAMF's large-scale hiring during 2015--2017. Interview dates are also unobserved; the timing interpretation rests on institutional knowledge of processing lags rather than direct measurement. The 12-month observation window, while designed to separate first-instance decisions from appeals, may differentially exclude marginal cases if treatment affects processing speed rather than decision content. I present evidence against this alternative, but it cannot be fully ruled out. Finally, these results are identified from a specific institutional context---centralized federal processing with geographic separation between officers and applicants---and may not generalize to asylum systems organized differently.

These results demonstrate that popular sentiment can permeate bureaucratic discretion in asylum adjudication, even when institutional design separates decision-makers from the populations affected by their decisions. This raises questions for asylum system design: would greater centralization of case assignment, rotation of officers across regions, or algorithmic screening tools reduce susceptibility to local sentiment? The evidence I present documents the problem but cannot establish which institutional reforms would be effective. A back-of-the-envelope calculation illustrates the stakes, under the assumption that the effect applies uniformly across treated offices. The estimation sample contains approximately 130,000 applicants (a 20\% random sample of the registry), implying roughly 650,000 applicants in the full population over the sample period. With a baseline monthly approval rate of 5.2\% and an average decline of approximately 1.8 percentage points across the two individually significant months (months 6--7), the implied cumulative reduction in approval probability for a treated applicant would be on the order of 3.5 percentage points; including months 8--9, where effects of similar magnitude are estimated but not individually significant, the cumulative effect would be approximately 5.6 percentage points. This is an illustrative calculation subject to substantial uncertainty: the point estimates are imprecise, effects may be heterogeneous across offices, and the calculation rests on the causal interpretation of the estimates. Even if only a fraction of all applicants are processed at treated offices in a given year, the implied number of forgone positive decisions could be substantial.

Officer-level administrative data, recently becoming available in some European countries, would allow decomposing the office-level effect into individual behavioral change and compositional turnover. Access to interview dates would sharpen the timing interpretation and distinguish the proposed mechanism from slow information diffusion or other confounds. Research on downstream outcomes---appeal success rates, labor market integration, and return migration---would reveal whether the initial decision effects documented here persist or are corrected through subsequent institutional channels. Comparative analysis across countries with different asylum institutional designs---decentralized systems, systems with binding precedent, or systems employing structured decision tools---would establish whether the permeability of bureaucratic discretion to local violence is a general phenomenon or a feature of particular organizational structures.

\newpage
\bibliography{library}

\newpage
\section*{Appendix}
\setcounter{table}{0}
\renewcommand{\thetable}{A\arabic{table}}
\setcounter{figure}{0}
\renewcommand{\thefigure}{A\arabic{figure}}

% ── Appendix A: Institutional Details ──────────────────────────────
\subsection*{A. Institutional Details}

\begin{landscape}
\begin{table}[htbp]
\centering
\caption{Types of International Protection in Germany}
\label{tbl:protect_type}
\input{Tables/tbl_protect_type}
\end{table}
\end{landscape}

% ── Appendix B: Additional Descriptives ────────────────────────────
\subsection*{B. Additional Descriptives}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\textwidth]{Figures/_descriptives/durations/fig_antragstellung_bis_anhoerung.png}
    \caption{Duration from Application to Interview}
    \label{fig:dur_application_interview}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Distribution of months between asylum application filing and personal interview (\textit{Anh\"orung}). Source: Federal parliamentary inquiry data on BAMF processing times, 2014 Q4--2018 Q3.
\end{minipage}
\end{figure}

\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\textwidth]{Figures/_descriptives/durations/fig_total_duration.png}
    \caption{Total Processing Duration}
    \label{fig:dur_total}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Distribution of total months from asylum application filing to initial decision by the BAMF branch office. Source: Federal parliamentary inquiry data on BAMF processing times, 2014 Q4--2018 Q3.
\end{minipage}
\end{figure}

% ── Appendix C: Identification and Balance ─────────────────────────
\subsection*{C. Identification and Balance}

\begin{table}[htbp]
\centering
\caption{Balance Tests: Applicant Characteristics as Outcomes}
\label{tab:balance}
\input{Tables/table_balance_tests}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Each column reports event study coefficients from a separate regression where the dependent variable is an applicant characteristic indicator. Sample restricted to first observation per application. Fixed effects: BAMF branch office, residence county, calendar month. Standard errors clustered at the BAMF branch office level in parentheses. $^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01.
\end{minipage}
\end{table}

\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{Figures/event_study/fig_balance_characteristics.png}
\caption{Balance Tests: Event Study Coefficients for Applicant Characteristics}
\label{fig:balance}
\end{figure}

\begin{table}[htbp]
\centering
\caption{Balance Tests: Predicted Approval Rates as Outcomes}
\label{tab:balance_predicted}
\input{Tables/table_balance_predicted}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Each column uses a predicted approval rate as the dependent variable. Predictions computed from cell means (nationality $\times$ calendar month $\times$ gender $\times$ minor status) using either pre-treatment periods or never-treated observations. Sample restricted to first observation per application. Fixed effects: BAMF branch office, residence county, calendar month. Standard errors clustered at the BAMF branch office level. $^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01.
\end{minipage}
\end{table}

\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{Figures/event_study/fig_balance_predicted.png}
\caption{Balance Tests: Predicted Approval Rates around Treatment}
\label{fig:balance_predicted}
\end{figure}

% ── Appendix D: Robustness ─────────────────────────────────────────
\subsection*{D. Robustness}

\begin{table}[httb!]
    \centering
\caption{Robustness: Alternative Distance Thresholds}
\input{Tables/table3_robustness_distance}
\label{tab:robustness_distance}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Standard errors are in parentheses. The mean of the dependent variable is also reported. Column (1) defines an arson attack within a 25km radius. Column (2) defines an arson attack within a 10km radius. Column (3) defines an arson attack within the same county as the BAMF branch office. All specifications include branch office and residence county fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls (gender, family status, birth year, minor status). Standard errors are clustered at the BAMF branch office level. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}

\begin{table}[httb!]
    \begin{center}
\caption{Robustness: Sample Timeframe Variations}
    \label{tab:robustness_timeframe}

\input{Tables/table3_robustness_timeframe}
\end{center}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Standard errors are in parentheses. The mean of the dependent variable is also reported. Column (1) presents results for the full sample (2016--2018). Column (2) restricts the sample to applications decided up to 2017. Column (3) restricts the sample to applications decided up to 2016. The table reports results from a regression of an indicator for asylum approval on indicators for time to an arson attack. The event study model includes dummies for each month from 5 months before the attack to 11 months after. The reference period is the month before the attack. All specifications include branch and residence fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls. Standard errors are clustered at the BAMF branch office level. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}

% Combined robustness table
\begin{table}[httb!]
    \centering
    \caption{Robustness: Sample timeframe and observation duration}
    \label{tab:robustness_combined}
    \input{Tables/table_robustness_combined}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Standard errors are in parentheses. Panel A varies the sample timeframe. Panel B varies the maximum observation duration after application. All specifications include branch office and residence county fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls (gender, family status, birth year, minor status). Standard errors are clustered at the branch office level. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}

\begin{figure}[htbp]
\centering
\includegraphics[width=\textwidth]{Figures/event_study/fig_rob_timeframe_acce.png}
\caption{Robustness: Event study coefficients across sample timeframes (any protection)}
\label{fig:rob_timeframe}
\begin{minipage}{\textwidth}
\footnotesize \textit{Notes}: Event-study coefficients for any protection across different sample timeframes. Each series restricts the sample to decisions through the indicated year. Dependent variable: binary indicator for receiving any form of protection. All specifications include branch office and residence county fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls. Standard errors clustered at branch office level. Vertical bars show 95\% confidence intervals.
\end{minipage}
\end{figure}

% ── Appendix E: Heterogeneous Effects ──────────────────────────────
\subsection*{E. Heterogeneous Effects}

% Demographic split samples table
\begin{landscape}
\begin{table}[httb!]
    \centering
    \caption{Heterogeneous effects: Demographic splits}
    \label{tab:split_demo}
    \input{Tables/table_split_samples_demo}
\begin{minipage}{\linewidth}
\footnotesize \textit{Notes}: Standard errors are in parentheses. The table reports event study coefficients for subsamples defined by demographic characteristics. MENA includes applicants from Middle East and North Africa. Syria identifies Syrian applicants. Single Female/Male identifies unmarried applicants by gender. Pre-treatment coefficients not shown. All specifications include branch office and residence county fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls (gender, family status, birth year, minor status). Standard errors are clustered at the branch office level. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}
\end{landscape}

% Geographic split samples table
\begin{landscape}
\begin{table}[httb!]
    \centering
    \caption{Heterogeneous effects: Geographic and political splits}
    \label{tab:split_geo}
    \input{Tables/table_split_samples_geo}
\begin{minipage}{\linewidth}
\footnotesize \textit{Notes}: Standard errors are in parentheses. The table reports event study coefficients for subsamples defined by geographic and political characteristics. East Germany includes the former East German states. Far-Right '13/'17 splits by median AfD vote share in federal elections. Low Approval includes countries with below-median approval rates. Aggravated Arson indicates attacks classified under \S 306a, \S 306b, or \S 308 StGB, representing offenses with higher potential risk to human life. News Coverage splits by median newspaper readership. All specifications include branch office and residence county fixed effects, calendar month $\times$ duration $\times$ nationality fixed effects, and demographic controls (gender, family status, birth year, minor status). Standard errors are clustered at the branch office level. \\
$^{*}$p$<$0.10, $^{**}$p$<$0.05, $^{***}$p$<$0.01
\end{minipage}
\end{table}
\end{landscape}

% ── Appendix F: Mechanism Details ──────────────────────────────────
\subsection*{F. Mechanism Details}

\paragraph{News Coverage Data.} To measure the salience of arson attacks, I use the GDELT Global Knowledge Graph to identify German news articles covering each attack, filtering by arson and refugee-related themes within a one-day window of each incident. Readership is measured using circulation data from IVW (\textit{Informationsgemeinschaft zur Feststellung der Verbreitung von Werbeträgern}), Q4 2014, ensuring the measure captures pre-treatment potential exposure rather than post-attack changes in media behavior.

% Severity interaction figure (monthly coefficients replace old binned table)
\begin{figure}[httb!]
\centering
\begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_interaction_regul_w_acce.png}
    \textbf{(a) Any Protection}
\end{minipage}
\hfill
\begin{minipage}{0.48\textwidth}
    \centering
    \includegraphics[width=\textwidth]{Figures/event_study/fig_interaction_regul_w_fluc.png}
    \textbf{(b) Full Protection}
\end{minipage}
\caption{Attack severity interaction. Interaction coefficients from event study with aggravated arson indicator (\S 306a/b, \S 308 StGB). Reference period: $k=-1$. Standard errors clustered at branch office level. 95\% confidence intervals shown.}
\label{fig:severity_event}
\end{figure}


\end{document}

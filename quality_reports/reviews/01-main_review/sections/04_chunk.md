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
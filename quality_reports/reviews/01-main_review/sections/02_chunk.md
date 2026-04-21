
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
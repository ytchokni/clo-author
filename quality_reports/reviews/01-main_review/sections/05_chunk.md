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
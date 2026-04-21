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
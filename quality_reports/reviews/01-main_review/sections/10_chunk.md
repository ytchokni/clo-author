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

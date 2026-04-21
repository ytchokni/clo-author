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
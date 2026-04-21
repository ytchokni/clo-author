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
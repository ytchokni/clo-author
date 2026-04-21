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
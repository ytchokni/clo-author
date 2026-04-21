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
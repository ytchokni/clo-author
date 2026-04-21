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
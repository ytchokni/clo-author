%%{init: {
  'theme': 'default',
  'themeVariables': { 'fontSize': '16px' },
  'flowchart': { 'nodeSpacing': 70, 'rankSpacing': 80 }
}}%%

graph LR

%% =====================
%% STYLE DEFINITIONS
%% =====================
classDef observable fill:#90EE90,stroke:#000,stroke-width:2px,rx:10,ry:10,width:150px,height:60px;
classDef hidden fill:#D3D3D3,stroke:#000,stroke-width:2px,stroke-dasharray:5 5,rx:10,ry:10,width:150px,height:60px;

%% =====================
%% CASE 1: DIRECT ACCEPTANCE
%% =====================
subgraph Case1["Case 1: Direct Acceptance"]
    A1[Application] --> B1[Interview] --> C1[Acceptance]
end

class A1,C1 observable
class B1 hidden

%% =====================
%% CASE 2: REJECTION WITHOUT APPEAL
%% =====================
subgraph Case2["Case 2: Rejection Without Appeal"]
    A2[Application] --> B2[Interview] --> C2[Rejection]
    C2 -->|No Appeal| D2[Final Rejection]
end

class A2,C2 observable
class B2,D2 hidden

%% =====================
%% CASE 3: REJECTION WITH APPEAL
%% =====================
subgraph Case3["Case 3: Rejection With Appeal"]
    A3[Application] --> B3[Interview] --> C3[Rejection]
    C3 -->|Appeal Filed| D3[Final Decision]
end

class A3,C3 observable
class B3,D3 hidden

NBER WORKING PAPER SERIES

SCARED STRAIGHT? THREAT AND ASSIMILATION OF REFUGEES IN GERMANY Philipp Jaschke Sulin Sardoschau Marco Tabellini Working Paper 30381 http://www.nber.org/papers/w30381

NATIONAL BUREAU OF ECONOMIC RESEARCH 1050 Massachusetts Avenue Cambridge, MA 02138 August 2022

We thank Daron Acemoglu, Annai' Casanueva Artis, Christian Dustmann, Stefano Fiorin, Vicky Fouka, Nicola Gennaioli, Simon Goerlach, Felix Iglhaut, Ross Mattheis, Markus Nagler, Nina Roussile, and participants at IZA 18th Annual Migration Meeting, the Center for European Studies University of Milan, PUC Chile, the EBRD and King's College Workshop on the Economics and Politics of Migration, the 5th Lille conference on ``Understanding Voluntary and Forced Migration'', The Economics of Migration Senior Seminar, the IAB Colloquium, the 2022 Science Po Summer Workshop: Labor, the 2022 Migration BSE Summer Forum, and the 10th Annual Conference on Immigration in OECD countries, the European Economic Association and Econometric Society summer meeting, the Göttingen Development Economics Seminar, and the RWI Leibniz Institute Research Seminar for helpful comments. We are grateful to Tommaso Colussi for sharing with us data on attacks against mosques between 2001 and 2011. Ataberk Daskiran, Michelle Harnisch, and Gisela Salim Peyer provided outstanding research assistance. All remaining errors are ours. The views expressed herein are those of the authors and do not necessarily reflect the views of the National Bureau of Economic Research.

NBER working papers are circulated for discussion and comment purposes. They have not been peerreviewed or been subject to the review by the NBER Board of Directors that accompanies official NBER publications.

© 2022 by Philipp Jaschke, Sulin Sardoschau, and Marco Tabellini. All rights reserved. Short sections of text, not to exceed two paragraphs, may be quoted without explicit permission provided that full credit, including © notice, is given to the source.

Scared Straight? Threat and Assimilation of Refugees in Germany Philipp Jaschke, Sulin Sardoschau, and Marco Tabellini NBER Working Paper No. 30381 August 2022 JEL No. F22,J15,Z10

### ABSTRACT

This paper studies the effects of threat on convergence to local culture and economic assimilation of refugees, exploiting plausibly exogenous variation in their allocation across German regions between 2013 and 2016. We combine novel survey data on cultural preferences and economic outcomes of refugees with corresponding information on locals, and construct a threat index that integrates contemporaneous and historical variables. On average, refugees assimilate both culturally and economically. However, while refugees assigned to more hostile regions converge to local culture more quickly, they do not exhibit faster economic assimilation. Our evidence suggests that refugees exert more assimilation effort in response to local threat, but do not integrate faster because of higher discrimination in more hostile regions.

Philipp Jaschke IAB Regensburger Str. 100 Nürnberg, Bavaria 90478 Germany Philipp.Jaschke@iab.de Sulin Sardoschau Humboldt University Mohrenstrasse 40 Berlin, Berl 10117 Germany sulin.sardoschau@hu-berlin.de

Marco Tabellini Harvard Business School 279 Morgan Hall Soldiers Field Boston, MA 02163 and CEPR and also NBER mtabellini@hbs.edu

A data appendix is available at http://www.nber.org/data-appendix/w30381

# 1 Introduction

The increase in international migration ﬂows has put the issue of immigrant assimilation at the forefront of the political debate. Adding to the movement of hundreds of millions of economic migrants, there has been an unprecedented rise in the number of refugees. The recent Russian invasion of Ukraine has forced more than 6 million individuals to leave the country since February 24, 2022 (UNHCR, 2022). Moreover, it is estimated that as many as 1 billion individuals may be forced to relocate because of climate change by 2050 (United Nations, 2020). Concerns about refugees’ ability or willingness to assimilate in host societies are recurring themes within the debate over what is often referred to as the refugee crisis.

In recent years, several European countries have introduced integration policies, such as restrictions on dressing habits of Muslim women – a move that is supported by a substantial proportion of citizens.1 In 2016, Germany passed the Integration Act, which prohibited the free movement of refugees for fear of “refugee ghettos”. These and similar policies are often motivated by the idea that top-down pressure promotes refugees’ assimilation. While the eﬀects of government interventions have been extensively evaluated in the literature (Abdelgadir & Fouka, 2020; Bandiera et al., 2019; Fouka, 2020; Lleras-Muney & Shertzer, 2015), less is known about the impact of locals’ attitudes and behavior on the integration of refugees. Yet, assimilation pressure exerted, directly or indirectly, from the bottom-up by citizens at the local level may be at least as important

- as formal, top-down policies. In this paper, we study the eﬀects of local threat and hostility on refugees’ conver-


gence to local culture and on their economic assimilation. The relationship between threat and assimilation is ex-ante ambiguous. On the one hand, a more friendly environment might make it easier for refugees to integrate by facilitating inter-group interactions. Similarly, lack of openness and forced assimilation may trigger backlash among immigrants, who try to preserve their own cultural norms. On the other hand, natives’ hostility may heighten refugees’ incentives to signal allegiance to the nation and its values – a process we label “threat hypothesis”. However, faster cultural convergence triggered by threat may not coincide with successful economic and social integration. For one, out-group members may use cultural convergence as a signaling device, changing only more superﬁcial (and observable) social norms. Moreover, in areas with higher

1For instance, a majority of European voters are in favor of introducing bans on Islamic veils. See: https://www. pewresearch.org/global/2010/07/08/widespread-support-for-banning-full-islamic-veil-in-western-europe/.

threat, the majority group may discriminate more against minorities for any level of eﬀort exerted by the latter to assimilate.

We take these ideas to the data in the context of Germany, which received more than 1.6 million refugees between 2013 and 2018. To measure regional cultural convergence, we construct an index of cultural similarity between refugees and locals combining two datasets. First, we use the novel IAB-BAMF-SOEP Survey of Refugees – a longitudinal and nationally representative survey that collects information on sociodemographic characteristics as well as values, habits, and preferences of around 8,000 refugees. Second, we take preferences and values of more than 30,000 locals from the German Socio-Economic Panel (SOEP).

We deﬁne cultural similarity in stated preferences at the individual (refugee) level as follows. We select the eight questions that capture cultural preferences and are available in both surveys (risk attitudes, type and frequency of leisure activities, positive and negative reciprocity, interest in politics, trust, locus of control, and views over fairness in the society).2 All these cultural traits are strongly associated with political orientation, ideology, and social attitudes of SOEP respondents in our sample. They have also been shown to correlate with individual behavior and preferences, such as tax evasion, propensity to participate in protests, preferences for redistribution, and moral values (Bergolo et al., 2020; Cantoni et al., 2022; Enke, 2020), and to vary substantially across countries (Falk et al., 2018).

For each trait, we compute the distance between the answer provided by a refugee and that given by all locals living in the region at baseline. We then aggregate the questionspeciﬁc diﬀerence using an index of Euclidean distance, which captures the shortest, unweighted distance between two points in the cultural space (Cha, 2007). From the same survey datasets, we also obtain self-reported measures of labor force participation and wages of both refugees and locals, which we use to analyze the economic convergence of refugees, relative to baseline economic outcomes of locals. We validate self-reported measures of economic assimilation using administrative data, linking survey respondents to administrative records that contain daily information on refugees’ employment and wages.

Our empirical strategy exploits the quasi-random allocation of refugees that arrived

- at diﬀerent points in time between 2013 and 2016 across German NUTS-2 regions. To address the concern that refugees may selectively relocate to regions whose cultural preferences are more similar to theirs, we rely on an Intention to Treat (ITT) approach that


2Results are not sensitive to the exact set of questions included.

measures both refugees’ outcomes and the local environment in the region of assignment, rather than that of residence. In our preferred speciﬁcation, we control for individual characteristics, district ﬁxed eﬀects, and interactions between year dummies and baseline district characteristics.3 We ﬁnd strong evidence of both cultural and economic convergence.

Then, we turn to the role of local hostility, which we measure using diﬀerent proxies for anti-minority sentiments – from historical pogroms to the vote share of modern far-right, anti-immigrant parties to ethno-centrism of locals. Since local threat may be endogenous to refugees’ inﬂows, all variables are measured before the outcomes of individuals in our sample are recorded. To express these diﬀerent components in a single variable, we combine them into a principal components index, which we validate using refugees’ self-reported fears about xenophobia and feelings of being welcome in Germany.

Consistent with refugees responding to local pressure, cultural convergence is faster in regions with higher threat. Comparing a refugee allocated to a region at the 75th percentile of the distribution of the threat index to one allocated to a region at the 25th percentile, the former is 70% closer to local culture than the latter, after one year. Also in line with threat-induced assimilation, refugees who experience more anti-immigrant demonstrations in the region of assignment during the ﬁrst six months since their arrival exhibit higher cultural similarity to locals in subsequent years. Yet, despite the faster cultural convergence, refugees assigned to areas with a higher threat index do not display more rapid economic assimilation. This holds both when measuring refugees’ economic outcomes relative to those of locals in the region and when considering them in absolute value.

We go beyond the eight traits included in our cultural similarity index, and consider a set of “core” values, such as attitudes towards women’s rights, support for democracy, and religiosity. Since we are unable to measure the corresponding preferences for locals, we consider absolute (rather than relative) cultural change. We ﬁnd that refugees assigned to more threatening areas are more supportive of democracy and decrease attendance of religious events over time. At the same time, threat does not inﬂuence gender norms and the importance of religion among refugees.

We provide evidence that our results are not driven either by ex-ante selection on the side of authorities or by ex-post sorting on the side of refugees. In particular, we show that our ﬁndings are unlikely to be inﬂuenced by: i) changes in the composition

3In Germany, there are more than 400 districts (which correspond to NUTS-3 regions), or Kreisfreie Sta¨dte, with an average number of 180,000 inhabitants. Germany has 38 NUTS-2 regions and 16 NUTS-1 regions (Federal States).

of refugees – e.g., with individuals who are more likely to converge towards local culture or economically integrate to move to Germany over time; ii) changes in assignment policies over time – e.g., refugees being assigned to places with diﬀerent cultural and economic characteristics and threat levels; and, iii) selective internal migration – e.g., with refugees relocating to areas that are a better cultural or economic match for them or diﬀerential out-migration from threat regions.

We also verify that results are: not driven by selective survey attrition; robust to alternative deﬁnitions of cultural similarity and threat (including cultural similarity and threat index measured at endline, rather than at baseline); and, not driven by selective out-migration of locals or changes in their cultural preferences over time. Results are also robust to dropping potential outliers, conducting the analysis at diﬀerent geographical levels, accounting for spatial correlation in the error term, excluding individuals interviewed multiple times (to address concerns of bias in diﬀerence-in-diﬀerences designs with heterogeneous treatment eﬀects, De Chaisemartin & d’Haultfoeuille, 2020; Goodman-Bacon, 2021), and estimating 2SLS regressions instrumenting threat in the region of residence with that in the region of assignment. Finally, we run a horse-race between threat and other local variables, such as the size of ethnic enclaves, diﬀerent proxies for local economic structure, and measures of cultural distinctiveness, which may be correlated with local hostility and simultaneously inﬂuence refugees’ assimilation.

As anticipated above, one interpretation for our results is that threat induces refugees to exert more eﬀort to learn and adopt local culture; yet, locals living in areas characterized by higher threat may discriminate more against minorities, hindering the successful (social and economic) assimilation of the latter. This is consistent with assimilation being a two-sided process (Fouka et al., 2022). Out-group members can choose if and how much eﬀort to exert in order to learn local norms and culture. Such eﬀort does not lead to successful assimilation, unless locals (i.e., in-group members) accept refugees into their group. Interpreting self-reported cultural preferences as a measure of assimilation eﬀort, our ﬁndings suggest that threat-induced pressure leads out-group members to exert more eﬀort. Yet, the same level of eﬀort is less likely to translate into successful assimilation (proxied for by economic outcomes) in more hostile environments. Despite higher eﬀort, refugees are not more likely to be employed or to have higher wages in areas where the threat environment is stronger. In the second part of the paper, we provide diﬀerent pieces of evidence consistent with our preferred interpretation.

First, we ﬁnd that threat increases refugees’ assimilation only along margins where cooperation with locals is not needed (e.g., attendance of voluntary integration courses).

Relatedly, refugees assigned to areas with higher threat are less likely to have interactions with locals, either as co-workers or as customers. Second, we document that threatinduced convergence is stronger among more vulnerable refugees, such as women, less educated individuals, and families with children. Third, we show that the eﬀects of threat are stronger in places where one’s ethnic enclave is smaller, and refugees may thus feel less protected from natives’ hostility. Fourth, our analysis reveals that refugees in high threat regions converge faster to the preferences of locals who are employed. This is consistent with threat leading refugees to conform to the norms set by the individuals that are perceived as “resource-holding” within the majority group.

Finally, we provide suggestive evidence on the behavior and attitudes of locals by estimating panel regressions that control for district and survey year ﬁxed eﬀects, and interact the (regional) threat index with the refugee share of the district population. Locals living in areas with a higher threat index are more likely to express xenophobic views against refugees, as the size of the latter increases. This holds even though refugees assigned to more threatening areas converge faster to local culture. These patterns are mirrored by locals’ behavior: refugee inﬂows lead to more frequent endogamous mating among locals living in areas with a higher threat index.4

Taken together, our results indicate that, even though hostility may increase the extent to which minorities adopt local culture in the short-run, this does not translate into faster or more successful assimilation. Furthermore, it is unclear whether threat-induced faster cultural convergence is long-lasting. In fact, threat may eventually discourage minorities from exerting eﬀort to assimilate, leading to lower, rather than higher, assimilation in the medium to long-run. Also, and importantly, our analysis does not consider the mental, physical, and social costs suﬀered by individuals facing hostility (Benner et al., 2018; Graeber & Schikora, 2021; Schilling & Stillman, 2021; Walther et al., 2020).

Our paper is related to diﬀerent strands of the literature. First, we contribute to the literature on assimilation and cultural transmission. Several papers have studied the eﬀects of government policies and local pressure on the assimilation of minorities. While some works ﬁnd that forced assimilation backﬁres, due to backlash among minorities (Abdelgadir & Fouka, 2020; Fouka, 2020; Dahl et al., 2021; Glover, 2019), others document that government and social pressure may foster assimilation (Bisin & Tura, 2019; Fouka, 2019; Saavedra, 2021). We complement these works by focusing on refugees in the German context, and by measuring both threat and assimilation at the local –

4Using data from Twitter and from the presence of local (pro-refugees) NGOs, we do not ﬁnd evidence that faster cultural assimilation in high-threat regions stems from integration activities organized by locals (or, non-proﬁt organizations).

rather than national – level. Moreover, relying on rich survey data allows us to directly measure stated preferences of both minorities and majority group members.

In the context of migration, economists have analyzed immigration-induced changes in preferences of natives (see Alesina & Tabellini, 2022, for a recent review), the inﬂuence of emigrants on the cultural dynamics of the origin community (Barsbai et al., 2017; Rapoport et al., 2021), and changes in or the persistence of immigrants’ preferences (Abramitzky et al., 2020a; Fern´andez & Fogli, 2009).5

Our paper is also related to the vast and growing literature on the economic integration of refugees in high-income countries (see Becker & Ferrara, 2019, and Brell et al., 2020, for recent reviews). Closest to our paper, Aksoy et al. (2021) use data from the Survey of Refugees to show that more favorable labor market conditions and more open attitudes among locals promote the economic and cultural integration of refugees. We complement their ﬁndings in at least three ways. First, we construct a measure of convergence to local – as opposed to national – culture. Second, we develop a comprehensive measure capturing immediate threat, rather than attitudinal openness, faced by refugees. Third, our empirical strategy relies on weaker identifying assumptions and allows us to study the speed, rather than the level, of assimilation. These diﬀerences may explain why our ﬁndings on cultural assimilation diverge from those in Aksoy et al. (2021).6

Finally, our work speaks to the literature that leverages the quasi-exogenous allocation of refugees within Germany to assess the eﬀect of local characteristics on a wide range of economic outcomes (Bahar et al., 2022; Battisti et al., 2021). More broadly, we complement the growing literature on the causes and consequences of the post-2015 refugee inﬂow to Germany and Europe (Battisti et al., 2019; Busch et al., 2020; Deole & Huang, 2020; Gehrsitz & Ungerer, 2022; Giavazzi et al., 2020; Hangartner et al., 2019; Hilbig & Riaz, 2022; Mart´en et al., 2019).

The remainder of the paper is structured as follows. Section 2 describes the institutional background. Section 3 presents the data. Section 4 lays out the empirical strategy. Section 5 presents the main results, and Section 6 examines the mechanisms. Section 7 concludes.

- 5Our work is also related to Boelmann et al. (2021), who study how German reuniﬁcation, and the ensuing regional migration, changed the working behavior of female migrants who moved between the East and the West of Germany.
- 6As explained in Section 4, we rely on the consistent allocation of refugees across districts over time, while most existing papers, including Aksoy et al. (2021), exploit the (quasi-random) allocation of refugees across districts conditional on controls at a given point in time.


# 2 Background: Refugee Migration to Germany

Germany has been one of the main destinations for refugees in Europe. Between 2015 and 2018 alone, a total of 1.6 million asylum applications were ﬁled in Germany, amounting to over 40% of all applications in the European Union during this time (Eurostat, 2021). The surge in asylum applications followed the eruption of the civil war in Syria and the growing threat of the so-called Islamic State in Iraq. Starting in 2011, an increasing number of refugees ﬂed to neighboring countries, moving westward to seek protection in Europe. The movement of hundreds of thousands of refugees from Syria and Iraq through Turkey and the Balkan Route, crossing Greece, Serbia, Croatia, or alternatively Hungary, rippled into an even larger and more diverse movement of people, including asylum seekers from Albania and Kosovo.

The number of asylum applications in Germany peaked in late 2015, following Angela Merkel’s highly contested decision to admit refugees that were stranded in Hungary (Figure 1). This decision was a deviation from the Dublin Regulation, which assigns the responsibility of administering an asylum request to the country of ﬁrst-entry. However, the regulation was eﬀectively (though not oﬃcially) abandoned before September

- 2015, as registration and administrative capacities in Italy and Greece ached under the immigration pressure, and most refugees desired to move to Northern Europe. In order to curb the number of refugees, in March 2016, the European Union established a treaty with Turkey that encouraged stricter controls by Turkish authorities at its Western shores. Turkey agreed to take back refugees from Greece, and resettle local refugees in the European Union. The treaty, in combination with the closing of the Southern Hungarian border, led to a steep decline in asylum applications in Germany, which have remained relatively low (at pre-2014 levels) since then.7


Despite early warning signs, such as increasing numbers of refugees in Iraq and Syria’s neighboring countries and growing refugee inﬂows across Europe, German authorities remained ill-prepared for the upcoming inﬂux. The accommodation of hundreds of thousands of refugees within a few months proved to be a major challenge for Germany. The main tool for the distribution of refugees across States (Bundesl¨ander) was the socalled K¨onigsteiner Schlu¨ssel, which allocated refugees according to a State’s economic capacity (tax revenues) and population. States themselves could then distribute refugees within their districts, following independent but similar criteria. Focusing on 2016, Figure A.1 shows that the local presence of refugees is consistent with the distribution

7Yet, Germany has received more than 900,000 Ukrainian refugees since February 2022 (UNHCR, 2022).

that would have arisen under the the assignment through the K¨onigsteiner Schlu¨ssel.

The German government sought to allocate refugees depending on the availability of housing at the local level, taking into account their demographic characteristics (such as age, gender, family status, and country of origin). However, for the most part, the pace of refugee arrivals left no room either for one-on-one conversations with assignment oﬃcers or for in-depth analyses of refugees’ proﬁles. Within a short period of time, the available accommodations were ﬁlled up and local authorities had to rely on alternative solutions, such as vacant houses, empty hotels, old military barracks, schools, and improvised container colonies and tents (Baier & Siegert, 2018).

Beyond the initial assignment to accommodations within states, refugees had the ability to self-relocate under certain circumstances. Those who were still in the asylum application process or who had already been rejected were not allowed to move within the ﬁrst three months of stay in Germany. Many of the rejected asylum applicants receive a special status, by which they are not oﬃcially refugees but whose stay in the country is tolerated (Duldung). Until August 2016, accepted applicants as well as persons with Duldung and pending applications that passed the three month mark were allowed to move freely across Germany.

Economic pull factors and large secondary migration fueled the fear of parallel societies if refugees were to choose their place of residence freely. Consequently, lawmakers passed the Integration Act in the summer of 2016, restricting the free movement across states even for asylum seekers with approved status for the ﬁrst three years. Six out of sixteen states (mainly the wealthiest and most densely populated states, such as Bavaria, Baden-W¨urttemberg, and North Rhine-Westphalia) tightened the law further, prohibiting refugees to move out of the districts they were initially assigned to, unless they could earn their own living.

In general, asylum seekers whose application has not yet been processed have access to the labor market after a waiting period of three months, except if they come from a so-called safe country of origin. The same period applies to persons with tolerated status, i.e., individuals whose asylum application has been rejected but for whom it is currently not possible to leave the country. The work permit is issued only for a speciﬁc job after review by the authorities. Instead, persons with approved asylum status can enter the labor market without any restriction.

# 3 Data and Measures of Threat and Assimilation

## 3.1 Data Sources

The German Socio-Economic Panel. The German Socio-Economic Panel (SOEP) is a large, nationally representative longitudinal study that surveys around 15,000 households and about 30,000 individuals every year since 1984, mostly in face to face interviews. The SOEP includes rich information on demographics, socio-economic status, and migration background of respondents. It also reports the state, the region, and the district of residence of respondents.8 This allows us to construct a measure of local culture that we can match to the answer given by refugees at the same level of aggregation (district, region, and state). In our baseline analysis, we consider all local residents (other than refugees, i.e., respondents of SOEP-Core) between 18 and 66, regardless of their nativity.9

The refugee survey. We complement the SOEP with waves 1 to 3 (survey years 20162018) of the IAB-BAMF-SOEP Survey of Refugees to measure refugees’ preferences over time. This is a longitudinal, representative survey of refugees, asylum seekers, and their family members in Germany (Br¨ucker et al., 2016). The survey is conducted jointly by the Institute for Employment Research (IAB), the Research Center of the Federal Oﬃce of Migrants and Refugees (BAMF FZ), and the SOEP at the German Institute for Economic Research (DIW Berlin). The sampling frame of the survey is the Central Register of Foreigners in Germany, where each foreign citizen is registered by her or his legal status. The target population is composed of individuals arrived as asylum seekers in Germany between January 1, 2013, and December 31, 2016, irrespective of their current legal status. The total sample includes about 8,000 adult respondents (18 years and older), who were surveyed up to three times between 2016 and 2018.10 As for locals, we restrict attention to individuals between 18 and 66, in order to focus on working-age population. Additionally, we exclude from the sample refugees that have been in the country for more than 6 years (less than 1% of the sample) as of the latest survey year in 2018. We impose this restriction because these individuals arrived well before the 2015 refugee crisis, and are thus not comparable to the population of refugees considered in our paper.

- 8We use data version 36, including years 1984-2019 (SOEP, 2020). For more details on sampling, ﬁeldwork, data structure, and content of the SOEP, we refer to Goebel et al. (2019).
- 9The age restriction is imposed to focus on working age population. Results are robust to omitting this restriction. Results are also unchanged when restricting attention to German-born locals to deﬁne economic and cultural variables.


10See K¨uhne et al. (2019) for more details.

The main questionnaire includes more than 400 questions regarding migration, employment and education history, socioeconomic and demographic characteristics, health status, measures of social and political integration, as well as values and attitudes. This data is complemented with a questionnaire conducted at the household level that asks questions about housing, living conditions, and welfare beneﬁts. Crucially for our purposes, the refugee survey is designed to closely match the questions in the SOEP, and both sample and the interview process are similar between the two surveys. This feature ensures the comparability of the two surveys – a key condition to study diﬀerences in values and attitudes between refugees and locals.

Administrative data on refugees’ labor market outcomes. We exploit a novel feature of the refugee survey that allows us to link individual respondents to administrative data on daily employment and wages (Keita & Tr¨ubswetter, 2020). We use this data, whose details are presented in Appendix C.1, to calculate alternative measures of economic assimilation for the record linkage sample. The administrative data reduces concerns about misreporting of employment or wages in the survey sample. We also retrieve the share of foreigners (non-German citizens) working in the company where refugees are employed on June 30th of the year of the survey.

Additional datasets. We complement the datasets described above with additional data sources. First, we obtain total population and the number of refugees at the district level at baseline (December 2012) from the German Federal Statistical Oﬃce (Destatis, 2021). Second, we retrieve data on regional unemployment rates across districts and the employment rates and median wages of immigrants at baseline (NUTS-2 and regionof-origin-speciﬁc) from the statistics department of the Federal Employment Agency (Bundesagentur fu¨r Arbeit, 2020). Third, as additional proxies for locals’ attitudes, we collect: i) Twitter posts in German from 2013 to 2018 that contain the hashtag #refugeeswelcome; and, ii) the number of NGOs in a NUTS-2 region that were active as of 2017. Both datasets are described in detail in Appendix C. Finally, we collect data to construct the local threat index from multiple sources, which we describe when introducing the index in the next section.

## 3.2 Measurement

Threat environment. We deﬁne local threat by focusing on NUTS-2 regions, and considering diﬀerent variables. First, we collect historical data on pogroms and violence against Jews from Voigtla¨nder & Voth (2012), and the 1933 vote share of the Nazi-

party from Falter & H¨anisch (1990). Second, we obtain data on political attitudes in more recent times: the 2013 vote share of the far-right, anti-immigrant National Democratic Party (NPD) from the Federal Elections Oﬃce (Bundeswahlleiter, 2020), and the frequency of marches organized by the far-right political groups between 2005 and 2012 from Kanol & Knoesel (2021). Third, we use attacks against mosques between 2001 and 2011 from Colussi et al. (2021). Finally, we measure ethno-centrism of locals by combining anti-immigrant and anti-diversity attitudes from ALLBUS (2021) (pooling the survey years 2008, 2010, and 2012),11 and an inverse measure for “openness” – a sub-dimension of the Big-5 personality traits associated with ethnocentrism from the SOEP.12 We describe all the components of the index and their sources in Table A.1.

In order to measure threat in a single index, we calculate the ﬁrst principal component of each measure just described. We plot the threat index across NUTS-2 regions in Figure 2, both unconditional (left panel) and conditional on state ﬁxed eﬀects (right panel). Table A.2 reports the correlation between the various components of the index. Both the index and its components display signiﬁcant regional variation, and the individual dimensions seem to be geographically correlated with each other. Overall, threat levels are most pronounced in Eastern Germany – a pattern especially apparent for the right-wing vote. This is in line with the literature connecting a history of socialism with right-wing attitudes (Acemoglu et al., 2022; Lange, 2021).

We validate our measure of threat in Figure A.2. In the left panel, we report the residual bin-scatterplot for the relationship between a self-reported measure of fears about xenophobia that ranges from 1 to 3, with higher values reﬂecting more concerns, expressed by refugees (y-axis) and the threat index (x-axis). The corresponding regression partials out survey year ﬁxed eﬀects, months since arrival, and individual characteristics.13 There is a positive and statistically signiﬁcant relationship between the two variables, indicating that refugees assigned to regions with a higher threat index are more likely to report concerns about xenophobia. The right panel conﬁrms these patterns using refugees’ answer to the question of whether they feel welcome in Germany (on a 1 to 5 scale, with higher numbers referring to more inclusive feelings). Figure A.3 shows that such relationship holds for both women (Panel A) and men (Panel B), even though the patterns are stronger for the former than for the latter, suggesting that

- 11ALLBUS (The German General Social Survey) is a survey conducted every two years since 1980, which elicits attitudes and behavior of residents. A representative part of the survey population participates also in face-to-face interviews.
- 12Research in social psychology found a consistent association between openness to experience and ethnocentrism. See, for instance, McCrae (1996), Butler (2000), and Jost (2006).
- 13Individual controls are: gender, age, age squared, kids born before arrival in Germany, country of origin, marital status and location of partner as well as work experience and education upon arrival.


women may be responding more than men to threat. We return to this idea in our analysis, below.

All components of the threat index described above are measured before the inﬂow of refugees in our sample to reduce concerns of endogeneity (as natives’ hostility may change with the arrival of refugees). In Appendix B.6, we replicate results using a contemporaneous measure of threat, whose components are described in Appendix C.3. Cultural traits. To measure convergence to local culture, we build on the existing literature (Alesina et al., 2017; Bertrand & Kamenica, 2018; Desmet et al., 2017; Desmet & Wacziarg, 2021; Rapoport et al., 2021), and exploit high frequency attitudinal data from the refugee survey. We construct an Euclidean measure of cultural proximity between each refugee and all locals living in the NUTS-2 region of assignment, rather than at the national level. This measure allows us to examine whether, over time, refugees’ preferences become closer to those reported by locals at baseline. We describe the construction of this index in more detail below.

When deﬁning the local context, we face a trade-oﬀ between granularity and representativeness. Although we can observe respondents’ location at the district level, some districts host fewer than 20 non-refugee respondents. For this reason, we prefer to use a higher aggregation level: the NUTS-2 region.14 The cultural dimensions used in our analysis arise from the overlapping questions in the refugee survey and in the SOEP. We consider the 8 questions that are systematically available for both locals and refugees and that, in our view, are best positioned to capture cultural preferences and social norms. These are: risk attitudes, negative and positive reciprocity, frequency of diﬀerent types of leisure and cultural activities (sports, movies, restaurants, opera, etc.), interest in politics, locus of control, generalized trust, and views over fairness in society. Table A.3 reports all questions, together with the exact wording and the range of possible answers.15

In Table A.5, we present the correlation between each of the traits considered in our analysis and several proxies for political orientation, cultural and social attitudes, and preferences for redistribution and altruism of SOEP (local, i.e., non-refugee) respondents.16 Panel A documents that, in most cases, there is a strong correlation between the cultural traits included in our analysis and political preferences of individuals in-

14Germany has 38 NUTS-2 regions, which gives us a suﬃcient number of observations per region to reduce measurement

error, while also capturing the relevance of local culture. 15In Appendix B, we verify that results are robust to including additional survey questions (reported in Table A.4). 16See Table A.6 for the exact wording of each variable. In Table A.5, we adjust standard errors to account for multiple

hypotheses testing using the procedure in Clarke et al. (2020), Romano & Wolf (2016), and Romano & Wolf (2005a,b).

terviewed in the SOEP, and that the patterns are consistent with the literature (Block & Block, 2006; Carney et al., 2008; Littvay et al., 2011).17 A similar picture emerges from Panels B and C, which consider cultural preferences (e.g., support for same-sex marriages, views towards gender roles, and religiosity) and altruism and preferences for redistribution, respectively. These results are again consistent with the literature (Falk et al., 2018).

Overall, Table A.5 suggests that the traits we focus on encompass and are correlated with key political, cultural, and social preferences. This should not be surprising, since they have also been shown to predict political and economic behavior in a variety of settings. For instance, Cantoni et al. (2022) document that risk preferences and positive reciprocity are determinants of protest participation. Bergolo et al. (2020) show that lower locus of control and higher altruism are positively correlated with tax evasion. Littvay et al. (2011) and Kam (2012) ﬁnd that political participation is increasing in self-eﬃcacy and risk tolerance, respectively.18

Returning to our context, there is substantial variation in local preferences across regions. Figure A.4 illustrates this point by plotting the distribution of positive and negative reciprocity among locals across NUTS-2 regions in 2010. Similar patterns hold for the other cultural dimensions. While cultural preferences display substantial geographic heterogeneity, they tend to be highly persistent over time. In Figure A.5, we plot the average and standard deviation of locals’ preferences over time, for each of the components of the index. Despite the wide time frames (between 10 and 15 years) and the potential changes in the demographic composition of the population, local preferences remain remarkably stable. This suggests that the traits included in the cultural similarity index are geographically anchored and hardly malleable on the local side.

Deﬁning cultural similarity. Diﬀerent statistical measures can be used to capture distance, entropy, or divergence (Cha, 2007). Most of these are derivatives of the Minkowski norm, which is deﬁned as Dmink(X,Y ) =

p n

i=1 |xi − yi|p, where X and Y are two independent probability density functions. The most frequently used measure of cultural distance, at least within economics, is the Euclidean distance, which belongs

- 17For instance, higher levels of positive reciprocity and trust are associated with higher satisfaction in German democracy and with stronger concerns about climate change. Individuals who report higher negative reciprocity are more likely to have right-leaning political preferences and to be worried about immigration. As expected, respondents that are more interested in politics are more likely to have participated in recent elections. They are also less worried about immigration, more concerned about climate change, and more likely to hold a left-leaning political ideology.
- 18Interestingly, in our sample there is a negative, albeit only marginally signiﬁcant, relationship between risk tolerance and the probability of having voted in parliamentary elections.


to the group of geometric distances (Alesina et al., 2017; Bertrand & Kamenica, 2018; Rapoport et al., 2021). Intuitively, it captures the shortest, unweighted distance between two points in the cultural space.19

Following the literature, we use the Euclidean distance to capture the cultural proximity between a refugee and a local (non-refugee) resident in the same NUTS-2 region (where the refugee was assigned). For each of the questions in Table A.3, we ﬁrst calculate the pairwise diﬀerences between the refugee and all locals, xi − yi. Then, we square those diﬀerences and take the mean. Finally, we calculate the square root of this term so as to obtain the Euclidean pairwise distance between the individual refugee and all individuals living in the same NUTS-2 region for a speciﬁc question DEucl(X,Y ) = 2 8i=1(xi − yi)2. We then take the mean Euclidean distance over all refugee-local pairs and all questions, and invert this term to get a cultural similarity measure.

To isolate refugees’ convergence to local culture, we ﬁx responses of local residents at baseline. While locals’ preferences may change in response to refugee inﬂows, making our baseline measure less accurate, we want to prevent our proxy for cultural convergence from being inﬂuenced by locals moving closer to refugees. Therefore, we take locals’ responses to a speciﬁc question in the year before the large inﬂux of refugees starting in 2014. When a question was not asked in 2013, we use the closest observation year possible.20 This guarantees that the index of cultural proximity is constructed using pre-determined preferences of locals. Appendix B veriﬁes that there is no correlation between any of the dimensions we include in the index (for locals) and the inﬂow of refugees over time, regardless of the level of threat prevailing in the region. It also documents that results are unchanged when measuring locals’ preferences at endline.

We illustrate the average cultural similarity between refugees and locals across regions in Figure A.6.

Additional cultural values. The cultural similarity index allows us to measure refugees’ convergence towards the values of locals living in the same region along several key traits. We complement this relative measure with a set of questions that were only asked in the survey of refugees but are not available for locals. Speciﬁcally, in Section 5.2.3, we examine the evolution of refugees’ views towards gender equality, support for democracy, and religiosity in absolute terms. Appendix C.2 provides a detailed description of each variable.

19Speciﬁcally, the Euclidean Distance is part of the Minkowski family with p = 2. 20All questions were asked before 2014 (in 2013, 2012, or 2010).

Economic assimilation. We measure economic assimilation using a strategy similar to that described above for cultural convergence. Speciﬁcally, we take the self-reported employment status (either zero or one) of each refugee, and subtract from it the baseline average employment rate of locals in the same NUTS-2 region (taken from administrative data sources of Bundesagentur fu¨r Arbeit, 2020). For the sub-sample of individuals who are employed, we replicate this procedure for earnings, taking the absolute value of the diﬀerence between the wage earned by the refugee and the median wage of locals in the same NUTS-2 region.21 For the sub-sample of employed refugees, we can link survey information to administrative employment data, addressing potential biases stemming from misreporting of employment status by refugees. We therefore also construct the very same measures of economic assimilation using these data.

## 3.3 Descriptive Statistics

- Table 1 reports the summary statistics for the main variables and the characteristics of refugees (Panel A) and locals (Panel B), for the full sample and separately for regions above and below the median value of threat (-.63). On average, the cultural distance between refugees and locals is -1.91, with very similar values and distributions in high and low threat regions. The average refugee in our sample has been in Germany for 29 months; again, this number is similar in high and low threat regions. On average, the employment gap between locals and refugees is 50%, and, among those employed, refugees earn 840 Euros less than locals.


Table 1 also presents summary statistics for additional variables considered in our analysis, such as attending integration and language courses, and time spent with Germans. Along all dimensions, refugees assigned to low-threat regions tend to report slightly lower values. Consistent with the more formal evidence documented below, refugees seem to integrate in the host region quickly: more than 50% of the individuals in our sample are or have been attending integration courses, and 14% of those who are in a relationship have a partner who was born in Germany at the time of interview. Moreover, according to the assessment of the interviewer, refugees’ proﬁciency in German tends to be intermediate-level.

More than three in four refugees in our sample come from Syria, Afghanistan, or Iraq; Africa and the West Balkans account for another 10% of respondents (not shown). Refugees are more likely to be male and younger than locals, and only about a third of

21Since, in general, refugees’ employment and wages signiﬁcantly lag those of locals (Brell et al., 2020), results are very similar when focusing on absolute, rather than relative, convergence.

them arrive with a secondary school leaving certiﬁcate (as compared to 85% of locals). About 17% of locals have a migration background, with the largest group coming from Poland.22

Panel C reports district-level controls used in the main analysis as well as the (regional) threat index. High threat regions are characterized by higher unemployment, lower population density, and a lower share of refugees. Mechanically, the threat index is higher in regions above the median. However, as shown in Table A.7, its components display substantial variation. Somewhat surprisingly, historical variables (1920s pogroms and 1933 NSDAP vote share) are not higher in regions where the index is higher. In fact, pogroms are lower in those regions where the overall threat index is above the median. A similar pattern emerges for 2001-2011 attacks against mosques, implying that the variation behind the threat index does not load onto either historical anti-Semitic attitudes or recent attacks against mosques. This is consistent with the decomposition of results presented below, where we show that neither historical threat variables nor attacks against mosques have an eﬀect on cultural convergence. Instead, natives’ attitudes towards refugees from ALLBUS (2021), the 2013 NPD vote share, and participation in far-right marches are all higher in regions with the threat index above the median.

Table A.8 presents summary statistics for additional variables, including each cultural dimension separately for refugees and locals. Risk aversion is higher among the former, consistent with the literature on risk-taking adjustment after traumatic events (Ceriani & Verme, 2018; Bialy et al., 2017). Refugees also report lower values of negative reciprocity, but higher values of positive reciprocity, relative to locals. Both groups report intermediate values for locus of control and for views over fairness of society. Refugees are instead less interested in politics, less likely to consume leisure time, and report slightly lower generalized trust than locals. Notably, preferences of refugees and locals are very similar in regions above and below the median of the threat index.

22Given the high share of non-native local residents, Appendix B replicates the analysis deﬁning the cultural similarity index by restricting attention to locals born in Germany.

# 4 Empirical Strategy

## 4.1 Estimating Equation

To study how local threat inﬂuences refugees’ cultural and economic assimilation with each additional month spent in Germany, we estimate:

Yidrt = γd + γt + β1MSAit + β2MSAit × Threatr + X it + Z dt + Qit + idrt (1)

where Y is either cultural or economic assimilation (relative to the local population in the same NUTS-2 region r) of refugee i in district d and survey year t; MSA refers to months since arrival of the refugee; and, Threat is the threat index for region r described in Section 3.2. The key regressor of interest is the interaction term between MSA and threat. The coeﬃcient β2 captures the diﬀerential eﬀect that each additional month has on the assimilation of a refugee when spent in a region with a diﬀerent level of threat. Positive values of β2 would indicate that refugees converge faster (economically or culturally) in areas with higher threat.

In our preferred speciﬁcation, we control for: i) district ﬁxed eﬀects, γd, which absorb any district-speciﬁc, time invariant characteristic, including the threat index (deﬁned at the NUTS-2 region); ii) baseline district level variables (unemployment rate, population density, and share of asylum seekers) interacted with year dummies, Z dt; iii) individual characteristics (gender, age, age squared, country of origin, and marital status, dummy for children living in the household born before arrival, work experience, and education upon arrival), X it; and, iv) refugee speciﬁc time-varying dummy variables, Qit, to account for compositional changes in the questionnaire and refugees’ responses (or missing values). The latter control guarantees that we compare refugees that answered the same set of attitudinal questions over time.

We use the region of assignment – rather than the region of residence – as the location of treatment, thereby implementing an intention to treat (ITT) approach.23 Standard errors are clustered at the person-level to account for the fact that some refugees are surveyed repeatedly, following the sampling-based clustering approach proposed by Abadie et al. (2017).24

- 23In Appendix B, we show that results are similar when estimating 2SLS regressions, using threat in the region of assignment as instrument for threat in the region of residence.
- 24Results are robust to clustering standard errors at the district level, and to using Conley (1999) adjusted standard errors to account for potential spatial correlation in the error term (Appendix B).


## 4.2 Threats to Identiﬁcation

The key identifying assumption behind our empirical strategy is that the allocation of refugees across German regions did not change over time in a way that was correlated with refugees’ prospects of assimilation or with the underlying hostility prevailing in the region of assignment. This would be violated if the “cultural match” between refugees and locals or the economic opportunities available to refugees were to change over time between regions with diﬀerent levels of threat. For example, oﬃcials may have become better able to match refugees to regions on the basis of their cultural similarity in a way that was correlated with the level of threat prevailing in a region. Alternatively, it is possible that, due to the rising number of asylum seekers, refugees arriving later were assigned to areas with more sluggish labor markets, with worse cultural aﬃnity, and with higher levels of hostility. In any of these scenarios, our estimates would be biased due to ex-ante sorting of refugees across regions.

A second threat to the empirical strategy is the possible ex-post sorting of either locals or refugees. Using an ITT approach addresses the potential relocation decision of refugees (e.g., away from more threatening regions and into more welcoming ones). However, it does not deal with the fact that locals with varying degrees of openness may selectively move away from regions that were assigned a higher number of refugees, and that also varied in their level of threat. Even if cultural similarity between refugees and locals is deﬁned using the culture prevailing in the region at baseline, locals’ migration patterns may nonetheless change both incentives for refugees to exert eﬀort and their eventual assimilation.

In Appendix B, we describe in detail the exercises performed to corroborate the validity of our empirical strategy, but we preview the most important ones here. First, we address concerns about ex-ante selection of refugees across regions with diﬀerent characteristics and with diﬀerent levels of threat. We document that the pre-entry characteristics of refugees, including baseline cultural similarity, assigned to diﬀerent regions did not change over time. This holds both when considering the full sample and when focusing separately on regions above and below the median of the threat index (Tables B.1 and B.2).

Second, we deal with potential ex-post sorting in diﬀerent ways. Even though the ITT design already deals with this concern for refugees, we directly examine the possibility that the latter selectively moved across regions during our sample period. Reassuringly, there is no evidence of either economic or cultural selection on the side of refugees (Fig-

ure B.1). Exploiting the residency obligation requirement introduced in the summer of

- 2016, which restricted a subset of refugees to move freely across Germany, we also verify that our estimates are very similar for movers and stayers (Table B.3). In addition, we check that refugees assigned to regions with higher levels of threat are not more likely to out-migrate (Table B.4, Panel A), that refugee inﬂows are not associated with diﬀerential migration of locals (Table B.4, Panel B), and that there is no selective attrition among refugees (Table B.5).25


We summarize additional robustness checks after presenting our main results, in Section 5.3 below.

# 5 Results

## 5.1 Cultural and Economic Assimilation of Refugees

Figure 3 plots the relationship between months since arrival and both cultural similarity (blue, solid line) and economic assimilation (green, dashed line) in the raw data, without any control. The two lines suggest that the cultural and the economic distance between locals and refugees shrinks over time. We turn to the formal regression analysis in

- Table 2, presenting results for cultural convergence and for economic assimilation in Panels A and B respectively.26 Cultural assimilation. In column 1 of Panel A, we regress the cultural similarity index (CSI) against months since arrival (MSA), after partialling out survey-question composition ﬁxed eﬀects and individual controls. The coeﬃcient on MSA is positive and statistically signiﬁcant, conﬁrming the pattern displayed in Figure 3. In columns 2 to 5, we gradually introduce a more stringent set of controls. In column 2, we interact survey year ﬁxed eﬀects with baseline district controls (unemployment rate, population density, and the refugee share of the population). Columns 3 and 4 further include state and NUTS-2 region ﬁxed eﬀects. Finally, column 5 controls for district ﬁxed eﬀects, thereby comparing local convergence between refugees assigned to the same district in diﬀerent months. The controls and ﬁxed eﬀects of column 5 are those included in our preferred speciﬁcation, and used in the remainder of the paper.


In all cases, the coeﬃcient on MSA is positive and statistically signiﬁcant, indicating that refugees converge to local culture as they spend more time in a region. Moreover,

- 25Refugee out-migration is not sensitive to threat since - even before the residency obligation - logistic and ﬁnancial restrictions made it hard for refugees to move out of their location of assignment.
- 26Coeﬃcients and standard errors are multiplied by 100 for readability.


the point estimate remains virtually unchanged when including additional controls, suggesting that the allocation process is unlikely to be inﬂuenced by factors that may vary over time and correlate with the assimilation trajectories of refugees.27 To interpret the magnitudes of our estimates, we ask when the average cultural similarity between a refugee and a local would equal that between two locals living in the same region. To do so, we calculate the CSI between all locals in the same region using the pairwise diﬀerence between locals. This is, on average, -1.38: as expected, lower (in absolute value) than the distance between refugees and locals (-1.91). According to our preferred speciﬁcation, refugees close 3% of this gap in one year. Assuming a linear relationship, refugees would halve their cultural distance from locals in about 18 years.

In Table A.11, we present results separately for the various items included in the CSI, adjusting conﬁdence intervals for multiple hypothesis testing (Clarke et al., 2020; Romano & Wolf, 2016, 2005a,b).28 Refugees converge towards locals’ averages for positive reciprocity (column 3), interest in politics (column 7), and leisure activities (column 8), albeit coeﬃcients are statistically signiﬁcant only for the latter two. Since Table A.11 considers convergence relative to locals, it remains silent about the direction in which refugees’ preferences change over time.

In Figure A.7, we plot the change in refugees’ preferences by arrival cohort, after partialling out individual controls, interactions between district characteristics and year dummies, and district ﬁxed eﬀects. Over time, refugees consume more leisure and become more interested in politics. These trends are consistent with the convergence results reported in Table A.11, since refugees are, on average, less likely to spend time on leisure and to be interested in politics, relative to locals (Table A.8). Along other dimensions, refugees’ preferences seem to change little, except for reciprocity. In the latter case, refugees display a somewhat higher (resp. lower) positive (resp. negative) reciprocity. However, these patterns are noisy, and are not evident among more recent cohorts.

Economic assimilation. In Panel B of Table 2, we turn to economic assimilation, focusing on the most stringent speciﬁcation (column 5) for brevity.29 The dependent variable is the diﬀerence between an indicator for the employment status reported by a refugee and the average employment rate among locals at baseline. Mirroring results

- 27Table A.9 adds controls more gradually, verifying that also in this case the coeﬃcient on MSA remains stable.

Table A.10 reports the coeﬃcients on individual and district level controls.

- 28The number of observations varies by question, since not all items were asked in all years.
- 29Table A.9 (Panel B) introduces controls more gradually, while Table A.12 reports coeﬃcients on individual and district


level controls.

in Panel A, refugees converge to the average employment rate of locals in the region of assignment with each additional month in Germany. According to our estimates, one extra year in the region of assignment reduces the employment gap by 9 percentage points (or, almost 20% relative to the mean). Restricting attention to refugees who are employed, Table A.13 documents that similar patterns hold for wages.

One may be worried that results were inﬂuenced by desirability bias or by misreporting among refugees. If this were correlated with time spent in Germany, our estimates would be biased. To address this issue, we exploit the fact that the refugee survey can be linked to administrative data (Record-Linkage), which records both employment and wages except for the civil servants, self-employed, family workers, soldiers, and people in military or alternative service (see Appendix C.1). Table A.14 veriﬁes that results are unchanged when using SOEP-Record-Linkage data. While we cannot repeat this exercise for cultural convergence, these patterns suggest that our estimates are unlikely to suﬀer from social desirability or other sources of reporting bias.

Overall, ﬁndings in Table 2 indicate that refugees converge to local culture and integrate economically as they spend more time in a German region. While cultural convergence may be responsible for the increase in employment and wages of refugees, the opposite relationship might hold, with economic assimilation fostering convergence to local culture. Our goal here is not to identify which force (if any) moves ﬁrst, possibly triggering the other. Rather, we are interested in separately estimating the reduced form relationship between months spent in the region of assignment on the one hand and cultural similarity and economic integration on the other.

## 5.2 Threat and Assimilation

#### 5.2.1 Main Findings

In this section, we examine how threat inﬂuences cultural and economic convergence of refugees at the regional level. Ex-ante, the eﬀects of threat on cultural and economic assimilation are ambiguous. On the one hand, a more open environment might make it easier for refugees to integrate, by facilitating social and economic interactions. Moreover, lack of openness by the host community may inhibit assimilation or even cause backlash, with refugees being more likely to preserve their own cultural norms in the presence of hostile attitudes of locals (Abdelgadir & Fouka, 2020; Fouka, 2020).

On the other hand, local hostility may increase incentives to assimilate among minorities. Refugees assigned to regions with higher threat may feel stronger psychological

pressure and might be more worried about their safety or that of their relatives, because of their distance from locals. As a result, they may exert more eﬀort to learn about and adopt social norms, abandoning their own culture more quickly (Fouka, 2019; Saavedra, 2021). However, assimilation is not a deterministic process, and locals living in more hostile regions may be more likely to discriminate against out-group members, even when the latter exert higher levels of eﬀort. Hence, a higher desire to assimilate might not translate into successful (economic and social) integration.

We test these ambiguous predictions in column 6 of Table 2, where we replicate column 5 by interacting MSA with the threat index described in Section 3.2.30 Focusing on cultural similarity (Panel A), the coeﬃcient on MSA is barely aﬀected, while that on the interaction term between threat and MSA is positive and statistically signiﬁcant. That is, refugees assigned to more hostile regions converge faster to local culture as they spend more time in Germany.31 The eﬀects are quantitatively large. When comparing a refugee assigned to a region at the 75th percentile of the threat index with one assigned to a region at the 25th percentile, the CSI of the former would be 70% higher than that of the latter after one year.32

Turning to economic assimilation (Panel B), the coeﬃcient on MSA remains, again, positive and statistically signiﬁcant. However, and contrary to the patterns observed in Panel A, the point estimate on the interaction term is close to zero and not statistically signiﬁcant. Table A.13 presents similar results focusing on (relative) wages, and Table A.14 veriﬁes that our ﬁndings are unchanged when using administrative data.

#### 5.2.2 Additional Results

Heterogeneity by months since arrival. In Figure 4, we examine the trends of cultural and economic convergence by arrival cohorts. We replicate the preferred speciﬁcation for both cultural (left panel) and economic (right panel) convergence, replacing the continuous measure of MSA with 12-month interval dummies, using the 0-12 months group as omitted category. To ease the visualization of results, rather than interacting MSA dummies with the threat index, we split the sample between refugees assigned to regions above (green squares) and below (blue dots) the median.

For refugees assigned to regions with threat above the median, the increase in cultural similarity is evident already after the ﬁrst year. Since then, cultural convergence

- 30The main coeﬃcient on threat, which is deﬁned at the regional level, is absorbed by the district ﬁxed eﬀects.
- 31Table A.15 presents results for the speciﬁcation reported in column 6 of Table 2 adding controls one at the time.
- 32This number is obtained by multiplying the coeﬃcient on the interaction in column 6 (.075) by the inter-quartile


range of the threat index (1.15), and then scaling this by the coeﬃcient on MSA (.125).

progresses, though slowly, reaching a plateau after 48 months. However, standard errors are large, and the CSI of refugees who spent two years or more in Germany is not statistically diﬀerent from that of refugees that spent between one and two years in the country. A very diﬀerent picture emerges when focusing on refugees assigned to regions with threat below the median. For this group, cultural convergence does not take place until the fourth year since arrival: only individuals that spent 48 months or more in Germany are somewhat more similar to locals, relative to refugees that spent less than 12 months in the country, although the point estimate is not statistically diﬀerent from zero. These patterns suggest that our results are driven by refugees assigned to regions with higher threat, who, possibly because of fear, converge quickly to local culture.

Turning to economic assimilation, instead, we note that refugees assimilate at a very similar pace across regions, suggesting that (as already documented in Table 2, column 6) faster cultural convergence does not coincide with more successful economic integration. Moreover, diﬀerently from cultural convergence, economic assimilation does not slow down after the ﬁrst two years. Rather, refugees (in both types of regions) make steady progress over time.33

Exposure to far-right demonstrations. In Appendix D.1, we test the possibility that refugees’ cultural convergence might be inﬂuenced by episodes of hostility occurring in the ﬁrst months since their arrival, when they might be more susceptible and feel more vulnerable to natives’ harassment. We compute the number of far-right demonstrations that occurred in the region of assignment in the ﬁrst months since a refugee’s arrival. To reduce endogeneity concerns, we focus on events happening within a short period of time since the arrival of individual respondents.34 We focus on “early” episodes also because refugees’ perceptions of local hostility are likely to be shaped by what they experience early on.35

Table D.1 shows that, holding constant the number of months spent in the country, refugees exposed to far-right marches early on are signiﬁcantly closer to local culture. This eﬀect is driven by individuals assigned to high-threat regions, where the number of demonstrations is larger than in low-threat regions. Results are similar when considering demonstrations occurring within the ﬁrst 1, 3, 6, and 9 months since a refugee’s arrival.

- 33The absence of discrete jumps across arrival cohorts weighs against the possibility that institutional factors (such as labor market access after a given number of months) mechanically inﬂuence refugees’ economic assimilation.
- 34Speciﬁcally, one may be concerned that the number of demonstrations are be endogenous to refugees’ inﬂows, which might also have an independent impact on a respondent’s assimilation trajectories.
- 35This would be consistent with the psychological literature on “synaptic tagging and capture” (Frey & Morris, 1997; Richter-Levin & Akirav, 2003; Talarico et al., 2004), and with the idea that demonstrations happening early on might act as “belief twisting events” (Cogley & Sargent, 2008; Friedman & Schwartz, 2008).


Yet, consistent with earlier demonstrations having a more profound impact on refugees’ perceptions, the coeﬃcient falls as the number of months considered increases.

Threat dimensions. In Table A.16, we analyze how the diﬀerent components of the threat index inﬂuence the trajectories of refugees’ cultural and economic assimilation. Based on principal-component-analyses (Table A.18), we divide the 11 components of the index in three categories with eigenvalue greater than one: a ﬁrst one loading heavily on contemporary anti-immigrant sentiments; a second one reﬂecting historical hostility against minorities; and, a third one proxying for contemporaneous openness among locals.

As documented in Panel A, contemporaneous anti-immigrant sentiments (column 1) and the lack of openness among locals in recent surveys (column 3) are both strongly associated with higher cultural convergence. Instead, the coeﬃcient on the interaction between MSA and historical proxies for anti-minority attitudes (column 2) is not statistically signiﬁcant at conventional levels, even though it is positive. This holds also when including all three sub-components simultaneously (column 4).36 One explanation for these patterns, also consistent with the evidence discussed in the previous paragraph, is that, especially upon arrival, refugees’ perceptions and actions may be more strongly inﬂuenced by recent attitudes among locals (such as anti-immigrant feelings or the degree of openness) than by historical events. Even though support for the NSDAP and historical pogroms have persistent eﬀects on local culture (Voigtla¨nder & Voth, 2012), when compared to more recent measures of anti-immigrant sentiments, the former may be less noticeable in the eyes of refugees. Another possibility, not in contrast with the previous one, is that refugees do not perceive anti-Semitism as a direct threat, since more than 85% of them come from majority-Muslim countries (see also Table 1).

Panel B of Table A.16 shows that none of the individual threat categories, when interacted with MSA, has a statistically signiﬁcant eﬀect on economic assimilation. Moreover, in all cases, the point estimate is quantitatively small.

Other mediating factors. Thus far, we have focused on one speciﬁc factor that inﬂuences refugees’ cultural and economic assimilation: local threat. We now explore the potential inﬂuence of other social and economic forces on refugees’ cultural and economic assimilation. We describe the analysis in more detail in Appendix D.2, but we

36In Table A.17, we explore the impact of each threat component at the time. Consistent with Table A.16, natives’ attitudes seem to be driving the threat-induced cultural convergence of refugees. Moreover, in line with the evidence presented in Appendix D.1, far-right marches increase the pace of refugees’ cultural convergence.

summarize the main results, reported in Table D.2, here.37 First, we ﬁnd that neither the size nor the opportunities available to the ethnic enclave (proxied for by the average employment rate in the enclave) have a systematic eﬀect on cultural convergence. On the other hand, economic assimilation is slower when the share of individuals born in the same country of origin is higher. But, higher employment rates among co-ethnics make economic assimilation faster. Second, we document that task diversity among employees in the region does not inﬂuence the speed of either cultural or economic convergence, while skill complexity increases refugees’ assimilation along both margins.38 Third, in line with ambiguous theoretical predictions, refugees’ cultural and economic assimilation do not vary with either the distinctiveness (relative to national culture) or the degree of heterogeneity of local culture.

Finally, we conduct a horse-race, which simultaneously includes interactions between MSA and threat as well as that between MSA and each of the forces discussed above. Crucially, the coeﬃcient on the interaction between MSA and threat remains in line with that from our preferred speciﬁcation (Table 2, column 6).39 This reduces concerns that our ﬁndings may be driven by the spurious correlation between the level of hostility prevailing in the region and other forces, although we cannot rule out the possibility that factors other than those considered here may be driving our results.

#### 5.2.3 Local Threat and “Core” Values

The CSI allows us to measure local convergence by combining several important cultural traits. Yet, it does not include a set of “core” values, such as gender norms, support for democracy, and religiosity, since these are not asked to locals. Ex-ante, it is unclear whether local threat leads to faster assimilation also along these core beliefs, as abandoning such deep-rooted preferences might be too costly for refugees. In this section, we take advantage of the fact that the refugee survey elicits preferences over these three sets of issues. Hence, although we cannot measure relative convergence, we analyze how threat inﬂuences refugees’ cultural change in gender norms, views towards democracy, and religious habits and beliefs.

In Appendix C.2, we construct diﬀerent index that proxy for refugees’ attitudes towards women’s rights, the importance of democracy, and religiosity. Then, in Table 3,

- 37In column 1, we report the interaction between MSA and the threat index. Throughout the table, we standardize all variables to ease comparisons across mediators.
- 38We consider the impact of task diversity and skill complexity (as well as the robustness of our results to these controls), since they might inﬂuence refugees’ assimilation (Peri & Sparber, 2009).
- 39As discussed in Appendix D.2, the eﬀect of threat on cultural convergence is sizeable and close to that of the size of ethnic enclaves or the employment rate of their members.


we replicate our preferred speciﬁcation (Table 2, column 6) for each of these variables. In column 1, we consider gender norms. The positive coeﬃcient on MSA indicates that, with each additional month spent in Germany, refugees are more likely to agree to gender egalitarian statements.40 Yet, even though the coeﬃcient on the interaction between MSA and threat is positive, it is not statistically signiﬁcant at conventional levels. That is, there is no evidence that the change in refugees’ cultural preferences occurs faster in regions with higher levels of threat.41

A somewhat diﬀerent pattern emerges in column 2, where the coeﬃcient on MSA is positive but not statistically signiﬁcant, while that on the interaction term is positive and precisely estimated.42 One possible explanation for the diﬀerent eﬀects of threat on changes in gender norms and support for democracy is that the latter may be less sticky, and thus easier to adapt, than the former. Moreover, gender norms are more likely to belong to the “private sphere”, compared to the more abstract notion of institutional preferences.

In column 3, we turn to the importance of religion. Neither the coeﬃcient on MSA nor that on the interaction between MSA and threat is statistically signiﬁcant. These results are consistent with religious preferences being substantially stickier than other cultural traits (Giavazzi et al., 2019), so that refugees might deem it too costly to abandon their religious faith.43 Finally, in column 4, we ﬁnd that, although refugees increase the frequency of attendance of religious events as they spend more time in Germany, this eﬀect is reversed for individuals assigned to more threatening regions.44

The seemingly contrasting results obtained in columns 3 and 4 may be due to the fact that fewer places of worship for Muslims become available over time in more hostile regions. Another possibility, consistent with the “threat hypothesis”, is that visiting places of worship is more easily observable than private beliefs about the importance of religiosity. Hence, refugees may keep their (private) religious orientation, while adjusting their (publicly observable) behavior by reducing the frequency with which they attend religious events, in order to signal cultural assimilation in response to threat.

- 40Results are unchanged when interacting year dummies with baseline female labor force participation in the district to

account for the possibility that diﬀerential trends for attitudes towards women (among locals) may be driving our results.

- 41Results for each individual component of the women’s right index are reported in Table A.19, using the original (resp.,


dichotomized) scale in odd (resp., even) columns. See also Appendix C.2 for more details.

42Table A.20 replicates the analysis separately for each component of the index. Results are very similar when interacting year dummies with a measure of locals’ satisfaction with democracy (in 2010), to allow districts to be on diﬀerential trends with respect to support for democracy among natives.

- 43In fact, religion might help refugees endure the struggles caused by forced displacement (McMichael, 2002).
- 44In unreported regressions, we veriﬁed that our estimates are robust to interacting year dummies with the baseline


share of Muslim individuals in the district. Table A.20 replicates results separately for the dummy and the non-dummy version of religiosity outcomes.

## 5.3 Summary of Robustness Checks

In addition to checks on ex-ante selection and ex-post sorting of refugees and locals (summarized above and presented in Tables B.1 to B.4), we perform a variety of analyses to probe the robustness of our results. These are described in detail in Appendix B.

First, we show that changes in the sample composition – due to either attrition or changes in the sampling framework – do not drive our results (Table B.5). Speciﬁcally, we verify that the likelihood of appearing in the subsequent survey wave does not depend on either the threat index or the level of cultural similarity in the previous wave. We also do not ﬁnd that refugees with a lower CSI are more likely to drop out of the survey in higher threat regions. Second, we repeat the analysis using the Canberra and Herﬁndahl index, which are diﬀerent statistical measures of cultural assimilation (Table B.6). Results remain positive but smaller in size for the Canberra index, while they become statistically insigniﬁcant for the Herﬁndahl index. This is to be expected, since the Herﬁndahl measure captures exact cultural matches, and is thus a very restrictive measure of cultural similarity. Third, we replicate our results by constructing the CSI including additional questions, restricting attention to native-born locals, dropping individual components, and measuring cultural preferences of locals in the latest survey wave (Tables B.7, B.8, and B.9). We also verify that locals’ individual sub-components of the CSI do not change diﬀerentially in high-threat regions following refugee inﬂows (Table B.10). Fourth, we drop individual components of the threat index to assuage concerns that our results may be driven by speciﬁc types of threat (Table B.11), and replicate the analysis deﬁning threat at endline (Table B.12). Fifth, we vary the size and the composition of the geographic units used to measure cultural and economic convergence (Table B.13). Finally, we show that results are robust to: i) clustering standard errors at the district level and accounting for potential spatial correlation (Conley, 1999); ii) interacting year dummies with a dummy for Eastern Germany and with dummies for a refugee’s country of origin; iii) controlling for refugee arrival year ﬁxed eﬀects; iv) excluding individuals surveyed more than once to address concerns of bias in diﬀerence-in-diﬀerences designs with heterogeneous treatment eﬀects (De Chaisemartin & d’Haultfoeuille, 2020; Goodman-Bacon, 2021); v) dropping potential outliers; and, vi) instrumenting threat in the region of residence using that in the region of assignment (Tables B.14 and B.15).

# 6 Mechanisms

Results in Section 5 are consistent with a framework where refugees exert more eﬀort to adopt local culture in more hostile regions, possibly because of fear. Yet, precisely in these regions, locals might require higher levels of eﬀort for minorities to be accepted in the in-group. Thus, despite the higher assimilation eﬀort (proxied for by cultural convergence), refugees may not be more likely to experience assimilation success (measured with economic convergence) in regions characterized by higher levels of hostility. In this section, we provide diﬀerent pieces of evidence consistent with this interpretation.

## 6.1 Assimilation Eﬀort vs Success

One-sided vs cooperative assimilation outcomes. Table 4 provides evidence consistent with the hypothesis that in regions with higher threat refugees exert more eﬀort to get acquainted with local culture, but that such eﬀort does not translate into higher social assimilation. We begin from a speciﬁc question in the refugee survey, which asks individuals whether they attend or have attended integration or language courses. According to the Residence Act, immigrants with a residence permit are obliged to visit an integration course of the Federal Oﬃce for Migrants and Refugees (BAMF) if they cannot communicate at least in a simple way in German. Persons whose asylum application has not yet been decided and who come from a country with good prospects of staying or who have a tolerated status can apply for participation. Refugees also have the option of attending additional courses, oﬀered by local agencies or non-proﬁt organizations. We create two separate dummies equal to one if a refugee is attending (or has attended) a mandatory and a voluntary course, respectively.

If refugees were to exert stronger eﬀort to integrate in more threatening areas, we would expect the interaction between MSA and threat to enter positively for voluntary courses, but not for mandatory ones. This is precisely what we observe in columns 1 and 2 of Table 4. Both for voluntary (column 1) and for BAMF (column 2) courses, the coeﬃcient on MSA is positive and statistically signiﬁcant. However, the interaction term between MSA and threat is positive and precisely estimated only for the former. Moreover, the size of the coeﬃcient on the interaction term is more than four times larger for voluntary than for BAMF courses.

Next, in column 3, we ask whether refugees’ proﬁciency in German, as assessed by the interviewer, is higher among individuals assigned to regions with a higher threat index. The coeﬃcient on MSA is positive and statistically signiﬁcant, indicating that

refugees become more proﬁcient in German over time. However, the interaction between MSA and threat, albeit positive, is small and noisy. One interpretation is that, even though refugees can exert eﬀort to learn German, locals must be willing to interact with them, for the former to become ﬂuent. In more threatening environments, it may be harder for refugees to interact with locals, either because the former are worried about approaching the latter or because of stronger discrimination and segregation against minorities (or both). Furthermore, the additional eﬀort exerted by refugees in regions with higher threat might be directed to learning region-speciﬁc norms, and is thus not captured in German speaking ability.

Columns 4 to 6 turn to diﬀerent proxies for inter-group contact. Refugees are more likely to interact with Germans (column 4) and to have a German-born partner (columns 5 and 6) as they spend time in Germany.45 Yet, despite the faster cultural convergence prevailing in more threatening regions, the interaction between MSA and threat is never statistically signiﬁcant and is always quantitatively small. That is, in spite of the higher cultural similarity, refugees are not more likely to have close contact with locals in regions with a higher threat index.

Finally, columns 7 and 8 provide suggestive evidence that refugees experience a higher degree of labor market segregation in regions with higher levels of threat. First, we document that refugees in more threatening regions end up working in more ethnically segregated ﬁrms, where, arguably, lower levels of cooperation with (or, acceptance from) locals are needed (column 7).46 Second, we ﬁnd that refugees assigned to regions with higher threat are less likely to work in “interactive non-routine” occupations, which involve more interactions with both coworkers and consumers (column 8).47

Heterogeneous eﬀects. Next, we focus on cultural assimilation, and explore heterogeneity by respondents’ characteristics. In Table 5, we cut the data along four dimensions: gender, age, presence of children when entering Germany, and education obtained in the country of origin.48 In columns 1 and 2, we report results separately for women and men. Although both groups converge to local culture as they spend more time in a region, only women seem to respond to higher threat. This can be because women may

45In column 5 (resp. column 6), the sample is restricted to female (resp. male) respondents. 46To produce this result, we use data from Keita & Tru¨bswetter (2020) that links refugees in our survey to administrative

data at the ﬁrm level to identify the share of immigrant workers in a company.

- 47Based on Dengler et al. (2014), we classify occupations that are characterized by interactive non-routine tasks, analytical non-routine tasks, cognitive routine tasks, manual routine tasks, and manual non-routine tasks following Autor et al. (2003). Our ﬁndings are consistent with those in Peri & Sparber (2009) and Haas et al. (2013), according to which it is particularly hard for immigrants to be employed in interactive tasks.
- 48Since these socio-demographic characteristics may be correlated with many other variables, we interpret the evidence presented here as suggestive.


be more vulnerable, and thus more likely to react to threat (consistent with Figure A.3). Another possibility, not in contrast with the previous one, is that external threat lowers the pressure faced by women from other family members to retain their home-country culture. In columns 3 and 4, we show that, instead, threat has no diﬀerential eﬀect for young (18 to 30 years-old) and old individuals.

Next, in columns 5 and 6, we split the sample between individuals who arrived in Germany with and without children. The coeﬃcient on the interaction between threat and MSA is more than twice as large for refugees who arrived in Germany with children than for those who did not. Moreover, it is statistically signiﬁcant for the former, but not for the latter. This is consistent with the idea that the threat-induced convergence should be stronger among parents, who may be worried about harassment against their oﬀspring, or that discrimination and physical violence may impair their ability to take care of their children.49 In columns 7 and 8, we turn to education (acquired before leaving the country of origin), splitting the sample between respondents without and with a school-leaving certiﬁcate, respectively. Consistent with less educated individuals being more vulnerable to discrimination and harassment, the interaction between threat and MSA is larger for this group than for individuals with higher levels of education, even though the diﬀerence is not statistically signiﬁcant at conventional levels.

Finally, in columns 9 and 10, we consider the size of the ethnic enclave, splitting respondents who live in districts with the share of individuals born in their country of origin above and below the sample median, respectively. Our results indicate that threatinduced convergence is driven by refugees living in areas with smaller enclaves. This is consistent with refugees feeling more vulnerable to local hostility, and thus responding by exerting more eﬀort.50 Instead, where the ethnic community is larger, refugees may feel less exposed to, and better able to insulate from, natives’ harassment.

Convergence to group-speciﬁc local culture. In Table 6, we ask whether local convergence is “global” or if, instead, refugees are more likely to converge to the preferences of locals that belong to similar economic or demographic groups. In columns 1 to 4, we create group-speciﬁc CSI along two dimensions: gender and age. In column 1 (resp., column 2), the dependent variable is the CSI for an individual and locals of the same (resp., opposite) gender. Both the coeﬃcient on MSA and that on the interaction between threat and MSA are very similar when considering the own and the other group

- 49It is also possible that parents learn about local conditions, including both threat and social norms, indirectly, as their oﬀspring interact with native-born children.
- 50Note that also the coeﬃcient on MSA is large and statistically signiﬁcant only in the sample with a smaller ethnic network.


CSI. In columns 3 and 4, we replicate this exercise using age to create one’s own and other group. In particular, we calculate CSI to the pool of locals within (outside) a range of minus 5 to plus 5 years around the age of the refugee. Also in this case, convergence to local culture is independent of the reference group considered.

Finally, we test whether refugees converge faster to the preferences of locals who are employed (column 5), relative to those who are not (column 6).51 The coeﬃcient on MSA is similar when considering the CSI constructed with the preferences of the employed and with those of the non-employed. However, the coeﬃcient on the interaction between threat and MSA is quantitatively larger (and statistically signiﬁcant) for the employedrelated CSI. This is consistent with at least two (non-mutually exclusive) interpretations. First, refugees view employed locals as “role models”, and try to converge to the preferences of the group that is perceived as more successful. Second, employment status may be associated with authority: when facing higher threat, refugees may thus try to conform to the norms set by the individuals that they perceive as “resource-holding”, or leaders. The latter interpretation is also in line with the eﬀort-success framework, where refugees strategically invest in cultural assimilation eﬀort in order to access economic opportunities.

## 6.2 Refugee Inﬂows and Locals’ Preferences

In this section, we turn to the attitudes and the behavior of locals. We can no longer exploit variation in months spent by refugees in a German region using an ITT design and relying on the quasi-random allocation of refugees over time. Instead, we analyze if the relationship between refugee inﬂows and natives’ attitudes and behavior varies with the pre-existing level of threat in the region by estimating panel regressions that include district and survey year ﬁxed eﬀects. All regressions also include the share of refugees (measured at the end of the year prior to that of the interview), individual controls, and baseline district characteristics interacted with year dummies.52 Since this analysis is admittedly less cleanly identiﬁed than that conducted above, results should be interpreted with caution – as suggestive evidence on locals’ response to refugee inﬂows. Locals’ attitudes. We begin by examining how the views of locals in regions with diﬀerent levels of threat change in response to refugee inﬂows. We report results in Table 7, considering diﬀerent measures of attitudes towards refugees, which were asked

51The sample of non-employed locals includes both unemployed individuals and those who are not in the labor force. 52District characteristics are the same as before. Individual controls include: age, age squared, gender, nativity, and

education (classiﬁed in 4 categories). The main eﬀect of threat is absorbed by the district ﬁxed eﬀects.

in survey years 2016 and 2018. In columns 1 to 3, we focus on locals’ assessment of the impact of refugees on the economy, cultural life, and Germany as a place to live. In columns 4 and 5, we turn to respondents’ opinion on whether refugees represent a risk for the short- and the long-run, respectively. In all columns, higher values refer to more positive views towards refugees.

The coeﬃcient on the refugee share is positive (albeit, never statistically signiﬁcant); instead, the interaction term is strongly negative and precisely estimated. That is, along all dimensions we consider, following the inﬂow of asylum seekers, locals living in regions with a higher threat index view refugees more negatively. In light of our ﬁndings for refugees’ cultural convergence, this pattern is striking: even though refugees converge faster in regions with higher threat, locals’ attitudes become more negative following refugee inﬂows in these regions. The worsening of locals’ views may, at least in part, also explain why refugees are unable to enjoy a faster economic or social assimilation in more threatening regions, despite faster cultural convergence.

Locals’ behavior. Next, we turn to locals’ behavior, examining if the inﬂow of refugees inﬂuences the prevalence of endogamous mating among German-born locals. Inter-marriage, or inter-group mating more generally, is considered the “ﬁnal stage of assimilation” by sociologists (Gordon, 1964). The increase in refugee population might change the pattern of inter-group mating by altering sex-ratios, since refugees are more likely to be both male and young, relative to locals (Table 1).53 Mechanically, changes in sex-ratios should increase the probability of inter-group mating for native-born women and reduce it for native men. However, in the presence of highly segmented marriage or mating markets, the direct eﬀect of refugee inﬂows on sex-ratios would be muted. Since only .2% of the German-born SOEP respondents in our sample report having a relationship with an individual of refugee background, we expect changes in sex-ratios to play a negligible role, if at all, on inter-group mating.

In Table A.21, we restrict the sample to German-born individuals who report being in a relationship, and deﬁne the dependent variable as a dummy equal to one if the partner was born in Germany. We then estimate the same regression described above, where the main regressor of interest is, again, the interaction between the threat index and the district-year refugee share. The coeﬃcient on this term is positive and statistically signiﬁcant at the 10% level, with a p-value of .062 (column 1). This indicates that refugee inﬂows increase the prevalence of endogamous mating, but only in areas characterized by a higher threat index. Said diﬀerently, the inﬂow of refugees induces natives in more

53Sex-ratios are typically deﬁned as the relative number of men and women in the marriage market (Angrist, 2002).

threatening regions to turn inward, possibly explaining why, in spite of higher cultural similarity, refugees are unable to integrate faster in these areas.

Splitting the sample by gender reveals that results are entirely driven by women (column 2): the coeﬃcient on the interaction term is twice as large as in the full sample and statistically signiﬁcant at the 1% level. When considering native men (column 3), instead, results are noisy and quantitatively small. One interpretation is that native women in areas with a higher threat index react more than men to the presence of outsiders, and decide to start a new relationship with a partner who shares a similar cultural background. Another possibility, not in contrast with the previous one, is that families in regions with a higher threat index exert stronger pressure on women – but not on men – to start a new relationship with a native partner when ethnic diversity is higher, so as to preserve cultural homogeneity.

Locals’ counter-mobilization. We have thus far conjectured that the faster cultural convergence of refugees in regions with higher threat was driven by fear and anxiety, instilled by locals’ hostility. This is consistent with the negative relationship between refugee inﬂows and (changes in) locals’ attitudes and behavior in more threatening areas documented above. An alternative interpretation is that the stronger hostility prevailing in high-threat regions led some locals and non-proﬁt organizations to coordinate eﬀorts to facilitate the cultural integration of refugees (Vu¨llers & Hellmeier, 2022).

To test this hypothesis, in columns 4 to 6 of Table A.21, we restrict attention to locals. We estimate the same regressions described above, using as dependent variable a dummy equal to one if the respondent: i) donated to a refugee speciﬁc cause (column 4); ii) volunteered for a refugee related cause (column 5); iii) demonstrated to support refugees (column 6).54 While higher refugee inﬂows are associated with fewer donations to refugee causes, there is no diﬀerential eﬀect for locals living in regions with a higher threat index. Results for the other two proxies for counter-mobilization are imprecisely estimated.

In Appendix D.3, we corroborate the (lack of) evidence on counter-mobilization among locals by examining the relationship between refugee inﬂows and both pro-refugee tweets and the presence of NGOs across regions. While only suggestive, this analysis does not support the idea that refugees’ faster cultural convergence in regions with a higher threat index was driven by (pro-refugee) counter-mobilization among locals.

54These questions were available only for years 2016 and 2018. In addition to district ﬁxed eﬀects, interactions between year dummies and baseline district controls, and individual characteristics, we include respondents’ overall willingness to volunteer in associations and engage politically at baseline in 2010 and 2012, respectively. Results are unchanged when dropping these additional controls.

# 7 Conclusion

In this paper, we study how local hostility inﬂuences the convergence to local culture and the economic assimilation of refugees. We exploit plausibly exogenous variation in the allocation of refugees across German regions between 2013 and 2016, and rely on novel survey data to measure the preferences of both refugees and locals as well as their economic performance. We ﬁnd that refugees converge to local culture and assimilate economically as they spend more time in Germany. However, this process is not uniform: cultural convergence is faster among refugees assigned to areas where locals display higher hostility against minorities. Yet, despite the higher cultural convergence, refugees are not more likely to integrate economically in these regions.

These patterns are consistent with a framework where refugees respond to pressure by exerting more eﬀort to learn and adopt local culture. However, in order for refugees to successfully assimilate (socially and economically), locals must be willing to accept them in the majority group. If discrimination against minorities is higher in regions characterized by higher threat, refugees may not be able to achieve faster integration, even if they exert more eﬀort to learn and adopt local culture. The second part of the paper provides diﬀerent pieces of evidence consistent with this interpretation.

Our paper has no normative implications, and our results do not imply that minority groups should (or should not) assimilate to the culture of receiving countries. At the same time, our work casts doubts on the eﬀectiveness of pressure and hostility as tools to promote integration. While minorities may exert more eﬀort to learn and adopt local values and social norms, they may not successfully assimilate in host societies if locals take actions that hinder inter-group interactions. Our ﬁndings also open the door to several fascinating questions. Does cultural convergence generated by threat in the short-run persist also in the long-run? Or, does backlash among minorities arise? Can inter-group interactions induce locals to accept more diversity, and reduce pressure exerted (directly or indirectly) on migrants and refugees to assimilate?

As the number of forcibly displaced individuals is projected to rise exponentially in the years to come, answering these questions will be of ﬁrst order importance.

# References

Abadie, A., Athey, S., Imbens, G. W., & Wooldridge, J. (2017). When Should You Adjust Standard Errors for Clustering? NBER Working Paper 24003.

Abdelgadir, A. & Fouka, V. (2020). Political Secularism and Muslim Integration in the West: Assessing the Eﬀects of the French Headscarf Ban. American Political Science Review, 114(3), 707–723.

Abramitzky, R., Boustan, L., & Eriksson, K. (2020a). Do Immigrants Assimilate More Slowly Today Than in the Past? American Economic Review: Insights, 2(1), 125–41.

Abramitzky, R., Boustan, L. P., & Connor, D. (2020b). Leaving the Enclave: Historical Evidence on Immigrant Mobility from the Industrial Removal Oﬃce. NBER Working Paper 27372.

Acemoglu, D., De Feo, G., De Luca, G., & Russo, G. (2022). War, Socialism, and the Rise of Fascism: an Empirical Exploration. The Quarterly Journal of Economics, 137(2), 1233–1296.

Advani, A. & Reich, B. (2015). Melting Pot or Salad Bowl: the Formation of Heterogeneous Communities. IFS Working Papers W15/30.

Aksoy, C. G., Poutvaara, P., & Schikora, F. (2021). First Time Around: Local Conditions and Multi-dimensional Integration of Refugees. ifo Working Paper No. 361.

Alesina, A., Tabellini, G., & Trebbi, F. (2017). Is Europe an Optimal Political Area? Brookings Papers on Economic Activity, 48(1 (Spring)), 169–234.

Alesina, A. & Tabellini, M. (2022). The Political Eﬀects of Immigration: Culture or Economics? Journal of Economic Literature, Forthcoming.

ALLBUS (2021). German General Social Survey – Cumulation 1980-2018. GESIS Data Archive, Cologne. ZA5276 Data ﬁle Version 1.1.0, https://doi.org/10.4232/1.13774.

Angrist, J. (2002). How do Sex Ratios Aﬀect Marriage and Labor Markets? Evidence from America’s Second Generation. The Quarterly Journal of Economics, 117(3), 997–1038.

Autor, D. H., Levy, F., & Murnane, R. J. (2003). The Skill Content of Recent Technological Change: An empirical Exploration. The Quarterly Journal of Economics, 118(4), 1279–1333.

Bahar, D., Ozg¨¨ uzel, C., Hauptmann, A., & Rapoport, H. (2022). Migration and PostConﬂict Reconstruction: The Eﬀect of Returning Refugees on Export Performance in the Former Yugoslavia. Review of Economics and Statistics, Forthcoming.

Baier, A. & Siegert, M. (2018). Die Wohnsituation Geﬂ¨uchteter. BAMF-Kurzanalyse, 02|2018.

Bandiera, O., Mohnen, M., Rasul, I., & Viarengo, M. (2019). Nation-Building Through Compulsory Schooling During the Age of Mass Migration. The Economic Journal, 129(617), 62–109.

Barsbai, T., Rapoport, H., Steinmayr, A., & Trebesch, C. (2017). The Eﬀect of Labor Migration on the Diﬀusion of Democracy: Evidence from a Former Soviet Republic. American Economic Journal: Applied Economics, 9(3), 36–69.

Battisti, M., Giesing, Y., & Laurentsyeva, N. (2019). Can Job Search Assistance Improve the Labour Market Integration of Refugees? Evidence from a Field Experiment. Labour Economics, 61, 101745.

Battisti, M., Peri, G., & Romiti, A. (2021). Dynamic Eﬀects of Co-Ethnic Networks on Immigrants’ Economic Success. The Economic Journal, 132(641), 58–88.

BBSR (2018). Laufende Raumbeobachtung – Raumabgrenzungen, Siedlungsstrukturelle Kreistypen. The Federal Institute for Research on Building, Urban Aﬀairs and Spatial Development (BBSR), https://www.bbsr.bund.de/BBSR/DE/forschung/raumbeobachtung/Raumabgrenzungen/ deutschland/kreise/siedlungsstrukturelle-kreistypen/kreistypen.html?nn=2544954.

Becker, S. O. & Ferrara, A. (2019). Consequences of Forced Migration: A Survey of Recent Findings. Labour Economics, 59, 1–16.

Benner, A. D., Wang, Y., Shen, Y., Boyle, A. E., Polk, R., & Cheng, Y.-P. (2018). Racial/Ethnic Discrimination and Well-Being During Adolescence: A Meta-Analytic Review. American Psychologist, 73(7), 855–883.

Bergolo, M. L., Leites, M., Perez-Truglia, R., & Strehl, M. (2020). What makes a tax evader? NBER Working Paper 28235.

Bertrand, M. & Kamenica, E. (2018). Coming Apart? Cultural Distances in the United States Over Time. NBER Working Paper 24771.

Bialy, N. E., Nicklisch, A., & Voigt, S. (2017). Risk-taking, Trust, and Traumatization of Refugees in Germany – A Field Experiment. Number D18-V1 in Beitr¨age zur Jahrestagung des Vereins f¨ur Socialpolitik 2017: Alternative Geld- und Finanzarchitekturen Session: Experiments - Games III Kiel, Hamburg: ZBW - Deutsche Zentralbibliothek f¨ur Wirtschaftswissenschaften, Leibniz-Informationszentrum Wirtschaft.

Bisin, A. & Tura, G. (2019). Marriage, Fertility, and Cultural Integration in Italy. NBER Working Paper 26303.

Block, J. & Block, J. H. (2006). Nursery School Personality and Political Orientation Two Decades Later. Journal of Research in Personality, 40(5), 734–749.

Boelmann, B., Raute, A., & Schonberg, U. (2021). Wind of Change? Cultural Determinants of Maternal Labor Supply. CEPR Discussion Paper No. DP16149.

Boustan, L. P. (2010). Was Postwar Suburbanization “White Flight”? Evidence from the Black Migration. The Quarterly Journal of Economics, 125(1), 417–443.

Brell, C., Dustmann, C., & Preston, I. (2020). The Labor Market Integration of Refugee Migrants in High-Income Countries. Journal of Economic Perspectives, 34(1), 94–121.

Br¨ucker, H., Rother, N., & Schupp, J. (2016). IAB-BAMF-SOEP-Befragung von Geﬂ¨uchteten: Uberblick¨ und erste Ergebnisse. Number 116. DIW Berlin: Politikberatung kompakt.

Bundesagentur fu¨r Arbeit (2020). Bescha¨ftigtenstatistik. Bundesanzeiger (2016). Bekanntmachungdes Ko¨nigsteiner Schl¨ussels f¨ur das Jahr 2016.

BAnz AT 20.06.2016 B1.

Bundeswahlleiter (2013). Ergebnisse der Bundestagswahl 2013. Bundeswahlleiter (2020). Ergebnisse der Bundestagswahl 2017.

Busch, C., Krueger, D., Ludwig, A., Popova, I., & Iftikhar, Z. (2020). Should Germany Have Built a New Wall? Macroeconomic Lessons from the 2015-18 Refugee Wave. Journal of Monetary Economics, 113, 28–55.

Butler, J. C. (2000). Personality and Emotional Correlates of Right-Wing Authoritarianism. Social Behavior and Personality: an International Journal, 28(1), 1–14.

Cantoni, D., Heizlsperger, L.-J., Yang, D. Y., Yuchtman, N., & Zhang, Y. J. (2022). The Fundamental Determinants of Protest Participation: Evidence from Hong Kong’s Antiauthoritarian Movement. Journal of Public Economics, 211, 104667.

Carney, D. R., Jost, J. T., Gosling, S. D., & Potter, J. (2008). The Secret Lives of Liberals and Conservatives: Personality Proﬁles, Interaction Styles, and the Things They Leave Behind. Political psychology, 29(6), 807–840.

Ceriani, L. & Verme, P. (2018). Risk Preferences and the Decision to Flee Conﬂict. World Bank Policy Research Working Paper 8376.

Cha, S.-H. (2007). Comprehensive Survey on Distance/Similarity Measures Between Probability Density Functions. International Journal of Mathematical Models and Methods in Applied Sciences, 1(4), 300–307.

Clarke, D., Romano, J. P., & Wolf, M. (2020). The Romano–Wolf Multiple-Hypothesis Correction in Stata. The Stata Journal, 20(4), 812–843.

Cogley, T. & Sargent, T. J. (2008). The Market Price of Risk and the Equity Premium:

A Legacy of the Great Depression? Journal of Monetary Economics, 55(3), 454–476. Colella, F., Lalive, R., Sakalli, S. O., & Thoenig, M. (2019). Inference with Arbitrary

Clustering. IZA Discussion Papers(12584). Colussi, T., Isphording, I. E., & Pestel, N. (2021). Minority Salience and Political Extremism. American Economic Journal: Applied Economics, (3), 237–71. Conley, T. G. (1999). GMM Estimation with Cross Sectional Dependence. Journal of Econometrics, 92(1), 1–45.

Dahl, G. B., Felfe, C., Frijters, P., & Rainer, H. (2021). Caught Between Cultures: Unintended Consequences of Improving Opportunity for Immigrant Girls. The Review of Economic Studies, Forthcoming.

David, H. & Dorn, D. (2013). The Growth of Low-Skill Service Jobs and the Polarization of the US Labor Market. American Economic Review, 103(5), 1553–97.

De Chaisemartin, C. & d’Haultfoeuille, X. (2020). Two-way Fixed Eﬀects Estimators

with Heterogeneous Treatment Eﬀects. American Economic Review, 110(9), 2964–96. Dengler, K., Matthes, B., & Paulus, W. (2014). Occupational Tasks in the German

Labour Market. FDZ Methodenreport.

Deole, S. S. & Huang, Y. (2020). How do New Immigration Flows Aﬀect Existing Immigrants? Evidence from the Refugee Crisis in Germany. GLO Discussion Paper 579.

Desmet, K., Ortu˜no-Ort´ın, I., & Wacziarg, R. (2017). Culture, Ethnicity, and Diversity. American Economic Review, 107(9), 2479–2513.

Desmet, K. & Wacziarg, R. (2021). The Cultural Divide. The Economic Journal,

131(637), 2058–2088. Destatis (2021). Federal Statistical Oﬃce, Genesis-Online Database. Devlin, J., Chang, M., Lee, K., & Toutanova, K. (2018). BERT: Pre-Training of Deep

Bidirectional Transformers for Language Understanding. CoRR, abs/1810.04805.

Edin, P.-A., Fredriksson, P., & ˚Aslund, O. (2003). Ethnic Enclaves and the Economic Success of Immigrants—Evidence from a Natural Experiment. The Quarterly Journal of Economics, 118(1), 329–357.

Enke, B. (2020). Moral Values and Voting. Journal of Political Economy, 128(10), 3679–3729.

Eriksson, K. (2020). Ethnic Enclaves and Immigrant Outcomes: Norwegian Immigrants During the Age of Mass Migration. European Review of Economic History, 24(3), 427–446.

Eurostat (2021). Asylum and First Time Asylum Applicants - Annual Aggregated Data (Rounded). Eurostat Data Browser.

Falk, A., Becker, A., Dohmen, T., Enke, B., Huﬀman, D., & Sunde, U. (2018). Global Evidence on Economic Preferences. The Quarterly Journal of Economics, 133(4), 1645–1692.

Falter, J. W. & H¨anisch, D. (1990). Election and Social Data of the Districts and Municipalities of the German Empire from 1920 to 1933. GESIS Data Archive, Cologne. ZA8013 Data ﬁle Version 1.0.0, https://doi.org/10.4232/1.8013.

Fern´andez, R. & Fogli, A. (2009). Culture: An Empirical Investigation of Beliefs, Work, and Fertility. American Economic Journal: Macroeconomics, 1(1), 146–77.

- Fouka, V. (2019). How do Immigrants Respond to Discrimination? The Case of Germans in the US During World War I. American Political Science Review, 113(2), 405–422.
- Fouka, V. (2020). Backlash: The Unintended Eﬀects of Language Prohibition in US Schools After World War I. The Review of Economic Studies, 87(1), 204–239.


Fouka, V., Mazumder, S., & Tabellini, M. (2022). From Immigrants to Americans: Race and Assimilation during the Great Migration. The Review of Economic Studies, 89(2), 811–842.

Frey, U. & Morris, R. G. (1997). Synaptic Tagging and Long-Term Potentiation. Nature, 385(6616), 533–536.

Friedman, M. & Schwartz, A. J. (2008). A Monetary History of the United States, 1867-1960. Princeton University Press.

Fujiwara, T., M¨uller, K., & Schwarz, C. (2021). The Eﬀect of Social Media on Elections: Evidence from the United States. NBER Working Paper 28849.

Gehrsitz, M. & Ungerer, M. (2022). Jobs, Crime and Votes: A Short-run Evaluation of the Refugee Crisis in Germany. Economica, 89(355), 592–626.

Giavazzi, F., Iglhaut, F., Lemoli, G., & Rubera, G. (2020). Terrorist Attacks, Cultural Incidents and the Vote for Radical Parties: Analyzing Text from Twitter. NBER Working Paper 26825.

Giavazzi, F., Petkov, I., & Schiantarelli, F. (2019). Culture: Persistence and Evolution. Journal of Economic Growth, 24(2), 117–154.

Glover, D. (2019). Job Search and Intermediation Under Discrimination: Evidence from Terrorist Attacks in France. Chaire Securisation des Parcours Professionels, Working Paper 2019-02.

Goebel, J., Grabka, M. M., Liebig, S., Kroh, M., Richter, D., Schr¨oder, C., & Schupp, J. (2019). The German Socio-Economic Panel (SOEP). Jahrb¨ucher f¨ur National¨konomie und Statistik, 239(2), 345–360.

Goodman-Bacon, A. (2021). Diﬀerence-in-diﬀerences with Variation in Treatment Timing. Journal of Econometrics, 225(2), 254–277.

Gordon, M. M. (1964). Assimilation in American Life: The Role of Race, Religion, and National Origins. Oxford University Press on Demand.

Graeber, D. & Schikora, F. (2021). Hate is too Great a Burden to Bear: Hate Crimes and the Mental Health of Refugees. CEPA Discussion Paper No. 31.

Guhr, O., Schumann, A.-K., Bahrmann, F., & Bo¨hme, H. J. (2020). Training a BroadCoverage German Sentiment Classiﬁcation Model for Dialog Systems. In Proceedings of The 12th Language Resources and Evaluation Conference (pp. 1627–1632).

Haas, A., Lucht, M., & Schanne, N. (2013). Why to Employ Both Migrants and Natives? A Study on Task-Speciﬁc Substitutability. Journal for Labour Market Research, 46(3), 201–214.

Hangartner, D., Dinas, E., Marbach, M., Matakos, K., & Xefteris, D. (2019). Does Exposure to the Refugee Crisis Make Natives More Hostile? American Political Science Review, 113(2), 442–455.

Hatte, S., Madinier, E., & Zhuravskaya, E. (2021). Reading Twitter in the Newsroom: How Social Media Aﬀects Traditional-Media Reporting of Conﬂicts. Available at SSRN 3845739.

Hilbig, H. & Riaz, S. (2022). Freedom of Movement Restrictions Inhibit the Social Integration of Refugees. The Journal of Politics, Forthcoming.

Jost, J. T. (2006). The End of the End of Ideology. American Psychologist, 61(7), 651–670.

Kam, C. D. (2012). Risk Attitudes and Political Participation. American Journal of Political Science, 56(4), 817–836.

Kanol, E. & Knoesel, J. (2021). Right-Wing Extremist Mobilization in Germany. WZB Berlin Social Science Center, Version 1.0.0, 125–41.

Keita, S. & Tru¨bswetter, P. (2020). IAB-BAMF-SOEP Survey of Refugees linked to administrative data of the IAB. Institute for Employment Research (IAB), FDZDatenreport 15-2020 EN.

K¨uhne, S., Jacobsen, J., & Kroh, M. (2019). Sampling in Times of High Immigration: The Survey Process of the IAB-BAMF-SOEP Survey of Refugees. Survey Methods: Insights from the Field.

Lange, M. (2021). The Legacy of State Socialism on Attitudes Toward Immigration. Journal of Comparative Economics, 49(3), 733–750.

Littvay, L., Weith, P. T., & Dawes, C. T. (2011). Sense of Control and Voting: A Genetically-Driven Relationship. Social Science Quarterly, 92(5), 1236–1252.

Lleras-Muney, A. & Shertzer, A. (2015). Did the Americanization Movement Succeed? An Evaluation of the Eﬀect of English-Only and Compulsory Schooling Laws on Immigrants. American Economic Journal: Economic Policy, 7(3), 258–90.

Marte´n, L., Hainmueller, J., & Hangartner, D. (2019). Ethnic Networks Can Foster the Economic Integration of Refugees. Proceedings of the National Academy of Sciences, 116(33), 16280–16285.

McCrae, R. R. (1996). Social Consequences of Experiential Openness. Psychological Bulletin, 120(3), 323.

McMichael, C. (2002). ‘Everywhere is Allah’s Place’: Islam and the Everyday Life of Somali Women in Melbourne, Australia. Journal of Refugee Studies, 15(2), 171–188.

M¨uller, K. & Schwarz, C. (2020). From Hashtag to Hate Crime: Twitter and AntiMinority Sentiment. Available at SSRN 3149103.

Peri, G. & Sparber, C. (2009). Task Specialization, Immigration, and Wages. American Economic Journal: Applied Economics, 1(3), 135–69.

Rapoport, H., Sardoschau, S., & Silve, A. (2021). Migration and Cultural Change. IZA Discussion Papers(14772).

Richter-Levin, G. & Akirav, I. (2003). Emotional Tagging of Memory Formation—In the Search for Neural Mechanisms. Brain Research Reviews, 43(3), 247–256.

- Romano, J. P. & Wolf, M. (2005a). Exact and Approximate Stepdown Methods for Multiple Hypothesis Testing. Journal of the American Statistical Association, 100(469), 94–108.
- Romano, J. P. & Wolf, M. (2005b). Stepwise Multiple Testing as Formalized Data Snooping. Econometrica, 73(4), 1237–1282.


Romano, J. P. & Wolf, M. (2016). Eﬃcient Computation of Adjusted p-values for Resampling-Based Stepdown Multiple Testing. Statistics & Probability Letters, 113, 38–40.

Saavedra, M. (2021). Kenji or Kenneth? Pearl Harbor and Japanese-American Assimilation. Journal of Economic Behavior & Organization, 185, 602–624.

Schilling, P. & Stillman, S. (2021). The Impact of Natives’ Attitudes Towards Immigrants on Their Integration in the Host Country. IZA Discussion Paper No. 14728.

Sharoﬀ, S. (2006). Open-Source Corpora: Using the Net to Fish for Linguistic Data. International Journal of Corpus Linguistics, 11(4), 435–462.

SOEP (2020). Socio-Economic Panel (SOEP), data for years 1984-2019, version 36. doi: 10.5684/soep.core.v36eu.

Talarico, J. M., LaBar, K. S., & Rubin, D. C. (2004). Emotional Intensity Predicts Autobiographical Memory Experience. Memory & Cognition, 32(7), 1118–1132.

UNHCR (2022). Ukraine Refugee Situation. UNHCR Operational Data Portal. Accessed on 12 August 2022.

Voigtl¨ander, N. & Voth, H.-J. (2012). Persecution Perpetuated: the Medieval Origins of Anti-Semitic Violence in Nazi Germany. The Quarterly Journal of Economics, 127(3), 1339–1392.

V¨ullers, J. & Hellmeier, S. (2022). Does Counter-mobilization Contain Right-wing Populist Movements? Evidence from Germany. European Journal of Political Research, 61(1), 21–45.

Walther, L., Fuchs, L. M., Schupp, J., & von Scheve, C. (2020). Living Conditions and the Mental Health and Well-being of Refugees: Evidence from a Large-scale German Survey. Journal of Immigrant and Minority Health, 22(5), 903–913.

##### Figure 1. Monthly asylum applications in Germany (in thousands)

![image 1](Jaschke 2022 Scared Straight_images/imageFile1.png)

Notes: The graph plots the number of monthly asylum applications in Germany by month. Asylum applicants are adult individuals from outside the EU-28, who may have also applied for asylum in other EU countries. Source: Authors’ calculation from Eurostat (2021).

##### Figure 2. Conditional and unconditional threat map across NUTS-2 regions

![image 2](Jaschke 2022 Scared Straight_images/imageFile2.png)

Notes: The maps plot the unconditional (left) and conditional (right) z-standardized threat index described in the text for each of the 38 NUTS-2 regions. Conditional means partial out Federal State ﬁxed eﬀects.

##### Figure 3. Economic and cultural convergence

![image 3](Jaschke 2022 Scared Straight_images/imageFile3.png)

Notes: The graph shows the evolution of cultural (in blue solid line) and economic (in green dashed line) similarity between refugees and locals since refugee arrival. Economic and cultural similarity are z-standardized.

##### Figure 4. Cultural and economic assimilation by arrival cohorts

![image 4](Jaschke 2022 Scared Straight_images/imageFile4.png)

Notes: The ﬁgure compares cultural similarity (resp. economic assimilation in terms of employment similarity) of refugees from diﬀerent arrival cohorts in the presence of above versus below median threat. Threat is deﬁned as in the main analysis. The ﬁgure plots the coeﬃcients of 12-months bins for months since arrival (MSA) from separate regressions for the below and above median sample in terms of threat. The mean value of cultural similarity is -1.91 (resp. -1.90) for refugees in regions with threat below (resp. above) the median. The mean value of economic assimilation is -0.53 (resp. -0.48) for refugees in regions with threat below (resp. above) the median.

Table1.Descriptivestatistics

AllBelowmedianthreatAbovemedianthreat

MeanStd.dev.MinMaxNMeanStd.dev.MinMaxNMeanStd.dev.MinMaxN

PanelA.Refugees

Gender:female0.380.490112,3340.390.49016,0220.380.48016,312

None0.440.500112,2790.470.50015,9940.420.49016,285

Secondaryschoolleavingcertiﬁcate0.320.470112,2790.310.46015,9940.330.47016,285

MonthssincearrivaltoGermany28.9613.1207212,33429.4213.150726,02228.5113.070726,312

Age34.0110.22186612,33433.7910.2918666,02234.2210.1418666,312

Iraq0.130.330112,3340.150.35016,0220.110.32016,312

Compulsoryschoolleavingcertiﬁcate0.240.430112,2790.220.41015,9940.250.44016,285

Other0.220.410112,3340.220.42016,0220.210.41016,312

Afghanistan0.120.320112,3340.130.33016,0220.110.32016,312

Culturalsimilarityindex-1.910.48-6-112,334-1.910.46-5-16,022-1.900.49-6-16,312

Employmentsimilarity-0.500.39-1012,334-0.530.39-106,022-0.480.38-106,312

Wagegap(basedonsurvey)-838.53957.77-2,32612,6752,201-9181,004-2,32612,6751,124-755.60899.87-2,0768,3481,077

Countryofbirth:Syria0.530.500112,3340.500.50016,0220.560.50016,312

PartnerGermanborn0.140.35012,1710.150.35011,0500.130.34011,121

TimespentwithGermans(1never-6daily)3.721.881612,3023.751.88166,0073.691.88166,295

Mandatoryintegrationcourse0.530.500112,2430.530.50015,9830.540.50016,260

Voluntaryintegrationcourse0.560.500112,1010.550.50015,9350.560.50016,166

Languageskills:(1bad-5good,interviewer)3.011.371512,3343.051.35156,0222.981.39156,312

Worriedaboutxenophobia(1low-3high)1.350.601312,1241.330.58135,9211.370.62136,203

Additionalcharacteristics

Additionaloutcomes

Schoolcertiﬁcate:

Mainvariables

PanelB.Locals

Gender:female0.540.5001253,3680.550.5001129,6720.540.5001123,696

Age42.5313.011866253,36842.1612.851866129,67242.9213.161866123,696

Bachelorsorhigher0.250.4301220,2720.260.4401113,3840.230.4201106,888

Other0.170.3701253,3130.200.4001129,6430.130.3401123,670

Highesteducation:Lowersecondary0.140.3501220,2720.150.3601113,3840.140.3401106,888

Schoolcertiﬁcate:None0.140.3501244,2520.170.3701124,8000.120.3201119,452

Countryofbirth:Germany0.830.3801253,3130.790.4101129,6430.860.3401123,670

Shortcyclenon-tertiary0.610.4901220,2720.590.4901113,3840.630.4801106,888

Compulsoryschoolleavingcertiﬁcate0.010.1101244,2520.010.1101124,8000.010.1101119,452

Secondaryschoolleavingcertiﬁcate0.850.3601244,2520.820.3801124,8000.870.3301119,452

Culturalsimilarityindex-1.380.46-6-118,300-1.380.47-6-19,058-1.380.45-6-19,242

Additionaloutcomes

PanelC.District-levelandNUTS-2-levelvariables

Threatprincipalcomponent(NUTS-2)0.002.04-3612,334-1.550.62-3-16,0221.481.82-166,312

Populationdensity(district,Dec-2012)960.551,114384,46812,3341,0751,098404,4686,022851.631,119383,7856,312

Shareofrefugees(district,Dec-2012)0.750.370212,3340.850.40026,0220.650.30026,312

Unemploymentrate(district,Dec-2012)6.872.9811612,3346.072.621146,0227.633.092166,312

variablesusedascontrolsintheanalysis.Thethreatindexisdeﬁnedattheregionallevel(seeSection3.2).Languageskillsrefertoabilitytoread,write,andspeakin

thethreatindexabove(resp.below)thesamplemedianincolumns6to10(resp.incolumns11to15).PanelCreportssummarystatisticsforthemaindistrict-level

Notes:Thetablereportssummarystatisticsfortherefugees(PanelA)andlocals(PanelB)for:i)thefullsampleincolumns1to5;and,ii)separatelyforregionswith

German.SeeTableA.8fordescriptivesofvariablesnotincludedhere.

##### Table 2. Assimilation and local threat: Main results

(1) (2) (3) (4) (5) (6)

Panel A. Cultural similarity index (mean: -1.905) MSA 0.081∗∗ 0.076∗ 0.094∗∗ 0.113∗∗∗ 0.118∗∗∗ 0.125∗∗∗

(0.040) (0.042) (0.041) (0.041) (0.042) (0.042) MSA × Threat 0.075∗∗

(0.032)

Person-Year observations 12,334 12,334 12,334 12,334 12,334 12,334 Person observations 6,691 6,691 6,691 6,691 6,691 6,691 R2 adjusted 0.344 0.347 0.368 0.374 0.392 0.392

Panel B. Refugees’ relative employment (mean: -0.504) MSA 0.778∗∗∗ 0.757∗∗∗ 0.760∗∗∗ 0.776∗∗∗ 0.771∗∗∗ 0.772∗∗∗

(0.029) (0.042) (0.041) (0.041) (0.042) (0.042) MSA × Threat 0.016

(0.032)

Person-Year observations 12,334 12,334 12,334 12,334 12,334 12,334 Person observations 6,691 6,691 6,691 6,691 6,691 6,691 R2 adjusted 0.155 0.161 0.172 0.181 0.196 0.195

Individual controls Yes Yes Yes Yes Yes Yes Fixed Eﬀects

Federal-State No No Yes No No No NUTS-2 No No No Yes No No District No No No No Yes Yes District controls × survey year No Yes Yes Yes Yes Yes

Notes: The sample consists of 6,691 refugees for a total of 12,334 refugee-year observations. The dependent variable is the cultural similarity index (resp. refugees’ relative employment) in Panel A (resp. Panel B). MSA refers to months since arrival. Threat is the threat index described in the text, and is z-standardized within each model. Positive coeﬃcients indicate a reduction in distance to locals. Coeﬃcients and standard errors are multiplied by 100 for presentation. All regressions include dummies for missing control variables and individual characteristics (gender, age, age squared, kids born before arrival in Germany living in the household, country of origin, marital status and location of partner as well as work experience and education upon arrival). Column 2 adds interaction between year dummies and district controls (unemployment rate, share of refugees, and population density), all measured in December 2012. Columns 3, 4, and 5 add respectively federal state, NUTS-2 region, and district ﬁxed eﬀects to the speciﬁcation of column 2. Column 6 includes the interaction between months since arrival and the standardized threat index. Panel A always controls for dummies for the composition of questions included in the cultural similarity index. Standard errors, in parentheses, are clustered at the person-level. ∗ p < 0.10, ∗∗ p < 0.05, ∗∗∗ p < 0.01.

##### Table 3. Cultural change: “core values”

(1) (2) (3) (4) Women’s rights Importance of Importance of religion Freq. church and relig.

democracy (1 low - 4 very important) events attendance (1 never - 5 daily)

MSA 0.528∗∗∗ 0.189 -0.247 0.392∗∗∗

(0.143) (0.169) (0.153) (0.137) MSA × Threat 0.164 0.477∗∗∗ 0.039 -0.211∗

(0.137) (0.158) (0.145) (0.120)

Person-Year observations 5,925 4,737 4,954 8,004 Person observations 5,925 4,737 4,954 5,127 R2 adjusted 0.079 0.089 0.086 0.176

Individual controls Yes Yes Yes Yes Fixed Eﬀects

District Yes Yes Yes Yes District controls × survey year Yes Yes Yes Yes

Notes: The dependent variables are variables constructed from refugees’ survey that reﬂect agreement of refugees’ for 3 “core” values: women’s rights (column 1), importance of democracy (column 2), importance of religion (column 3), and frequency of church and religious events attendance (column 4). The exact deﬁnition of each variable is reported in Appendix C.2. MSA refers to months since arrival. Threat is the threat index described in the text, and is zstandardized within each model, along with the dependent variable. Coeﬃcients and standard errors are multiplied by 100 for presentation. All regressions include dummies for missing control variables, individual characteristics (gender, age, age squared, kids born before arrival in Germany living in the household, country of origin, marital status and location of partner as well as work experience and education upon arrival), district ﬁxed eﬀects, and the interaction between year dummies and district controls (unemployment rate, share of refugees, and population density), all measured in December 2012. Standard errors, in parentheses, are clustered at the person-level. ∗ p < 0.10, ∗∗ p < 0.05, ∗∗∗ p < 0.01.

- Table4.Assimilationoutcomes:One-sidedvscooperative


(1)(2)(3)(4)(5)(6)(7)(8)

coursecourse5good)(1never-6daily)females)males)incompanynon-routine

integrationintegrationskills(1bad-withGermansborn(amongborn(amongforeignersinteractive

VoluntaryMandatoryLanguageTimespentPartnerGermanPartnerGermanPercentageMaintask

(0.061)(0.056)(0.128)(0.203)(0.216)(0.144)(12.624)(0.080)

∗∗∗∗∗∗∗∗∗∗∗∗∗∗MSA0.5070.6193.2962.2910.3800.27810.9850.080

(0.042)(0.040)(0.100)(0.157)(0.112)(0.074)(10.471)(0.066)

∗∗∗∗×MSAThreat0.0900.0210.0480.0410.075-0.07920.197-0.110

R2adjusted0.1170.2110.2990.1170.4980.4780.1360.070

Personobservations6,6056,6656,6916,6834407348551,516

Person-Yearobservations12,10112,24312,33412,3027731,3981,1432,058

Dep.var.mean0.5560.5343.0123.7210.1730.12133.3210.102

IndividualcontrolsYesYesYesYesYesYesYesYes

Notes:Thedependentvariableisi)attendancetonon-BAMFintegrationcourses(column1);ii)attendancetoBAMFintegrationcourses(column2);iii)theGerman

beforearrivalinGermanylivinginthehousehold,countryoforigin,maritalstatusandlocationofpartneraswellasworkexperienceandeducationuponarrival),district

leveloftheintervieweeassessedbytheinterviewer(column3);iv)theself-reportedtimespentwithGermans(column4);v)adummyforhavingaGerman-bornpartner

(column8).MSAreferstomonthssincearrival.Threatisthethreatindexdescribedinthetext,andisz-standardizedwithineachmodel.Coeﬃcientsandstandard

ﬁxedeﬀects,andtheinteractionofyeardummiesanddistrictcontrols(unemploymentrate,shareofrefugees,andpopulationdensity),allmeasuredinDecember2012.

errorsaremultipliedby100forpresentation.Allregressionsincludedummiesformissingcontrolvariables,individualcharacteristics(gender,age,agesquared,kidsborn

whoareforeign-bornintherefugee’scompany(column7);and,havingoccupationswhichrequireahigherfrequencyofinteractionswithbothcoworkersandconsumers

forfemalesandmales,obtainedfromtheself-declarationofthepartnerinthesurvey(columns5and6);vi)thepercentageofnon-Germancitizensamongemployees

×DistrictcontrolssurveyyearYesYesYesYesYesYesYesYes

DistrictYesYesYesYesYesYesYesYes

∗∗∗∗∗∗Standarderrors,inparentheses,areclusteredattheperson-level.p<0.10,p<0.05,p<0.01.

FixedEﬀects

- Table5.Heterogeneouseﬀects


(1)(2)(3)(4)(5)(6)(7)(8)(9)(10)

GenderAgeChildinhouseholdEducationabroadNetworksize

FemaleMale18-30>30YesNoNon-certiﬁedCertiﬁedAboveBelow

∗∗∗∗∗∗∗∗∗∗∗MSA0.1440.0960.1230.1050.0870.1490.0590.1060.0610.194

(0.064)(0.058)(0.067)(0.056)(0.056)(0.070)(0.065)(0.058)(0.056)(0.065)

∗∗∗∗∗∗∗∗∗×0.0320.0760.0740.0940.0460.0910.054-0.0460.149MSAThreat0.126

(0.053)(0.040)(0.048)(0.043)(0.044)(0.050)(0.051)(0.041)(0.040)(0.051)

Dep.var.mean-1.945-1.880-1.885-1.920-1.929-1.876-1.943-1.875-1.911-1.898

Personobservations2,6634,0283,1073,8304,0152,8883,0263,6363,6123,078

R2adjusted0.3960.3890.3780.4080.3910.3910.4150.3760.3960.402

Person-Yearobservations4,7197,6155,1757,1597,0745,0075,4496,8306,5375,796

IndividualcontrolsYesYesYesYesYesYesYesYesYesYes

Notes:Thedependentvariableistheculturalassimilationindex.Eachcolumnpresentstheregressiononadiﬀerentsubsample.Thesampleisrestrictedtorefugee

rate,shareofrefugees,andpopulationdensity),allmeasuredinDecember2012,anddummiesforthecompositionofquestionsincludedintheculturalsimilarityindex.

locationofpartneraswellasworkexperienceandeducationuponarrival),districtﬁxedeﬀects,theinteractionofyeardummiesanddistrictcontrols(unemployment

iv)withandwithoutacertiﬁededucationdegree(columns7and8);v)aboveorbelowthemedianoftheshareofindividualsfromthesamecountryoforiginofthe

respondent(columns9and10).MSAreferstomonthssincearrival.Threatisthethreatindexdescribedinthetext,andisz-standardizedwithineachmodel.Positive

controlvariables,individualcharacteristics(gender,age,agesquared,kidsbornbeforearrivalinGermanylivinginthehousehold,countryoforigin,maritalstatusand

respondentsthatare:i)femaleandmale(columns1and2);ii)belowandabovetheageof30(columns3and4);iii)withandwithoutchildren(columns5and6);and,

coeﬃcientsindicateareductionindistancetolocals.Coeﬃcientsandstandarderrorsaremultipliedby100forpresentation.Allregressionsincludedummiesformissing

×DistrictcontrolssurveyyearYesYesYesYesYesYesYesYesYesYes

DistrictYesYesYesYesYesYesYesYesYesYes

∗∗∗∗∗∗Standarderrors,inparentheses,areclusteredattheperson-level.p<0.10,p<0.05,p<0.01.

FixedEﬀects

Table6.Group-speciﬁcculturalconvergence

(1)(2)(3)(4)(5)(6)

GenderAgeEmploymentoflocals

OwngroupOthergroupOwngroupOthergroupYesNo

∗∗∗∗∗∗∗∗∗∗∗∗∗∗∗∗∗∗MSA0.1110.1380.1190.1290.1300.109

(0.043)(0.044)(0.044)(0.042)(0.043)(0.040)

(0.033)(0.032)(0.034)(0.032)(0.033)(0.030)

∗∗∗∗∗∗∗∗∗∗∗×0.0740.0820.0720.0900.041MSAThreat0.076

Person-Yearobservations12,33412,33412,33412,33412,33412,334

Dep.var.mean-1.900-1.897-1.895-1.906-1.895-1.922

R2adjusted0.3760.3950.3660.3940.3790.421

Personobservations6,6916,6916,6916,6916,6916,691

IndividualcontrolsYesYesYesYesYesYes

allmeasuredinDecember2012,anddummiesforthecompositionofquestionsincludedintheculturalsimilarityindex.Standarderrors,inparentheses,areclusteredat

refugeeswithinandoutsideeachspeciﬁcgroup.Columns1and2(resp.3and4)deﬁneculturaldistanceforownandothergender(resp.agegroup).Agegroupsare

ofthesame(resp.diﬀerent)agegroup.Columns5and6considerculturalsimilaritybetweeneachrefugeeandemployed&non-employedlocals,respectively.MSArefers

tomonthssincearrival.Threatisthethreatindexdescribedinthetext,andisz-standardizedwithineachmodel.Positivecoeﬃcientsindicateareductionindistance

(gender,age,agesquared,kidsbornbeforearrivalinGermanylivinginthehousehold,countryoforigin,maritalstatusandlocationofpartneraswellasworkexperience

deﬁnedas10-yearwindows.Columns1and2measuredistancetolocalsofthesameandoppositegender,respectively.Column3(resp.4)measuresthedistancetolocals

Notes:Thesampleconsistsof6,691refugeesforatotalof12,334refugee-yearobservations.Thedependentvariableistheculturalsimilarityindexbetweenlocalsand

andeducationuponarrival),districtﬁxedeﬀects,theinteractionofyeardummiesanddistrictcontrols(unemploymentrate,shareofrefugees,andpopulationdensity),

tolocals.Coeﬃcientsandstandarderrorsaremultipliedby100forpresentation.Allregressionsincludedummiesformissingcontrolvariables,individualcharacteristics

×DistrictcontrolssurveyyearYesYesYesYesYesYes

DistrictYesYesYesYesYesYes

∗∗∗∗∗∗theperson-level.p<0.10,p<0.05,p<0.01.

FixedEﬀects

##### Table 7. Locals’ response to refugees: Attitudes towards refugees

(1) (2) (3) (4) (5) Impact of refugees on Refugee risk or chance

Economy Cultural life Germany as a Short-run Long-run (1 bad - (1 undermine place to live (1 (1 risk - (1 risk 11 good) - 11 enrich) worse - 11 better) 11 chance) 11 chance)

Refugee share 2.308 -4.330 -4.561 0.823 5.156

(5.070) (5.062) (4.569) (4.702) (5.114) Refugee share × Threat -13.223∗∗∗ -8.023∗∗∗ -11.812∗∗∗ -11.172∗∗∗ -7.499∗∗ (2.933) (2.974) (2.774) (2.823) (3.063)

Person-Year observations 39,287 39,287 39,287 39,287 39,287 Person observations 25,009 25,009 25,009 25,009 25,009 R2 adjusted 0.114 0.128 0.114 0.059 0.140 Dep. var. mean 5.571 5.580 5.081 3.922 5.403

Individual controls Yes Yes Yes Yes Yes Fixed Eﬀects

District Yes Yes Yes Yes Yes District controls × survey year Yes Yes Yes Yes Yes

Notes: The sample consists of 25,009 locals for a total of 39,287 person-year observations for years 2016 and 2018 where all 5 questions used as dependent variables were asked. The dependent variable is locals’ opinion about: i) the impact of refugees on: the economy, cultural life and Germany as a place to live (columns 1 to 3); and, ii) refugees representing a risk in the short and in the long run (columns 4 and 5). Refugee share, in percent, is the refugee share in the district population, measured on December 31st of the year prior to the interview. Threat is the threat index described in the text, and is z-standardized. Positive coeﬃcients indicate a more positive view of refugees. Coeﬃcients and standard errors are multiplied by 100 for presentation. All regressions include dummies for missing control variables, individual characteristics (gender, age, age squared, highest education among 4 categories, and migration background: none, indirect, 5 years ago or less, 6-10 years, more than 10 years), district ﬁxed eﬀects, and the interaction of year dummies and district controls (unemployment rate, share of refugees, and population density), all measured in December 2012. Standard errors, in parentheses, are clustered at the person-level. ∗ p < 0.10, ∗∗ p < 0.05, ∗∗∗ p < 0.01.


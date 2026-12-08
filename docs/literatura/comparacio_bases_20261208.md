# How the literature built, verified and shared its founder / founder-CEO variable

Research notes for the thesis support document. Prepared 8/12/2026. Research only; nothing in the repository was changed.

## 0. Method and legend

- I read the data section and the appendix of every paper for which a full text could be opened without login, paywall or anti-bot bypass. PDFs were converted with `pdftotext` and searched for: `hand-collect`, `manually`, `inter-coder`, `reliab`, `cross-check`, `validat`, `error rate`, `misclassif`, `data availability`, `replication`, `upon request`, `online/internet appendix`, `supplementary`. "Not reported" below means: data section and appendix read, and none of those terms found in the whole text.
- For AAF, Fahlenbrach, Villalonga-Amit, Sraer-Thesmar, Barontini-Caprio, Andres (WP) and Goergen et al. (WP) I used the copies already downloaded on 24/11/2026 (see `docs/literatura/fundador_20261124.md`); on 8/12/2026 I re-requested each URL and the byte size matched the cached file.
- Quotes are literal (only typographic ligatures normalised). Pages are those of the version stated.
- Blocked today (403 / anti-bot / DNS): ScienceDirect, Wiley Online Library, SSRN, CORE, ResearchGate, academia.edu, NBER PDF (504), web.archive.org (connection reset), gredos.usal.es (Anubis challenge), eeassoc.org/journal, banque-france.fr, economics.harvard.edu, part of academic.oup.com.

| Mark | Meaning |
|---|---|
| `verificat` | Read by me in the source at the URL given |
| `verificat (secundària)` | Read by me, but in a secondary source that quotes or describes the original; the secondary URL is given |
| `no verificat` | Could not be read; reason stated. Nothing is filled from memory |

---

## 1. European samples

### 1.1 Sraer & Thesmar (2007), JEEA 5(4):709-751 — France

Version read: published. URL: https://typeset.io/pdf/performance-and-behavior-of-family-firms-evidence-from-the-15sdh9qxjq.pdf

1. **Sample.** French listed non-financial, non-real-estate firms, 1994-2000. "There are 2,973 observations in our panel (some 420 firms each year), for which we were able to retrieve the firm's family status" (p. 714). Table 1 (p. 714): 864 widely held, **922 founder-managed**, 721 heir-managed, 466 professionally managed observations. Family status tracked for 595 of 731 firms (p. 744). `verificat`
2. **Identification.** Appendix A.2 (p. 743): "Taking all firms listed on the stock exchange in 1999, we begin by determining whether these firms are 'family firms' or not. To do so, we look at the firm's shareholders. When we find that the founder or the founder's family was a blockholder of the company, we label the firm as 'family firm'." Sources (p. 743): "In addition to the basic DAFSA files, the information on the company's history and the identity of the owner are collected from three main sources. First, we directly look into the annual company reports obtained mainly through the Internet. […] we use the information collected since 1997 by the Conseil des Marchés Financiers (CMF). […] Last, we complemented these two sources of information with the use of various French business newspaper web sites (L'Expansion, Le Nouvel Economiste)." Founder-CEO category (p. 743): "A firm is said to be 'founder-controlled' when the founder of the firm still holds the family block and is CEO." `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported. Classification was made once for 1999 and then traced through CEO changes (p. 744): "We then track back any family status changes between 1994 and 1999 by looking at CEO changes in the period. We find 161 such CEO changes and try, for every one of them, to determine whether the nature of the family status is affected: Only 52 of them actually turn out to correspond to such transitions."
   - Double coding, inter-coder reliability, error rate: not reported.
   - Coverage is reported (a form of attrition disclosure): "Out of a total sample […] of 731 non-financial/non–real estate firms, we are able to track the family status for 595 firms" (p. 744).
   - Co-founders (p. 743): "we deal with the problem of multiple founders by considering that it is sufficient that one of the family is still present among the shareholders".
   - Non-founders counted as founders (p. 743): "we stumbled upon raiders […] (for instance François Pinault, or Vincent Bolloré). We label these firms as family firms (and more precisely as 'founder-controlled')—even though they did not create, per se, the companies in question."
   - Mergers, spin-offs, holdings, ambiguous cases: not reported. `verificat`
4. **Data public?** No data statement in the paper (only "available from the authors" for some untabulated regressions, notes 15 and 17). D. Thesmar's publications page lists this paper with no replication link, while his later papers carry "Replication package" links (https://sites.google.com/site/dthesmar/academic-publications). Harvard Dataverse and Zenodo title search: 0 results. JEEA Zenodo community (181 records; oldest listed is from 2024): nothing for this paper. D. Sraer's Google Site redirected to a login page. Result: **not found**. `verificat` (for the places searched)
5. **Journal policy.** See section 4 (JEEA): policy "introduced in June 2009", so it did not apply in 2007.

### 1.2 Barontini & Caprio (2006), European Financial Management 12(5):689-723 — continental Europe

Version read: published. URL: https://www.iris.sssup.it/retrieve/dd9e0b31-bd39-709e-e053-3705fe0a83fd/%5b689-723%5deufm_004.pdf

1. **Sample.** 675 listed corporations with assets over €300 million in 11 countries (Belgium, Denmark, Finland, France, Germany, Italy, Netherlands, Norway, Spain, Sweden, Switzerland), 1999-2001 ("The 675 corporations in 1999 decrease to 640 in 2000 and 606 in 2001", section 2.A). Table 3 Panel C (p. 699): founder-controlled corporations n = 92, of which **Founder CEO 46**; descendant-controlled n = 203. `verificat`
2. **Identification.** Ownership sources (p. 692; the repository note `fundador_20261124.md` gives p. 693, which is the page of Table 1): "we work on (1) official registers held by stock market authorities, and (2) information disclosed by the corporations, either in the 'investor relation' section of their websites, or in their annual reports. […] Other reliable sources of information were considered (3) Worldscope, Extel and Osiris, (4) information contained in the various national annual directories of listed companies published privately, (5) information contained in the financial press, that we obtain both through Lexis-Nexis and web-search engines. For sources 3–5 we considered the information valid if confirmed by two different sources. In Appendix A we make a list of sources used by country." Founder vs descendant (p. 694): "To obtain the latter variable we have to perform a particularly careful scrutiny of the documentation supplied by family companies on their websites, and of information available through the press." `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported. Appendix A (p. 721) lists sources **by country** only (e.g. "France AMF (www.amf-france.org), Euronext"; "Germany Wer gehoert zu wem (Commerzbank), Onvista"; "Spain CNMV (www.cnmv.es)"; "For all countries: Worldscope and Extel […]; Osiris […]; corporations' websites; news searched on Lexis-Nexis and the world wide web (Google search engine)").
   - Reliability: a two-source rule for databases, directories and press (quoted above). No double coding or error rate.
   - Unresolved cases are counted (note 9, p. 700): "for a further 17 we were not able to conclude whether the corporation is still run by the founder or by his descendants."
   - Holding chains and non-founders (note 8, p. 700): "we consider a corporation founder-controlled also when it is controlled by another corporation that, in its turn, is controlled by its own founder. Finally, we consider founder-controlled a corporation controlled by an individual that did not found it, but took control of it without being a descendant of the previous controlling family (an illustrious example is that of Mr. Arnault […])."
   - Mergers, spin-offs, co-founders: not reported. `verificat`
4. **Data public?** No statement in the paper. Dataverse / Zenodo title search: 0 results. **Not found.** `verificat` (places searched)
5. **Journal policy.** EFM (Wiley): `no verificat` (author-guidelines page returned 403). See section 4.

### 1.3 Andres (2008), Journal of Corporate Finance 14(4):431-445 — Germany

Version read: **working paper**, November 2007 ("Family Ownership as the Optimal Organizational Structure?"). URL: https://igier.unibocconi.eu/sites/default/files/media/attach/Andres_060208.pdf. The published wording may differ.

1. **Sample.** "all companies listed on the official market (Amtlicher Handel) on the Frankfurt Stock Exchange on December, 31 1998"; banks and insurers dropped; "final sample of 275 firms and 1,701 firm-year observations" with data until end of 2004 (p. 6). Table 1: 103 family firms in 1998, of which **39 at the founder generation**. Founder-CEO firm-years: not stated as a count. `verificat` (WP)
2. **Identification.** (p. 6) "data on the composition of executive boards (Vorstand), and supervisory boards (Aufsichtsrat), as well as detailed information on the shareholder structure, were manually collected from Hoppenstedt yearbooks. […] Names of the board members were gathered for every other year, shareholdings on a yearly basis." Categories (p. 8): "'founder-controlled' if the founder still acts as the company's CEO". `verificat` (WP)
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported.
   - Reliability rule, for family affiliation of board members (p. 6): "the family affiliation had to be confirmed by at least two publicly available sources (e.g. newspapers) or one official company publication (annual statement, ad hoc announcement, anniversary publication…)." No double coding or error rate.
   - Note the sampling: board names "for every other year", not every year.
   - Predecessors (p. 7): "a person is considered the founder if he or she founded the sample company or the predecessor company (in case of a change in the legal form and/or the company's name)."
   - Founders who joined later (p. 7): "when a person acquires a majority stake in a company and runs the company as CEO, he/she is treated as a founder if he/she changes the company's operational business significantly."
   - Acquisitions (p. 7): "a family business is taken over - it is no longer treated as a family firm".
   - Co-founders (p. 7-8): "if a firm was founded by more than one person, they are together treated as one family." `verificat` (WP)
4. **Data public?** No statement in the WP; the acknowledgement thanks "Hoppenstedt Financial Information GmbH" for its contribution to data collection. Dataverse / Zenodo title search: 0. **Not found.** `verificat` (places searched)
5. **Journal policy.** JCF (Elsevier): journal-specific policy `no verificat`. See section 4.

### 1.4 Maury (2006), Journal of Corporate Finance 12(2):321-341 — Western Europe

Version read: **none of the article**. ScienceDirect 403, SSRN 403, CORE 403; RePEc has no abstract and no other version. I read only the summary chapter of the author's doctoral thesis (Hanken, 2004), where this paper is Essay 1: https://helda.helsinki.fi/server/api/core/bitstreams/de122aa3-fec8-4214-8f75-994154d1f2bf/content

1. **Sample.** Thesis summary (p. 15): "Using a sample of 1452 publicly traded Western European listed firms, I present cross-sectional evidence". `verificat` for the thesis version only. The published article is reported by others as 1,672 firms in 13 countries: "Maury (2006) studied a sample of 1672 non-financial Western-European firms" (S. de Vries, Erasmus thesis, https://thesis.eur.nl/pub/42856/Vries-S.-de-409798.pdf). `verificat (secundària)`
2. **Identification.** `no verificat` (article not read). Two secondary descriptions: (a) Pindado, Requejo & de la Torre (EFMA 2009 WP, p. 10): Maury uses "the 10 percent cut-off point, which he uses to identify family firms"; (b) Barontini & Caprio (2006, p. 690) state, with Maury cited as the only similar paper: "To our knowledge, our paper is the first one to document the consequences of family control at the founder and descendants stage across continental Europe." This suggests Maury has no founder / founder-CEO variable, but I could not confirm it in the article. `verificat (secundària)`
3. **Audit trail / reliability / edge cases.** `no verificat`.
4. **Data public?** Dataverse / Zenodo title search: 0. Article page not readable. **Not found.**
5. **Journal policy.** JCF: `no verificat`.

### 1.5 Franks, Mayer, Volpin & Wagner (2012), RFS 25(6):1675-1712 — France, Germany, Italy, UK

Version read: City Research Online copy ("unspecified version […] may differ from the final published version"). URL: https://openaccess.city.ac.uk/3277/1/The%20Life%20Cycle%20of%20Family%20Firms.pdf

1. **Sample.** Three samples: TOP 4,000 (largest 1,000 firms in each of four countries, private and listed, 1996 and 2006); LISTED FAMILY: "827 listed family-controlled firms in France, Germany, Italy, and the United Kingdom in December 1996" (Table 5); ALL FIRM (Amadeus, 27 countries, cross-section 2006). **There is no founder-CEO variable.** Table 5 Panel A reports "Founding family still in control (%)" 69.7, "CEO is a family member (%)" 74.1 and "2nd or higher generation in control (%)" 59.5. `verificat`
2. **Identification.** Family control = "control of at least 25% of voting rights, where this stake is held directly or via a control chain whose links all exceed the 25% threshold" (section 2.1). "We have devoted considerable efforts in order to ensure the accuracy of our data and manually trace ultimate owners for all 4,000 firms. To do this, we combine shareholding links reported in Amadeus with a large number of alternate sources, including Wer gehoert zu Wem for Germany, the London Share Price Data Base for the United Kingdom, Consob for Italy, and DAFSA for France." Founding vs non-founding family (section 3.4): "whether the controlling family directly descends from the firm's founder (founding family) or has acquired the business from the founding family (nonfounding family)". How the founder was established is not described in the main text. `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not in the paper. "We describe how we build this ownership data in detail in the Data Appendix", with note 6: "The Data Appendix is available on the authors' webpages."
   - Validation by comparison with Faccio & Lang (2002): "we classify only 827 companies as unequivocally family controlled out of a total of 1,359 companies identified as family controlled in the original FL (2002) sample" (section 2.2). This is the only quantified re-check of an earlier hand-collected dataset that I found in the papers read.
   - Admitted limit of the algorithmic sample (section 2.3): "we rely on algorithms in order to classify firms into ownership categories and cannot manually verify the quality of the data, as we could for the other samples, because of the large number of observations."
   - Missing cases are counted: "Unknown status" 18 firms (Table 5 Panel B).
   - Double coding / error rate: not reported. `verificat`
4. **Data public?** The Data Appendix: not found. P. Volpin's page lists the paper without any appendix or data link (https://sites.google.com/site/paolovolpin/); H. Wagner's Google Site redirected to a login page; the OUP article page shows only a generic "Supplementary Data" menu label and I could not see any file. Dataverse (incl. title search) and Zenodo: 0. **Not found.** `verificat` (places searched)
5. **Journal policy.** RFS in 2012: sharing was voluntary. See section 4.

### 1.6 Bennedsen, Nielsen, Pérez-González & Wolfenzon (2007), QJE 122(2):647-691 — Denmark

Version read: **working paper**, September 2005 (CBS WP 21/2005). URL: https://research-api.cbs.dk/ws/files/59002117/wp21_2005.pdf. The NBER PDF (w12356) returned 504. The QJE abstract was read on the OUP page.

1. **Sample.** WP: "We constructed a dataset with 9,511 successions in limited liability (publicly and privately held) firms in Denmark between 1994 and 2002"; "family successions occur in 2,980 out of 9,511 CEO successions" (31.3 %). The published article's count may differ: `no verificat`. **No founder / founder-CEO variable**; the object is family vs unrelated succession. `verificat` (WP)
2. **Identification.** Administrative registers, not hand-collection from documents: "Financial and management information are from Købmandsstandens Oplysningsbureau (KOB) […] based primarily on the annual reports that all limited liability firms are required to file with the Danish Ministry of Economic and Business Affairs"; "Individual and family data about departing and incoming CEOs are from the Danish Civil Registration System (CPR). […] We use these data to construct CEOs' family trees and to identify whether departing and incoming CEOs are related by blood or marriage"; names matched to CPR numbers with "a database from the Danish Commerce and Companies Agency" (section II.A). `verificat` (WP)
3. **Audit trail / reliability / edge cases.** A match rate is reported (note 6): "We match around 90 percent of all managers involved in successions." Note 5 explains how false matches are limited (names compared within the firm, not the population). No error-rate estimate. `verificat` (WP)
4. **Data public?** Based on confidential register data (CPR numbers). Dataverse title search: 0. OUP page: generic "Supplementary Data" label only. **Not found.**
5. **Journal policy.** QJE had no data policy in 2007 (adopted 2016). See section 4.

### 1.7 Cucculelli & Micucci (2008), Journal of Corporate Finance 14(1):17-31 — Italy

Version read: **working paper**, Banca d'Italia Temi di discussione no. 680 (2008). URL: https://www.bancaditalia.it/pubblicazioni/temi-discussione/2008/2008-0680/en_tema_680.pdf

1. **Sample.** Private manufacturing firms in four Italian regions. "The initial sample size for the survey consisted of 7,500 companies […]. A telephone survey of all these companies, conducted in the period March-July 2005, collected 3,548 answered questionnaires." "Founder-managed companies make up 64.6% of the total sample". Succession sample: "229 firms (177 heir-managed companies […] and 52 unrelated-managed firms)" (section 2.1). `verificat` (WP)
2. **Identification.** Self-report by the firm: "publicly available data sources do not usually report the major factors affecting the succession, such as the firm's start-up date, the year of the founder's exit […]. Most data can only be gathered by direct interviews. For this reason, a dataset has been constructed by matching two complementary sources: a cross-sectional survey dataset collected directly from the companies using questionnaire-based phone interviews, and a dataset from Cerved consisting of company accounts." "After asking for the company's start-up year, and the details of the person currently managing the company, the questions took two different directions. If the founder was still managing the company […]" (section 2.1). `verificat` (WP)
3. **Audit trail / reliability / edge cases.** Response rate is implied (3,548 of 7,500). No documentary source per firm, no validation of the answers against documents, no treatment of co-founders or mergers reported. `verificat` (WP)
4. **Data public?** Dataverse / Zenodo title search: 0. **Not found.**
5. **Journal policy.** JCF: `no verificat`.

### 1.8 Pindado, Requejo & de la Torre (2011 JCF 17(5):1389-1409; 2014 J. Empirical Finance 27:58-74) — Western Europe / Euro zone

Version read: **neither published article**. The repository copy of the 2011 paper (http://hdl.handle.net/10366/149745, Gredos) is behind an anti-bot challenge; the 2014 paper is on ScienceDirect (403). I read two working papers by the same three authors on the same data design: EFMA 2009 "Do family firms outperform non-family ones? A panel data analysis of Western European corporations" (https://www.efmaefm.org/0EFMAMEETINGS/EFMA%20ANNUAL%20MEETINGS/2009-Milan/papers/351.pdf) and Documento de Trabajo 02/08 (https://diarium.usal.es/irequejo/files/2014/03/2008-NTDE-Does-family-ownership-impact-positively-on-firm-value.pdf). Whether the published articles keep the same wording is `no verificat`.

1. **Sample (EFMA 2009 WP).** "an unbalanced panel comprising 834 companies (4,729 observations) for which the information is available for at least four consecutive years between 2000 and 2006"; nine countries (UK, France, Greece, Netherlands, Spain, Germany, Switzerland, Finland, Sweden) (section 3.1). `verificat` (WP)
2. **Identification.** No document-based founder variable. Family firms from a commercial database plus a surname match (section 3.2): "using the information provided by AMADEUS database we identify the firms in which the largest shareholder is 'an individual or a family'. […] when according to AMADEUS the largest owner is just an individual, we investigate whether there is another individual with the same family name either in the board of directors or with a stake in the company". Founder influence is **proxied by firm age** (note 4): "we consider that the founder influence is still present in family firms which are less than 30 years old, and classify these family businesses as being controlled by the first generation. Family firms with more than 30 years of existence are considered to have experienced the transition to the next generation". `verificat` (WP)
3. **Audit trail / reliability / edge cases.** Not reported. The definition deliberately excludes lone founders: "we avoid the risk of classifying as family-controlled companies which are owned and run by an entrepreneur (i.e., those named as 'lone founder businesses' by Miller, Le Breton-Miller, Lester and Cannella, 2007)". `verificat` (WP)
4. **Data public?** AMADEUS is proprietary. Dataverse / Zenodo title search: 0. **Not found.**
5. **Journal policy.** JCF and J. Empirical Finance: `no verificat`.

### 1.9 Crespí & Pascual (2009) and Stein & Gallego (2012) — Spain

Not founder papers. As recorded in `docs/literatura/ceo_20261124.md` (lines 32-41, 111, 134-135), both identify the **primer ejecutivo** (CEO), not the founder: Crespí Cladera & Pascual Fuster (2009, *Estabilidad Financiera* 16, Banco de España) follow the issuer's self-declaration in the IAGC; Stein & Gallego (2012, IESE WP-1053) follow delegated powers in the IAGC and fix the reference date ("tomando como base al máximo ejecutivo a 31 de diciembre de 2006"). I did not re-open them today. They are relevant to the CEO half of the thesis database (document-based, fixed reference date), not to the founder variable.

---

## 2. US benchmarks

### 2.1 Anderson & Reeb (2003), Journal of Finance 58(3):1301-1328

Version read: **none**. Wiley 403; ResearchGate, CORE and SSRN blocked; the pre-publication PDF on afajof.org returned 503 and its Wayback copy failed (connection reset). Semantic Scholar lists the paper as closed access.

1. **Sample.** MIT Sloan Management Review summary (https://sloanreview.mit.edu/article/governance-the-advantages-of-family-ownership): "The authors combed through proxy statements from 1992 to 1999 for 403 nonbank, nonutility members of the S&P 500"; "Their search revealed 141 family firms, representing 35% of the sample". `verificat (secundària)`. Founder-CEO counts: `no verificat`.
2. **Identification.** Only as described by others. Villalonga & Amit (2006, p. 389-390): family firms "following Anderson and Reeb (2003), as those in which the founder or a member of the family by either blood or marriage is an officer, a director, or the owner of at least 5% of the firm's equity". Sraer & Thesmar (2007, note 7, p. 714): in Anderson and Reeb's classification "a successful raider would not count as a founder". `verificat (secundària)`. The literal sentences of the JF data section: `no verificat`.
3. **Audit trail / reliability / edge cases.** `no verificat`.
4. **Data public?** Dataverse / Zenodo title search: 0. An address I tried for R. Anderson's data page (http://www.ronandersonprofessionalpage.net/data-sets.html) did not resolve (DNS); this is an unverified lead, not a finding. davidreeb.net returned 404. **Not found.**
5. **Journal policy.** JF had no code or data policy in 2003 (code policy adopted September 2016). See section 4.

### 2.2 Villalonga & Amit (2006), JFE 80(2):385-417

Version read: published ("article in press" file with final pagination). URL: https://pages.stern.nyu.edu/~bvillalo/VillalongaAmit_JFE2006.pdf

1. **Sample.** "a panel of 52,787 shareholder-firm-year observations, representing 2,808 firm-years from 508 firms listed on the Fortune 500 during the period 1994–2000" (p. 388). Family firm-years 1,041; **founder-CEO firm-years 215** (Table 6, Panel A). `verificat`
2. **Identification.** Table 1 (p. 390): "Founder: Individual responsible for the firm's early growth and development. Founders have to be identified as such in at least two public data sources and have no other source mention a different person as the founder. Sources: Proxies and other SEC documents, Hoover's, corporate websites, and web searches about company histories and family relationships". Phase I sources (p. 389): "(1) Proxy statements […]; (2) Spectrum data on institutional holdings; (3) Hoover's, corporate websites, and web searches about company histories and family relationships; and, (4) various Securities and Exchange Commission (SEC) filings". `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported (sources are listed for the variable, not per firm).
   - Reliability rule (p. 392): "To reduce arbitrariness, we only consider as founders those individuals who are identified as such in at least two public data sources, and no other data source that we are aware of mentions a different person as the founder." This is the strictest verification rule among the papers read. No double coding or error rate is reported; the acknowledgement thanks four people "for their tireless contributions to the data collection effort".
   - Predecessors, co-founders, mergers (p. 389-391): "the founder may have founded either our sample firm or a predecessor firm"; "when there is more than one founder, either because there were two or more cofounders of the firm or because our sample firm is the outcome of a merger of family firms, we consider as the founding family the one with the largest voting stake."
   - Founders who joined later / transformers (p. 392): "the person who is generally recognized as a firm's founder is the one responsible for the firm's early growth and development […], yet this need not be the same individual who started and incorporated the company".
   - Systematic exclusions (p. 392): executives who became the largest shareholder "through the accumulation of stock-based compensation, through a spin-off, or through a management or leveraged buyout (with the exception of Cardinal Health […])", fund families, and "general partners in venture capital funds or leveraged buyout funds".
   - Data difficulty acknowledged (p. 414): "this sector has received relatively little attention, partly because of the difficulty in obtaining reliable data on these firms." `verificat`
4. **Data public?** B. Villalonga's NYU page links only the paper PDFs, no data (https://pages.stern.nyu.edu/~bvillalo/). Dataverse / Zenodo title search: 0. **Not found.** `verificat` (places searched)
5. **Journal policy.** JFE did not require data or code in 2006. See section 4.

### 2.3 Fahlenbrach (2009), JFQA 44(2):439-466

Version read: published. URL: https://gwern.net/doc/economics/2009-fahlenbrach.pdf

1. **Sample.** IRRC firms, 1992-2002: "13,881 firm-years, representing 2,327 unique firms and 3,633 unique CEOs" (p. 442). Table 1 (p. 443): **361 founder-CEO firms (15.5 %), 372 founder-CEOs, 1,468 founder-CEO firm-years (10.6 %)**. `verificat`
2. **Identification.** (p. 442) "To identify founder-CEOs, I read the proxy section on key executive personnel for each firm-CEO combination in the database. To qualify as founder-CEO, a CEO must either be a founder or a member of the group that founded the company. A CEO who took over the company through a management or leveraged buyout or a CEO who belongs to the second or older generation of a family firm does not qualify as a founder-CEO. When the proxy does not provide information about the CEO's employment history from which I can infer whether he founded the firm, I use the Hoover's report on the company's history. For the rare cases in which Hoover's does not mention the company's founder, I use a Dow Jones Interactive Service news search to verify the founder status of the CEO." `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported. The unit coded is the firm-CEO pair, not the firm-year.
   - Double coding / error rate: not reported (six research assistants are thanked).
   - Ambiguous cases are disclosed and tested (note 2, p. 442): "Some of the founder classifications require more subjective assessments. […] Fewer than 10 firms have such a subjective classification, and all results hold when I remove these firms from my sample." Buffett (Berkshire Hathaway) and the Tisch brothers (Loews) are the two examples given.
   - Co-founders: "11 companies were led subsequently by two different cofounders" (p. 442).
   - Mergers, spin-offs, holdings: not reported. `verificat`
4. **Data public?** The author's EPFL lab pages list the paper but link no founder data (https://www.epfl.ch/labs/sfi-rf/ and /en/ruediger-fahlenbrach/). The Cambridge Core article page shows no supplementary material or data statement in the part I could read. Dataverse / Zenodo title search: 0. **Not found.** `verificat` (places searched)
5. **Journal policy.** JFQA's code and data policy applies to submissions from 1 January 2024. See section 4.

### 2.4 Adams, Almeida & Ferreira (2009), Journal of Empirical Finance 16(1):136-150

Version read: published. URL: https://personal.lse.ac.uk/FERREIRD/FoundersJEF.pdf

1. **Sample.** "Our final sample consists of 2128 complete firm-years of data for 321 firms during the 1992–1999 time period" (1998 Fortune 500, excluding financials and utilities; p. 138). "a founder was the CEO at some point for **50 of our sample firms (15.6% of firms)**. On the whole a founder was the CEO during **11.1% of firm-years**" (p. 140). Separate founder file: "580 observations on founders for 321 firms". `verificat`
2. **Identification.** (p. 138) "Since ExecuComp does not contain information on whether the CEO is also a founder, for all firm-years we checked whether the current CEO was one of the firm's founders in a variety of sources consisting of proxy statements, annual reports and the internet. We set founderCEO in a given year equal to 1 if any source explicitly named the current CEO as a founder or the main executive at the time the company began (including when it was spun-off)." Note 3: "very few proxies, annual reports or company websites disclosed the names of the original founders. We were most successful conducting searches using the Google search engine." Other sources (p. 139-140): International Directory of Company Histories, Hoover's Company Profile Database, the National Commission on Entrepreneurship (2001) study, company websites, "archived stories from the sources Forbes, Fortune and U.S. News on Lexis–Nexis", Forbes' Peopletracker. `verificat`
3. **Audit trail / reliability / edge cases.**
   - Per-observation source: not reported, although the check was done "for all firm-years".
   - Double coding / error rate: not reported (four research assistants are thanked).
   - A mechanical rule replaces checking for old firms (note 4, p. 138): "We assigned a value of zero to the founderCEO dummy if the firm was incorporated at least 64 years prior to the current year." Fahlenbrach (2009, note 5, p. 444) describes the same dataset: "Adams et al. (2009) carefully study the history of 258 out of the 321 firms in their sample to identify all founders and whether they are dead or alive. For 63 firms incorporated prior to 1930, they do not collect data and assume all founders are dead."
   - Mergers, spin-offs, ownership changes (p. 138-139): four founding events ("a simple business start-up […], a merger of equals, a spin-off […], and a major change in ownership, e.g. an LBO, MBO or other acquisition, that leads to a major change in the development of the company"), with counts: 260 start-ups, 32 mergers of equals, 16 ownership changes, 13 spin-offs (Table 1 note), and a robustness check on start-ups only (note 7).
   - Loose attribution admitted (p. 139): "We also generally consider any person to be a founder of the company who is identified as such in any of our data sources. In some cases our sources also identify important investors in the company or the first CEO who was hired by a founder as founders."
   - Attrition (note 2): "We lose 440 firm-years, mostly due to missing data in either Execucomp, CRSP, or one of the sources that we use to collect data on founders." `verificat`
4. **Data public?** D. Ferreira's research page lists the paper with no data link (https://sites.google.com/view/danielferreira/home/research). Dataverse / Zenodo title search: 0. **Not found.** `verificat` (places searched)
5. **Journal policy.** J. Empirical Finance (Elsevier): `no verificat`.

### 2.5 Miller, Le Breton-Miller, Lester & Cannella (2007), Journal of Corporate Finance 13(5):829-858

Version read: **abstract only** (ASU research portal, https://asu.elsevierpure.com/en/publications/are-family-firms-really-superior-performers/). ScienceDirect 403, academia.edu 403, CORE 403; RePEc has no other version; Semantic Scholar: closed access.

1. **Sample.** Abstract: "examining both Fortune 1000 firms and a random sample of 100 much smaller public companies". Years, firm-years and founder counts: `no verificat`.
2. **Identification.** Abstract: "a fundamental but neglected distinction between lone founder businesses in which no relatives of a founder are involved, and true family businesses that do include multiple family members as major owners or managers." Sources and coding sentences: `no verificat`.
3. **Audit trail / reliability / edge cases.** `no verificat`. The abstract itself warns that "findings are indeed highly sensitive both to the way in which family businesses are defined and to the nature of the sample."
4. **Data public?** Dataverse / Zenodo title search: 0 datasets. The FORRT replication atlas lists one replication on Chinese data and says nothing about the original data (https://forrt.org/flora-replication-atlas/doi/10.1016/j.jcorpfin.2007.03.004/). **Not found.**
5. **Journal policy.** JCF: `no verificat`.

---

## 3. Recent papers (2015-2025) with a founder / founder-CEO variable on European listed firms

I found no published paper with a founder-CEO panel on the STOXX Europe 600 or a comparable pan-European index. What I found:

| Paper | Sample | How the founder / founder-CEO was identified | Status |
|---|---|---|---|
| Goergen, Mira & Ansari (2021), *European Financial Management* 27(5):925-958. WP read: ECGI Finance 620/2019, https://www.ecgi.global/sites/default/files/2026-10/fin-620-2019_earnings_management_around_founder_ceo_re-appointments_and_s.pdf | France, Germany, UK, 2001-2016. "The final sample comprises 621 firms, of which 248 are family firms and 373 are non-family firms"; 793 events, 307 in family firms | "The corporate governance characteristics for the sample firms and the biographies of the incumbent CEO as well as the successor CEO are collected from the company reports, Reuters, Thomson One Banker, company websites and country-specific company guides" (note 14 adds Hoppenstedt Aktienführer and Companies Handbooks). Note 11: "A CEO is considered to be a family CEO if the CEO is the founder or a descendant of the founder, the CEO's surname is identical to the firm's name, or he/she shares his/her surname with another member of the firm's board of directors." Variable table: sources "Annual reports, LexisNexis"; "The re-appointment events in all three countries are also confirmed via reliable news sources and also the AGM agenda". Note 33: "Wherever possible, the date is confirmed using more than one source." No per-observation source, no reliability statistic | `verificat` (WP) |
| Eugster & Isakov (2019), *Journal of Banking & Finance* 107. WP read: Fribourg SES 490 (2017), https://folia.unifr.ch/documents/305929/files/WP_SES_490.pdf | Switzerland: "195 companies listed on the SIX Swiss Exchange from January 2003 to December 2013"; 19,928 firm-months; "10% of family firms have a founder-CEO"; Table 1: "Family with founder CEO" 0.04 of the sample, on average 5.5 firms per year (min 3, max 8) | "Ownership data are collected by hand […]. Data are collected from the annual reports of companies, as well as from Swiss stock guides, newspaper articles, firm homepages, or the commercial register when needed." Appendix: "obtained from the database of Isakov and Weisskopf (2014) and updated by hand-collecting data from annual reports and from the Swiss stock guides"; "Dummy variable that takes the value 1 if the CEO is the founder of the family firm". A separate "private investor" class for individuals who "have neither founded the company nor shaped it in a substantial way". No per-observation source, no reliability statistic | `verificat` (WP) |
| Mueller (2023), *Junior Management Science* 8(2):333-357 (a student journal; low weight), https://www.econstor.eu/bitstream/10419/295042/1/5206-3511.pdf | German CDAX firms, 2013-2017; lone-founder vs family firms on three dimensions (ownership, management, supervisory board) | "Data on firm's ownership, management, and governance […] were obtained manually from firm websites and annual reports as well as through the Hoppenstedt database […] allows the identification of founders and family members of the sample firms". No audit trail | `verificat` |
| Caprio, Del Giudice & Signori (2020), *European Financial Management* 26(2):386-415 | Listed European non-financial firms (abstract) | Abstract only: distinguishes "first-generation family firms" (founders) and "heir CEOs". Identification method `no verificat` (Wiley 403). https://publicatt.unicatt.it/handle/10807/146885 | abstract `verificat`; method `no verificat` |
| Barontini & Bozzi (2018), *Journal of Economics and Business* 97:1-18 | Continental Europe (abstract) | Abstract only: "generational stage of the firm (founder or descendant-controlled firms)". Method `no verificat`. https://publicatt.unicatt.it/handle/10807/119315 | abstract `verificat`; method `no verificat` |

Common pattern in the three I could read: sources are named for the variable as a whole (annual reports, stock guides, press, websites); no source per firm-year, no archived URL, no inter-coder check, no public dataset.

---

## 4. Journal data and code policies

| Journal | Paper(s) here | Policy when the paper was published | Policy today | Status and source |
|---|---|---|---|---|
| **Journal of Finance** | Anderson & Reeb 2003 | None. The code-sharing policy was adopted in September 2016: "the authors had made the initial submission of their paper before we adopted the code sharing policy in September 2016" (JF editor's post, 3/9/2018). That 2016 policy required code only: "Authors are also encouraged to include the data along with the source code if public posting of the data does not violate copyright or confidentiality agreements"; FAQ: "Why not require posting of data as well? […] much of the data used in finance research is proprietary and licensed." | "Data and Code Sharing Policy" (file dated 1 April 2024): authors "must disclose all software programs, detailed computation methods, and log files […] and the actual data used", excluding third-party proprietary data. "For Manuscript Data collected manually, if the Authors wish to keep the contents of such manually collected Manuscript Data confidential, the Authors must notify the JoF editors at the time of initial submission and the JoF editors agree to not disclose such manually collected Manuscript Data for two years from when submitted." | `verificat`. https://afajof.org/2018/09/code-sharing-policy-update/ ; https://afajof.org/wp-content/uploads/files/policies-and-guidelines/CodePolicy.pdf ; https://afajof.org/wp-content/uploads/files/policies-and-guidelines/CodePolicy_FAQ.pdf ; https://afajof.org/wp-content/uploads/Data-and-Code-Sharing-Policy-1-April-2024.pdf |
| **Journal of Financial Economics** | Villalonga & Amit 2006 | Not mandatory. Colliard, Hurlin & Pérignon (2021, p. 10), on JFE papers of 2010-2020: "over the past decade, this journal has encouraged authors to share code and data associated with their papers but never made it mandatory"; only "67 published papers or 4.97% of all published papers" had code or data posted. JFE policy text as of February 2019: "We continue to encourage authors to provide code and data". For 2006 itself this is an inference from those two sources. | Mandatory: "Authors of accepted manuscripts […] must make available to the JFE any data, programs, and details for the computations necessary for replication" (Mendeley Data). Exception: "hand-collected data the authors would like to keep confidential for a period not exceeding two years". Start date not on the page; Colliard et al. (note 10, p. 9) attribute the new policy to "Whited, 2021". | `verificat` (today) and `verificat (secundària)` (history). https://www.jfinec.com/data-and-code-sharing-policy ; https://zenodo.org/records/5818365/files/The%20Economics%20of%20Research%20Reproducibility.pdf ; https://github.com/atrisovic/econ-data-policy (README, study of February 2019) |
| **Review of Financial Studies** | Franks et al. 2012 | Voluntary. Policy text as of February 2019: authors "should be encouraged to provide the programs needed for replication […]. Authors should also be encouraged to include the data along with the source code." The first mandatory (code) policy "applied to new submissions from July 1, 2020, through October 1, 2025"; under it data were only encouraged, with a pseudo-data set otherwise. | "This code and data sharing policy […] applies to all submissions conditionally accepted on or after October 1, 2025." "Primary data collected by the author and secondary data not otherwise available must be included in the replication package unless the exceptions for non-public data apply". "Authors who wish to retain exclusive usage rights to certain data (e.g., hand-collected data) are encouraged to create and apply an appropriate license" or "propose a withholding period". Package goes to the RFS Dataverse and is checked by Data Editors. | `verificat`. https://sfs.org/review-of-financial-studies/code-sharing-policy/ ; https://sfs.org/code-sharing-policy-archived/ ; history `verificat (secundària)`: https://github.com/atrisovic/econ-data-policy |
| **JFQA** | Fahlenbrach 2009 | No mandatory policy: the current one "applies to new submissions from January 1, 2024, onward. Compliance with the policy is voluntary for papers initially submitted prior to that date." | Code required; "Authors are required to include the raw datasets needed to reproduce the paper's results, unless they are restricted from doing so because of copyright or confidentiality agreements" (then a pseudo data set). JFQA Dataverse at Harvard. | `verificat`. https://jfqa.org/submissions/jfqa-code-sharing-policy/ |
| **Quarterly Journal of Economics** | Bennedsen et al. 2007 | None. "The American Economic Review was the first 'top 5' economics journal to introduce a DAP back in 2004 […], whereas the Quarterly Journal of Economics was a late adopter in 2016" (Colliard et al. 2021, p. 2). The February 2019 survey records for QJE: "5 years ago: NO policy or archive". | QJE "has adopted the American Economic Review data availability policy"; data and programs to the QJE Dataverse; exemptions for proprietary data need the editor's approval and a Readme on how to obtain the data. | today `verificat` (https://academic.oup.com/qje/pages/Data_Policy, policy text also quoted in https://github.com/atrisovic/econ-data-policy); year `verificat (secundària)` |
| **JEEA** | Sraer & Thesmar 2007 | None. JEEA's own policy page, as copied in February 2019: "The data policy was introduced in June 2009. All papers whose first submission (not 'publication', nor 'acceptance') was after that date are subject to the data policy. Articles whose first submission date back to earlier than June 2009 are NOT subject to the data policy." | Data and programs required before publication; replication packages are hosted in the JEEA community on Zenodo ("This community hosts the data and code replication packages for articles published in JEEA", 181 records). The current wording and the Data Editor checks: `no verificat` (eeassoc.org/journal and the OUP author-guidelines page returned 403). | `verificat (secundària)` for 2009 (https://github.com/atrisovic/econ-data-policy, citing eeassoc.org); `verificat` for Zenodo (https://zenodo.org/communities/jeea_replication/about) |
| **Journal of Corporate Finance** (Elsevier) | Maury 2006; Miller et al. 2007; Andres 2008; Cucculelli & Micucci 2008; Pindado et al. 2011 | `no verificat`. I found no evidence of any data requirement at JCF in 2006-2011, and no source that states the history. | Journal-specific text `no verificat` (guide for authors on ScienceDirect returned 403). Elsevier's general framework is `verificat`: journals choose among options A to E; under A and B authors "are encouraged to" deposit data, under C they "are required to" deposit or "make a statement explaining why", under D and E deposit is required (https://www.elsevier.com/researcher/author/tools-and-resources/research-data/data-guidelines). Which option JCF applies: `no verificat`. | see cell |
| **Journal of Empirical Finance** (Elsevier) | AAF 2009; Pindado et al. 2014 | `no verificat` | `no verificat` (same block) | — |
| **European Financial Management** (Wiley) | Barontini & Caprio 2006; Goergen et al. 2021; Caprio et al. 2020 | `no verificat` | Journal-specific tier `no verificat` (Wiley page 403). Wiley's general tiers are `verificat`: "Encourages", "Expects", "Mandates", "Mandates Data Sharing and Peer Reviews Data" (https://authors.wiley.com/author-resources/Journal-Authors/open-access/data-sharing-citation/data-sharing-policy.html). | see cell |
| **Journal of Banking & Finance** (Elsevier) | Eugster & Isakov 2019 | As of February 2019: "This journal encourages and enables you to share data that supports your research publication where appropriate". Not mandatory. | `no verificat` | `verificat (secundària)`: https://github.com/atrisovic/econ-data-policy |

Context from the same sources: in February 2019, of 37 leading economics journals, "about 65% of the journals require data sharing, and 27% of them encourage" it, and the Journal of Finance had "No data policy specified" in its submission guidelines (Trisovic & Mattern, GitHub README). Colliard et al. (2021, p. 2) cite Höffler (2017): "54% of a sample of 343 economics journals […] have a DAP".

**Reading for the thesis.** For every paper in sections 1 and 2 whose journal history I could establish (JF 2003, JFE 2006, JEEA 2007, QJE 2007, JFQA 2009, RFS 2012), posting the data was **not mandatory** at publication. For the Elsevier and Wiley journals (JCF, J. Empirical Finance, EFM) I could not establish the history. The current policies of JF, JFE and RFS all carve out hand-collected data (two-year confidentiality at JF and JFE; licence or withholding period at RFS), so even today a hand-collected founder dataset can be withheld for a time.

---

## 5. Comparison table

"Audit trail" = a source recorded and reported per observation (firm or firm-year). "Reliability check" = double coding, inter-coder statistic, error-rate estimate or validation sample. A rule about the number of sources is noted but is not counted as a reliability check.

| Paper | Region | Sample | Founder sources named | Per-observation audit trail | Reliability check | Data public | Journal required data at publication |
|---|---|---|---|---|---|---|---|
| Sraer & Thesmar 2007 | France | 2,973 obs., ~420 firms/year, 1994-2000; 922 founder-managed obs. | DAFSA yearbooks, annual reports, CMF filings, business press | No | No (coverage reported: 595 of 731 firms) | Not found | No (JEEA policy from June 2009) |
| Barontini & Caprio 2006 | 11 continental countries | 675 firms, 1999-2001; 46 founder-CEO firms | Regulator registers, IR pages, annual reports; Worldscope/Extel/Osiris, directories, press (two sources) | No (sources by country) | No (two-source rule; 17 unresolved firms disclosed) | Not found | `no verificat` (EFM) |
| Andres 2008 (WP read) | Germany | 275 firms, 1,701 firm-years, 1998-2004; 39 founder-generation firms in 1998 | Hoppenstedt yearbooks; two public sources or one official company publication for family links | No | No (two-source rule) | Not found | `no verificat` (JCF) |
| Maury 2006 (not read) | Western Europe | 1,672 firms (secondary); 1,452 in thesis version | `no verificat`; probably no founder variable | `no verificat` | `no verificat` | Not found | `no verificat` (JCF) |
| Franks et al. 2012 | FR, DE, IT, UK (+27 countries) | 827 listed family firms in 1996; no founder-CEO variable | Amadeus, Wer gehört zu wem, LSPD, Consob, DAFSA, Faccio-Lang data | No (Data Appendix "on the authors' webpages", not found) | Partial: re-check of Faccio-Lang (827 of 1,359 confirmed) | Not found | No (RFS voluntary until 2020) |
| Bennedsen et al. 2007 (WP read) | Denmark | 9,511 successions in WP; no founder variable | KOB accounts, civil register (CPR), companies agency | n/a (register linkage) | Match rate reported (~90 %) | No (confidential registers) | No (QJE policy from 2016) |
| Cucculelli & Micucci 2008 (WP read) | Italy (4 regions) | 3,548 survey answers; 229 successions | Telephone survey of the firm (self-report), Cerved | No | No | Not found | `no verificat` (JCF) |
| Pindado et al. 2011/2014 (WPs read) | Western Europe | 834 firms, 4,729 obs., 2000-2006 (2009 WP) | AMADEUS + surname match; founder stage = firm age under 30 years | No | No | Not found (proprietary) | `no verificat` (JCF, JEF) |
| Anderson & Reeb 2003 (not read) | US, S&P 500 | 403 firms, 1992-1999 (secondary) | Proxy statements (secondary) | `no verificat` | `no verificat` | Not found | No (JF policy from 2016) |
| Villalonga & Amit 2006 | US, Fortune 500 | 508 firms, 2,808 firm-years, 1994-2000; 215 founder-CEO firm-years | Proxies and SEC filings, Hoover's, corporate websites, web searches | No | No (two-source rule and "no other source names a different founder") | Not found | No (JFE encouraged only) |
| Fahlenbrach 2009 | US, IRRC | 2,327 firms, 13,881 firm-years, 1992-2002; 1,468 founder-CEO firm-years | Proxy biography → Hoover's → Dow Jones news | No | No (fewer than 10 subjective cases disclosed and dropped in a robustness test) | Not found | No (JFQA policy from 2024) |
| Adams, Almeida & Ferreira 2009 | US, Fortune 500 (1998) | 321 firms, 2,128 firm-years, 1992-1999; founder-CEO in 11.1 % of firm-years | Proxies, annual reports, internet/Google, Int. Directory of Company Histories, Hoover's, NCE study, Lexis-Nexis press | No | No (age cut-off of 64 years replaces checking) | Not found | `no verificat` (JEF) |
| Miller et al. 2007 (abstract only) | US, Fortune 1000 + 100 small firms | `no verificat` | `no verificat` | `no verificat` | `no verificat` | Not found | `no verificat` (JCF) |
| Goergen et al. 2021 (WP read) | FR, DE, UK | 621 firms, 793 events, 2001-2016 | Company reports, Reuters, Thomson One, websites, company guides, LexisNexis | No | No (dates "confirmed using more than one source" where possible) | Not found | `no verificat` (EFM) |
| Eugster & Isakov 2019 (WP read) | Switzerland | 195 firms, 2003-2013 | Annual reports, stock guides, press, websites, commercial register | No | No | Not found | No (JBF encouraged only, Feb. 2019) |
| **Thesis database** (for reference, from `CLAUDE.md`) | STOXX Europe 600 | 1,040 firms, 6,012 ISIN-years, 2016-2025 | Issuer and regulator documents (A), quality press (B) | Yes: literal quote, URL and archive capture per entry | Script check of the quote against the archived capture (no second human coder) | Not stated in the instructions | — |

**What the comparison shows.**

1. No paper that I could read reports a source per observation, a literal quote, or an archived copy. Sources are named once for the whole variable (or, in Barontini & Caprio, per country).
2. No paper reports double coding, an inter-coder statistic or an error rate. The nearest things are: a two-source rule (Villalonga & Amit; Barontini & Caprio and Andres for press and database information), disclosure of subjective cases with a robustness test (Fahlenbrach), disclosure of unresolved cases (Barontini & Caprio: 17 firms; Sraer & Thesmar: 136 of 731 firms untracked), a register match rate (Bennedsen et al.), and a re-check of a previous dataset (Franks et al.: 827 of 1,359 Faccio-Lang family firms confirmed, i.e. 39 % not confirmed as unequivocally family controlled).
3. In several European papers the founder variable is not built from documents about the founder at all: a firm-age proxy (Pindado et al.), a surname match (Pindado et al.; Goergen et al. for family CEOs), or a self-report by telephone (Cucculelli & Micucci). Franks et al., Bennedsen et al. and probably Maury have no founder-CEO variable.
4. I found no founder dataset posted in Harvard Dataverse, Zenodo, the authors' pages that I could open, or the journal pages that I could open. Mendeley Data and openICPSR could not be searched reliably (see section 6).
5. Where the history could be established, the journal did not require data at publication.

---

## 6. What could not be verified

1. **Anderson & Reeb (2003)**: full text not accessible. Missing: the literal identification sentences, the sources named beyond proxy statements, founder-CEO counts, treatment of ambiguous cases.
2. **Miller et al. (2007)**: only the abstract. Missing: years, firm-years, sources, coding procedure.
3. **Maury (2006)**: only the thesis summary (1,452 firms) and secondary descriptions (1,672 firms; 10 % threshold). Missing: whether there is any founder variable, and the data source (Faccio-Lang is cited by the search engine as likely, not confirmed).
4. **Pindado, Requejo & de la Torre (2011, 2014)**: published texts not read; the quotes are from 2008-2009 working papers by the same authors.
5. **Andres (2008), Cucculelli & Micucci (2008), Bennedsen et al. (2007), Goergen et al. (2021), Eugster & Isakov (2019)**: quotes are from working papers; the published wording and numbers may differ (Bennedsen et al.: the published number of successions was not seen).
6. **Franks et al. (2012)**: the Data Appendix "available on the authors' webpages" was not found; the copy read is an author version.
7. **Journal policies**: JCF, Journal of Empirical Finance and EFM, both historical and current journal-specific text; the current JEEA wording; the exact start date of the mandatory JFE policy (only "Whited, 2021" via Colliard et al.). The date "1 April 2024" for the JF policy comes from the file name, not from the text.
8. **Data repositories**: Mendeley Data's search API ignored the query (it returned all 163,852 records), and openICPSR's search returned HTTP 500, so neither was really searched. Publisher pages on OUP showed only a generic "Supplementary Data" menu label; whether files exist behind it was not seen. R. Anderson's and D. Reeb's sites did not resolve or returned 404; D. Sraer's and H. Wagner's Google Sites required login.
9. **Caprio et al. (2020) and Barontini & Bozzi (2018)**: abstracts only.
10. **Crespí & Pascual (2009) and Stein & Gallego (2012)**: not re-opened today; reported from the repository's own notes.

## 7. URLs opened (main ones)

- Papers: see each section.
- Journal policy sources: afajof.org (four URLs above); jfinec.com/data-and-code-sharing-policy; sfs.org/review-of-financial-studies/code-sharing-policy/ and sfs.org/code-sharing-policy-archived/; jfqa.org/submissions/jfqa-code-sharing-policy/; academic.oup.com/qje/pages/Data_Policy; zenodo.org/communities/jeea_replication/about; elsevier.com research data guidelines; authors.wiley.com data sharing policy.
- Policy history: Colliard, Hurlin & Pérignon, "The Economics of Research Reproducibility" (version of 15 July 2021), https://zenodo.org/records/5818365/files/The%20Economics%20of%20Research%20Reproducibility.pdf ; Trisovic & Mattern, "Economics Journals and Data Policies" (study of February 2019), https://github.com/atrisovic/econ-data-policy/blob/master/README.md
- Repository searches: Harvard Dataverse API (`/api/search`, quoted title of each paper, plus "founder CEO" and "founder-CEO": 0 datasets each); Zenodo API (same phrases: 0 datasets with those titles; "founder CEO" restricted to datasets: 1 unrelated record).

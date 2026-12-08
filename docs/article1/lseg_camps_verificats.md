# Petició de dades LSEG (Datastream, Worldscope, I/B/E/S, Workspace): camps verificats

Data de la comprovació: 08/12/2026. Feina de recerca; no s'ha tocat cap repositori.

## 0. Com llegir aquest document

- **Estat `verificat`**: el codi i el nom els he llegit en una font oberta: la pàgina oficial de definició del datatype de Datastream, la Worldscope Data Definitions Guide (Issue 16), una guia de l'LSEG, un exemple oficial de l'LSEG (organització de GitHub `LSEG-API-Samples`) o un article o guia universitària que reprodueix el text.
- **Estat `no verificat`**: no l'he pogut llegir en cap font oberta. Dono el millor candidat. Si el candidat surt en codi de tercers amb una sortida real, ho dic, però continua sent `no verificat`.
- Abreviatura **DTD/X**: la pàgina oficial de definició del datatype X de Datastream, `https://product.datastream.com/Navigator/HelpFiles/DatatypeDefinitions/en/0/X.htm`. Hi ha una pàgina per a cada codi, tant per als datatypes de Datastream com per als WC de Worldscope. Totes les DTD citades s'han descarregat i llegit, i retornen HTTP 200. Un 404 vol dir que aquell codi no té pàgina.
- **WSG16**: *Refinitiv Worldscope Database – Data Definitions Guide (Issue 16)*, 10/04/2020, 843 pàgines: https://lib.tsinghua.edu.cn/PDF/Worldscopeshiyongzhinan.pdf (copia pública d'una biblioteca universitària).
- **EXPR**: *Datastream expressions and functions* (guia de l'LSEG, copia de la Universitat de Bolonya): https://bigiavi.sba.unibo.it/cataloghi-e-risorse-online/eikon-datastream/datastream-expressions-and-functions.pdf/@@download/file/Datastream%20expressions%20and%20functions.pdf
- **DSWS-PY**: *Datastream Web Service – Getting started with Python* (LSEG, 2024): https://developers.lseg.com/content/dam/devportal/api-families/eikon/datastream-web-service/documentation/manuals-and-guides/Datastream%20LSEG%20DSWS%20Python%202024.pdf
- **DSWS-LIM**: *DSWS for Desktop – user stats and limits* (LSEG): https://developers.lseg.com/content/dam/devportal/api-families/eikon/datastream-web-service/documentation/manuals-and-guides/dsws-for-desktop---user-stats-and-limits_0.pdf
- **BERN**: *Introduction to Datastream*, Institut für Finanzmanagement, Universitat de Berna, abril 2017: https://www.ifm.unibe.ch/e39710/e39716/e274093/files495520/DATASTREAM.pdf
- **SAFE**: contingut del Data Center de SAFE Frankfurt: https://datacenter.safe-frankfurt.de/documents/DDL_WS_content_guide.txt
- **SCHMIDT**: Schmidt, von Arx, Schrimpf, Wagner i Ziegler (2011), *On the Construction of Common Size, Value and Momentum Factors in International Stock Markets: A Guide with Applications*, CER-ETH WP 11/141 (versió de treball de l'article de FMPM 2019): https://www.ethz.ch/content/dam/ethz/special-interest/mtec/cer-eth/cer-eth-dam/documents/working-papers/WP-11-141.pdf
- **LSEG-OWN**: exemple oficial de l'LSEG, propietat consolidada (`lseg.data`): https://github.com/LSEG-API-Samples/Example.DataLibrary.Python/blob/efba8aebd01900fd53ddf5fb13d1a0935089e101/Examples/2-Content/2.10-Ownership/EX-2.10.01-Ownership-Consolidated.ipynb
- **LSEG-INS**: exemple oficial de l'LSEG, insiders: mateix repositori, `EX-2.10.04-Ownership-Insider.ipynb`.
- **LSEG-ORG**: exemple oficial de l'LSEG, org info: mateix repositori, `EX-2.10.05-Ownership-Orginfo.ipynb`.
- **LSEG-CHEAT**: chuleta oficial de l'Eikon Data API: https://github.com/LSEG-API-Samples/Article.EikonAPI.Python.CheatSheet/blob/8fcda3c48f710226c9e80d13cf208ed5bca5cba3/EikonDataAPI-CheatSheet.ipynb
- **LSEG-SCREEN**: tutorial oficial 9 (Screeners): https://github.com/LSEG-API-Samples/Example.DataLibrary.Python/blob/efba8aebd01900fd53ddf5fb13d1a0935089e101/Tutorials/1.Access/LD%20Lib.%20Python%20Tutorial%209%20-%20Screeners.ipynb
- **LSEG-DQ**: exemple oficial de `dataquery` (M&A): https://github.com/LSEG-API-Samples/dataquery/blob/7a9426aa6f554acb17359aa1f93b3ffd26fd4884/Dataquery%20calls%20example.ipynb
- **LSEG-SYMB**: exemple oficial de conversió de simbologia (llista de camps amb títol): https://github.com/LSEG-API-Samples/Example.RDP.DotNETCore.SymbologyConversion/blob/72786326997abd6330a45527058e7895a4e03ac4/README.md
- **LSEG-ESGCAT**: catàleg oficial de camps ESG: https://github.com/LSEG-API-Samples/Article.DataLibrary.Python.ESGDisclosuresDistribution/blob/17dc8566f47b670e7eada5c040044e6a1777540a/ESGFieldCategories.csv
- **ESG-METH**: *Environmental, Social and Governance scores from LSEG*, octubre de 2024: https://www.lseg.com/content/dam/data-analytics/en_us/documents/methodology/lseg-esg-scores-methodology.pdf
- **STOXX-FS**: fitxa de l'índex STOXX Europe 600, dades a 31/08/2023: https://www.stoxx.com/document/Bookmarks/CurrentFactsheets/SXXGR.pdf

Fonts **que no he pogut obrir**: el fòrum de la LSEG Developer Community (Cloudflare, HTTP 403), SSRN (403), l'original d'Ince i Porter (2006), Landis i Skouras (2021) a ScienceDirect (accés de pagament; la còpia verda és a SSRN, que dona 403) i Griffin, Kelly i Nardari (2010, RFS, accés tancat). El que dic d'aquestes fonts ve de fonts secundàries, i ho indico cada vegada.

## 1. Productes i com s'hi accedeix

| Producte | Què hi ha | Com s'hi accedeix |
|---|---|---|
| **Datastream** | Sèries de mercat d'accions (P, RI, MV, NOSH, VO…), datatypes estàtics (DSCD, ISIN, TYPE, MAJOR…), free float (NOSHFF…), dividends, llistes de constituents (L…), llistes de morts (DEAD..) i de Worldscope (WSCOPE..), I/B/E/S resum (EPS1MN…) i Worldscope (WC…) | Datastream for Office (complement d'Excel dins Workspace) o l'API DSWS (`DatastreamPy`, R `DatastreamDSWS2R`). Els WC i els I/B/E/S es demanen amb el mateix mecanisme: DSWS-PY mostra `fields=['WC08311',…]` i `fields=['EPS1MN','SAL1MN']` |
| **Worldscope** | Dades comptables anuals i intermèdies, i dades descriptives (dates, ISIN, inactiu, data de fundació) | Dins Datastream (codis WC) i dins Workspace (camps `TR.F.*`, no verificats aquí) |
| **I/B/E/S** | Consens i recomanacions | Històric com a sèrie temporal a Datastream (EPS1MN…). La guia de la WU de Viena diu: «To access historical forecasted values from IBES, you'll need to use Datastream integrated into the Workspace Excel Add-on» (https://library.wu.ac.at/bib/fit4research/wp-content/uploads/2025/01/Forecasts_manuals_LSEG-Workspace.pdf). A Workspace: `TR.EPSMean`, `TR.RecMean`… (LSEG-CHEAT) |
| **Workspace (TR.*)** | Propietat (Ownership), insiders, org info, M&A i noves emissions (SDC), ESG, consellers i directius, joiners/leavers d'índexs | Excel `=@RDP.Data()` / `=TR()` o la Python LSEG Data Library (`lseg.data`: `ld.get_data`, `ownership.*`) |

**Què inclou una llicència universitària.** Varia segons la institució, i l'LSEG no publica un llistat general (no verificat). Exemples documentats:
- WU Viena: «In LSEG Workspace incl. Datastream, you have access to forecast values from IBES» (guia citada).
- Universitat de Vaasa: Workspace, Worldscope, I/B/E/S, ESG, Datastream i Mergers & Acquisitions (https://sites.uwasa.fi/accfindatabases/lseg-workspace/).

Recomanació: abans d'enviar la petició, confirmar per escrit amb la biblioteca que la llicència inclou (a) Datastream amb Worldscope i I/B/E/S, (b) Workspace Ownership, (c) Officers & Directors, (d) Deals/SDC (M&A i noves emissions) i (e) ESG, i quin és el límit mensual de DSWS (10 milions de punts de dades al mes per a Desktop, DSWS-LIM).

## 2. Correccions principals a l'esborrany

1. **WC18272 i WC18273 estaven intercanviats.** WC18272 = *Company Founded Date*; WC18273 = *Date Of Incorporation* (DTD/WC18272, DTD/WC18273, WSG16 p. «Field 18272/18273»).
2. **WC05350** ara es diu *Date Of Fiscal Period End (Formerly Date Of Fiscal Year End)*, en format YYYYMMDD (DTD/WC05350).
3. **WC01751** ara es diu *Net Income Used To Calculate Earnings Per Share (Formerly Net Income Available To Common)* (DTD/WC01751).
4. **Data d'anunci dels resultats anuals: WC05905** (*Earnings Per Share Report Date – Fiscal Period End*). WC05901-WC05904 són les dates dels trimestres 1-4 (DTD/WC05905, DTD/WC05901).
5. **FTAG no existeix** (DTD 404). INDM/INDC/INDG són la classificació sectorial pròpia de Datastream, nivell 6 (nom, mnemònic i codi).
6. **GICS sí que existeix a Datastream**, amb els noms GDSCN (sector), GDIGN (grup d'indústries), GDICN (indústria) i GDSIN (subindústria) (DTD/GDSIN). Els datatypes del codi numèric GICS no els he verificat.
7. **RECMN no existeix** (DTD 404). Per a la recomanació mitjana, el camp verificat és `TR.RecMean` (Workspace). RECNO (nombre de recomanacions) sí que existeix a Datastream.
8. **Els sufixos de divisa**: la sintaxi verificada és `X(DT)~CC`, on CC pot ser el codi ISO (`~USD`, `~EUR`) o el codi de divisa de Datastream (EXPR). No he verificat els codis curts `~U$` ni `~E`; amb `~USD` i `~EUR` n'hi ha prou.
9. **UDDE**: la llista de dividends de DTD/DY la defineix com «Dividend Rate Unadjusted (based on Ex-Date)», però el títol de la pàgina DTD/UDDE diu «based upon payment date». La pàgina és incoherent. Cal fer servir DDE (ajustat, guardat a la data ex) i XDDE (data ex).
10. **Datastream no té cap camp de «fundador» ni d'«historial de CEO»**. A Workspace no he trobat cap camp de fundador en cap font.

## 3. Taules per blocs

### A. Identificació i dades estàtiques (es demanen per ISIN, i en llevar per DSCD)

| Camp | Codi | Producte | Definició (resum de la font) | URL | Estat |
|---|---|---|---|---|---|
| Codi Datastream | DSCD | Datastream | Identificador de cotització de 6 caràcters; «permanent record, it will not change in the event of a corporate action or name change». En una escissió es pot crear un codi nou (enllaç amb `SPLC#`) | DTD/DSCD | verificat |
| Codi d'empresa Datastream | CDSCD | Datastream | Identificador d'entitat de 6 caràcters | DTD/CDSCD | verificat |
| Nom de la cotització | NAME | Datastream | Màxim 49 caràcters; les cotitzacions secundàries porten el mercat a les posicions 19-24 | DTD/NAME | verificat |
| Nom ampliat | ENAME | Datastream | NAME sense abreviar | DTD/ENAME | verificat |
| Nom anterior / data del canvi | PNAME / DNMC | Datastream | Només l'últim canvi de nom; «earlier histories are not captured» | DTD/PNAME, DTD/DNMC | verificat |
| Nom de l'empresa | CNAME (ECNAME, ampliat) | Datastream | Màxim 24 caràcters | DTD/CNAME | verificat |
| Mnemònic | MNEM | Datastream | Identificador de cotització amb prefix de mercat | DTD/MNEM | verificat |
| ISIN | ISIN | Datastream | ISO 6166 | DTD/ISIN | verificat |
| ISIN (Worldscope) | WC06008 | Worldscope | ISIN de la classe d'acció de WC06005; dada **actual** («Current Item») | DTD/WC06008 | verificat |
| SEDOL | SECD | Datastream | Nivell de cotització; pot canviar amb les operacions corporatives | DTD/SECD | verificat |
| Codi local | LOC | Datastream | Identificador oficial de la borsa, amb prefix (p. ex. `UK:ASC`) | DTD/LOC | verificat |
| RIC | RIC | Datastream | RIC del mercat principal; altres mercats amb el sufix del codi de mercat | DTD/RIC | verificat |
| PermIDs | QPID, IPID, OPID | Datastream | PermID de cotització, d'instrument i d'organització (surten a «See also» de DTD/ISIN) | DTD/ISIN | verificat (només el nom) |
| Worldscope Permanent ID | WC06105 | Worldscope | Identificador permanent d'empresa o valor | DTD/WC06105 | verificat |
| Ticker I/B/E/S | WC06038; IBTKR | Worldscope; I/B/E/S a Datastream | Enllaç amb I/B/E/S; IBTKR porta el prefix `@:` | DTD/WC06038, DTD/IBTKR | verificat |
| País: classificació de Datastream | GEOGN / GEOGC / GEOG | Datastream | Domicili en crear l'IPO, amb excepcions (Bermudes, BVI, Caiman, Guernsey, Man, Jersey → lloc de l'IPO); metodologia revisada el novembre de 2023; es revisa periòdicament | DTD/GEOGN | verificat |
| País de domicili | CODON / CODOM / CODOC / DOISO | Datastream | «country of the legal domicile of a company's head office» | DTD/CODON | verificat |
| País de constitució | COINN / COINM / COINC / INISO | Datastream | «country in which the company is incorporated» | DTD/COINN | verificat |
| País de cotització | GEOLN / GEOL / GEOLC | Datastream | País de la cotització | DTD/GEOLN | verificat |
| País de l'emissor de l'ISIN | GGISN | Datastream | Les 2 primeres lletres de l'ISIN | DTD/GGISN | verificat |
| País de Worldscope | WC06027 (Nation Code), WC06026 (Nation, camp de l'adreça) | Worldscope | WC06027 = país en què se segueix l'empresa; en determina la divisa d'anàlisi | DTD/WC06027, WSG16 FAQ 8 | verificat |
| País de la seu (Workspace) | TR.HeadquartersCountry, TR.HQCountryCode, TR.HQAddressCountryISO | Workspace | Seu central | LSEG-ORG, LSEG-SYMB | verificat |
| Mercat | EXMNEM / EXNAME / EXDSCD; ISOMIC | Datastream | Mercat de cotització; el principal es tria per liquiditat. També hi ha el mercat anterior i la data del canvi (PEXMNEM, CDATE) | DTD/EXMNEM | verificat |
| Divisa del preu | PCUR; ISOCUR | Datastream | Codi de divisa de Datastream; ISO 4217 | DTD/PCUR, DTD/ISOCUR | verificat |
| Divisa dels comptes | WC06099 | Worldscope | Divisa en què es presenten els estats financers | DTD/WC06099 | verificat |
| Tipus d'instrument | TYPE | Datastream | EQ, ADR, GDR, CF, ET, ETC, ETN, INVT… | DTD/TYPE | verificat |
| Classificació RCS | TRAC (codi) / TRAD (descripció) | Datastream | Refinitiv Classification Scheme; «not available for any instruments delisted before» 2013 | DTD/TRAC, DTD/TYPE | verificat |
| Valor principal de l'empresa | MAJOR | Datastream | Y/N; un sol valor per empresa, «usually the initial security listed or largest by market cap» | DTD/MAJOR | verificat |
| Cotització principal o secundària | ISINID; PRIMQTE | Datastream | P/S; PRIMQTE dona el DSCD de la cotització principal | DTD/ISINID, DTD/PRIMQTE | verificat |
| Cotitzacions i valors vinculats | QTEALL / QTDALL; SECALL / SECAALL | Datastream | Totes les cotitzacions (QTDALL inclou les deslistades) i tots els valors de l'empresa, amb l'indicador Active/Dead | DTD/QTDALL, DTD/SECAALL | verificat |
| Cobertura | COV | Datastream | R/F/L/C/E/W/D/G; D = «Quote is delisted. Research data remains available» | DTD/COV | verificat |
| Estat | ESTAT | Datastream | ACT. / SUSP / DEAD | DTD/ESTAT | verificat |
| Inici de l'historial | BDATE | Datastream | Normalment, la data de cotització; al Regne Unit i Irlanda, un dia abans per carregar el preu de l'IPO; pot ser la data en què Datastream va començar a cobrir el mercat | DTD/BDATE | verificat |
| Data de l'últim preu | TIME | Datastream | «date of the last recorded close price (P)»; `TIME#(X(NOSH))` per a altres sèries | DTD/TIME | verificat |
| Data de baixa (valor / cotització) | DEADDT / QDEADDT | Datastream | DEADDT = data de baixa del valor, fixada per la cotització principal; QDEADDT = la de la cotització | DTD/DEADDT, DTD/QDEADDT | verificat |
| Data d'inactivitat de l'empresa | WC07015 | Worldscope | «the day on which a company became privately held, merged, liquidated, or otherwise became inactive» | DTD/WC07015 | verificat |
| Data d'inactivitat del valor | WC07012 | Worldscope | Data en què l'acció deixa d'existir | DTD/WC07012 | verificat |
| Estat de l'empresa i **motiu de la baixa** | WC00000 (nota N) | Worldscope | «The reason why the company became inactive can be found in Footnote N attached to Field 00000 Company Status» («Company inactive: Acquired by XYZ…») | WSG16 FAQ 18; DTD/WC00000 | verificat |
| Data de fundació | **WC18272** | Worldscope | «COMPANY FOUNDED DATE represents the date the company was founded» | DTD/WC18272 | verificat |
| Data de constitució | **WC18273** | Worldscope | «DATE OF INCORPORATION represents the date the company was incorporated» | DTD/WC18273 | verificat |
| Any de fundació (Workspace) | TR.OrgFoundedYear | Workspace | Candidat; surt com a «Organization Founded Year», amb valors, en codi de tercers (https://github.com/Krankile/eikon-wrapper, `Eikon API Examples.ipynb`) | — | no verificat |
| Valor amb diverses classes d'acció | WC11501 | Worldscope | «X» si l'empresa té o ha tingut més d'una classe d'acció ordinària | DTD/WC11501 | verificat |
| Classe d'acció | WC06005 | Worldscope | Nom de l'acció de què es donen preus i dividends | DTD/WC06005 | verificat |
| Tipus d'entitat | WC06100 | Worldscope | A (ADR), C (empresa), … | DTD/WC06100 | verificat |
| Classificació general | WC06010 | Worldscope | 01 Industrial … 06 Other Financial | DTD/WC06010 | verificat |
| ICB, 4 nivells | Indústria ICBIC/ICBIM/ICBIN; supersector ICBSSC/ICBSSM/ICBSSN; sector ICBSC/ICBSM/ICBSN; subsector ICBSUC/ICBSUM/ICBSUN | Datastream | FTSE Russell ICB: 11 indústries, 20 supersectors, 45 sectors i 173 subsectors (estructura actual) | DTD/ICBIN | verificat |
| Codi ICB (Worldscope) | WC07040 | Worldscope | Codi ICB | DTD/WC07040 | verificat |
| Sector de Datastream (nivell 6) | INDM (nom) / INDC (mnemònic) / INDG (codi); nivells superiors INDC2-INDC6 | Datastream | Classificació sectorial pròpia de Datastream | DTD/INDM | verificat |
| FTSE Actuaries (FTAG) | — | — | No hi ha pàgina (404) | DTD/FTAG | no verificat (no existeix) |
| TRBC, 5 nivells | TR1/TR1N (sector econòmic), TR2/TR2N (sector de negoci), TR3/TR3N (grup d'indústries), TR4/TR4N (indústria), TR5/TR5N (activitat) | Datastream | TRBC | DTD/TR1N…TR5N | verificat |
| TRBC (Workspace) | TR.TRBCEconomicSector, TR.TRBCBusinessSector, TR.TRBCIndustryGroup, TR.TRBCIndustry, TR.TRBCActivity (i les variants `…Code`) | Workspace | TRBC | LSEG-CHEAT | verificat |
| GICS (noms) | GDSCN, GDIGN, GDICN, GDSIN | Datastream | GICS de S&P i MSCI | DTD/GDSIN | verificat |
| GICS (codis numèrics) | — | Datastream | No he trobat els datatypes dels codis | — | no verificat |
| SIC | WC07021 (principal) … WC07028 | Worldscope | SIC dels EUA del 1987 | DTD/WC07021 | verificat |
| NACE / NAICS | TR.NACEClassification; TR.NAICSSector | Workspace | — | LSEG-SYMB | verificat (només el nom) |
| Data de l'IPO / de la primera cotització | TR.IPODate, TR.FirstTradeDate | Workspace | Candidats. Segons un fragment de cerca del fòrum de l'LSEG, TR.FirstTradeDate és el primer dia que hi ha preus a la plataforma, i no la data de cotització | — | no verificat |
| IPO (SDC, noves emissions) | TR.NIIsIpo, TR.NIIssueDate, TR.NIOfferPrice, TR.NIIssuer, TR.NIIssuerNation, TR.NIProceedsAmtInclOverallotSoldAllMkts | Workspace (Deals) | Univers `SCREEN(U(IN(DEALS)/*UNV:DEALSEQ*/), TR.NIIsIpo==true, …)` | LSEG-SCREEN | verificat |
| Data de baixa de la cotització (Workspace) | TR.RetireDate | Workspace | «Quote Retire Date» | LSEG-SYMB | verificat |
| Cotització principal (Workspace) | TR.PrimaryQuote, TR.PrimaryRIC | Workspace | «Primary Quote RIC», «Primary Issue RIC» | LSEG-SYMB | verificat |

**Accions mortes i deslistades per ISIN. Què és verificat:**
- El DSCD és permanent; l'ISIN i el SEDOL poden canviar (DTD/DSCD, DTD/SECD).
- WC06008 és un camp **actual**: no dona l'historial d'ISIN.
- PNAME/DNMC només donen l'últim canvi de nom.
- Datastream manté les dades de les cotitzacions deslistades (COV=D; ESTAT=DEAD; DEADDT/QDEADDT).
- Les llistes de Worldscope inclouen les empreses mortes, i «the entity's name in the output will contain the status (dead or delisted) and the date on which it entered the status» (BERN, cap. 9).
- Hi ha llistes de morts per país: `DEAD` + codi de país. A SCHMIDT, apèndix A.2: DEADOE (Àustria), DEADBG (Bèlgica), DEADDK, DEADFN, DEADFR, DEADBD1/DEADBD2 (Alemanya), DEADIR, DEADIT, DEADNL, DEADNW, DEADPT, DEADES, DEADSW (Suècia i Suïssa, tal com surt al text), DEADUK, DEADLX, DEADGR… També hi ha llistes `WSCOPE` + país (WSCOPEUK, WSCOPEFR…).
- SCHMIDT nota 6, citant Ince i Porter (2006, p. 470): «it is very likely that not all dead stocks are captured by the dead lists».

**No verificat:**
- El format exacte del sufix «DEAD - dd/mm/yy» del NAME. BERN el descriu, però sense el format.
- Si un ISIN antic (anterior a un canvi d'ISIN) resol directament a Datastream.
- Si es pot demanar per ISIN a DSWS: DSWS-PY només documenta mnemònics i RIC entre `<>`.

**Recomanació:** demanar a l'LSEG la taula de correspondència ISIN → DSCD (i → RIC, inclosos els RIC retirats, que porten el sufix `^`; a LSEG-CHEAT surt `SCG.N^A19`) per als 1.040 ISIN. Fer totes les peticions posteriors per DSCD. Per a cada empresa, retornar QTDALL i SECAALL per identificar les classes A/B i les preferents (MAJOR, ISINID, TYPE, WC11501, WC06005). La capitalització de l'empresa ha de ser MVC, que suma les classes.

### B. Sèries de mercat (diàries i mensuals; divisa local, USD i EUR)

**Divisa.** S'aplica `X(DT)~USD` / `X(DT)~EUR` a la línia de datatypes (p. ex. `X(RI)~EUR`). Es fan servir «spot exchange rates sourced from WMR, fixed at 16:00 UK time each day» (EXPR, «Converting to a different currency»). Els preus del Regne Unit són en penics (DTD/P).

| Camp | Codi | Definició (resum) | URL | Estat |
|---|---|---|---|---|
| Índex de rendiment total | RI | Dividends reinvertits al preu P de la data ex. Fora dels EUA i el Canadà, el DDE és des del 1988. RI#S no es recomana: cal fer servir RI#T o RI*PI#S/PI#S | DTD/RI; EXPR | verificat |
| RI net (Regne Unit) / tal com es paga | RN / RZ | RN exclou el crèdit fiscal del Regne Unit (fins al 2004); RZ fa servir el pagament de dividends encara que hi hagi una barreja de brut i net | DTD/RN, DTD/RZ | verificat |
| Preu ajustat | P | Tancament ajustat i omplert amb l'últim valor («padded»); sense omplir: P#S | DTD/P | verificat |
| Preu sense ajustar | UP | Sense ajustar; omplert; UP#S | DTD/UP | verificat |
| Índex de preu | PI | Base 100 a la BDATE | DTD/PI | verificat |
| Valor de mercat | MV | NOSH×P, **en milions** | DTD/MV | verificat |
| Valor de mercat de l'empresa | MVC | «summing the market values (MV) of all eligible securities issued by the company» | DTD/MVC | verificat |
| Accions | NOSH; NOSHC (empresa) | **En milers** | DTD/NOSH, DTD/NOSHC | verificat |
| Factor d'ajust | AF; AX (puntual); CAI | Acumulat cap enrere; l'últim valor = 1 | DTD/AF | verificat |
| Operacions corporatives | CA01…CA30, CC01…, CEXD, CEXT | Estàtics dels últims esdeveniments | DTD/AF | verificat (només els noms) |
| Volum | VO (ajustat, sense omplir); UVO; VP (omplert) | **En milers** | DTD/VO, DTD/UVO, DTD/VP | verificat |
| Volum en valor | VA | En milers, en la divisa de cotització | DTD/VA | verificat |
| Nombre d'operacions | NT | Operacions del dia | DTD/NT | verificat |
| Preu / valor comptable | PTBV | Fa servir WC05476 (no EUA) | DTD/PTBV | verificat |
| Rendiment per dividend | DY | DPS/P en % | DTD/DY | verificat |
| Oferta / demanda | PB / PA | Sense omplir; PBP/PAP omplerts | DTD/PB, DTD/PA | verificat |
| Dividend per acció (12 mesos) | DPS | Dividend anualitzat dels últims 12 mesos | DTD/DPS | verificat |
| Dividend ajustat a la data ex | DDE | Ajustat i guardat a la data ex | DTD/DDE | verificat |
| Data ex / anunci / pagament (sèrie a la data ex) | XDDE / ANDE / PYDE; tipus DTE; marca fiscal DTAXE | Llista de DTD/DY | DTD/DY | verificat (noms) |
| Dividend sense ajustar | UDDE | Incoherència: la llista de DTD/DY diu «based on Ex-Date», el títol de DTD/UDDE diu «payment date» | DTD/UDDE | verificat (amb aquesta reserva) |
| Free float | NOSHFF | % lliure; = 100 − (NOSHGV+NOSHCO+NOSHPF+NOSHIC+NOSHEM+NOSHOF); llindar del 5 %; mensual («stored … on the first weekday of the month»); «histories going back to 1997» | DTD/NOSHFF | verificat |
| Participacions estratègiques | NOSHST (= NOSHSA + NOSHSP) | % estratègic | DTD/NOSHST | verificat |
| Empleats **i famílies** | NOSHEM | «held by company employees, or by those with a substantial position … that provides significant voting power … (typically family members)». **Útil per al control familiar o del fundador** | DTD/NOSHEM | verificat |
| Participacions creuades | NOSHCO | % que té una empresa en una altra | DTD/NOSHCO | verificat |
| Govern | NOSHGV | % | DTD/NOSHGV | verificat |
| Societat d'inversió | NOSHIC | % estratègic a llarg termini | DTD/NOSHIC | verificat |
| Fons de pensions | NOSHPF | % | DTD/NOSHPF | verificat |
| Altres | NOSHOF | % | DTD/NOSHOF | verificat |
| Estrangers | NOSHFR | % de residents en un altre país | DTD/NOSHFR | verificat |
| Free float alternatiu (Ownership Group) | NOSHAF, NOSHSS, AFNOSH, SSNOSH; NOSHCH (closely held, mensual, sense llindar) | Free float sense llindar del 5 % | DTD/NOSHFF, DTD/NOSHCH | verificat |
| Capitalització del free float | MVFF | MV×NOSHFF/100, en milions | DTD/MVFF | verificat |

**Baixa de borsa.**
- P està omplert: després de la baixa es repeteix l'últim valor. Per tallar-ho: `P#S`, o `#T` («unpads values only after the latest real value») (EXPR, «Unpadding values»).
- TIME dona la data de l'últim preu, DEADDT/QDEADDT la data de baixa i ESTAT=DEAD l'estat.
- **El motiu:** Worldscope, nota N de WC00000.
- **El preu de l'OPA i les dates:** M&A de Workspace (bloc H). Datastream no té cap rendiment de baixa (delisting return) en cap font oberta que hagi trobat: s'ha de construir.

**Índexs de referència.** RIC verificats a STOXX-FS, «Versions and symbols»:

| Versió | ISIN | Símbol | RIC |
|---|---|---|---|
| Preu, EUR | EU0009658202 | SXXP | .STOXX |
| Net Return, EUR | EU0009658210 | SXXR | .STOXXR |
| Gross Return, EUR | CH0102635015 | SXXGR | .SXXGR |
| Preu, USD | EU0009659044 | SXXL | .STOXXD |
| Net Return, USD | EU0009659051 | SXXV | .STOXXDR |
| Gross Return, USD | CH0148120675 | SXXGV | .SXXGV |

- A DSWS es pot demanar un RIC entre `<>` (DSWS-PY: «can be done with RIC instead as long as it is enclosed in <>»).
- El mnemònic de Datastream de l'índex: **no verificat**. Candidat: DJSTOXX, deduït de la llista LDJSTOXX.
- MSCI Europe: **no verificat** (ni el mnemònic ni el RIC).

**Taxa sense risc i tipus de canvi.** No he pogut verificar cap mnemònic de Datastream (Euribor a 1 mes, lletres alemanyes a 1 i 3 mesos, €STR/EONIA, T-bill dels EUA a 1 mes, WM/Refinitiv). EXPR només diu que se sol fer servir el rendiment de les lletres del Tresor a 3 mesos, o l'Euribor o el LIBOR on no hi ha mercat de lletres. Per a la conversió, n'hi ha prou amb `~EUR`/`~USD`. **Recomanació:** demanar a l'LSEG que hi posi el mnemònic, o fer servir fonts públiques (BCE, French Data Library), cosa que s'ha de comprovar a part.

**Constituents històrics del STOXX Europe 600.**
- La llista de Datastream es diu **LDJSTOXX**: «STOXX 600 – LDJSTOXX» (SAFE).
- Regla de les llistes datades: «prepending the capital letter L in front of the index' mnemonic … To obtain the composition at a specific date we append the month and the year in a two-digit format» (p. ex. LSWISSMI0908) (BERN, cap. 8). Per tant, el candidat és **LDJSTOXXmmaa** (p. ex. LDJSTOXX1016), però el nom datat concret **no està verificat**: cal comprovar-lo a Navigator.
- A DSWS, les llistes només es poden demanar en mode snapshot, una sola llista per petició i amb el sufix `|L` (DSWS-PY).
- Alternativa a Workspace: `TR.IndexJLConstituentRIC`, `TR.IndexJLConstituentName` i `TR.IndexJLConstituentChangeDate.change` sobre el RIC de l'índex, amb `SDate`/`EDate` i `IC=B` (LSEG-CHEAT, exemple amb `.SPX`). Amb `.STOXX` no està provat.

### C. Dades anuals de Worldscope

- **Unitats:** «for NOSH (Number of Shares) and WC01001 (Sales or Revenues), NOSH#U and WC01001#U return "1000", meaning Thousands»; MV#U = milions (EXPR, «How to determine the units/scale»). Les partides monetàries de Worldscope a Datastream són, doncs, **en milers**, en la divisa d'anàlisi. Cal comprovar cada partida amb `#U`.
- **Divisa:** la divisa d'anàlisi és la del país de WC06027. Si els estats financers són en una altra divisa, Worldscope els converteix: «converts them to local currency using the exchange rate(s) given in the statements» (camps 18214 i 18215) (WSG16 FAQ 8). La divisa original és WC06099.
- **Data:** WC05350 (data de tancament de l'exercici).
- **Data de publicació:** WC05905 a les sèries anuals «generally not available prior to 1992»; a les intermèdies, des del 2001 per a les empreses de fora dels EUA (DTD/WC05905).

Totes les files següents tenen l'estat **verificat**, amb la pàgina DTD/WCxxxxx com a URL.

| Codi | Nom oficial |
|---|---|
| WC05350 | Date Of Fiscal Period End |
| WC06099 | Currency Of Document |
| WC05905 | Earnings Per Share Report Date – Fiscal Period End |
| WC05901-WC05904 | EPS Report Date – First, Second, Third and Fourth Quarter |
| WC07536 | Accounting Standards Followed (01 locals, 02 internacionals, 03 US GAAP…) |
| WC02999 | Total Assets |
| WC03501 | Common Equity |
| WC03451 | Preferred Stock |
| WC03263 | Deferred Taxes |
| WC03995 | Total Shareholders' Equity (= preferents + capital comú) |
| WC03426 | Minority Interest (Balance Sheet) |
| WC03351 | Total Liabilities |
| WC03255 | Total Debt |
| WC03251 | Long Term Debt |
| WC03051 | Short Term Debt & Current Portion of LTD |
| WC02001 | Cash & Short Term Investments |
| WC02201 | Current Assets – Total |
| WC03101 | Current Liabilities – Total |
| WC02051 | Receivables (Net) |
| WC02101 | Inventories – Total |
| WC02501 | Property, Plant And Equipment – Net |
| WC02301 | PP&E – Gross |
| WC02649 | Total Intangible Other Assets – Net |
| WC18280 | Goodwill/Cost In Excess Of Assets Purchased, Net |
| WC02502 | Goodwill – Gross |
| WC01001 | Net Sales Or Revenues |
| WC01051 | Cost Of Goods Sold |
| WC01100 | Gross Income |
| WC01101 | Selling, General & Administrative Expenses |
| WC01151 | Depreciation, Depletion and Amortization |
| WC01250 | Operating Income |
| WC18191 | EBIT |
| WC18198 | EBITDA |
| WC18155 | Operating EBITDA |
| WC01251 | Interest Expense On Debt |
| WC01401 | Pre-tax Income |
| WC01451 | Income Taxes |
| WC01551 | Net Income Before Extraordinary Items/Preferred Dividends |
| WC01706 | Net Income After Preferred Dividends |
| WC01751 | Net Income Used To Calculate EPS |
| WC01201 | Research And Development Expense |
| WC02504 | **Development Costs – Net** (R+D capitalitzat; WC02505 brut, WC02506 amortització acumulada, a WSG16) |
| WC04601 | Capital Expenditure |
| WC04860 | Net Cash Flow – Operating Activities |
| WC04201 | Funds From Operations |
| WC04551 | Cash Dividends Paid – Total |
| WC05376 | Common Dividends (Cash) |
| WC05101 | Dividends Per Share |
| WC05201 | Earnings Per Share |
| WC05476 | Book Value Per Share |
| WC05491 | Book Value – Outstanding Shares – Fiscal |
| WC05301 | Common Shares Outstanding |
| WC05001 | Market Price – Year End |
| WC08001 | Market Capitalization |
| WC18100 | Enterprise Value |
| WC18199 | Net Debt |
| WC07011 | Employees |
| WC08301 | Return On Equity – Total (%) |
| WC08326 | Return On Assets |
| WC08316 | Operating Profit Margin |
| WC08021 | Closely Held Shares (%) |
| WC05475 | Closely Held Shares (inclou «Shares held by Individuals/Insiders» i els creuats; exclou els fons, etc.) |
| WC11501 | Indicator – Multiple Share Company |
| WC06005 | Type Of Share |
| WC07230 | Total Assets (U.S.$) |
| WC07240 | Net Sales Or Revenues (U.S.$) |
| WC07210 | Market Capitalization (U.S.$) |
| WC07220 | Common Equity (U.S.$) |
| WC09704 | Market Capitalization/Common Equity |
| WC03480 | Common Stock |
| WC03499 | Treasury Stock |
| WC04251 | Net Proceeds From Sale/Issue Of Common & Preferred |
| WC04751 | Common/Preferred Redeemed, Retired, Converted |
| WC03063 | Income Taxes Payable |
| WC03040 | Accounts Payable |
| WC03273 | Other Liabilities |
| WC02652 | Other Assets |
| WC02256 | Investments In Associated Companies |
| WC04001 | Net Income/Starting Line |
| WC04049 | Depreciation and Depletion (Cash Flow) |
| WC04831 | Funds From/For Other Operating Activities |
| WC04851 | Increase/Decrease In Cash and ST Investments |
| WC01301 | Reserves – Increase/Decrease |

**Partides per als factors.** Les fórmules són una proposta de treball; els codis estan verificats.
- **Book equity (FF):** WC03501, WC03263, WC03451, WC03995 i WC03426.
- **Rendibilitat operativa (FF 2015):** WC01001 − WC01051 − WC01101 − WC01251, sobre el book equity.
- **Rendibilitat bruta:** (WC01001 − WC01051) / WC02999, o WC01100.
- **Inversió:** creixement de WC02999.
- **Acumulacions (accruals):** canvis de WC02201, WC02001, WC03101, WC03051, WC03063 i WC01151; o bé WC01551 − WC04860.
- **Emissió neta d'accions:** NOSH×AF de Datastream, o WC05301; WC04251, WC04751.
- **Q de Tobin:** l'expressió global 168E de Datastream és `(X(MVC)*1000.000+PAD#(X(WC03451)~PCUR,C)+PAD#(X(WC03251)~PCUR,C)+PAD#(X(WC03051)~PCUR,C))/PAD#(X(WC02999)~PCUR,C)` (EXPR, «Tobin's Q»).

### D. Analistes (I/B/E/S)

| Camp | Codi | Producte | URL | Estat |
|---|---|---|---|---|
| BPA FY1: mitjana / mediana / nombre / desviació / màxim / mínim / CV | EPS1MN / EPS1MD / EPS1NE / EPS1SD / EPS1HI / EPS1LO / EPS1CV | Datastream (I/B/E/S) | DTD/EPS1MN…DTD/EPS1CV | verificat |
| Revisions FY1 (a l'alça / a la baixa des del valor mensual anterior) | EPS1UP / EPS1DN | Datastream | DTD/EPS1UP, DTD/EPS1DN | verificat |
| BPA FY2: mitjana / nombre | EPS2MN / EPS2NE | Datastream | DTD/EPS2MN, DTD/EPS2NE | verificat |
| Data de tancament de FY1 / FY2 | EPS1D / EPS2D | Datastream | DTD/EPS1D, DTD/EPS2D | verificat |
| Consens de l'exercici en curs (mitjana) | EPS1 | Datastream | DTD/EPS1 | verificat |
| Creixement a llarg termini: mitjana / nombre | LTMN / LTNE («I/B/E/S place more importance on the median») | Datastream | DTD/LTMN, DTD/LTNE | verificat |
| Nombre de recomanacions | RECNO | Datastream | DTD/RECNO | verificat |
| Recomanació mitjana | RECMN (404); `TR.RecMean` | Workspace | LSEG-CHEAT | TR.RecMean verificat; datatype de Datastream no verificat |
| Preu objectiu: mitjana / mediana / nombre | PTMN / PTMD / PTNE | Datastream | DTD/PTMN… | verificat |
| Accions segons I/B/E/S | IBNOSH (milions) | Datastream | DTD/IBNOSH | verificat |
| BPA consens (Workspace) | TR.EPSMean, TR.EPSMedian, TR.EPSHigh, TR.EPSLow, TR.EpsSmartEst; TR.LTGMean; TR.PriceTargetMean | Workspace | LSEG-CHEAT | verificat |
| BPA real i data d'anunci | TR.EPSActReportDate (paràmetres `Period=FQ0`, `Frq=FQ` en codi de tercers) | Workspace | — | no verificat |
| Data dels resultats (Worldscope) | WC05905 (anual), WC05901-WC05904 (trimestrals) | Worldscope | DTD/WC05905 | verificat |
| BPA real (I/B/E/S a Datastream) | No he trobat cap pàgina (EPSA, A1EPS i EPS0 donen 404) | — | — | no verificat |

**Consens històric en sèrie mensual.** EPS1MN, EPS1NE, EPS1SD… es demanen com a sèrie temporal amb `freq='M'` (DSWS-PY mostra EPS1MN amb `freq='D'`). EPS1UP es defineix «since Last Monthly Values», cosa que indica una actualització mensual. FY1 és sempre l'exercici no publicat de cada data: cal guardar EPS1D per alinear-ho.

### E. Propietat

| Camp | Codi | Producte | URL | Estat |
|---|---|---|---|---|
| Accionistes (consolidat) | `ownership.consolidated.investors`: TR.InvestorFullName, TR.InvestorType, TR.PctOfSharesOutHeld, TR.SharesHeld, TR.SharesHeldChange, TR.HoldingsDate | Workspace Ownership | LSEG-OWN | verificat |
| Historial d'accionistes | `ownership.consolidated.shareholders_history_report(…, Frequency.MONTHLY, …)`: també TR.InvParentType («Strategic Entities»…), TR.InvestorRegion, TR.InvInvmtOrientation, TR.FilingType | Workspace Ownership | LSEG-OWN | verificat |
| Desglossament per tipus d'inversor | TR.CategoryOwnershipPct, TR.CategoryInvestorCount, TR.InstrStatCatSharesHeld. Tipus que hi surten: Corporation, Individual Investor, Sovereign Wealth Fund, Pension Fund, Bank and Trust, Hedge Fund, Private Equity, Venture Capital, Foundation… | Workspace Ownership | LSEG-OWN | verificat |
| Free float i estratègics (Workspace) | TR.FreeFloat, TR.FreeFloatPct, TR.SharesOutstanding, TR.SharesHeldByStrategicInvestors | Workspace | LSEG-ORG | verificat |
| Insiders (CEO inclòs) | `ownership.insider.shareholders_report` (Insider Full Name…), `ownership.insider.transaction_report` | Workspace Ownership | LSEG-INS | verificat (només els mòduls i les columnes de l'exemple) |
| Fins on arriba l'historial i com cobreix Europa | — | — | — | no verificat |
| Drets de vot: classe dual, límit de vot, golden share | TR.DifferentVotingRightShare, TR.PolicyEqualVotingRight, TR.VotingCap, TR.VotingCapPctage, TR.VetoPowerGoldenShare, TR.EliminationCumVotingRights, TR.CompanyCrossShareholding, TR.AnalyticEqualShareholderRights | Workspace ESG | LSEG-ESGCAT | verificat (només el nom; la definició no l'he llegida) |
| Alternativa a Datastream | NOSHEM, NOSHST, NOSHCH; WC05475/WC08021 | Datastream / Worldscope | blocs B i C | verificat |

### F. Consellers i directius (només per contrastar per script la sèrie de CEO feta a mà)

Cap d'aquests camps no és a cap font oficial que hagi pogut obrir: tots són **no verificats**.
- **Candidats** (de fragments de cerca del fòrum de l'LSEG, que no s'ha pogut obrir, i d'un document de tercers, https://github.com/jjanon-git/nl2api/blob/4dfd54937c5374f9a285301c2210a7a7cc312819/docs/api-reference/officers-directors.md): TR.ODOfficerFullName, TR.ODOfficerFirstName, TR.ODOfficerLastName, TR.ODOfficerPositionDesc, TR.ODOfficerPositionStartDate, TR.ODOfficerPositionEndDate, TR.ODOfficerPersonAge, TR.OfficerName, TR.OfficerTitle, TR.OfficerTitleSince, TR.OfficerAge, TR.CEOName, TR.ChairmanName.
- **Paràmetres** citats als fragments: `ODRnk=ALL` (o `R1:R100`), `ODStatus=Active,Inactive`, `ODRole`, `ODType`.
- **Advertència** (fragments del fòrum, no verificat): els usuaris diuen que amb l'API només obtenen l'últim càrrec, i que l'historial complet només es veu a l'aplicació Officers & Directors de Workspace.
- **Camp de fundador:** no n'he trobat cap.

**Recomanació:** demanar expressament a l'LSEG un extracte històric d'Officers & Directors (persona, PermID de persona, càrrec, data d'inici, data de fi, edat) per als 1.040 ISIN, del 2016 al 2025, en lloc de dependre de l'API.

### G. Govern corporatiu (LSEG ESG)

- **Camps verificats (només el nom)** a LSEG-ESGCAT: TR.BoardSize, TR.AnalyticIndepBoard, TR.AnalyticStrictlyIndepBoard, TR.AnalyticNonExecBoard, TR.AnalyticCEOChairmanSeparation, TR.CEOBoardMember, TR.ChairmanExCEO, TR.BoardStructureType, TR.ClassifiedBoard, TR.StaggeredBoard, TR.BoardTermDuration, TR.AnalyticAntiTakeoverDevices, TR.PoisonPill, TR.PoisonPillAdoptionDate, TR.GoldenParachute, TR.VetoPowerGoldenShare, TR.DifferentVotingRightShare, TR.VotingCap, TR.VotingCapPctage, TR.AdvanceNoticeShareholderProposal, TR.BoardSuccessionPlan, TR.CEOCompTSR, TR.TRESGScore, TR.GovernancePillarScore(Grade)…
- **Cobertura** (ESG-METH): «circa 14,500 public entities with time series from 2002»; «back to fiscal year 2002 for approximately 1,000 companies (mainly US and European)».
- **No verificat:** les definicions de cada camp i els datatypes equivalents de Datastream.

### H. Altres camps necessaris

| Necessitat | Camp | Estat |
|---|---|---|
| Liquiditat i dies amb negociació | VO, VA, NT; dies amb rendiment zero a partir de P#S/RI | verificat (DTD/VO, DTD/VA, DTD/NT) |
| Cotització principal | ISINID=P, PRIMQTE, MAJOR=Y; TR.PrimaryQuote | verificat |
| ADR i GDR | TYPE ∈ {ADR, GDR}; WC06100=A | verificat |
| Historial de pertinença a l'índex | LDJSTOXX + mmaa; TR.IndexJLConstituent* | llista verificada; noms datats no verificats |
| Data i preu de l'IPO | BDATE; TR.NIIssueDate, TR.NIOfferPrice | verificat |
| M&A (SDC): data d'anunci, estat, adquirent, valor | TR.MnARelatedAnnDate, TR.MnAStatus (p. ex. 'C'), TR.MNASDCDealNumber, TR.MnARelatedAcquiror, TR.MnADealValue; univers `SCREEN(U(IN(DEALS)/*UNV:DEALSMNA*/)…)` | verificat (LSEG-DQ, LSEG-SCREEN) |
| M&A: objectiu, data efectiva, preu per acció, contraprestació | Candidats TR.MnATarget, TR.MnAAcquiror, TR.MnAAnnDate, TR.MnAEffectiveDate, TR.MnATargetNation, TR.MnATargetPublicStatus. Segons la mateixa nota de tercers, «TR.MnAPricePerShare» és invàlid (https://github.com/edwinhu/workflows, `skills/lseg-data/references/mna.md`) | no verificat |
| Rendiment de baixa | No existeix com a camp; es construeix amb el preu de l'oferta (M&A) i l'últim P#S | no verificat (cap font) |
| Ajust per diverses classes | MVC, NOSHC, WC11501 | verificat |

## 4. Filtres de qualitat de dades (citats)

**Filtres estàtics** (SCHMIDT, secció 2): «keep major listings (MAJOR="Y"), stocks located in the domestic market (e.g. GEOGN="UNITED STATES" …) and firms of the equity type (TYPE="EQ")». També: llistes de recerca, de morts i de Worldscope, i dades des del 1985.

**Filtres dinàmics** (SCHMIDT, taula 1, reproduïda literalment; cita Ince i Porter 2006):
- S01: elimina tots els rendiments zero (del RI) des del final de la mostra fins al primer rendiment no nul (I&P p. 465).
- S02: el mateix amb el PI.
- S03: «Penny-stocks» amb un preu sense ajustar inferior a una unitat de la moneda local (I&P p. 473).
- S04: posa a buit els rendiments si el preu és superior a 1.000.000.
- S05: si un dividend és més gran que la meitat del preu ajustat, el divideix per un valor fix.
- S06/S07: reconstrueix el RI amb el preu i els dividends si falta, o si la diferència és «greater than 0.5 in absolute terms» (I&P p. 473).
- S08: valor de mercat inconsistent (>0.5).
- **S09: rendiment superior al 890 % → buit.**
- **S10: «We delete the returns for which Rt or Rt-1 is greater than 300% and (1+Rt)(1+Rt-1)-1 is less than 50% (cf. Ince and Porter, 2006, p. 473-474, fn. 4)».**
- S11: només cotitzacions domèstiques (mnemònic de mercat).
- S12: buscar a l'ENAME «pref», «prf», «%», «duplicate» i «dupl» (I&P p. 471).

**Landis i Skouras (2021).** Original no obert. Descripció secundària d'Akbari, Bauer, Neuenkirch i Umlandt (2025), que apliquen els seus filtres (https://www.econstor.eu/bitstream/10419/333483/1/1935947923.pdf, secció 2.2):
- **Filtres estàtics:** exclouen les accions mal classificades (preferents, fons, DR, warrants), les cotitzacions creuades i múltiples (només la principal), les que cotitzen en divisa no domèstica i les que tenen la seu fora del país.
- **Filtres sobre el RI:** exclouen les accions sense RI; les que tenen ≥95 % dels rendiments diaris no nuls del mateix signe; les que tenen menys de 120 rendiments diaris vàlids; les que tenen més d'un 95 % de rendiments zero; les que tenen una volatilitat diària superior al 40 %; i les que tenen una desviació diària inferior a 0,01.
- **Filtres per dia:** eliminen les observacions d'una acció deslistada després de 10 observacions omplertes seguides; les seqüències de 30 o més dies amb el preu sense canvis; les reversions de més del 100 % seguides d'una caiguda de més del 50 %; els dies en què menys del 0,5 % de les accions tenen un rendiment vàlid; els preus zero o negatius; i les penny stocks (quartil inferior mensual del preu sense ajustar).
- Cal verificar els llindars a l'original abans de citar-los.

**Griffin, Kelly i Nardari (2010)** i **Hanauer i Windmüller**: no verificats (accés tancat). Ince i Porter (2006, p. 465) i la regla de l'1 $, segons Rossi (2011), MPRA 38303: «Ince and Porter (2006) exclude stocks trading below 1$» (https://mpra.ub.uni-muenchen.de/38303/1/MPRA_paper_38303.pdf).

## 5. Límits i consells d'extracció

- **DSWS** (DSWS-LIM, DSWS-PY): màxim 50 instruments i 50 datatypes per petició, amb un màxim de 100 instruments × datatypes. GetDataBundle: 20 subpeticions i 500 elements en total. «There is no limit on history, frequency». Desktop: 10 milions de punts de dades al mes; el consum es pot consultar amb `tickers='STATS', fields=['DS.USERSTATS']`.
- **Llistes:** només en mode snapshot, una per petició, amb el sufix `|L`; les expressions porten el sufix `|E`. La substitució de símbol `X` aplica l'expressió a cada instrument (p. ex. `fields=['X(RI)~EUR']`).
- **Datastream for Office:** «One request can only encompass 1'000 series». Per a peticions més grans s'han de fer servir *request tables* (BERN, 2017, secció 7).
- **Llarg o ample:** DatastreamPy retorna un DataFrame ample, amb columnes multiíndex instrument × datatype, que es pot transposar (DSWS-PY, «Transposing»). Per a 1.040 empreses × 10 anys, el més pràctic és fer lots de 50 DSCD × 2 datatypes i convertir-ho a format llarg en local.
- **Omplert o no:** P, UP i RI estan omplerts; VO, PB i PA no. Cal fer servir `#S` o `#T`, i per al RI, `RI#T` o `RI*PI#S/PI#S` (EXPR).
- **Escala:** el sufix `#U` dona la unitat (EXPR).
- **Worldscope en mensual:** alinear amb WC05350 i un desfasament (SCHMIDT fa servir WC05350 «to break down the yearly information into a monthly frequency»).

## 6. Taula final

| Camp | Codi | Producte | Freqüència | Estat |
|---|---|---|---|---|
| Codi Datastream | DSCD | DS | estàtic | verificat |
| ISIN / SEDOL / RIC / LOC / MNEM | ISIN / SECD / RIC / LOC / MNEM | DS | estàtic | verificat |
| ID permanent de Worldscope | WC06105 | WS | estàtic | verificat |
| Nom / nom ampliat / nom anterior | NAME / ENAME / PNAME, DNMC | DS | estàtic | verificat |
| País (DS / domicili / constitució / cotització / ISIN) | GEOGN / CODON / COINN / GEOLN / GGISN | DS | estàtic | verificat |
| País de la seu | TR.HeadquartersCountry | Workspace | estàtic | verificat |
| Mercat | EXMNEM / EXNAME | DS | estàtic | verificat |
| Divisa | PCUR / ISOCUR; WC06099 | DS / WS | estàtic / anual | verificat |
| Tipus / valor principal / cotització principal | TYPE / MAJOR / ISINID, PRIMQTE | DS | estàtic | verificat |
| RCS | TRAC / TRAD | DS | estàtic | verificat |
| Cotitzacions i valors vinculats | QTDALL / SECAALL | DS | estàtic | verificat |
| Estat / cobertura | ESTAT / COV | DS | estàtic | verificat |
| Inici / últim preu / baixa | BDATE / TIME / DEADDT, QDEADDT | DS | estàtic | verificat |
| Inactiu (empresa / valor) | WC07015 / WC07012 | WS | estàtic | verificat |
| Motiu de la baixa | WC00000 nota N | WS | estàtic | verificat |
| Data de fundació | WC18272 | WS | estàtic | verificat |
| Data de constitució | WC18273 | WS | estàtic | verificat |
| Any de fundació | TR.OrgFoundedYear | Workspace | estàtic | no verificat |
| Diverses classes / classe | WC11501 / WC06005 | WS | estàtic | verificat |
| ICB (4 nivells) | ICBIC…ICBSUN; WC07040 | DS / WS | estàtic | verificat |
| TRBC | TR1-TR5, TR1N-TR5N | DS | estàtic | verificat |
| GICS (noms) | GDSCN / GDIGN / GDICN / GDSIN | DS | estàtic | verificat |
| GICS (codis) | — | DS | estàtic | no verificat |
| SIC | WC07021 | WS | estàtic | verificat |
| Data de l'IPO | TR.IPODate / TR.FirstTradeDate | Workspace | estàtic | no verificat |
| IPO (SDC) | TR.NIIssueDate, TR.NIOfferPrice, TR.NIIsIpo | Workspace Deals | esdeveniment | verificat |
| Rendiment total | RI (RN, RZ) | DS | diària / mensual | verificat |
| Preu ajustat / sense ajustar / índex | P / UP / PI | DS | diària / mensual | verificat |
| Valor de mercat (valor / empresa) | MV / MVC | DS | diària / mensual | verificat |
| Accions (valor / empresa) | NOSH / NOSHC | DS | diària | verificat |
| Factor d'ajust | AF (AX, CAI) | DS | diària | verificat |
| Volum / volum en valor / operacions | VO, UVO, VP / VA / NT | DS | diària | verificat |
| Oferta / demanda | PB / PA | DS | diària | verificat |
| PTBV / DY / DPS | PTBV / DY / DPS | DS | diària | verificat |
| Dividends a la data ex | DDE, XDDE, ANDE, PYDE | DS | esdeveniment | verificat |
| Dividend sense ajustar | UDDE | DS | esdeveniment | verificat (definició incoherent) |
| Free float i components | NOSHFF, NOSHST, NOSHEM, NOSHCO, NOSHGV, NOSHIC, NOSHPF, NOSHOF, NOSHFR, MVFF | DS | mensual (des del 1997) | verificat |
| Closely held | NOSHCH; WC05475, WC08021 | DS / WS | mensual / anual | verificat |
| Conversió de divisa | `X(DT)~USD`, `X(DT)~EUR` | DS | — | verificat |
| STOXX 600 (RIC i ISIN de les 6 versions) | .STOXX, .STOXXR, .SXXGR, .STOXXD, .STOXXDR, .SXXGV | Workspace / DS (`<RIC>`) | diària | verificat |
| Mnemònic de DS del STOXX 600 | DJSTOXX (deduït) | DS | diària | no verificat |
| MSCI Europe | — | DS | diària | no verificat |
| Constituents del STOXX 600 | LDJSTOXX | DS | snapshot | verificat |
| Constituents datats | LDJSTOXXmmaa (per regla) | DS | snapshot | no verificat |
| Joiners / leavers | TR.IndexJLConstituentRIC, TR.IndexJLConstituentChangeDate | Workspace | esdeveniment | verificat (només el camp) |
| Taxa sense risc / tipus de canvi | — | DS | diària / mensual | no verificat |
| Partides comptables (secció C) | WC… (llista de la secció C) | WS | anual | verificat |
| Data de tancament / de publicació | WC05350 / WC05905 | WS | anual | verificat |
| R+D capitalitzat | WC02504 (WC02505, WC02506) | WS | anual | verificat |
| Q de Tobin | expressió 168E | DS | anual | verificat |
| Consens BPA FY1 i FY2 | EPS1MN, EPS1MD, EPS1NE, EPS1SD, EPS1HI, EPS1LO, EPS1CV, EPS1UP, EPS1DN, EPS2MN, EPS2NE, EPS1D, EPS2D | DS (I/B/E/S) | mensual | verificat |
| Creixement a llarg termini | LTMN, LTNE | DS (I/B/E/S) | mensual | verificat |
| Recomanacions (nombre) | RECNO | DS (I/B/E/S) | mensual | verificat |
| Recomanació mitjana | TR.RecMean (Workspace) | Workspace | — | verificat |
| Recomanació mitjana | — | DS | — | no verificat |
| Preu objectiu | PTMN, PTMD, PTNE; TR.PriceTargetMean | DS / Workspace | mensual | verificat |
| Data d'anunci dels resultats (I/B/E/S) | TR.EPSActReportDate | Workspace | trimestral | no verificat |
| BPA real (I/B/E/S a DS) | — | DS | — | no verificat |
| Accionistes per data | TR.InvestorFullName, TR.InvestorType, TR.SharesHeld, TR.PctOfSharesOutHeld, TR.HoldingsDate (`shareholders_history_report`) | Workspace Ownership | mensual | verificat |
| Insiders | `ownership.insider.*` | Workspace Ownership | esdeveniment | verificat |
| Classe dual i límits de vot | TR.DifferentVotingRightShare, TR.VotingCap, TR.VetoPowerGoldenShare… | Workspace ESG | anual | verificat (només el nom) |
| Historial de CEO i consellers | TR.ODOfficer* (candidats) | Workspace O&D | — | no verificat |
| Indicador de fundador | — | — | — | no verificat (no existeix en cap font) |
| Mida del consell, independents, dualitat, CEO al consell, defenses antiOPA | TR.BoardSize, TR.AnalyticIndepBoard, TR.AnalyticCEOChairmanSeparation, TR.CEOBoardMember, TR.AnalyticAntiTakeoverDevices, TR.ClassifiedBoard, TR.StaggeredBoard, TR.PoisonPill | Workspace ESG | anual (des del FY2002) | verificat (només el nom) |
| M&A (anunci, estat, adquirent, valor) | TR.MnARelatedAnnDate, TR.MnAStatus, TR.MnARelatedAcquiror, TR.MnADealValue, TR.MNASDCDealNumber | Workspace Deals | esdeveniment | verificat |
| M&A (objectiu, data efectiva, preu per acció) | TR.MnATarget, TR.MnAEffectiveDate… | Workspace Deals | esdeveniment | no verificat |

## 7. Què no he pogut verificar

1. Si DSWS i Datastream for Office accepten l'ISIN directament com a codi de sèrie (inclosos els ISIN antics o canviats), i el format exacte del sufix «DEAD» al NAME.
2. El mnemònic de Datastream del STOXX Europe 600 (candidat DJSTOXX) i de les seves versions de rendiment total i net en EUR i USD; el mnemònic de l'MSCI Europe; i els noms concrets de les llistes datades (LDJSTOXXmmaa).
3. Els mnemònics de les taxes sense risc (Euribor a 1 mes, lletres alemanyes a 1 i 3 mesos, €STR/EONIA, T-bill dels EUA a 1 mes) i dels tipus de canvi WM/Refinitiv; els codis curts de divisa `~U$` i `~E`.
4. Els datatypes dels codis numèrics GICS; si ICB i TRBC tenen historial (point-in-time) o només el valor actual.
5. A Datastream: el datatype de la recomanació mitjana d'I/B/E/S, el BPA real d'I/B/E/S i la seva data d'anunci. A Workspace: `TR.EPSActReportDate`.
6. Els camps de Workspace TR.OrgFoundedYear, TR.IPODate, TR.FirstTradeDate i TR.CEOName.
7. Tots els camps d'Officers & Directors, el seu historial per API, i si existeix un indicador de fundador (no l'he trobat).
8. Fins on arriba l'historial d'Ownership de Workspace i la seva cobertura a Europa.
9. Les definicions dels camps de govern d'ESG (només he verificat els noms) i els seus equivalents a Datastream.
10. Els camps de l'objectiu en M&A: objectiu, data efectiva, preu per acció, contraprestació i prima.
11. Els llindars originals de Landis i Skouras (2021), de Griffin, Kelly i Nardari (2010) i de Hanauer i Windmüller. Els d'Ince i Porter (2006) només els he llegit a SCHMIDT.
12. Què inclou exactament la llicència de la universitat del doctorand.

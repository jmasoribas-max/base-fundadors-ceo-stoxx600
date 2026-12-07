# Lot 31 · Reparació de l'evidència que va marcar l'auditoria final (7/12/2026)

## Per què

L'auditoria final a cegues ([`auditoria_final/README.md`](auditoria_final/README.md)) va coincidir amb la base en el CEO i en l'etiqueta, però va marcar 47 files amb l'evidència feble: una part de la prova sense cita, cites que no s'obren, cites que parlen d'una altra persona o societat, o un document que no cobreix el 31/10.

## Què s'ha fet

Dos agents han revisat les 47 files, aquesta vegada veient la base. El resultat de cada fila és a [`lot31_resum.csv`](lot31_resum.csv).

| Resultat | Files |
|---|---:|
| `reparat`: l'evidència queda completa i coincideix amb la base | 30 |
| `sense_canvi`: no calia res | 13 |
| `decisio_jordi` | 3 |
| `parcial`: encara falta una part | 1 |

- **Entrades noves:** 105 (`L31-…`): 18 de CEO, 52 de fundador i 35 de context. 104 són `[V]`, perquè l'importador ha tornat a baixar el document i hi ha trobat la cita. Una de context és `[NV]`, perquè la cita no s'ha trobat literalment.
- **15 entrades antigues passen a `[NV]` `no_valida`:** fragments que no anomenen ningú, cites truncades, columnes barrejades, una errada en un nom i les dues cites de fundador de LondonMetric (vegeu més avall).
- **10 entrades antigues porten una nota:** nou són cites d'un CEO d'un altre any, que continuen valent per als seus anys, i la d'HomeServe és d'un exercici que cobreix el 31/10/2020 però no el 31/10/2021.
- **Cap fila perd evidència:** s'ha comparat l'estat de totes les files abans i després.

## Reparacions principals

- **Files sense CEO que no tenien cap cita:**
  - BB Biotech 2016: «BB Biotech AG does not have an executive management pursuant to article 716b CO».
  - TAG Immobilien 2020: el Consell de Direcció no té president ni portaveu.
  - International Distributions Services 2021-2022: dos CEO de divisió que responen al Consell, sense CEO del grup.
- **Fundadors-CEO sense cita de fundador pròpia:**
  - Primary Health Properties 2020-2022: «Harry Hyman founded the Company in 1996».
  - IMCD: comunicat de l'emissor del 25/9/2025, «our founder, Piet van der Slikke». No és una cita contemporània (D37a).
- **LondonMetric 2020-2025.** Les dues cites de fundador del registre parlaven de Metric, la part absorbida a la fusió (regla 26, Q1), i no valen com a prova. L'1 se sosté ara amb dues cites de l'emissor sobre la cotitzada: «Andrew Jones is a co founder of LondonMetric» (informe anual 2026) i el web. És el patró de Paysafe.
- **Proves de no fundador amb una part sense cita:** Inficon (constitució el juny del 2000), Fortum (registre el 1998 i origen estatal), Tate & Lyle (fundadors i any, de l'informe 2018 al NSM), PGNiG (origen estatal, dels estatuts), Aedifica (taula del consell del 2006 amb els tres «Fondateur») i Worldline (origen del negoci el 1973).
- **CEO que no cobria el 31/10:** HomeServe 2021, Lundbeck 2017, Worldline 2024, Siemens Gamesa 2022, Electrocomponents 2021 i Pekao 2024.
- **Fresenius Medical Care 2016** (`parcial`): falta una cita oberta amb l'any de fundació de National Medical Care. La cita del 1971 demostra que ja existia quan el CEO tenia 16 anys, i la prova b tanca igualment.

## Decisions per a Jordi

1. **Cellnex 2016-2022 (`ES0105066007`) i 2019 (`ES0105066023`): les vuit files indeterminades de la base.** El fullet de sortida a borsa del 2015 (CNMV) dona peu a dues lectures:
   - **1 per D37 i P4:** «La mayoría de sus miembros han estado en la Sociedad más de diez años y está dirigida por el fundador de Cellnex (ATS)» (p. 128). És «fundador» sol, en un document de l'emissor, i no l'expressió «CEO fundador» de la Q3. La frase no diu el nom.
   - **0 per la prova e i P4:** «Cellnex fue constituida […] el 25 de junio de 2008 por Abertis» (p. 81), i Tobías Martínez «joined Acesa Telecom (Abertis Group) in the year 2000» com a directiu.

   Recomanació dels agents: 1 per D37, amb la marca de fundador d'escissió i la robustesa a 0, com Arkema.
2. **INWIT 2023-2025 (`IT0005090300`): regla del CEO.** L'emissor diu que el Consell «does not contemplate a Chief Executive Officer» i que el director general «is the figure most similar to the Chief Executive Officer». La base el té per R1. Recomanació: R3 amb la marca, com el 2022. L'etiqueta (0) no canvia. Les cites són al registre com a context fins que es decideixi.

## Per a un lot de correcció (no canvien cap etiqueta)

- **LondonMetric 2020-2025:** marques `fundador_transformador` i `dubte_D1`, i la robustesa de cita contemporània (D37a) per al 2020-2024.
- **Rightmove 2016:** l'1 depèn només de la Q2 («one of the co-founding executives»). La societat la van formar quatre agències el 2000, i cal la robustesa corresponent.
- **Columna `regles`:** Inficon (b → d) i Standard Life Aberdeen 2020 (d → b).
- **Mateixa cita per a altres anys:** BB Biotech 2017-2019 i TAG Immobilien 2018, 2019 i 2021.
- **Llistes de fundadors incompletes:** SGS (dos fundadors, segons l'Historisches Lexikon der Schweiz) i IMCD.
- **Steinhoff** (`L3|NL0011375019|PB-ST1`): l'entrada porta etiquetes que fan Jooste fundador de l'emissor. Cal marcar-la com a font en conflicte.
- **LVMH** (`…_F06`): la cita parla de creixement intern i hauria de ser de context.

## Notes

- **Azimut 2023:** l'emissor designa Zambotti «main person responsible» entre els cinc consellers delegats. La base manté els cinc com a co-CEO per la Q8. L'etiqueta és 0 en tots dos casos.
- **International Distributions Services 2022:** l'informe de remuneracions encara té una taula de «Chief Executive Officer» amb el CEO de Royal Mail. Llegit com a R3, la fila tindria CEO i seria 0, no NA. Es manté R-SC, com a la base.
- **alstria 2019:** una sola font D37, en un perfil de la plataforma EQS. No se n'ha trobat una segona.

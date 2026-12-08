# Lot 34, fase 3 · Segona passada sobre les empreses que la fase 2 va deixar obertes (7/12/2026)

## Què cobreix

La fase 2 ([`lot34_fase2_README.md`](lot34_fase2_README.md)) va deixar obertes 119 empreses del tram simple: 29 escalades per una qüestió de fons, 76 parcials i 14 que no s'havien pogut obrir. Amb Moncler i KPN, les cites de les quals venien d'un agregador, són **121 empreses** (714 files ISIN-any).

Set agents d'IA, amb el mateix model i esforç que a la fase 1, les han tornat a revisar veient el que la fase 2 hi havia trobat. No podien escalar: havien de tancar cada cas amb la metodologia, o presentar-lo com a decisió per a Jordi amb les dues lectures.

El resultat de cada empresa és a [`lot34_fase3_resum.csv`](lot34_fase3_resum.csv), amb el resultat que tenia a la fase 2.

## Resultats

| Resultat | Empreses |
|---|---:|
| `ok`: un cop llegits els documents, l'evidència registrada ja era suficient | 12 |
| `reparat`: s'ha aportat la cita que faltava | 95 |
| `parcial`: queda algun any o alguna part sense cita oberta | 6 |
| `no_obert`: no s'han pogut obrir els documents | 3 |
| `decisio_jordi` | 5 |
| **Total** | **121** |

- **De les 29 escalades:** 12 queden `ok`, 13 reparades, 2 parcials i 2 són decisions. La majoria de dubtes de fusió es tanquen amb la metodologia vigent: en una fusió no es prova contra la data de la fusió, sinó contra la part on era el CEO (J1) o contra totes les parts; i una holding nova, una reorganització dins el grup o un vehicle de compra (MBO o LBO) no són una fundació nova (P1, P2).
- **De les 90 parcials o no obertes:** 81 queden reparades amb documents trobats en altres dipòsits oficials (FCA NSM, AMF, CNMV, Oslo Børs, eMarket Storage, Companies House, el dipòsit de la UAB i comunicats de resultats del tercer trimestre).
- **Cap CEO ni cap etiqueta ha resultat equivocat**, fora dels casos de la secció de decisions.
- **Entrades noves al registre:** 535 (`L34-…`), de 116 empreses: 274 de CEO, 178 de fundador i 83 de context. 529 són `[V]` i 6 són `[NV]` `no_valida` (el script no ha trobat la frase seguida al document).
- **Entrades antigues:** 31 més passen a `[NV]` `no_valida`.
- **Vivendi 2017**, l'última fila sense cita de CEO, queda coberta amb un interval comprovat per Claude al document de l'AMF (nomenament el 24/6/2014 i document de l'11/3/2019).
- **Correcció d'etiquetes:** 17 entrades noves del lot portaven, a l'etiqueta de l'ocupador anterior, l'any d'entrada a l'ocupador anterior en lloc de l'any d'entrada a l'emissor. Se'n treu l'any; l'entrada a l'emissor ja la dona una altra cita.

## Balanç de tot el lot 34 (970 empreses)

| | Abans del lot | Després del lot |
|---|---:|---:|
| Files amb cita de CEO (C1) | 5.995 | 6.012 (totes) |
| Files P amb prova completa (C2) | 5.586 | 5.587 |
| Files amb CEO i prova (C1 i C2) | 5.962 | 5.978 |
| Files que només tanquen amb la prova de reserva (c) | 112 | 49 |
| Files acabades (amb la cita verificada a la còpia de Wayback) | 2.024 | 1.920 |

- **Entrades noves:** 1.762, de 541 empreses; 1.729 verificades literalment per script.
- **Entrades antigues:** 389 passen a `no_valida` i 40 queden amb una nota.
- **Per què no puja la prova completa:** les 34 files P que encara no la tenen són d'11 empreses (Aedifica, Fresenius Medical Care, BME, Haleon, UBI, Swedbank, Elia, Scout24, Vidrala, Metso i Azimut). En unes falta una part que no s'ha trobat en cap document obert, i en d'altres la prova depèn d'una decisió. La resta de reparacions substitueixen cites febles per cites bones, sense canviar l'estat de la fila.
- **Per què baixen les acabades:** 104 files depenen ara d'una cita nova, que encara no és arxivada, o han perdut una cita antiga que ja ho estava. Tornaran a pujar quan el flux de Wayback arxivi les entrades `L34-…`.

## Decisions per a Jordi (totes les del lot 34)

Claude ha llegit les cites de cada cas i les ha comprovat contra la metodologia. Cap canvi s'ha aplicat a `dades/`.

### A. Canvis recomanats (4)

1. **1&1 Drillisch 2018 (`DE0005545503`, Ralph Dommermuth): 0 → 1**, amb `dubte_D1` i robustesa a 0. L'emissor descriu una «reverse acquisition», i United Internet, que ell va fundar, té el 73,29 %. Mateix raonament que EssilorLuxottica (J1). Detall a la fase 1.
2. **Wise 2023 (`GB00BL9YR756`): CEO Harsh Sinha → Kristo Käärmann, 0 → 1.** El cofundador feia un permís sabàtic pagat i Sinha el substituïa «in the interim» (Q13). Robustesa R2 amb Sinha. Detall a la fase 1.
3. **Stadler Rail 2020 (`CH0002178181`, Peter Spuhler): 0 → 1** per fundador transformador (Q7). Detall a la fase 1.
4. **Moncler 2016-2025 (`IT0004965148`, Remo Ruffini): 0 → 1** per fundador transformador (Q7, tipus c), amb `ft`, `tipus_ft` i 0 a `founderceo_rob_sense_ft`.
   - «Nel 2003 rileva il marchio Moncler diventando socio e Presidente dell’omonima società» (informe de govern corporatiu 2016, comprovat per Claude).
   - «Ruffini rileva Moncler nel 2003 e inizia un processo di riposizionamento del marchio a livello mondiale».
   - Primer accionista, amb el 26,75 % a través de Ruffini Partecipazioni (taula de participacions rellevants del mateix informe, comprovada per Claude), i «Presidente e Amministratore Delegato» tots els anys.
   - L'emissor anomena fundadors René Ramillon i André Vincent (1952), de manera que l'1 no vindria d'una cita de fundador.
   - **Alternativa:** mantenir 0 per les proves a i b.

### B. Un criteri nou: l'hereu que transforma l'empresa (2 empreses)

5. **Bolloré 2016-2018 (`FR0000039299`, Vincent Bolloré) i OCI 2016 (`NL0010558797`, Nassef Sawiris), ara 0.**
   - Bolloré: l'empresa familiar (1822) «a été reprise par Vincent Bolloré au début des années 1980», i ell la va transformar i la controla.
   - OCI: el pare «transferred management control to his son, Nassef», que «embarked upon an ambitious diversification strategy» i n'és el primer accionista.
   - **Lectura recomanada:** mantenir 0. El criteri de fundador transformador (Q7) s'ha aplicat fins ara a persones que prenen el control d'una empresa des de fora (LVMH, CTS Eventim, ACS). Un hereu rep el control per successió, i la literatura que sosté la Q7 separa els descendents dels fundadors. Robustesa a 1 per a aquestes files, i una marca que les identifiqui.
   - **Alternativa:** 1 per Q7, perquè la definició no exclou literalment els hereus.
   - Wallenstam 2020-2021 (el CEO és fill del fundador) queda a 0 sense decisió: cap font documenta que transformés el negoci.

### C. Qui és el CEO quan dos consellers tenen el càrrec legal (4 empreses; l'etiqueta no canvia)

6. **Bankia 2016, Moncler 2019-2024, Lottomatica 2025 i Viscofan 2016-2018 i 2020.** En tots quatre casos un agent proposava canviar `ceos`, i Claude recomana no fer-ho:
   - **Bankia:** mantenir Sevilla sol. Només ell té el títol de «Consejero Delegado»; que el president tingui facultats delegades no li dona el càrrec.
   - **Moncler:** mantenir Ruffini sol. Santel i Eggs van ser «Amministratori Delegati», però l'emissor diu que Ruffini és «il principale responsabile della gestione della Società», que és com el codi italià anomena el CEO.
   - **Lottomatica:** mantenir Angelozzi sol. L'emissor anomena l'altre conseller amb el mateix càrrec legal «Deputy CEO».
   - **Viscofan:** mantenir Ampuero (president executiu). Els informes de govern corporatiu donen a Canales el títol «Director General / CEO», però l'emissor diu que Ampuero va ser «primer ejecutivo» fins al 2023 (en un informe del 2023 que ara no s'ha pogut tornar a obrir) i que Canales passaria a ser-ho el 2024. És el criteri de BME.
   - En tots quatre, robustesa amb l'altra persona. **Alternativa:** co-CEO o l'altra persona, per la lectura literal del càrrec.

### D. Es recomana no canviar res (2)

7. **Aedifica 2019-2025** i **Lundin Petroleum 2016-2020:** mantenir 0. Detall a la fase 1.

## Pendents

- **Empreses `parcial` (6):** Financière de Tubize, Holcim, LEG Immobilien, DSV, BP i Tenaris. Hi falta un any de naixement literal o algun any de CEO; el resultat no canvia en cap de les lectures provades.
- **Empreses `no_obert` (3):** Solvay, Aegon i Zurich. Tots els dipòsits provats rebutgen la descàrrega. Les ha de confirmar el flux de Wayback.
- **Dels pendents de la fase 1** (16 parcials i 1 no oberta) no se n'ha fet segona passada.
- **Marques proposades** (per a un lot de correcció; no canvien cap etiqueta): `fundacio_no_nova` (14 empreses) i `dubte_D1` (8), a més de les de les fases 1 i 2.
- **Control a cegues** d'una mostra de files revisades a la fase 2, amb un model diferent.

## Límits

- La revisió no és a cegues, i els agents són de la mateixa família de models que la resta de la feina. La comprovació independent és la del script (cita literal al document) i, al final, la validació humana de Jordi.
- A les empreses reparades, el document de la cita nova s'ha obert i comprovat. Les cites antigues que no s'han pogut obrir depenen de la verificació a la còpia de Wayback.

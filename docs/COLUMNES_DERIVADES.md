# Columnes derivades de la base

Claude, 8/12/2026. Base: `dades/base_isin_any_v8r3.csv`, 158 columnes, 6.012 files.

Cada columna de la base és d'un d'aquests quatre tipus:

- **Primària (18):** la fixen les decisions i l'evidència. Un lot de correcció la canvia amb cita.
- **Derivada (28):** es calcula a partir de les primàries amb una regla escrita. La recalcula `estat/derivades.py`; un lot de correcció no l'hauria de tocar a mà.
- **Històrica congelada (73):** instantània d'una versió anterior (sufixos `_v3`, `_v5`, `_v6`, `_v7`, `_v71`, `_v75r2`, `_v8`, i les famílies `sim_*`, `x5_*`, `v75_*`). No es recalcula.
- **Descriptiva (39):** text, fonts, identificadors o sector. No depèn de l'etiqueta.

Les robusteses noves de les regles 25-28 i de les decisions del 24/11 al 8/12/2026 no són a la base: les calcula `estat/robusteses.py` a `estat/robusteses.csv`.

Abreviatures: F = `FounderCEO`=1, P = 0, ND = `no_determinat`, NA = `NA_sense_ceo`. «Còpia» vol dir que la columna copia `FounderCEO`. C2 = `lots/correccio2_README.md`, secció «Regla de cada columna derivada». MET = `docs/METODOLOGIA_3_Articles_v0.10.10.md`.

La darrera columna diu quantes files tenen un valor diferent de l'etiqueta després d'aplicar el lot de correcció 12 (les cel·les en decisió, amb el valor d'avui, entre parèntesis). Les diferències amb `dades/` d'avui són a `estat/DERIVADES.md`.

## Columnes derivades (28)

| Columna | Regla | Entrades | Font de la regla | Files ≠ etiqueta |
|---|---|---|---|---:|
| `a_mostra_principal` | 1 si `fora_panel`=0, F o P i `dret_temporal`≠1 | FounderCEO, fora_panel, dret_temporal | DICCIONARI_CAMPS.md (col. 6, J14); MET (D31, D34); C2 | — |
| `a_mostra_nomes_verificats` | 1 si `a_mostra_principal`=1 i `verificacio_documental`=verificat | a_mostra_principal, verificacio_documental | C2 | — |
| `a_mostra_nomes_certificades` | 1 si `a_mostra_principal`=1 i `sim_estat_certificacio`=certificada | a_mostra_principal, sim_estat_certificacio | DICCIONARI_CAMPS.md (col. 134); C2 | — |
| `n_ceos` | Nombre de noms de `ceos` | ceos | DICCIONARI_CAMPS.md (col. 22) | — |
| `motiu_nd`, `detall_motiu_nd`, `motiu_nd_article`, `tancament_nd` | Buits si la fila no és ND (el text de les ND és entrada) | FounderCEO | C2; precedent CO1-002 | — |
| `motiu_na` | Buit si la fila no és NA (el text de les NA és entrada) | FounderCEO | `estat/estat_files.py` (C4) | — |
| `founderceo_rob_na_com_0` | NA → 0; còpia | FounderCEO | MET, «Robustesa» (sense CEO = 0); C2 | 32 |
| `founderceo_rob_nd_com_0` | ND → 0; còpia | FounderCEO | MET, «Robustesa» (no determinat = 0); C2 | 0 |
| `founderceo_rob_na_i_nd_com_0` | NA i ND → 0; còpia | FounderCEO | MET, «Robustesa»; C2 | 32 |
| `founderceo_rob_nd_com_1` | ND → 1; còpia | FounderCEO | MET, «Robustesa» v0.10 (límits); C2 | 0 |
| `founderceo_rob_fundacio_corporativa_com_0` | F amb la marca `fundacio_corporativa` → 0; còpia | FounderCEO, marques | MET, punt 6 (Cook/Harbour); C2 | 15 (+8 Dassault, decisió 1) |
| `founderceo_rob_r3_president_exec_com_1` | President executiu fundador que només seria CEO per R3 → 1; còpia | FounderCEO, llista `R3_PRESIDENT_FUNDADOR` | REGISTRE_CANVIS.md §4 (v8 r1); CLAUDE.md, regla 27 (Richemont 2017) i Q10 (Luxottica 2016-2017) | 3 |
| `founderceo_rob_sense_ft` | F amb `FT` a `regles` → 0; còpia | FounderCEO, regles | CLAUDE.md, Q7 («0 a `founderceo_rob_sense_ft`. S'aplica igual a tots els casos (LVMH…)»); MET, P5 | 30 |
| `founderceo_rob_ft_nomes_ab` | F amb `FT` a `regles` i l'FT sense fonts A/B → valor sense FT; còpia | FounderCEO, regles, llista `FT_SENSE_FONT_AB` | C2; correccio6_README.md («passa a 1, perquè l'FT té fonts A i B») | 17 (decisió 3) |
| `founderceo_rob_spinoff_com_0` | F amb `spinoff`=1 → 0; còpia | FounderCEO, spinoff | MET, «Robustesa» (spin-offs a 0); C2 | 24 (+8 Dassault, decisió 1) |
| `founderceo_rob_r2b_com_na` | R2b a `regles` (o marca `r2b`) → NA; còpia | FounderCEO, regles, marques | MET, D35/R2b; C2 | 3 |
| `founderceo_rob_pre_d37` | F per D37 (`D37` a `regles`) → classificació amb el criteri anterior a la D37; còpia | FounderCEO, regles, **entrada manual** a les files D37 | MET, D37 («Robustesa amb el criteri antic»); C2 | 28 (decisió 4) |
| `founderceo_rob_sense_origen_intern` | F amb la marca `origen_intern` → ND; còpia | FounderCEO, marques | MET, regla 5 i «Robusteses noves» (divisió interna o MBO a ND); C2 | 36 (+8 Dassault, decisió 1) |
| `founderceo_rob_sense_r3` | CEO per R3 amb el càrrec vacant → NA; còpia | FounderCEO, llista `CEO_R3` | MET, «Robustesa» v0.10 (sense R3 a NA); C2 | 26 (decisió 5) |
| `founderceo_rob_cita_contemporania` | F amb `d37_cita_contemporania`=no → 0; còpia | FounderCEO, d37_cita_contemporania | MET, D37a; CLAUDE.md, regla 27 (B&M, «queden a 0»); C2 | 43 (amb l'opció a de la decisió 2, 45) |
| `founderceo_rob_sense_fundador_transformador` | `fundador_transformador`=1 → `founderceo_rob_pre_d37`; còpia | FounderCEO, fundador_transformador, pre_d37 | REGISTRE_CANVIS.md §4 (fórmula v8 r1) | 20 |
| `sense_fundador_transformador` | Còpia de l'anterior | l'anterior | DICCIONARI_CAMPS.md (col. 79) | 20 |
| `founderceo_rob_fundador_escissio_com_0` | F amb `fundador_escissio`=1 → 0; còpia | FounderCEO, fundador_escissio | MET, «Robustesa» v0.10; C2 | 23 (+8 Dassault, decisió 1) |
| `founderceo_rob_c_com_nd` | P amb `regles` = `c_AAF64_reserva` sola → ND; còpia | FounderCEO, regles | MET (P8 de la v7.5); C2 | 738 (decisió 6) |
| `founderceo_rob_sense_decisions_doctorat` | `FounderCEO_v75r2` si la fila porta una decisió de Doctorat de la llista v8 r1 (C0220, C0241, 3_steinhoff, 4_mediclinic, 5_swedbank_b, 5_swedbank_e, 6_unicaja) i cap lot de correcció no n'ha canviat després l'etiqueta; còpia | FounderCEO, FounderCEO_v75r2, sim_decisio_doctorat, `lots/correccio*_canvis.csv` | REGISTRE_CANVIS.md §4 (v8 r1); C2 («si la fila ja no depèn de cap decisió de Doctorat, còpia») | 8 |

## Columnes primàries (18)

`isin`, `any`, `fora_panel`, `FounderCEO`, `ceos`, `regles`, `marques`, `ft`, `tipus_ft`, `spinoff`, `dret_temporal`, `fundador_transformador`, `fundador_escissio`, `d37_data_cita`, `d37_cita_contemporania`, `holding_pura`, `nomes_preferents`, `no_us_article`.

Dues d'aquestes es poden deduir d'una altra, però les deixo com a primàries:

- `no_us_article` és igual a `dret_temporal` a les 6.012 files (D34: drets «no utilitzables a l'article»).
- `d37_cita_contemporania` és `si` si `d37_data_cita` és de l'any de la fila o anterior, i `no` si és posterior. Coincideix a totes les files, llevat de WPP 2016 (`si_cita_alternativa`, una cita contemporània diferent de la de la data).

## Columnes històriques congelades (73)

No es recalculen. Algunes entren a les regles com a dades fixes.

| Columnes | Què són | Font |
|---|---|---|
| `FounderCEO_v75r2` | Etiqueta de la v75r2 (entrada de `founderceo_rob_sense_decisions_doctorat`) | DICCIONARI_CAMPS.md |
| `a_mostra_principal_v5`, `_v6`, `_v7`, `_v75r2` | Mostra principal de cada versió | DICCIONARI_CAMPS.md |
| `founderceo_rob_r3_president_exec_com_1_v8`, `founderceo_rob_sense_fundador_transformador_v8`, `sense_fundador_transformador_v8`, `founderceo_rob_sense_decisions_doctorat_v8`, `rob_recalcul_v8r1_nota`, `rob_recalcul_v8r1_nv` | Valors de la v8 abans del recàlcul de la r1 | DICCIONARI_CAMPS.md, addenda v8 r1 |
| `regla_aplicada_v3`, `via_fundador_v3`, `es_fundador_pack`, `id_canvi_v7`, `regla_canvi_v7`, `id_canvi_v71`, `regla_canvi_v71`, `estat_x7`, `x11_grup` | Passades anteriors | DICCIONARI_CAMPS.md |
| `x5_*` (10) | Passada X5 | DICCIONARI_CAMPS.md |
| `v75_*` (15) | Traçabilitat de la v7.5 | DICCIONARI_CAMPS.md |
| `sim_*` (26) | Simulació r4 v2 i certificació. `sim_estat_certificacio` és entrada de `a_mostra_nomes_certificades`. `sim_ceo_aplicat` ha de ser igual a `ceos` (C4 de `estat/estat_files.py`) i els lots de correcció l'actualitzen | DICCIONARI_CAMPS.md |
| `verificacio_documental` | Verificació documental heretada (entrada de `a_mostra_nomes_verificats`) | DICCIONARI_CAMPS.md |
| `ft_rob_3anys` | Robustesa de l'FT heretada de la v75r2, sense regla escrita (decisió 7) | correccio6_README.md |

## Columnes descriptives (39)

`nom_panell`, `pes_pct`, `font_holding_pura`, `estat_nomes_preferents`, `via_files`, `isin_files`, `estat_verificacio_externa`, `id_canvi`, `origen_classificacio`, `origen_ceo`, `verificacio_externa_per`, `font_classificacio_url`, `font_classificacio_cita`, `font_classificacio_sha_extracte`, `font_classificacio_pack`, `estat_verificacio`, `pendent_que`, `pack_origen`, `ids_decisio`, `ids_fonts`, `d37_data_cita_estat`, `nota_fundador_transformador`, `d37d_procedencia`, `d37_cita_contemp_url`, `d37_cita_contemp_data`, `d37_cita_contemp_sha_extracte`, `packs_provats`, i les 12 de sector (`supersector` … `supersector_fix`; el sector no depèn de l'etiqueta).

## Decisions

Columnes amb una regla que no és escrita enlloc, que és ambigua o que necessita un fet que no és a cap camp primari. Les cel·les afectades **no** són al lot de correcció 12: l'script hi conserva el valor de `dades/` (llista `DECISIO_PENDENT`) o el pren com a entrada manual.

### 1. Dassault Systèmes: escissió i fundació corporativa (32 cel·les)

- **Columnes:** `founderceo_rob_fundacio_corporativa_com_0`, `founderceo_rob_spinoff_com_0`, `founderceo_rob_fundador_escissio_com_0` i `founderceo_rob_sense_origen_intern`, a `FR0000130650` 2016-2020 i `FR0014003TT8` 2021-2023 (8 files). Avui totes valen 0 i l'etiqueta és 1.
- **Què diuen els documents:** l'anàlisi aprovada recomana, per a la C3, «robustesa D37a = 0 i `fundador_escissio`» (`docs/ANALISI_CRITERIS_v2_20261124.md`, i Jordi el 24/11: «amb les marques i robusteses de l'anàlisi»). Però `lots/correccio2_pendents.csv` deixa les quatre columnes `a_recalcular`, perquè l'escissió de Dassault Aviation del 1981 no és al registre i no se sap si la fundació va ser corporativa o interna.
- **Opció a:** registrar l'escissió i posar `fundador_escissio`=1 i `spinoff`=1 (com Cellnex i Arkema) i, si la cita ho diu, `fundacio_corporativa` i `origen_intern`. Les tres primeres columnes es queden a 0; `sense_origen_intern` passa a ND si hi ha la marca.
- **Opció b:** sense registre, la regla posa les quatre columnes a 1 (32 cel·les de 0 a 1).
- **Recomanació: a.** És el que l'anàlisi aprovada ja demanava. Fins aleshores, sense canvi.

### 2. Cita no contemporània: 0 o el valor de `pre_d37` (4 cel·les)

- **Columna:** `founderceo_rob_cita_contemporania` a les files F amb `d37_cita_contemporania`=no.
- **Què diuen els documents:** la regla 27 diu que a B&M, sense cita contemporània, «les files queden a 0», i l'anàlisi aprovada diu «robustesa D37a = 0» (Paysafe, Merlin, C3). Però a Investec 2016-2017 i a Primary Health 2020 la base hi posa el valor de `pre_d37`, i `lots/correccio2_pendents.csv` diu que «cal fixar quin dels dos criteris s'aplica». A Energean 2023 la cerca de la cita a l'AR 2022 encara és pendent (Q4).
- **Opció a (0):** canvien 4 cel·les: Investec 2016-2017 (ND → 0), Energean 2023 i Primary Health 2020 (1 → 0).
- **Opció b (valor de `pre_d37`):** canvien 33 cel·les: Genmab 2016-2018, Howden 2016, Paysafe 2016-2017, LondonMetric 2020-2025, Merlin 2016-2019 i Balder 2016-2024 (0 → 1, 25 cel·les), i Dassault Systèmes 2016-2023 (0 → ND, 8).
- **Recomanació: a.** És el text de la regla 27 i de l'anàlisi, i ja el segueixen 41 de les 45 files afectades (l'opció b, 12). Energean, a 0 mentre no es trobi la cita.

### 3. FT sense fonts A/B (`founderceo_rob_ft_nomes_ab`)

- **Què diuen els documents:** C2 diu «fila on l'1 ve de l'FT → valor sense FT»; `lots/correccio6_README.md` posa ACS a 1 «perquè l'FT té fonts A i B». Cap camp no diu quins FT no tenen fonts A/B. La base ho fa a CTS Eventim 2019-2025 (0) i a LVMH 2016-2025 (ND). Les altres files FT (ACS, Moncler, Stadler) són 1.
- **Opció a:** marca `ft_sense_font_ab` a CTS Eventim i LVMH. LVMH pren el valor sense FT de la decisió 8 (0): 10 cel·les de ND a 0.
- **Opció b:** la Q7 exigeix que la transformació sigui «documentada en una font A/B», i per tant tot FT vigent la té: la columna copia l'etiqueta (CTS 7 cel·les de 0 a 1; LVMH 10 de ND a 1) i és redundant. El registre té cites [V] de l'emissor sobre la creació de LVMH i el control i la direcció d'Arnault (`L3|FR0000121014|FR0000121014_F01` a `_F03`).
- **Recomanació: b,** després de comprovar al registre que l'FT de CTS Eventim també té font A/B. Fins aleshores, CTS a 0 (llista de l'script) i LVMH sense canvi.

### 4. `founderceo_rob_pre_d37` a les files D37 (77 files)

- **Què diuen els documents:** «classificació amb el criteri anterior (proves a-e; ND si cap no tanca)» (C2). Moltes files D37 hi tenen 1; el motiu no és escrit (probablement, la regla anterior `cita_fundador`). Cap camp primari no guarda aquest valor.
- **Proposta:** una marca per fila D37, `pre_d37_1`, `pre_d37_0` o `pre_d37_nd`, amb el valor actual. Files (valor actual): alstria 2019-2021 (1), Genmab 2016-2025 (1), Cellnex `ES0105066007` 2016-2022 i `ES0105066023` 2019 (ND), Dassault Systèmes 2016-2023 (ND), Howden 2016-2017 (1), Paysafe 2016-2017 (1), Investec 2016-2017 (ND), Rightmove 2016 (1), LondonMetric 2020-2025 (1), Merlin 2016-2019 (1), Energean 2023 (1), Bridgepoint 2021-2022 (0), Oxford Nanopore 2022 (1), Primary Health 2020-2022 (1), Reply `IT0005282865` 2021-2025 i `IT0005619678` 2024 (1), WPP 2016-2017 (0), B&M 2016-2021 (0), Balder 2016-2025 (1).
- **Recomanació:** afegir la marca en el lot de correcció següent. Fins aleshores, l'script pren el valor de `dades/` en aquestes files (entrada manual).

### 5. `founderceo_rob_sense_r3`: quins CEO són per R3

- **Què diuen els documents:** «CEO per R3 (càrrec vacant) → NA_sense_ceo» (C2; MET). Cap camp no ho diu: `ceo_president_exec` també marca presidents amb títol de CEO per R1 (Telefónica, BME, Viscofan), i `R3` a `regles` només surt a 4 files.
- **Proposta:** marca `ceo_r3` a les 26 files que avui hi són a NA: Schindler 2022-2024, Vifor 2017-2019, Nemetschek 2018-2021, Gerresheimer 2018, Mapfre 2025, Inditex 2016-2018, Aviva 2018, ITV 2017, Primary Health 2020, Atlantia 2019, Unipol 2024, UnipolSai 2016-2017 i INWIT 2022-2025. Fins aleshores, llista `CEO_R3` de l'script.
- **Pendent a part:** Mapfre 2016, 2017 i 2019 (`lots/correccio2_pendents.csv`: passen a R3 si es registren les entrades `revisio_font`).
- També `founderceo_rob_r3_president_exec_com_1` depèn d'una llista (Richemont 2017, Luxottica 2016-2017). La regla és escrita i no és ambigua; proposo la marca `r3_president_fundador` per no dependre de l'script.

### 6. `founderceo_rob_c_com_nd`: dues regles

- **Què diuen els documents:** la base segueix `regles` (P amb `c_AAF64_reserva` sola → ND, 738 files). `estat/robusteses.py` en calcula una altra versió amb l'evidència de la prova per parts (`c2_depen` de `estat/estat_files.py`): difereixen en 767 files (726 ND → 0, 35 0 → ND i 6 1 → ND).
- **Opció a:** mantenir la regla de `regles` a la base (la que aplica aquest lot).
- **Opció b:** en congelar la base, copiar-hi la columna de `estat/robusteses.py` i revisar `regles` de cop (anunciat a `lots/correccio8_README.md`).
- **Recomanació: b** en congelar la base. Mentrestant, a.

### 7. `ft_rob_3anys`: sense regla

- **Què diuen els documents:** «columna heretada de la v75r2 i el diccionari no en defineix la regla» (`lots/correccio6_README.md`). Val 1 a LVMH i Balder, ND a CTS Eventim i buit a ACS, Moncler i Stadler.
- **Recomanació:** declarar-la històrica congelada i no fer-la servir a l'article. Si cal una robustesa de l'FT amb un llindar de 3 anys, escriure'n la regla i calcular-la per script.

### 8. LVMH a `founderceo_rob_sense_ft` (aplicat)

- La base posa LVMH 2016-2025 a ND (amb les marques `nota_ft_data_control_1989_ND` i `nota_ft_any_x10_ND`) i les altres files FT a 0. La Q7 diu «0 a `founderceo_rob_sense_ft`. S'aplica igual a tots els casos (LVMH, CTS Eventim, ACS…)». La regla és escrita i nomena LVMH: el lot de correcció 12 hi posa 0 (10 cel·les). Si Jordi vol conservar l'ND per la data de control del 1989, cal una marca que ho digui.

### 9. Mostres de verificats i de certificades (aplicat)

- `a_mostra_nomes_verificats` i `a_mostra_nomes_certificades` llegeixen `verificacio_documental` i `sim_estat_certificacio`, que són de l'evidència antiga. A Cellnex 2016-2022 la regla torna a posar 1, com abans de la Q3 (l'etiqueta va passar de 1 a ND i ha tornat a 1 per D37). Si les mostres han de seguir l'estat actual de l'evidència, caldrà una regla nova amb `estat/estat_files.py`.

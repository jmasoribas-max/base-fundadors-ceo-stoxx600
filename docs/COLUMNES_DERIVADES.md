# Columnes derivades de la base

Claude, 8/12/2026; actualitzat el 9/12/2026 amb el lot de correcció 14. Base: `dades/base_isin_any_v8r3.csv`, 158 columnes, 6.012 files.

Cada columna de la base és d'un d'aquests quatre tipus:

- **Primària (18):** la fixen les decisions i l'evidència. Un lot de correcció la canvia amb cita.
- **Derivada (28):** es calcula a partir de les primàries amb una regla escrita. La recalcula `estat/derivades.py`; un lot de correcció no l'hauria de tocar a mà.
- **Històrica congelada (73):** instantània d'una versió anterior (sufixos `_v3`, `_v5`, `_v6`, `_v7`, `_v71`, `_v75r2`, `_v8`, i les famílies `sim_*`, `x5_*`, `v75_*`). No es recalcula.
- **Descriptiva (39):** text, fonts, identificadors o sector. No depèn de l'etiqueta.

Les robusteses noves de les regles 25-28 i de les decisions del 24/11 al 8/12/2026 no són a la base: les calcula `estat/robusteses.py` a `estat/robusteses.csv`.

Abreviatures: F = `FounderCEO`=1, P = 0, ND = `no_determinat`, NA = `NA_sense_ceo`. «Còpia» vol dir que la columna copia `FounderCEO`. C2 = `lots/correccio2_README.md`, secció «Regla de cada columna derivada». MET = `docs/METODOLOGIA_3_Articles_v0.10.10.md`.

La darrera columna diu quantes files tenen un valor diferent de l'etiqueta després d'aplicar el lot de correcció 14. Les diferències amb `dades/` són a `estat/DERIVADES.md` (han de ser 0: ho comprova la CI amb `estat/derivades.py --comprova`).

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
| `founderceo_rob_fundacio_corporativa_com_0` | F amb la marca `fundacio_corporativa` → 0; còpia | FounderCEO, marques | MET, punt 6 (Cook/Harbour); C2 | 15 |
| `founderceo_rob_r3_president_exec_com_1` | President executiu fundador que només seria CEO per R3 → 1; còpia | FounderCEO, marques (`r3_president_fundador`) | REGISTRE_CANVIS.md §4 (v8 r1); CLAUDE.md, regla 27 (Richemont 2017) i Q10 (Luxottica 2016-2017) | 3 |
| `founderceo_rob_sense_ft` | F amb `FT` a `regles` → 0; còpia | FounderCEO, regles | CLAUDE.md, Q7 («0 a `founderceo_rob_sense_ft`. S'aplica igual a tots els casos (LVMH…)»); MET, P5 | 39 |
| `founderceo_rob_ft_nomes_ab` | F amb `FT` a `regles` i la marca `ft_sense_font_ab` → valor sense FT; còpia | FounderCEO, regles, marques | C2; correccio6_README.md («passa a 1, perquè l'FT té fonts A i B») | 0 (cap fila no té la marca; decisió 3) |
| `founderceo_rob_spinoff_com_0` | F amb `spinoff`=1 → 0; còpia | FounderCEO, spinoff | MET, «Robustesa» (spin-offs a 0); C2 | 32 |
| `founderceo_rob_r2b_com_na` | R2b a `regles` (o marca `r2b`) → NA; còpia | FounderCEO, regles, marques | MET, D35/R2b; C2 | 3 |
| `founderceo_rob_pre_d37` | F per D37 (`D37` a `regles`) → classificació amb el criteri anterior a la D37; còpia | FounderCEO, regles, marques (`pre_d37_1`, `pre_d37_0`, `pre_d37_nd`) | MET, D37 («Robustesa amb el criteri antic»); C2 | 28 |
| `founderceo_rob_sense_origen_intern` | F amb la marca `origen_intern` → ND; còpia | FounderCEO, marques | MET, regla 5 i «Robusteses noves» (divisió interna o MBO a ND); C2 | 36 |
| `founderceo_rob_sense_r3` | CEO per R3 amb el càrrec vacant → NA; còpia | FounderCEO, marques (`ceo_r3`) | MET, «Robustesa» v0.10 (sense R3 a NA); C2 | 26 |
| `founderceo_rob_cita_contemporania` | F amb `d37_cita_contemporania`=no → 0; còpia | FounderCEO, d37_cita_contemporania | MET, D37a; CLAUDE.md, regla 27 (B&M, «queden a 0»); C2 | 45 |
| `founderceo_rob_sense_fundador_transformador` | `fundador_transformador`=1 → `founderceo_rob_pre_d37`; còpia | FounderCEO, fundador_transformador, pre_d37 | REGISTRE_CANVIS.md §4 (fórmula v8 r1) | 20 |
| `sense_fundador_transformador` | Còpia de l'anterior | l'anterior | DICCIONARI_CAMPS.md (col. 79) | 20 |
| `founderceo_rob_fundador_escissio_com_0` | F amb `fundador_escissio`=1 → 0; còpia | FounderCEO, fundador_escissio | MET, «Robustesa» v0.10; C2 | 31 |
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
| `ft_rob_3anys` | Robustesa de l'FT heretada de la v75r2, sense regla escrita. Històrica congelada per la decisió 7 (Jordi, 9/12/2026): no es fa servir a l'article | correccio6_README.md |

## Columnes descriptives (39)

`nom_panell`, `pes_pct`, `font_holding_pura`, `estat_nomes_preferents`, `via_files`, `isin_files`, `estat_verificacio_externa`, `id_canvi`, `origen_classificacio`, `origen_ceo`, `verificacio_externa_per`, `font_classificacio_url`, `font_classificacio_cita`, `font_classificacio_sha_extracte`, `font_classificacio_pack`, `estat_verificacio`, `pendent_que`, `pack_origen`, `ids_decisio`, `ids_fonts`, `d37_data_cita_estat`, `nota_fundador_transformador`, `d37d_procedencia`, `d37_cita_contemp_url`, `d37_cita_contemp_data`, `d37_cita_contemp_sha_extracte`, `packs_provats`, i les 12 de sector (`supersector` … `supersector_fix`; el sector no depèn de l'etiqueta).

## Decisions

Columnes amb una regla que no era escrita enlloc, que era ambigua o que necessitava un fet que no era a cap camp primari. Les decisions 1 a 5 i la 7 les va prendre Jordi el 9/12/2026 («perfecte, endavant», sobre les recomanacions d'aquest document) i són aplicades al lot de correcció 14 (`lots/correccio14_README.md`). La 6 s'aplica en congelar la base. Des del lot 14, l'script no té cap llista de files ni cap cel·la amb decisió pendent: tot el que necessita és a `regles`, a `marques` o a un altre camp primari.

### 1. Dassault Systèmes: escissió (decidit; 16 cel·les)

- **Decisió:** opció a. L'escissió del 1981 és al registre amb cita de l'emissor (`L7-FR0014003TT8-X01`: «Dassault Systèmes was founded in 1981 through the spin‑off of a small team of engineers from Dassault Aviation»). `spinoff`=1 i `fundador_escissio`=1 a `FR0000130650` 2016-2020 i `FR0014003TT8` 2021-2023 (8 files), com Arkema i Cellnex.
- **Efecte:** `founderceo_rob_spinoff_com_0` i `founderceo_rob_fundador_escissio_com_0` es queden a 0, ara per la regla. `founderceo_rob_fundacio_corporativa_com_0` i `founderceo_rob_sense_origen_intern` passen de 0 a 1 (16 cel·les), perquè les files no porten les marques `fundacio_corporativa` ni `origen_intern`. Arkema i Cellnex, que també són escissions, tampoc no les porten, i l'anàlisi aprovada només demanava `fundador_escissio` per a la C3.

### 2. Cita no contemporània: 0 (decidit; 4 cel·les)

- **Decisió:** opció a. `founderceo_rob_cita_contemporania` val 0 a totes les files F amb `d37_cita_contemporania`=no (regla 27, B&M: «queden a 0»).
- **Efecte:** Investec 2016-2017 (ND → 0), Energean 2023 i Primary Health 2020 (1 → 0). Energean torna a 1 si es troba la cita contemporània a l'informe anual 2022 (Q4).

### 3. FT sense fonts A/B (decidit; 17 cel·les)

- **Decisió:** opció b. La Q7 exigeix que la transformació sigui «documentada en una font A/B»; per tant tot FT vigent en té, i `founderceo_rob_ft_nomes_ab` copia l'etiqueta. La marca `ft_sense_font_ab` queda definida per si mai cal, i cap fila no la porta.
- **Comprovació feta:** l'FT de CTS Eventim té fonts de l'emissor al registre (`L20-DE0005470306-F02`), i el de LVMH també (`L3|FR0000121014|FR0000121014_F01` a `_F03`).
- **Efecte:** CTS Eventim 2019-2025 (0 → 1, 7 cel·les) i LVMH 2016-2025 (ND → 1, 10 cel·les). La columna és ara igual que l'etiqueta a totes les files.

### 4. `founderceo_rob_pre_d37` a les files D37 (decidit; cap cel·la canvia)

- **Decisió:** una marca per fila D37 amb el valor que ja tenia la columna: `pre_d37_1` (49 files), `pre_d37_nd` (18) o `pre_d37_0` (10). L'script llegeix la marca i ja no pren el valor de `dades/`.
- **Files:** alstria 2019-2021 (1), Genmab 2016-2025 (1), Cellnex `ES0105066007` 2016-2022 i `ES0105066023` 2019 (ND), Dassault Systèmes 2016-2023 (ND), Howden 2016-2017 (1), Paysafe 2016-2017 (1), Investec 2016-2017 (ND), Rightmove 2016 (1), LondonMetric 2020-2025 (1), Merlin 2016-2019 (1), Energean 2023 (1), Bridgepoint 2021-2022 (0), Oxford Nanopore 2022 (1), Primary Health 2020-2022 (1), Reply `IT0005282865` 2021-2025 i `IT0005619678` 2024 (1), WPP 2016-2017 (0), B&M 2016-2021 (0), Balder 2016-2025 (1).
- **Limitació:** el motiu dels valors 1 no és escrit (probablement, la regla anterior `cita_fundador`). La marca conserva el valor heretat; no el torna a justificar.

### 5. CEO per R3 (decidit; cap cel·la canvia)

- **Decisió:** marca `ceo_r3` a les 26 files que `founderceo_rob_sense_r3` tenia a NA: Schindler 2022-2024, Vifor 2017-2019, Nemetschek 2018-2021, Gerresheimer 2018, Mapfre 2025, Inditex 2016-2018, Aviva 2018, ITV 2017, Primary Health 2020, Atlantia 2019, Unipol 2024, UnipolSai 2016-2017 i INWIT 2022-2025. Marca `r3_president_fundador` a Richemont 2017 i Luxottica 2016-2017, per a `founderceo_rob_r3_president_exec_com_1`.
- **Pendent a part:** Mapfre 2016, 2017 i 2019 (`lots/correccio2_pendents.csv`: passen a R3 si es registren les entrades `revisio_font`).

### 6. `founderceo_rob_c_com_nd`: dues regles (decidit; s'aplica en congelar la base)

- **Què diuen els documents:** la base segueix `regles` (P amb `c_AAF64_reserva` sola → ND, 738 files). `estat/robusteses.py` en calcula una altra versió amb l'evidència de la prova per parts (`c2_depen` de `estat/estat_files.py`): difereixen en 767 files (726 ND → 0, 35 0 → ND i 6 1 → ND; recompte del 8/12/2026).
- **Decisió:** opció b. En congelar la base, s'hi copia la columna de `estat/robusteses.py` i es revisa `regles` de cop (anunciat a `lots/correccio8_README.md`). Mentrestant, la base manté la regla de `regles`.

### 7. `ft_rob_3anys`: històrica (decidit; cap cel·la canvia)

- **Decisió:** la columna queda com a històrica congelada i no es fa servir a l'article. Val 1 a LVMH i Balder, ND a CTS Eventim i buit a ACS, Moncler i Stadler, sense regla escrita (`lots/correccio6_README.md`). Si cal una robustesa de l'FT amb un llindar de 3 anys, se n'escriu la regla i es calcula per script.

### 8. LVMH a `founderceo_rob_sense_ft` (aplicat)

- La base posa LVMH 2016-2025 a ND (amb les marques `nota_ft_data_control_1989_ND` i `nota_ft_any_x10_ND`) i les altres files FT a 0. La Q7 diu «0 a `founderceo_rob_sense_ft`. S'aplica igual a tots els casos (LVMH, CTS Eventim, ACS…)». La regla és escrita i nomena LVMH: el lot de correcció 12 hi posa 0 (10 cel·les). Si Jordi vol conservar l'ND per la data de control del 1989, cal una marca que ho digui.

### 9. Mostres de verificats i de certificades (aplicat)

- `a_mostra_nomes_verificats` i `a_mostra_nomes_certificades` llegeixen `verificacio_documental` i `sim_estat_certificacio`, que són de l'evidència antiga. A Cellnex 2016-2022 la regla torna a posar 1, com abans de la Q3 (l'etiqueta va passar de 1 a ND i ha tornat a 1 per D37). Si les mostres han de seguir l'estat actual de l'evidència, caldrà una regla nova amb `estat/estat_files.py`.

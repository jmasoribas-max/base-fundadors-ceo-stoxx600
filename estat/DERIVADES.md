# Columnes derivades recalculades

Generat per `estat/derivades.py` a partir dels camps primaris de `dades/base_isin_any_v8r3.csv`. No toca `dades/`. Regles i fonts: `docs/COLUMNES_DERIVADES.md`. Valors recalculats: `estat/derivades.csv`.

Cel·les que difereixen de `dades/`: **556** a 59 files. Cel·les amb una decisió pendent (conserven el valor de `dades/`): 46.

## Diferències per columna

| Columna | Regla | Cel·les que canvien | Transicions |
|---|---|---:|---|
| `a_mostra_principal` | 1 si fora_panel=0, FounderCEO és 0 o 1 i dret_temporal≠1 (J14, D31, D34) | 0 | — |
| `a_mostra_nomes_verificats` | 1 si a_mostra_principal=1 i verificacio_documental=verificat | 8 | `0→1`: 7, `1→0`: 1 |
| `a_mostra_nomes_certificades` | 1 si a_mostra_principal=1 i sim_estat_certificacio=certificada | 8 | `0→1`: 7, `1→0`: 1 |
| `n_ceos` | nombre de noms de `ceos` (separats per |) | 0 | — |
| `motiu_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `detall_motiu_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `motiu_nd_article` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `tancament_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `motiu_na` | buit si FounderCEO no és NA_sense_ceo (C4 de estat/estat_files.py) | 0 | — |
| `founderceo_rob_na_com_0` | NA_sense_ceo → 0; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_nd_com_0` | no_determinat → 0; la resta copia FounderCEO | 8 | `0→1`: 6, `1→0`: 2 |
| `founderceo_rob_na_i_nd_com_0` | NA_sense_ceo i no_determinat → 0; la resta copia FounderCEO | 8 | `0→1`: 6, `1→0`: 2 |
| `founderceo_rob_nd_com_1` | no_determinat → 1; la resta copia FounderCEO | 35 | `1→0`: 35 |
| `founderceo_rob_fundacio_corporativa_com_0` | F amb la marca fundacio_corporativa → 0; la resta copia FounderCEO | 39 | `no_determinat→0`: 33, `no_determinat→1`: 6 |
| `founderceo_rob_r3_president_exec_com_1` | president executiu fundador que només seria CEO per R3 → 1; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_ft` | F amb FT a `regles` (l'1 ve de l'FT) → 0 (Q7); la resta copia FounderCEO | 52 | `no_determinat→0`: 43, `no_determinat→1`: 6, `1→0`: 2, `1→NA_sense_ceo`: 1 |
| `founderceo_rob_ft_nomes_ab` | F amb FT a `regles` i l'FT sense fonts A/B → el valor sense FT; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_spinoff_com_0` | F amb spinoff=1 → 0; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_r2b_com_na` | R2b (a `regles` o marca r2b) → NA_sense_ceo; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_pre_d37` | F per D37 → la classificació amb el criteri anterior (entrada manual); la resta copia FounderCEO | 35 | `no_determinat→0`: 33, `1→0`: 2 |
| `founderceo_rob_sense_origen_intern` | F amb la marca origen_intern → no_determinat; la resta copia FounderCEO | 41 | `no_determinat→0`: 35, `no_determinat→1`: 6 |
| `founderceo_rob_sense_r3` | CEO per R3 amb el càrrec vacant → NA_sense_ceo; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_cita_contemporania` | F amb d37_cita_contemporania=no → 0 (D37a, regla 27); la resta copia FounderCEO | 35 | `no_determinat→0`: 33, `1→0`: 2 |
| `founderceo_rob_sense_fundador_transformador` | fundador_transformador=1 → founderceo_rob_pre_d37; la resta copia FounderCEO (v8 r1) | 0 | — |
| `sense_fundador_transformador` | còpia de founderceo_rob_sense_fundador_transformador | 0 | — |
| `founderceo_rob_fundador_escissio_com_0` | F amb fundador_escissio=1 → 0; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_c_com_nd` | P amb `regles` = c_AAF64_reserva sola → no_determinat; la resta copia FounderCEO | 41 | `no_determinat→0`: 33, `no_determinat→1`: 6, `1→0`: 2 |
| `founderceo_rob_sense_decisions_doctorat` | FounderCEO_v75r2 si la fila porta una decisió de Doctorat de la llista v8 r1 i cap lot de correcció no n'ha canviat l'etiqueta; la resta copia FounderCEO | 0 | — |

## Per què difereixen

- Files on l'etiqueta va canviar sense recalcular la columna (lots de correcció o canvis de la v8): 546 cel·les.
- Diferències sense canvi d'etiqueta (coherència de la regla): 10 cel·les.

| ISIN | Any | Empresa | Columna | Ara | Recalculat |
|---|---|---|---|---|---|
| `FR0000121014` | 2016 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2017 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2018 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2019 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2020 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2021 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2022 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2023 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2024 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |
| `FR0000121014` | 2025 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_sense_ft` | no_determinat | 0 |

## Decisions pendents

Cel·les que conserven el valor de `dades/` fins que Jordi decideixi. Valor amb la regla recomanada:

| ISIN | Any | Empresa | Columna | Ara | Amb la regla recomanada |
|---|---|---|---|---|---|
| `FR0000121014` | 2016 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2017 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2018 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2019 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2020 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2021 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2022 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2023 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2024 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000121014` | 2025 | LVMH Moët Henn. L. Vuitton SE  | `founderceo_rob_ft_nomes_ab` | no_determinat | 0 |
| `FR0000130650` | 2016 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0000130650` | 2016 | Dassault Systèmes S.A. Actions | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0000130650` | 2016 | Dassault Systèmes S.A. Actions | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0000130650` | 2016 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0000130650` | 2017 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0000130650` | 2017 | Dassault Systèmes S.A. Actions | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0000130650` | 2017 | Dassault Systèmes S.A. Actions | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0000130650` | 2017 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0000130650` | 2018 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0000130650` | 2018 | Dassault Systèmes S.A. Actions | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0000130650` | 2018 | Dassault Systèmes S.A. Actions | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0000130650` | 2018 | Dassault Systèmes S.A. Actions | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0000130650` | 2019 | Dassault Systemes SE Actions P | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0000130650` | 2019 | Dassault Systemes SE Actions P | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0000130650` | 2019 | Dassault Systemes SE Actions P | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0000130650` | 2019 | Dassault Systemes SE Actions P | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0000130650` | 2020 | Dassault Systemes SE Actions P | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0000130650` | 2020 | Dassault Systemes SE Actions P | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0000130650` | 2020 | Dassault Systemes SE Actions P | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0000130650` | 2020 | Dassault Systemes SE Actions P | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0014003TT8` | 2021 | Dassault Systemes SE Actions P | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0014003TT8` | 2021 | Dassault Systemes SE Actions P | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0014003TT8` | 2021 | Dassault Systemes SE Actions P | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0014003TT8` | 2021 | Dassault Systemes SE Actions P | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0014003TT8` | 2022 | Dassault Systemes SE Actions P | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0014003TT8` | 2022 | Dassault Systemes SE Actions P | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0014003TT8` | 2022 | Dassault Systemes SE Actions P | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0014003TT8` | 2022 | Dassault Systemes SE Actions P | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `FR0014003TT8` | 2023 | Dassault Systemes SE Actions P | `founderceo_rob_fundacio_corporativa_com_0` | 0 | 1 |
| `FR0014003TT8` | 2023 | Dassault Systemes SE Actions P | `founderceo_rob_spinoff_com_0` | 0 | 1 |
| `FR0014003TT8` | 2023 | Dassault Systemes SE Actions P | `founderceo_rob_sense_origen_intern` | 0 | 1 |
| `FR0014003TT8` | 2023 | Dassault Systemes SE Actions P | `founderceo_rob_fundador_escissio_com_0` | 0 | 1 |
| `GB00B17BBQ50` | 2016 | Investec PLC Registered Shares | `founderceo_rob_cita_contemporania` | no_determinat | 0 |
| `GB00B17BBQ50` | 2017 | Investec PLC Registered Shares | `founderceo_rob_cita_contemporania` | no_determinat | 0 |
| `GB00BG12Y042` | 2023 | Energean PLC Registered Shares | `founderceo_rob_cita_contemporania` | 1 | 0 |
| `GB00BYRJ5J14` | 2020 | Primary Health Properties PLC  | `founderceo_rob_cita_contemporania` | 1 | 0 |

## Entrades manuals

- `founderceo_rob_pre_d37` a les 77 files F per D37 (`D37` a `regles`): el valor es pren de `dades/`, perquè la classificació anterior a la D37 no és a cap camp primari (decisió 4 de `docs/COLUMNES_DERIVADES.md`). D'aquí també `founderceo_rob_sense_fundador_transformador` a les que tenen `fundador_transformador`=1.
- Llistes de l'script, fets sense camp primari: `R3_PRESIDENT_FUNDADOR` (3 files), `CEO_R3` (26), `FT_SENSE_FONT_AB` (17). Marques proposades a `docs/COLUMNES_DERIVADES.md`.

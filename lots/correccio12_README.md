# Lot de correcció 12: columnes derivades recalculades

- **Proposta:** Claude, 8/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Canvis:** [`correccio12_canvis.csv`](correccio12_canvis.csv), **556 cel·les a 59 files** (`CO12-001` a `CO12-556`). No canvia `FounderCEO`, `ceos` ni `marques`, ni cap columna primària.
- **D'on surt:** `python3 estat/derivades.py --canvis lots/correccio12_canvis.csv`. L'script recalcula les 28 columnes derivades de la base a partir dels camps primaris. La regla de cada columna i la seva font són a [`docs/COLUMNES_DERIVADES.md`](../docs/COLUMNES_DERIVADES.md).
- **Aplicació:** `python3 estat/aplica_canvis.py lots/correccio12_canvis.csv --aplica --origen correccio12_claude`: CSV, xlsx, 188 entrades al registre i 17 fitxes. Després, `python3 estat/derivades.py --comprova` dona 0 diferències (queden 46 cel·les amb decisió pendent, que conserven el valor que tenien).
- **Control nou al CI:** `estat/derivades.py --comprova` s'afegeix a `.github/workflows/valida_pr.yml`. A partir d'ara, un PR que canviï una etiqueta sense recalcular les derivades no passa la comprovació. Per recalcular-les: `python3 estat/derivades.py --canvis lots/<lot>_canvis.csv`.

## Per què

Les columnes derivades les calculaven scripts que no són al repositori. Quan un lot canviava l'etiqueta, les derivades es canviaven a mà, i algunes files es van quedar amb valors antics:

| Origen | Files | Cel·les |
|---|---:|---:|
| Etiqueta canviada a la v8 i als lots de Doctorat, ND-1 i PR #6 sense recalcular les robusteses (`sim_canvi`=1): Anheuser-Busch InBev 2021-2025, Drillisch 2017, Unicaja 2025, Mandatum 2025, Orpea 2016-2021, SFR 2016, Dechra 2018-2023, Mediclinic 2016-2017, Harbour Energy 2022-2023, B&M 2016-2021, Aroundtown 2017-2020, Steinhoff 2016-2017, CD Projekt 2023 i Swedbank 2016-2018 | 41 | 529 |
| Cellnex 2016-2022: l'etiqueta va passar a ND (lot de correcció 2) i va tornar a 1 (lot de correcció 8), però les dues mostres restringides no es van restaurar | 7 | 14 |
| Tritax Big Box 2021: el lot de correcció 6 la va passar a NA sense actualitzar `founderceo_rob_sense_ft` ni les dues mostres restringides | 1 | 3 |
| LVMH 2016-2025: `founderceo_rob_sense_ft` era ND; la Q7 diu 0 per a tots els FT, LVMH inclòs | 10 | 10 |

Fora de LVMH, totes les diferències són de files que han canviat d'etiqueta. No n'hi ha cap que no s'expliqui.

## Canvis per columna i transició

| Columna | Cel·les | Transicions |
|---|---:|---|
| `founderceo_rob_sense_ft` | 52 | ND→0: 43 (33 + LVMH 10), ND→1: 6, 1→0: 2, 1→NA: 1 |
| `founderceo_rob_na_com_0` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_ft_nomes_ab` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_spinoff_com_0` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_r2b_com_na` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_sense_origen_intern` | 41 | ND→0: 35, ND→1: 6 |
| `founderceo_rob_sense_r3` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_fundador_escissio_com_0` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_c_com_nd` | 41 | ND→0: 33, ND→1: 6, 1→0: 2 |
| `founderceo_rob_fundacio_corporativa_com_0` | 39 | ND→0: 33, ND→1: 6 |
| `founderceo_rob_nd_com_1` | 35 | 1→0: 35 |
| `founderceo_rob_pre_d37` | 35 | ND→0: 33, 1→0: 2 |
| `founderceo_rob_cita_contemporania` | 35 | ND→0: 33, 1→0: 2 |
| `founderceo_rob_nd_com_0` | 8 | 0→1: 6, 1→0: 2 |
| `founderceo_rob_na_i_nd_com_0` | 8 | 0→1: 6, 1→0: 2 |
| `a_mostra_nomes_verificats` | 8 | 0→1: 7 (Cellnex), 1→0: 1 (Tritax 2021) |
| `a_mostra_nomes_certificades` | 8 | 0→1: 7 (Cellnex), 1→0: 1 (Tritax 2021) |

Sense canvis: `a_mostra_principal`, `n_ceos`, els cinc camps de motiu, `founderceo_rob_r3_president_exec_com_1`, `founderceo_rob_sense_fundador_transformador`, `sense_fundador_transformador` i `founderceo_rob_sense_decisions_doctorat`.

Les 6 transicions ND→1 són B&M 2016-2021 (F des del PR #6). Els 1→0 de les robusteses són Harbour Energy 2022-2023 (P des de la v8); els de les mostres, Tritax 2021. A `founderceo_rob_sense_ft`, B&M hi passa a 1 perquè el seu 1 no ve de l'FT.

## Decisions que no entren en aquest lot

Detall, opcions i files a [`docs/COLUMNES_DERIVADES.md`](../docs/COLUMNES_DERIVADES.md), secció «Decisions». Les cel·les afectades conserven el valor d'avui.

1. **Dassault Systèmes 2016-2023:** escissió i fundació corporativa (4 columnes, 32 cel·les). Recomanació: registrar l'escissió del 1981 i posar `fundador_escissio`=1 i `spinoff`=1, com demanava l'anàlisi aprovada de la C3.
2. **Cita no contemporània: 0 o `pre_d37`** (Investec 2016-2017, Energean 2023, Primary Health 2020; 4 cel·les). Recomanació: 0 (regla 27).
3. **FT sense fonts A/B** (`founderceo_rob_ft_nomes_ab`, CTS Eventim i LVMH). Recomanació: si l'FT de CTS també té font A/B, la columna copia l'etiqueta (la Q7 ja exigeix fonts A/B).
4. **`founderceo_rob_pre_d37` a les 77 files D37:** el valor no és a cap camp primari. Proposta: marques `pre_d37_1`, `pre_d37_0` o `pre_d37_nd`.
5. **`founderceo_rob_sense_r3`:** quins CEO són per R3. Proposta: marca `ceo_r3` a les 26 files que avui són NA; i `r3_president_fundador` a les 3 de `founderceo_rob_r3_president_exec_com_1`.
6. **`founderceo_rob_c_com_nd`:** la regla de `regles` (base) o la de l'evidència (`estat/robusteses.py`; difereixen en 767 files). Recomanació: la de l'evidència en congelar la base.
7. **`ft_rob_3anys`:** sense regla escrita. Recomanació: declarar-la històrica.

Dues decisions sí que s'apliquen, perquè la regla és escrita: LVMH a 0 a `founderceo_rob_sense_ft` (Q7, que nomena LVMH) i Cellnex a les mostres restringides (regla de C2, amb `verificacio_documental` i `sim_estat_certificacio` de l'evidència antiga). Si Jordi no hi està d'acord, se'n treuen les línies (`founderceo_rob_sense_ft` de `FR0000121014`, i `a_mostra_nomes_*` de `ES0105066007`).

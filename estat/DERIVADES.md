# Columnes derivades recalculades

Generat per `estat/derivades.py` a partir dels camps primaris de `dades/base_isin_any_v8r3.csv`. No toca `dades/`. Regles i fonts: `docs/COLUMNES_DERIVADES.md`. Valors recalculats: `estat/derivades.csv`.

Cel·les que difereixen de `dades/`: **0** a 0 files. Cel·les amb una decisió pendent (conserven el valor de `dades/`): 0.

## Diferències per columna

| Columna | Regla | Cel·les que canvien | Transicions |
|---|---|---:|---|
| `a_mostra_principal` | 1 si fora_panel=0, FounderCEO és 0 o 1 i dret_temporal≠1 (J14, D31, D34) | 0 | — |
| `a_mostra_nomes_verificats` | 1 si a_mostra_principal=1 i verificacio_documental=verificat | 0 | — |
| `a_mostra_nomes_certificades` | 1 si a_mostra_principal=1 i sim_estat_certificacio=certificada | 0 | — |
| `n_ceos` | nombre de noms de `ceos` (separats per |) | 0 | — |
| `motiu_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `detall_motiu_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `motiu_nd_article` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `tancament_nd` | buit si FounderCEO no és no_determinat (precedent CO1-002) | 0 | — |
| `motiu_na` | buit si FounderCEO no és NA_sense_ceo (C4 de estat/estat_files.py) | 0 | — |
| `founderceo_rob_na_com_0` | NA_sense_ceo → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_nd_com_0` | no_determinat → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_na_i_nd_com_0` | NA_sense_ceo i no_determinat → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_nd_com_1` | no_determinat → 1; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_fundacio_corporativa_com_0` | F amb la marca fundacio_corporativa → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_r3_president_exec_com_1` | marca r3_president_fundador (president executiu fundador que només seria CEO per R3) → 1; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_ft` | F amb FT a `regles` (l'1 ve de l'FT) → 0 (Q7); la resta copia FounderCEO | 0 | — |
| `founderceo_rob_ft_nomes_ab` | F amb FT a `regles` i la marca ft_sense_font_ab → el valor sense FT; la resta copia FounderCEO (cap fila té la marca: la Q7 ja exigeix fonts A/B) | 0 | — |
| `founderceo_rob_spinoff_com_0` | F amb spinoff=1 → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_r2b_com_na` | R2b (a `regles` o marca r2b) → NA_sense_ceo; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_pre_d37` | F per D37 → la classificació amb el criteri anterior, de la marca pre_d37_1, pre_d37_0 o pre_d37_nd; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_origen_intern` | F amb la marca origen_intern → no_determinat; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_r3` | marca ceo_r3 (CEO per R3 amb el càrrec vacant) → NA_sense_ceo; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_cita_contemporania` | F amb d37_cita_contemporania=no → 0 (D37a, regla 27); la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_fundador_transformador` | fundador_transformador=1 → founderceo_rob_pre_d37; la resta copia FounderCEO (v8 r1) | 0 | — |
| `sense_fundador_transformador` | còpia de founderceo_rob_sense_fundador_transformador | 0 | — |
| `founderceo_rob_fundador_escissio_com_0` | F amb fundador_escissio=1 → 0; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_c_com_nd` | P amb `regles` = c_AAF64_reserva sola → no_determinat; la resta copia FounderCEO | 0 | — |
| `founderceo_rob_sense_decisions_doctorat` | FounderCEO_v75r2 si la fila porta una decisió de Doctorat de la llista v8 r1 i cap lot de correcció no n'ha canviat l'etiqueta; la resta copia FounderCEO | 0 | — |

## Per què difereixen

- Files on l'etiqueta va canviar sense recalcular la columna (lots de correcció o canvis de la v8): 0 cel·les.
- Diferències sense canvi d'etiqueta (coherència de la regla): 0 cel·les.

## Decisions pendents

Cel·les que conserven el valor de `dades/` fins que Jordi decideixi. Valor amb la regla recomanada:

Cap.

## Entrades manuals

- Files F per D37 sense la marca `pre_d37_*` (el valor de `founderceo_rob_pre_d37` es pren de `dades/`): 0.
- Les llistes que l'script portava (CEO per R3, president executiu fundador per R3 i classificació anterior a la D37) són ara marques de la base: `ceo_r3`, `r3_president_fundador` i `pre_d37_1`, `pre_d37_0` o `pre_d37_nd` (lot de correcció 14).

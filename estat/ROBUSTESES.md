# Robusteses calculades per script

Generat per `estat/robusteses.py` a partir de la base, del registre i de `estat/estat_files.py`. No toca `dades/`: les columnes es copiaran a la base en congelar-la. Les regles de cada columna són a la capçalera de l'script.

Mostra principal (`a_mostra_principal`=1): 5.967 files. 370 F (6.20 %).

| Columna | Files que canvien (tota la base) | F a la mostra | P a la mostra | ND a la mostra | Altres a la mostra | % F (F / (F + P)) |
|---|---:|---:|---:|---:|---:|---:|
| `founderceo_rob_regla25_nd` | 726 | 331 | 4911 | 725 | 0 | 6.31 % |
| `founderceo_rob_r25_p1p2` | 88 | 364 | 5515 | 88 | 0 | 6.19 % |
| `founderceo_rob_r25_p3` | 159 | 370 | 5438 | 159 | 0 | 6.37 % |
| `founderceo_rob_r25_p4` | 31 | 340 | 5597 | 30 | 0 | 5.73 % |
| `founderceo_rob_r25_p6` | 3 | 367 | 5597 | 3 | 0 | 6.15 % |
| `founderceo_rob_r25_p7` | 10 | 370 | 5587 | 10 | 0 | 6.21 % |
| `founderceo_rob_r25_p8` | 421 | 370 | 5176 | 421 | 0 | 6.67 % |
| `founderceo_rob_sense_interval` | 52 | 362 | 5553 | 52 | 0 | 6.12 % |
| `founderceo_rob_conflicte_fonts` | 7 | 377 | 5590 | 0 | 0 | 6.32 % |
| `founderceo_rob_dues_fonts` | 11 | 360 | 5597 | 10 | 0 | 6.04 % |
| `founderceo_rob_sense_gestio_externa` | 12 | 363 | 5596 | 0 | 8 | 6.09 % |
| `founderceo_rob_sense_titol_funcional` | 11 | 366 | 5594 | 0 | 7 | 6.14 % |
| `founderceo_rob_c_com_nd` | 53 | 364 | 5550 | 53 | 0 | 6.15 % |
| `founderceo_rob_llista_predecessora_nd` | 113 | 370 | 5484 | 113 | 0 | 6.32 % |
| `founderceo_rob_0_documentat` | 34 | 370 | 5564 | 33 | 0 | 6.24 % |
| `founderceo_rob_hereu_transformador_com_1` | 4 | 374 | 5593 | 0 | 0 | 6.27 % |
| `founderceo_rob_substitut_per_baixa` | 1 | 369 | 5598 | 0 | 0 | 6.18 % |

`founderceo_rob_llista_predecessora_nd` i la cerca d'una segona font per a les files F amb una sola font: decisió de Jordi del 25/11/2026.

`founderceo_rob_hereu_transformador_com_1` i `founderceo_rob_substitut_per_baixa`: decisions de Jordi del 8/12/2026 (lot de correcció 10).

# Robusteses calculades per script

Generat per `estat/robusteses.py` a partir de la base, del registre i de `estat/estat_files.py`. No toca `dades/`: les columnes es copiaran a la base en congelar-la. Les regles de cada columna són a la capçalera de l'script.

Mostra principal (`a_mostra_principal`=1): 5.967 files. 370 F (6.20 %).

| Columna | Files que canvien (tota la base) | F a la mostra | P a la mostra | ND a la mostra | Altres a la mostra | % F (F / (F + P)) |
|---|---:|---:|---:|---:|---:|---:|
| `founderceo_rob_regla25_nd` | 732 | 331 | 4905 | 731 | 0 | 6.32 % |
| `founderceo_rob_r25_p1p2` | 90 | 364 | 5513 | 90 | 0 | 6.19 % |
| `founderceo_rob_r25_p3` | 163 | 370 | 5434 | 163 | 0 | 6.37 % |
| `founderceo_rob_r25_p4` | 31 | 340 | 5597 | 30 | 0 | 5.73 % |
| `founderceo_rob_r25_p6` | 3 | 367 | 5597 | 3 | 0 | 6.15 % |
| `founderceo_rob_r25_p7` | 10 | 370 | 5587 | 10 | 0 | 6.21 % |
| `founderceo_rob_r25_p8` | 418 | 370 | 5179 | 418 | 0 | 6.67 % |
| `founderceo_rob_sense_interval` | 52 | 362 | 5553 | 52 | 0 | 6.12 % |
| `founderceo_rob_conflicte_fonts` | 7 | 377 | 5590 | 0 | 0 | 6.32 % |
| `founderceo_rob_dues_fonts` | 11 | 360 | 5597 | 10 | 0 | 6.04 % |
| `founderceo_rob_sense_gestio_externa` | 12 | 363 | 5596 | 0 | 8 | 6.09 % |
| `founderceo_rob_sense_titol_funcional` | 11 | 366 | 5594 | 0 | 7 | 6.14 % |
| `founderceo_rob_c_com_nd` | 44 | 370 | 5553 | 44 | 0 | 6.25 % |
| `founderceo_rob_llista_predecessora_nd` | 110 | 370 | 5487 | 110 | 0 | 6.32 % |
| `founderceo_rob_0_documentat` | 20 | 370 | 5577 | 20 | 0 | 6.22 % |
| `founderceo_rob_hereu_transformador_com_1` | 4 | 374 | 5593 | 0 | 0 | 6.27 % |
| `founderceo_rob_substitut_per_baixa` | 1 | 369 | 5598 | 0 | 0 | 6.18 % |

`founderceo_rob_llista_predecessora_nd` i la cerca d'una segona font per a les files F amb una sola font: decisió de Jordi del 25/11/2026.

`founderceo_rob_hereu_transformador_com_1` i `founderceo_rob_substitut_per_baixa`: decisions de Jordi del 8/12/2026 (lot de correcció 10).

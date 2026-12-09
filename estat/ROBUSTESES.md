# Robusteses calculades per script

Generat per `estat/robusteses.py` a partir de la base, del registre i de `estat/estat_files.py`. No toca `dades/`: les columnes es copiaran a la base en congelar-la. Les regles de cada columna són a la capçalera de l'script.

Mostra principal (`a_mostra_principal`=1): 5.967 files. 379 F (6.35 %).

| Columna | Files que canvien (tota la base) | F a la mostra | P a la mostra | ND a la mostra | Altres a la mostra | % F (F / (F + P)) |
|---|---:|---:|---:|---:|---:|---:|
| `founderceo_rob_regla25_nd` | 740 | 340 | 4888 | 739 | 0 | 6.50 % |
| `founderceo_rob_r25_p1p2` | 98 | 373 | 5496 | 98 | 0 | 6.36 % |
| `founderceo_rob_r25_p3` | 156 | 379 | 5432 | 156 | 0 | 6.52 % |
| `founderceo_rob_r25_p4` | 31 | 349 | 5588 | 30 | 0 | 5.88 % |
| `founderceo_rob_r25_p6` | 3 | 376 | 5588 | 3 | 0 | 6.30 % |
| `founderceo_rob_r25_p7` | 12 | 379 | 5576 | 12 | 0 | 6.36 % |
| `founderceo_rob_r25_p8` | 425 | 379 | 5163 | 425 | 0 | 6.84 % |
| `founderceo_rob_sense_interval` | 52 | 371 | 5544 | 52 | 0 | 6.27 % |
| `founderceo_rob_conflicte_fonts` | 7 | 386 | 5581 | 0 | 0 | 6.47 % |
| `founderceo_rob_dues_fonts` | 11 | 369 | 5588 | 10 | 0 | 6.19 % |
| `founderceo_rob_sense_gestio_externa` | 12 | 372 | 5587 | 0 | 8 | 6.24 % |
| `founderceo_rob_sense_titol_funcional` | 11 | 375 | 5585 | 0 | 7 | 6.29 % |
| `founderceo_rob_c_com_nd` | 44 | 379 | 5544 | 44 | 0 | 6.40 % |
| `founderceo_rob_llista_predecessora_nd` | 110 | 379 | 5478 | 110 | 0 | 6.47 % |
| `founderceo_rob_0_documentat` | 4 | 379 | 5584 | 4 | 0 | 6.36 % |
| `founderceo_rob_hereu_transformador_com_1` | 4 | 383 | 5584 | 0 | 0 | 6.42 % |
| `founderceo_rob_substitut_per_baixa` | 1 | 378 | 5589 | 0 | 0 | 6.33 % |

`founderceo_rob_llista_predecessora_nd` i la cerca d'una segona font per a les files F amb una sola font: decisió de Jordi del 25/11/2026.

`founderceo_rob_hereu_transformador_com_1` i `founderceo_rob_substitut_per_baixa`: decisions de Jordi del 8/12/2026 (lot de correcció 10).

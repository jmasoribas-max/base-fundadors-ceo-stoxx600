# Estat de la base per fila

Fitxer generat per `estat/estat_files.py`. No l'editis a mà. Definicions a [`estat/README.md`](README.md).

Entrades llegides:

- `dades/base_isin_any_v8r3.csv` SHA-256 `9c3b4a838f8443cf3183945457dbad25df2dcaad4df5b17fdc7c9a8a0512248b`
- `docs/REGISTRE_CANVIS.csv` SHA-256 `644df59934300899160bb74684f18ab27d8f6d5d09bdfe3769b752019e3d478b` (20.124 entrades)
- `PENDENTS.md` SHA-256 `923f2d5261bb7eb1e63464a375488a6bed135b23921c1175594acfe6bc0cd684`
- `estat/dubtes_tancats.csv` SHA-256 `e008555e34a8de5f201564d6386a0e238e52e434227fd9cbc672872b9c366215`

## Resum per etiqueta

| Etiqueta | Files | C1 CEO | C2 fundador | C1 i C2 | C4 coherent i sense dubtes | C3 arxiu | **Acabades** |
|---|---:|---:|---:|---:|---:|---:|---:|
| F (`1`) | 359 | 359 (100,0 %) | 357 (99,4 %) | 357 (99,4 %) | 359 (100,0 %) | 199 (55,4 %) | **199 (55,4 %)** |
| P (`0`) | 5.621 | 5.604 (99,7 %) | 5.586 (99,4 %) | 5.571 (99,1 %) | 5.619 (100,0 %) | 1.809 (32,2 %) | **1.807 (32,1 %)** |
| NA | 32 | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 22 (68,8 %) | **22 (68,8 %)** |
| ND | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 6.012 | 5.995 (99,7 %) | 5.975 (99,4 %) | 5.960 (99,1 %) | 6.010 (100,0 %) | 2.030 (33,8 %) | **2.028 (33,7 %)** |

## Embut

| Pas | Files |
|---|---:|
| Panell | 6.012 |
| Amb evidència de CEO i de fundador (C1 i C2) | 5.960 (99,1 %) |
| … i coherents, sense dubtes oberts (C4) | 5.958 (99,1 %) |
| … i arxivades a Wayback amb la cita verificada (C3): **acabades** | 2.028 (33,7 %) |

## Què falta, per condició

Una fila pot tenir més d'una mancança.

| Mancança | F | P | NA | ND | Total |
|---|---:|---:|---:|---:|---:|
| `falta_ceo` | 0 | 17 | 0 | 0 | 17 |
| `falta_fundador` | 2 | 35 | 0 | 0 | 37 |
| `incoherent` | 0 | 2 | 0 | 0 | 2 |
| `dubte_obert` | 0 | 0 | 0 | 0 | 0 |
| `falta_arxiu` | 160 | 3.812 | 10 | 0 | 3.982 |

## Detall de C1 (CEO) i C2 (fundador)

| Valor de `c1_ceo` | Files |
|---|---:|
| `ok` | 5.963 |
| `rsc_documentat` | 32 |
| `co_ceo_parcial` | 9 |
| `falta` | 8 |

| Valor de `c2_fundador` | Files |
|---|---:|
| `ok_prova_b` | 2.120 |
| `ok_prova_a` | 1.851 |
| `ok_prova_d` | 805 |
| `ok_prova_e` | 663 |
| `ok_registre` | 350 |
| `ok_prova_c` | 112 |
| `prova_incompleta` | 35 |
| `rsc_documentat` | 32 |
| `ok_prova_b|b` | 25 |
| `ok_columna_antiga` | 7 |
| `ok_prova_d|d` | 6 |
| `falta` | 2 |
| `ok_prova_b|b|b|d|b` | 2 |
| `ok_prova_d|b` | 1 |
| `ok_prova_b|d` | 1 |

### C2 de les files P: prova de no fundador completa per parts

Decisió de Jordi del 24/11/2026 (opció b): un 0 només compta com a documentat si la prova té totes les parts, cadascuna amb la seva cita A/B. Parts: a llista de fundadors; e origen estatal o corporatiu; c any de fundació 64 anys o més abans; b any de fundació i naixement del CEO; d any de fundació i ocupador anterior del CEO.

| | Files P |
|---|---:|
| Amb alguna cita de fundador (criteri anterior al 24/11) | 5.563 (99,0 %) |
| Amb una prova completa per parts (criteri vigent) | 5.586 (99,4 %) |
| … prova a (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.851 |
| … prova e (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 663 |
| … prova b (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 2.149 |
| … prova d (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 815 |
| … prova c (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 112 |
| Cita que diu que el CEO és fundador (contradicció, a revisar) | 0 |
| Amb alguna part però sense cap prova completa | 35 |
| Sense cap part documentada | 0 |

| Valor de `c3_arxiu` | Files |
|---|---:|
| `falta_fundador` | 2.244 |
| `ok` | 2.030 |
| `falta_ceo+fundador` | 1.345 |
| `falta_ceo` | 336 |
| `sense_evidencia` | 52 |
| `falta_fundador_columna_antiga` | 5 |

## Segons l'estat de certificació antic (`sim_estat_certificacio`)

| Estat antic | Files | C1 i C2 | Acabades |
|---|---:|---:|---:|
| `certificada` | 1.773 | 1.758 (99,2 %) | 198 (11,2 %) |
| `certificada_ceo_pendent` | 108 | 108 (100,0 %) | 56 (51,9 %) |
| `no_certificada` | 241 | 241 (100,0 %) | 192 (79,7 %) |
| `fora_mostra_auditoria` | 3.890 | 3.853 (99,0 %) | 1.582 (40,7 %) |

## Per empresa (ISIN)

| | Totes les files amb C1 i C2 | Totes les files acabades | Total |
|---|---:|---:|---:|
| Empreses amb almenys un any F | 90 | 35 | 91 |
| Totes les empreses | 1.020 | 288 | 1.040 |

## Incoherències del CSV (2 files)

| ISIN | Any | FounderCEO | `ceos` | `regles` | Problema |
|---|---|---|---|---|---|
| `DE000KBX1006` | 2019 | 0 | Ralph Heuwing|Peter Laier|Jürgen Wilder | `R-SC;R2b` | P_sense_prova_de_no |
| `DE000KBX1006` | 2020 | 0 | Peter Laier|Frank Markus Weber|Jürgen Wilder | `R-SC;R2b` | P_sense_prova_de_no |

## Avisos (no bloquegen)

- `carrec_no_detectat_a_la_cita`: 99 files
- `prova_C2_diferent_de_regles`: 3196 files

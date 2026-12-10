# Estat de la base per fila

Fitxer generat per `estat/estat_files.py`. No l'editis a mà. Definicions a [`estat/README.md`](README.md).

Entrades llegides:

- `dades/base_isin_any_v8r3.csv` SHA-256 `381196cb9a3dfcbab7963238f2277377c6ba91bb33f6120b760c77551f99e12c`
- `docs/REGISTRE_CANVIS.csv` SHA-256 `464577b078a11a97b020e8108df7d55f2b2810f17a7754c47a28173e0b1cf1d5` (22.515 entrades)
- `PENDENTS.md` SHA-256 `923f2d5261bb7eb1e63464a375488a6bed135b23921c1175594acfe6bc0cd684`
- `estat/dubtes_tancats.csv` SHA-256 `e008555e34a8de5f201564d6386a0e238e52e434227fd9cbc672872b9c366215`

## Resum per etiqueta

| Etiqueta | Files | C1 CEO | C2 fundador | C1 i C2 | C4 coherent i sense dubtes | C3 arxiu | **Acabades** |
|---|---:|---:|---:|---:|---:|---:|---:|
| F (`1`) | 381 | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 367 (96,3 %) | **367 (96,3 %)** |
| P (`0`) | 5.599 | 5.599 (100,0 %) | 5.595 (99,9 %) | 5.595 (99,9 %) | 5.599 (100,0 %) | 4.786 (85,5 %) | **4.786 (85,5 %)** |
| NA | 32 | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 30 (93,8 %) | **30 (93,8 %)** |
| ND | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 6.012 | 6.012 (100,0 %) | 6.008 (99,9 %) | 6.008 (99,9 %) | 6.012 (100,0 %) | 5.183 (86,2 %) | **5.183 (86,2 %)** |

## Embut

| Pas | Files |
|---|---:|
| Panell | 6.012 |
| Amb evidència de CEO i de fundador (C1 i C2) | 6.008 (99,9 %) |
| … i coherents, sense dubtes oberts (C4) | 6.008 (99,9 %) |
| … i arxivades a Wayback amb la cita verificada (C3): **acabades** | 5.183 (86,2 %) |

## Què falta, per condició

Una fila pot tenir més d'una mancança.

| Mancança | F | P | NA | ND | Total |
|---|---:|---:|---:|---:|---:|
| `falta_ceo` | 0 | 0 | 0 | 0 | 0 |
| `falta_fundador` | 0 | 4 | 0 | 0 | 4 |
| `incoherent` | 0 | 0 | 0 | 0 | 0 |
| `dubte_obert` | 0 | 0 | 0 | 0 | 0 |
| `falta_arxiu` | 14 | 813 | 2 | 0 | 829 |

## Detall de C1 (CEO) i C2 (fundador)

| Valor de `c1_ceo` | Files |
|---|---:|
| `ok` | 5.980 |
| `rsc_documentat` | 32 |

| Valor de `c2_fundador` | Files |
|---|---:|
| `ok_prova_b` | 1.947 |
| `ok_prova_a` | 1.898 |
| `ok_prova_d` | 945 |
| `ok_prova_e` | 724 |
| `ok_registre` | 381 |
| `ok_prova_c` | 46 |
| `rsc_documentat` | 32 |
| `ok_prova_b|b` | 25 |
| `ok_prova_d|d` | 7 |
| `prova_incompleta` | 4 |
| `ok_prova_b|b|b|d|b` | 2 |
| `ok_prova_d|b` | 1 |

### C2 de les files P: prova de no fundador completa per parts

Decisió de Jordi del 24/11/2026 (opció b): un 0 només compta com a documentat si la prova té totes les parts, cadascuna amb la seva cita A/B. Parts: a llista de fundadors; e origen estatal o corporatiu; c any de fundació 64 anys o més abans; b any de fundació i naixement del CEO; d any de fundació i ocupador anterior del CEO.

| | Files P |
|---|---:|
| Amb alguna cita de fundador (criteri anterior al 24/11) | 5.583 (99,7 %) |
| Amb una prova completa per parts (criteri vigent) | 5.595 (99,9 %) |
| … prova a (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.898 |
| … prova e (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 724 |
| … prova b (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.975 |
| … prova d (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 955 |
| … prova c (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 46 |
| Cita que diu que el CEO és fundador (contradicció, a revisar) | 0 |
| Amb alguna part però sense cap prova completa | 4 |
| Sense cap part documentada | 0 |

| Valor de `c3_arxiu` | Files |
|---|---:|
| `ok` | 5.183 |
| `falta_fundador` | 642 |
| `falta_ceo` | 125 |
| `falta_ceo+fundador` | 58 |
| `sense_evidencia` | 4 |

## Segons l'estat de certificació antic (`sim_estat_certificacio`)

| Estat antic | Files | C1 i C2 | Acabades |
|---|---:|---:|---:|
| `certificada` | 1.773 | 1.770 (99,8 %) | 1.563 (88,2 %) |
| `certificada_ceo_pendent` | 108 | 108 (100,0 %) | 85 (78,7 %) |
| `no_certificada` | 241 | 241 (100,0 %) | 224 (92,9 %) |
| `fora_mostra_auditoria` | 3.890 | 3.889 (100,0 %) | 3.311 (85,1 %) |

## Per empresa (ISIN)

| | Totes les files amb C1 i C2 | Totes les files acabades | Total |
|---|---:|---:|---:|
| Empreses amb almenys un any F | 96 | 88 | 96 |
| Totes les empreses | 1.038 | 826 | 1.040 |

## Incoherències del CSV (0 files)


## Avisos (no bloquegen)

- `carrec_no_detectat_a_la_cita`: 98 files
- `prova_C2_diferent_de_regles`: 3210 files

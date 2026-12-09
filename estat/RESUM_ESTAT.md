# Estat de la base per fila

Fitxer generat per `estat/estat_files.py`. No l'editis a mà. Definicions a [`estat/README.md`](README.md).

Entrades llegides:

- `dades/base_isin_any_v8r3.csv` SHA-256 `381196cb9a3dfcbab7963238f2277377c6ba91bb33f6120b760c77551f99e12c`
- `docs/REGISTRE_CANVIS.csv` SHA-256 `d76288b4429898ef191c515865d8986df684ff07580993660213658776a55067` (22.515 entrades)
- `PENDENTS.md` SHA-256 `923f2d5261bb7eb1e63464a375488a6bed135b23921c1175594acfe6bc0cd684`
- `estat/dubtes_tancats.csv` SHA-256 `e008555e34a8de5f201564d6386a0e238e52e434227fd9cbc672872b9c366215`

## Resum per etiqueta

| Etiqueta | Files | C1 CEO | C2 fundador | C1 i C2 | C4 coherent i sense dubtes | C3 arxiu | **Acabades** |
|---|---:|---:|---:|---:|---:|---:|---:|
| F (`1`) | 381 | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 306 (80,3 %) | **306 (80,3 %)** |
| P (`0`) | 5.599 | 5.599 (100,0 %) | 5.595 (99,9 %) | 5.595 (99,9 %) | 5.599 (100,0 %) | 3.633 (64,9 %) | **3.633 (64,9 %)** |
| NA | 32 | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 26 (81,2 %) | **26 (81,2 %)** |
| ND | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 6.012 | 6.012 (100,0 %) | 6.008 (99,9 %) | 6.008 (99,9 %) | 6.012 (100,0 %) | 3.965 (66,0 %) | **3.965 (66,0 %)** |

## Embut

| Pas | Files |
|---|---:|
| Panell | 6.012 |
| Amb evidència de CEO i de fundador (C1 i C2) | 6.008 (99,9 %) |
| … i coherents, sense dubtes oberts (C4) | 6.008 (99,9 %) |
| … i arxivades a Wayback amb la cita verificada (C3): **acabades** | 3.965 (66,0 %) |

## Què falta, per condició

Una fila pot tenir més d'una mancança.

| Mancança | F | P | NA | ND | Total |
|---|---:|---:|---:|---:|---:|
| `falta_ceo` | 0 | 0 | 0 | 0 | 0 |
| `falta_fundador` | 0 | 4 | 0 | 0 | 4 |
| `incoherent` | 0 | 0 | 0 | 0 | 0 |
| `dubte_obert` | 0 | 0 | 0 | 0 | 0 |
| `falta_arxiu` | 75 | 1.966 | 6 | 0 | 2.047 |

## Detall de C1 (CEO) i C2 (fundador)

| Valor de `c1_ceo` | Files |
|---|---:|
| `ok` | 5.980 |
| `rsc_documentat` | 32 |

| Valor de `c2_fundador` | Files |
|---|---:|
| `ok_prova_b` | 1.937 |
| `ok_prova_a` | 1.892 |
| `ok_prova_d` | 955 |
| `ok_prova_e` | 715 |
| `ok_registre` | 381 |
| `ok_prova_c` | 61 |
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
| … prova a (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.892 |
| … prova e (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 715 |
| … prova b (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.965 |
| … prova d (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 965 |
| … prova c (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 61 |
| Cita que diu que el CEO és fundador (contradicció, a revisar) | 0 |
| Amb alguna part però sense cap prova completa | 4 |
| Sense cap part documentada | 0 |

| Valor de `c3_arxiu` | Files |
|---|---:|
| `ok` | 3.965 |
| `falta_fundador` | 1.749 |
| `falta_ceo` | 149 |
| `falta_ceo+fundador` | 145 |
| `sense_evidencia` | 4 |

## Segons l'estat de certificació antic (`sim_estat_certificacio`)

| Estat antic | Files | C1 i C2 | Acabades |
|---|---:|---:|---:|
| `certificada` | 1.773 | 1.770 (99,8 %) | 1.176 (66,3 %) |
| `certificada_ceo_pendent` | 108 | 108 (100,0 %) | 69 (63,9 %) |
| `no_certificada` | 241 | 241 (100,0 %) | 190 (78,8 %) |
| `fora_mostra_auditoria` | 3.890 | 3.889 (100,0 %) | 2.530 (65,0 %) |

## Per empresa (ISIN)

| | Totes les files amb C1 i C2 | Totes les files acabades | Total |
|---|---:|---:|---:|
| Empreses amb almenys un any F | 96 | 70 | 96 |
| Totes les empreses | 1.038 | 588 | 1.040 |

## Incoherències del CSV (0 files)


## Avisos (no bloquegen)

- `carrec_no_detectat_a_la_cita`: 98 files
- `prova_C2_diferent_de_regles`: 3223 files

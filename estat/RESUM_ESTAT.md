# Estat de la base per fila

Fitxer generat per `estat/estat_files.py`. No l'editis a mà. Definicions a [`estat/README.md`](README.md).

Entrades llegides:

- `dades/base_isin_any_v8r3.csv` SHA-256 `381196cb9a3dfcbab7963238f2277377c6ba91bb33f6120b760c77551f99e12c`
- `docs/REGISTRE_CANVIS.csv` SHA-256 `1533495a713641faf203a4a1b2c400641910faf8dfebc20c39b0c87a846bbf98` (22.515 entrades)
- `PENDENTS.md` SHA-256 `923f2d5261bb7eb1e63464a375488a6bed135b23921c1175594acfe6bc0cd684`
- `estat/dubtes_tancats.csv` SHA-256 `e008555e34a8de5f201564d6386a0e238e52e434227fd9cbc672872b9c366215`

## Resum per etiqueta

| Etiqueta | Files | C1 CEO | C2 fundador | C1 i C2 | C4 coherent i sense dubtes | C3 arxiu | **Acabades** |
|---|---:|---:|---:|---:|---:|---:|---:|
| F (`1`) | 381 | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 381 (100,0 %) | 306 (80,3 %) | **306 (80,3 %)** |
| P (`0`) | 5.599 | 5.599 (100,0 %) | 5.595 (99,9 %) | 5.595 (99,9 %) | 5.599 (100,0 %) | 2.943 (52,6 %) | **2.943 (52,6 %)** |
| NA | 32 | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 26 (81,2 %) | **26 (81,2 %)** |
| ND | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 6.012 | 6.012 (100,0 %) | 6.008 (99,9 %) | 6.008 (99,9 %) | 6.012 (100,0 %) | 3.275 (54,5 %) | **3.275 (54,5 %)** |

## Embut

| Pas | Files |
|---|---:|
| Panell | 6.012 |
| Amb evidència de CEO i de fundador (C1 i C2) | 6.008 (99,9 %) |
| … i coherents, sense dubtes oberts (C4) | 6.008 (99,9 %) |
| … i arxivades a Wayback amb la cita verificada (C3): **acabades** | 3.275 (54,5 %) |

## Què falta, per condició

Una fila pot tenir més d'una mancança.

| Mancança | F | P | NA | ND | Total |
|---|---:|---:|---:|---:|---:|
| `falta_ceo` | 0 | 0 | 0 | 0 | 0 |
| `falta_fundador` | 0 | 4 | 0 | 0 | 4 |
| `incoherent` | 0 | 0 | 0 | 0 | 0 |
| `dubte_obert` | 0 | 0 | 0 | 0 | 0 |
| `falta_arxiu` | 75 | 2.656 | 6 | 0 | 2.737 |

## Detall de C1 (CEO) i C2 (fundador)

| Valor de `c1_ceo` | Files |
|---|---:|
| `ok` | 5.980 |
| `rsc_documentat` | 32 |

| Valor de `c2_fundador` | Files |
|---|---:|
| `ok_prova_b` | 1.982 |
| `ok_prova_a` | 1.857 |
| `ok_prova_d` | 941 |
| `ok_prova_e` | 719 |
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
| … prova a (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.857 |
| … prova e (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 719 |
| … prova b (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 2.010 |
| … prova d (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 951 |
| … prova c (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 61 |
| Cita que diu que el CEO és fundador (contradicció, a revisar) | 0 |
| Amb alguna part però sense cap prova completa | 4 |
| Sense cap part documentada | 0 |

| Valor de `c3_arxiu` | Files |
|---|---:|
| `ok` | 3.275 |
| `falta_fundador` | 2.427 |
| `falta_ceo+fundador` | 179 |
| `falta_ceo` | 127 |
| `sense_evidencia` | 4 |

## Segons l'estat de certificació antic (`sim_estat_certificacio`)

| Estat antic | Files | C1 i C2 | Acabades |
|---|---:|---:|---:|
| `certificada` | 1.773 | 1.770 (99,8 %) | 936 (52,8 %) |
| `certificada_ceo_pendent` | 108 | 108 (100,0 %) | 62 (57,4 %) |
| `no_certificada` | 241 | 241 (100,0 %) | 186 (77,2 %) |
| `fora_mostra_auditoria` | 3.890 | 3.889 (100,0 %) | 2.091 (53,8 %) |

## Per empresa (ISIN)

| | Totes les files amb C1 i C2 | Totes les files acabades | Total |
|---|---:|---:|---:|
| Empreses amb almenys un any F | 96 | 69 | 96 |
| Totes les empreses | 1.038 | 480 | 1.040 |

## Incoherències del CSV (0 files)


## Avisos (no bloquegen)

- `carrec_no_detectat_a_la_cita`: 98 files
- `prova_C2_diferent_de_regles`: 3182 files

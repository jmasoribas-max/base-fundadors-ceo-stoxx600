# Estat de la base per fila

Fitxer generat per `estat/estat_files.py`. No l'editis a mà. Definicions a [`estat/README.md`](README.md).

Entrades llegides:

- `dades/base_isin_any_v8r3.csv` SHA-256 `cfa1200458a16d951a39eb45a02fea26e10ac6ff80a0665ca41ec62ef703d99d`
- `docs/REGISTRE_CANVIS.csv` SHA-256 `ffcc7ff3ed0df2e07b422ec56f4c1ce1b2995b9789e92914956e3235e262cf3a` (22.065 entrades)
- `PENDENTS.md` SHA-256 `923f2d5261bb7eb1e63464a375488a6bed135b23921c1175594acfe6bc0cd684`
- `estat/dubtes_tancats.csv` SHA-256 `e008555e34a8de5f201564d6386a0e238e52e434227fd9cbc672872b9c366215`

## Resum per etiqueta

| Etiqueta | Files | C1 CEO | C2 fundador | C1 i C2 | C4 coherent i sense dubtes | C3 arxiu | **Acabades** |
|---|---:|---:|---:|---:|---:|---:|---:|
| F (`1`) | 359 | 359 (100,0 %) | 359 (100,0 %) | 359 (100,0 %) | 359 (100,0 %) | 195 (54,3 %) | **195 (54,3 %)** |
| P (`0`) | 5.621 | 5.621 (100,0 %) | 5.587 (99,4 %) | 5.587 (99,4 %) | 5.619 (100,0 %) | 1.705 (30,3 %) | **1.703 (30,3 %)** |
| NA | 32 | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 32 (100,0 %) | 22 (68,8 %) | **22 (68,8 %)** |
| ND | 0 | 0 | 0 | 0 | 0 | 0 | **0** |
| **Total** | 6.012 | 6.012 (100,0 %) | 5.978 (99,4 %) | 5.978 (99,4 %) | 6.010 (100,0 %) | 1.922 (32,0 %) | **1.920 (31,9 %)** |

## Embut

| Pas | Files |
|---|---:|
| Panell | 6.012 |
| Amb evidència de CEO i de fundador (C1 i C2) | 5.978 (99,4 %) |
| … i coherents, sense dubtes oberts (C4) | 5.976 (99,4 %) |
| … i arxivades a Wayback amb la cita verificada (C3): **acabades** | 1.920 (31,9 %) |

## Què falta, per condició

Una fila pot tenir més d'una mancança.

| Mancança | F | P | NA | ND | Total |
|---|---:|---:|---:|---:|---:|
| `falta_ceo` | 0 | 0 | 0 | 0 | 0 |
| `falta_fundador` | 0 | 34 | 0 | 0 | 34 |
| `incoherent` | 0 | 2 | 0 | 0 | 2 |
| `dubte_obert` | 0 | 0 | 0 | 0 | 0 |
| `falta_arxiu` | 164 | 3.916 | 10 | 0 | 4.090 |

## Detall de C1 (CEO) i C2 (fundador)

| Valor de `c1_ceo` | Files |
|---|---:|
| `ok` | 5.980 |
| `rsc_documentat` | 32 |

| Valor de `c2_fundador` | Files |
|---|---:|
| `ok_prova_b` | 2.007 |
| `ok_prova_a` | 1.859 |
| `ok_prova_d` | 937 |
| `ok_prova_e` | 700 |
| `ok_registre` | 359 |
| `ok_prova_c` | 49 |
| `prova_incompleta` | 34 |
| `rsc_documentat` | 32 |
| `ok_prova_b|b` | 25 |
| `ok_prova_d|d` | 6 |
| `ok_prova_b|b|b|d|b` | 2 |
| `ok_prova_d|b` | 1 |
| `ok_prova_b|d` | 1 |

### C2 de les files P: prova de no fundador completa per parts

Decisió de Jordi del 24/11/2026 (opció b): un 0 només compta com a documentat si la prova té totes les parts, cadascuna amb la seva cita A/B. Parts: a llista de fundadors; e origen estatal o corporatiu; c any de fundació 64 anys o més abans; b any de fundació i naixement del CEO; d any de fundació i ocupador anterior del CEO.

| | Files P |
|---|---:|
| Amb alguna cita de fundador (criteri anterior al 24/11) | 5.602 (99,7 %) |
| Amb una prova completa per parts (criteri vigent) | 5.587 (99,4 %) |
| … prova a (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 1.859 |
| … prova e (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 700 |
| … prova b (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 2.036 |
| … prova d (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 947 |
| … prova c (per a tots els CEO de la fila o, amb co-CEO, per a algun) | 49 |
| Cita que diu que el CEO és fundador (contradicció, a revisar) | 0 |
| Amb alguna part però sense cap prova completa | 34 |
| Sense cap part documentada | 0 |

| Valor de `c3_arxiu` | Files |
|---|---:|
| `falta_fundador` | 2.350 |
| `ok` | 1.922 |
| `falta_ceo+fundador` | 1.369 |
| `falta_ceo` | 337 |
| `sense_evidencia` | 34 |

## Segons l'estat de certificació antic (`sim_estat_certificacio`)

| Estat antic | Files | C1 i C2 | Acabades |
|---|---:|---:|---:|
| `certificada` | 1.773 | 1.763 (99,4 %) | 193 (10,9 %) |
| `certificada_ceo_pendent` | 108 | 108 (100,0 %) | 55 (50,9 %) |
| `no_certificada` | 241 | 241 (100,0 %) | 171 (71,0 %) |
| `fora_mostra_auditoria` | 3.890 | 3.866 (99,4 %) | 1.501 (38,6 %) |

## Per empresa (ISIN)

| | Totes les files amb C1 i C2 | Totes les files acabades | Total |
|---|---:|---:|---:|
| Empreses amb almenys un any F | 91 | 35 | 91 |
| Totes les empreses | 1.029 | 273 | 1.040 |

## Incoherències del CSV (2 files)

| ISIN | Any | FounderCEO | `ceos` | `regles` | Problema |
|---|---|---|---|---|---|
| `DE000KBX1006` | 2019 | 0 | Ralph Heuwing|Peter Laier|Jürgen Wilder | `R-SC;R2b` | P_sense_prova_de_no |
| `DE000KBX1006` | 2020 | 0 | Peter Laier|Frank Markus Weber|Jürgen Wilder | `R-SC;R2b` | P_sense_prova_de_no |

## Avisos (no bloquegen)

- `carrec_no_detectat_a_la_cita`: 98 files
- `prova_C2_diferent_de_regles`: 3185 files

# Lot de correcció 8: Cellnex, INWIT i marques de l'auditoria final (7/12/2026)

- **Proposta:** Claude, 7/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 7/12/2026: «d'acord amb les dues recomanacions» (Cellnex i INWIT). Les marques de LondonMetric i de Rightmove apliquen criteris ja aprovats i es van anunciar a `lot31_README.md`; Jordi les aprova en fusionar aquest PR. La columna `aprovacio` de cada fila diu a quin dels dos grups pertany.
- **Canvis:** [`correccio8_canvis.csv`](correccio8_canvis.csv), **268 cel·les a 18 files** (`CO8-001` a `CO8-268`). **8 files canvien de `FounderCEO`**, totes de Cellnex.
- **Evidència:** entrades del lot 31 (`L31-…`, ja a `main`) i tres entrades noves del lot 32 (`L32-…`), que hereten la verificació de l'entrada `[V]` amb la mateixa cita i la mateixa URL.
- **Com s'ha aplicat:** `python3 estat/aplica_canvis.py lots/correccio8_canvis.csv --aplica --origen correccio8_claude`. La prova en sec no va trobar cap discrepància entre `valor_actual` i el CSV o l'xlsx de la base. L'script ha escrit 66 entrades `correccio_coherencia` al registre i 5 fitxes. Després s'han regenerat l'estat, les robusteses, el dashboard i el manifest.

## Què canvia

| Bloc | Files | Cel·les | Canvi |
|---|---|---:|---|
| Cellnex `ES0105066007` 2016-2022 i `ES0105066023` 2019 | 8 | 223 | FounderCEO ND → 1 per D37 (P4, P6). Marca D37, `spinoff`=1 i `fundador_escissio`=1. Robusteses de l'escissió a 0; la resta, a 1 |
| INWIT `IT0005090300` 2023-2025 | 3 | 6 | Marca `ceo_president_exec` (R3) i `founderceo_rob_sense_r3` = NA_sense_ceo. FounderCEO es manté a 0 |
| LondonMetric `GB00B4WFW713` 2020-2025 | 6 | 36 | `regles` cita_fundador → D37. Marques D37 i `dubte_D1`, `fundador_transformador`=1 i robustesa de cita contemporània a 0. FounderCEO es manté a 1 |
| Rightmove `GB00B2987V85` 2016 | 1 | 3 | Marques `fundacio_corporativa` i `origen_intern`, amb les seves robusteses. FounderCEO es manté a 1 |

### Cellnex: de ND a 1

El CEO del 2016 al 2022 és Tobías Martínez. Eren les vuit files indeterminades de la base.

- **Cita de fundador (D37).** Fullet de l'oferta de venda i admissió a negociació del 23/4/2015 (CNMV), p. 128: «La mayoría de sus miembros han estado en la Sociedad más de diez años y está dirigida por el fundador de Cellnex (ATS)». Parla de l'equip directiu, que dirigeix el conseller delegat. És «fundador» sol, en un document de l'emissor (P6), i no l'expressió «CEO fundador» que la Q3 no accepta. La frase no diu el nom.
- **Origen corporatiu.** El mateix fullet diu: «Cellnex fue constituida […] el 25 de junio de 2008 por Abertis» (p. 81). L'informe de govern corporatiu del 2019 diu que Martínez «joined Acesa Telecom (Abertis Group) in the year 2000».
- **Regla.** Per la P4, el primer CEO d'una escissió no és fundador per defecte, i ho és si una font A de l'empresa l'anomena fundador. Aquí ho fa.
- **Robusteses.**
  - Com Arkema, les files porten `fundador_escissio`=1 i queden a 0 a `founderceo_rob_fundador_escissio_com_0` i a `founderceo_rob_spinoff_com_0`.
  - `founderceo_rob_pre_d37` es queda a ND, perquè sense la cita de l'emissor la fila era indeterminada.
  - La cita és del 2015, anterior a tots els anys: `d37_cita_contemporania`=si.
- **Mostra principal.** Les set files de `ES0105066007` hi entren. La del 2019 de `ES0105066023` no, perquè és un dret temporal.

### INWIT 2023-2025: R3

Informe de govern corporatiu 2024 de l'emissor: el Consell «does not contemplate a Chief Executive Officer» i el General Manager «is the figure most similar to the Chief Executive Officer». Diego Galli és el CEO per R3, amb la mateixa marca que la fila del 2022 (decisió X9-7).

### LondonMetric 2020-2025

Les cites antigues deien que Andrew Jones va cofundar Metric, que London & Stamford va absorbir el 2013 (regla 26, Q1). Ara l'1 se sosté amb «Andrew Jones is a co founder of LondonMetric» (informe anual 2026, D37). És el patró de Paysafe (decisió del 25/11/2026): preval la D37, amb `fundador_transformador`=1. La cita és del 2026, i per això la robustesa de cita contemporània queda a 0.

### Rightmove 2016

L'1 se sosté amb «one of the co-founding executives» (Q2). La pàgina d'història de l'emissor diu que la societat la van formar quatre agències immobiliàries el 2000. S'hi posen les marques de fundació corporativa amb fundador intern, com a Galapagos, perquè la robustesa corresponent la tracti.

## Efecte

| | Abans | Ara |
|---|---:|---:|
| Fundadors-CEO (panell) | 351 | 359 |
| No fundadors | 5.621 | 5.621 |
| Sense CEO | 32 | 32 |
| Indeterminades | 8 | **0** |
| Mostra principal | 5.960 | 5.967 |
| Fundadors-CEO a la mostra principal | 350 (5,87 %) | 357 (5,98 %) |

Les files acabades passen de 2.033 a 2.028: cinc files de Cellnex que ja tenien les cites comprovades a la còpia ara depenen també de la cita de fundador nova, que encara no té còpia verificada.

## No inclòs en aquest lot

De la llista de `lot31_README.md` queden per a la revisió de tota la base: la columna `regles` (es farà de cop per a les 3.194 files), les cites de BB Biotech 2017-2019 i de TAG Immobilien 2018, 2019 i 2021, les llistes de fundadors de SGS i d'IMCD, i les entrades de Steinhoff i de LVMH.

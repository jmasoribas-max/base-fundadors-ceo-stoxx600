# Lot 37: cerca final de les files sense prova completa

**Data:** 8/12/2026. **Abast:** les 34 files P que no tenien la prova de no fundador completa (11 empreses) i les 2 files incoherents de Knorr-Bremse. És el pas 1.3 del full de ruta (`docs/informes/estat_i_full_de_ruta_20261208.pdf`). No canvia cap etiqueta, cap CEO ni cap cel·la de `dades/`.

## Què s'ha fet

1. **Cerca sense límit d'intents (A.4)**, empresa per empresa, amb el model de la fase 1 del lot 34 i les mateixes instruccions (`lots/lot34_instruccions_agents.md`). S'han obert 102 cites ja registrades (totes literals) i se n'han afegit 26 de noves (`origen` = `proposta_claude_lot37`). 20 documents no s'han pogut obrir amb una descàrrega simple (sec.gov, filings.xbrl.org i alguns emissors); queden per al flux de Wayback.
2. **Importació per script** (`traspas/importa_entrades.py`): 23 cites noves amb la cita trobada literalment al document tornat a baixar (`[V]`), 1 `pendent_arxiu` (Scout24, pàgina amb JavaScript) i 2 `no_valida` (Azimut, fullet del 2004: la cita és d'una taula i l'script no la troba seguida).
3. **Un canvi a `estat/estat_files.py`:** la comprovació de la matriu de la prova e (P3) ara també es pot tancar amb la prova d, com diu la regla 25 («amb a, b o d sobre la matriu»). Fins ara l'script només hi admetia l'origen estatal, una llista de fundadors o la prova b. Només canvia les 4 files de Haleon; a Technip Energies 2023-2025 la dependència passa de «P1» a «regla 25» (la fila té ara dues proves, cadascuna amb un criteri diferent de la regla 25).

## Resultat

| | Files |
|---|---:|
| Sense prova completa abans | 34 |
| Tancades en aquest lot | 14 |
| Pendents d'una decisió de Jordi | 16 |
| Sense font A/B després de la cerca (A.4) | 4 |

**Tancades (14 files, 5 empreses).** Cap necessita una decisió nova:

| Empresa | Files | Prova | Què faltava |
|---|---|---|---|
| BME | 2016-2019 | e | L'origen de la Bolsa de Madrid (creada per una llei) estava mal etiquetat. Les files ja porten `dubte_D1`: cada CEO es prova contra la part on era (J1), i el holding del 2002 no és fundació nova (P1) |
| UBI Banca | 2016-2019 | b | Els anys de fundació de les dues parts de Banca Lombarda (1883 i 1888) tenien una etiqueta que l'script no llegia. Massiah va néixer el 1959. La fusió del 2007 es descriu com a «equal partnership» i es comptabilitza com a adquisició: `dubte_D1` i J1 |
| Haleon | 2022-2025 | e | Escissió de GSK (P4). La matriu es comprova amb la prova d: GSK és del 2000 i McNamara hi va entrar el 2015, des de Novartis |
| Metso | 2025 | b | Faltava l'any de la part Rauma de la fusió del 1999 (1990, fullet de l'escissió del 2013). Takaluoma, nascut el 1973, tanca la prova b contra les dues parts (Valmet, 1951) |
| Vidrala | 2023 | b | Edat declarada: «(42 años)» en un fet rellevant del 2011. La metodologia admet l'edat declarada (secció 8, punt 5). Els dos anys possibles (1968 i 1969) són posteriors a la fundació (1965-1966) |

A BME, UBI i Metso la prova només tanca perquè s'anul·la l'any de la fusió o del holding. L'script ho marca com a dependència de la regla 25, i aquestes files passen a ND a la robustesa `founderceo_rob_regla25_nd`.

## Decisions per a Jordi (16 files)

| # | Cas | Files | Què s'ha de decidir | Recomanació |
|---|---|---|---|---|
| 1 | **Elia** 2023-2024 (Vandenborre) | 2 | L'emissor dona dues dates: «founded on 28 June 2001» i «its activities started in 1937». Amb el 1937 tanca la prova b; amb el 2001, no en tanca cap | 1937, amb les marques `fundacio_no_nova` i `data_fundacio_conflicte` (robustesa com a ND). El 2001 és la separació d'un negoci que ja existia (P1). És el mateix criteri que a Covivio |
| 2 | **Aedifica** 2019-2025 (Gielens) | 7 | L'emissor diu que la van constituir dues empreses (Banque Degroof i GVA Finance) i, a la taula de consellers, marca tres persones com a «Administrateur - Fondateur» (Charles, Simont i Maroy). Gielens surt a la mateixa taula sense aquesta marca. No hi ha cap font dels fundadors de GVA Finance | Acceptar-ho com a prova a amb llista implícita (`llista_exhaustiva=implicita`, robustesa com a ND): l'emissor distingeix qui és fundador entre els consellers, i el CEO no ho és. Alternativa: deixar-la com a «0 sense prova completa» amb `e_matriu_personal` |
| 3 | **Fresenius Medical Care** 2016-2021 (Powell) | 6 | L'emissor descriu l'operació del 1996 com a fusió i també com a compra («taking over»). Amb `dubte_D1` es prova contra Fresenius (1912) i tanca la prova b. Si s'aplica la D1, falta l'any de fundació de National Medical Care | `dubte_D1` (regla 26: descripció i estructura es contradiuen). Powell hi va entrar el 1997, no era a cap de les dues parts |
| 4 | **Scout24** 2025 (Weitz) | 1 | La prova d té la fundació (1998), l'entrada (2008) i la feina anterior («mergers & acquisitions in an international environment»), però cap document de l'emissor diu el nom de l'ocupador | Acceptar-la: la part documenta que treballava en un altre lloc abans d'entrar-hi, deu anys després de la fundació |

Quan decideixis, els canvis són: una etiqueta d'anul·lació o de part al registre i, als casos 1 a 3, les marques a `dades/` en un lot de correcció.

**Knorr-Bremse 2019 i 2020 (incoherència).** Els documents de l'emissor mostren una direcció col·legiada transitòria a les dues dates (R2b), amb els tres noms que ja hi ha a `ceos`. La columna `regles` diu `R-SC;R2b`, i `R-SC` (cap CEO identificable) contradiu el document. Recomanació: deixar-hi només `R2b`. L'etiqueta 0 no canvia: cap dels sis és Georg Knorr, i les cites noves hi afegeixen la prova c.

## Sense font A/B després de la cerca (4 files, regla A.4)

| Empresa | Files | Què falta | On s'ha buscat |
|---|---|---|---|
| Azimut | 2016 | Dels tres co-CEO, falta la prova de Paola Mungo (nascuda el 1967): ni l'any d'entrada ni l'ocupador anterior | Fullet de la sortida a borsa del 2004, informes de govern del 2016 i el 2017, web de l'emissor |
| Swedbank | 2016-2018 | Bonnesen va entrar el 1987 a Första Sparbanken; cap font dona l'any de fundació d'aquest banc | Pàgina d'història, informe anual 2017 (còpia de Finansinspektionen), comunicats a Cision |

Queden com a «0 sense prova completa». La robustesa `founderceo_rob_0_documentat` les posa a ND. Cal decidir si es mantenen a la mostra principal (pas 1.3 del full de ruta).

## Detall

`lots/lot37_resum.csv`: una línia per empresa, amb la prova que tanca, el que falta, el que s'ha buscat i on.

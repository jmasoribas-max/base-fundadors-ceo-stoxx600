# Lot de correcció 13: decisions dels lots 36 i 37 (9/12/2026)

- **Proposta:** Claude, 9/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 9/12/2026: «Accepto les recomanacions que em fas», sobre la taula de decisions dels lots 36 (`lots/lot36/README.md`) i 37 (`lots/lot37_README.md`).
- **Canvis:** [`correccio13_canvis.csv`](correccio13_canvis.csv), **55 cel·les a 26 files** (`CO13-001` a `CO13-055`), i [`correccio13_derivades_canvis.csv`](correccio13_derivades_canvis.csv), **162 cel·les derivades** de les 9 files que canvien d'etiqueta, generades per `estat/derivades.py --canvis`. **9 files passen de `FounderCEO`=0 a 1.** Cap canvi a `ceos`.
- **Evidència:** 10 entrades noves (`L38-…`), totes `[V]` per script: 6 cites noves (tornades a baixar del document original), 3 que reutilitzen una cita ja verificada per portar-hi una etiqueta, i 1 comprovada al fitxer baixat durant la cerca.

## Què canvia

| Cas | Files | Canvi | Regla |
|---|---|---|---|
| **Andritz**, Wolfgang Leitner | 2016-2021 | `FounderCEO` 0 → 1; `regles` → `cap;FT`; `ft`=1; `tipus_ft`=c | Q7. El 1999 un consorci amb la seva fundació compra l'empresa; n'és el primer accionista individual (31,5 % el 2021) i el CEO; l'emissor li atribueix l'estratègia d'unes 80 adquisicions |
| **Casino**, Jean-Charles Naouri | 2016, 2017 i 2019 | El mateix | Q7. Controla Casino des del 1998 a través d'Euris i Rallye (majoria dels vots), n'és el president-director general des del 2005, i la transformació se li atribueix en una font de l'emissor (2005) i en un llibre de referència (font B) |
| **Elia**, Catherine Vandenborre | 2023-2024 | Marques `fundacio_no_nova` i `data_fundacio_conflicte`; s'anul·la el 2001 com a any de fundació | P1 i P7. La fundació rellevant és la de l'activitat (1937). Tanca la prova b |
| **Aedifica**, Stefaan Gielens | 2019-2025 | Marca `llista_exhaustiva=implicita`; llista de fundadors de l'emissor | P8. L'emissor marca tres consellers com a «Fondateur» i el CEO, a la mateixa taula, no. Tanca la prova a |
| **Fresenius Medical Care**, Rice Powell | 2016-2021 | Marca `dubte_D1`; s'anul·la el 1996 com a any de fundació | Regla 26. L'emissor descriu l'operació del 1996 com a fusió i com a compra. Tanca la prova b contra Fresenius |
| **Scout24**, Ralf Weitz | 2025 | Només al registre: la part de l'ocupador anterior s'accepta sense el nom | Prova d: fundació el 1998, entrada el 2008, feina anterior en fusions i adquisicions |
| **Knorr-Bremse** | 2019-2020 | `regles` de `R-SC;R2b` a `R2b;a` | Direcció col·legiada transitòria a les dues dates. S'hi afegeix la prova a, com a Pandora 2018, perquè la comprovació de coherència demana una prova a-e |

Greidinger (Cineworld), Lindquist (NIBE) i Tronchetti Provera (Pirelli) es queden a 0, sense cap canvi.

## Les reserves que queden escrites

- **Andritz:** Leitner ja era CEO des del 1994, abans de la compra del 1999, que es va fer amb fons (Carlyle i GE Capital en tenien el 47,5 %).
- **Casino:** bona part de l'expansió (Franprix, Leader Price, Amèrica Llatina, Cdiscount) és del 1997-2000, quan Naouri era accionista de control però no primer executiu, i els documents del 2016-2019 no li atribueixen els canvis pel nom. La base no té Casino al panell el 2018.
- Tots dos porten 0 a la robustesa `founderceo_rob_sense_ft`, com la resta de fundadors transformadors.
- **Elia, Aedifica i Fresenius Medical Care:** la classificació depèn d'un criteri de la regla 25, i les files passen a ND a `founderceo_rob_regla25_nd`.

## Efecte

| | Abans | Després |
|---|---:|---:|
| Files de fundador-CEO | 372 | 381 |
| ISIN amb algun fundador-CEO | 94 | 96 |
| Fundador-CEO a la mostra principal | 370 (6,20 %) | 379 (6,35 %) |
| Files de fundador transformador | 40 (7 ISIN) | 49 (9 ISIN) |
| Files P sense prova completa | 20 | 4 |
| Files incoherents | 2 | 0 |
| Files acabades | 2.397 | 2.401 |

Queden sense prova completa Azimut 2016 i Swedbank 2016-2018 (regla A.4): segueixen a la mostra principal, i la robustesa `founderceo_rob_0_documentat` les tracta com a ND.

**Un efecte secundari.** En anul·lar el 1996 a Fresenius Medical Care, la fila del 2022 (Kriwet) passa a tancar la prova d amb una cita de fundació que encara no està verificada a l'arxiu, i deixa de comptar com a acabada fins que Wayback la verifiqui.

## Dos canvis d'script

- `estat/estat_files.py`: una llista de fundadors amb l'etiqueta `implicita=si` es tracta com a llista tancada implícita (P8), i la fila en depèn a la robustesa de la regla 25.
- `estat/derivades.py`: paràmetre `--aprovacio` per al text d'aprovació del fitxer de canvis que genera.

## Pendent

- **Hereu transformador.** La marca només la porten Bolloré i OCI. El lot 36 n'ha trobat a 12 empreses més; es decideix amb la directora si s'aplica a totes.
- **Decisions tècniques del lot de correcció 12** (`docs/COLUMNES_DERIVADES.md`), sense resposta encara.

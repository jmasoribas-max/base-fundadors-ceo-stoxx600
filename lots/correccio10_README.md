# Lot de correcció 10: decisions del lot 34 (8/12/2026)

- **Proposta:** Claude, 8/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 8/12/2026: «he fusionat el 68, 69 i 70, d'acord amb totes les recomanacions» (decisions de [`lot34_fase3_README.md`](lot34_fase3_README.md)).
- **Canvis:** [`correccio10_canvis.csv`](correccio10_canvis.csv), **312 cel·les a 31 files** (`CO10-001` a `CO10-312`). **13 files passen de `FounderCEO`=0 a 1**, i una canvia de CEO.
- **Evidència:** 11 entrades noves (`L35-…`), totes `[V]`. Deu reutilitzen cites ja verificades dels lots 4, 5 i 34, ara registrades com a cita de fundador o de CEO. Una és nova (la participació de Ruffini a Moncler).
- **Com s'ha aplicat:** `python3 estat/aplica_canvis.py lots/correccio10_canvis.csv --aplica --origen correccio10_claude`, sense cap discrepància a la prova en sec. Després s'han regenerat l'estat, les robusteses, el dashboard i el manifest.

## Efecte

| | Abans | Després |
|---|---:|---:|
| Fundadors-CEO (`FounderCEO`=1) | 359 | 372 |
| No fundadors (`FounderCEO`=0) | 5.621 | 5.608 |
| Fundadors-CEO a la mostra principal (5.967 files) | 357 (5,98 %) | 370 (6,20 %) |

## A. Quatre canvis de 0 a 1

### 1&1 Drillisch 2018 (`DE0005545503`, Ralph Dommermuth)

- L'informe anual 2018 descriu l'operació del 2017 com una «reverse acquisition»: jurídicament Drillisch adquireix 1&1 Telecommunication, i comptablement 1&1 adquireix Drillisch. United Internet té el 73,29 % de la societat resultant.
- El mateix informe diu: «In 1988, Ralph Dommermuth, born in 1963, founded 1&1 EDV Marketing GmbH». I el web de l'emissor: «Ralph Dommermuth legt den Grundstein für die heutige 1&1 AG mit der Gründung der 1&1 EDV-Marketing GmbH».
- Descripció i estructura no lliguen (regla 26): marca `dubte_D1`. Per la J1 compta la part on era el CEO, que és la que ell va fundar. És el raonament d'EssilorLuxottica (26/11/2026).
- `regles` passa de d a cita_fundador. Les robusteses derivades prenen el valor d'EssilorLuxottica 2018.
- **Lectura alternativa:** 0 per la forma jurídica (Q1). La marca `dubte_D1` identifica la fila.

### Wise 2023 (`GB00BL9YR756`): el CEO és Kristo Käärmann

- Comunicat de l'emissor del 10/5/2023: «Wise CEO, Kristo Käärmann, has announced his intention to take sabbatical leave from September 2023 until December 2023» i «Chief Technology Officer, Harsh Sinha, will stand in for Kristo in the interim».
- Per la Q13, un CEO de baixa continua sent el CEO mentre el càrrec no quedi vacant. `ceos` passa de Harsh Sinha a Kristo Käärmann.
- El mateix comunicat diu «Co-founded by Kristo Käärmann and Taavet Hinrikus» (D37): `FounderCEO` passa a 1, com el 2021-2022 i el 2024-2025.
- La marca `interi` (que era de Sinha) surt, i entra `ceo_de_baixa_substitut`. La robustesa `founderceo_rob_substitut_per_baixa` posa la fila a 0, que és el valor amb Sinha.

### Stadler Rail 2020 (`CH0002178181`, Peter Spuhler): fundador transformador

- «In 1989, Spuhler acquires Stadler-Fahrzeuge AG with a loan of almost five million Swiss francs» (web de l'emissor).
- «Peter Spuhler had already led the company as Group CEO from 1989 to 2018» (informe anual 2020). El 2020 torna a ser-ne el CEO, de manera interina (la marca `interi` es manté).
- Primer accionista, amb el 42,3 % (informe anual 2025; la dada no és del 2020).
- L'emissor anomena fundador Ernst Stadler (1942): l'1 ve del criteri de fundador transformador (Q7, tipus c), no de la D37. `regles` = cap;FT, `ft`=1, `tipus_ft`=c, i 0 a `founderceo_rob_sense_ft`.
- **Llacuna anotada:** falta una cita única que quantifiqui la transformació. La dada dels 18 empleats del 1989 és en una pàgina que no s'ha pogut tornar a baixar.

### Moncler 2016-2025 (`IT0004965148`, Remo Ruffini): fundador transformador

- «Nel 2003 rileva il marchio Moncler diventando socio e Presidente dell’omonima società. Nei successivi dieci anni ha sviluppato il suo progetto di globalizzazione del piumino» (informe de govern corporatiu 2016).
- «Ruffini rileva Moncler nel 2003 e inizia un processo di riposizionamento del marchio a livello mondiale» (informe de govern corporatiu 2025).
- «RPH detiene attraverso Ruffini Partecipazioni n. 66.921.551 azioni ordinarie della Società […] pari al 26,753% circa del capitale sociale di Moncler» (informe 2016). El segon accionista del pacte, ECIP M, en té el 9,528 %.
- «Presidente e Amministratore Delegato» tots els anys.
- L'emissor anomena fundadors René Ramillon i André Vincent (1952). Mateix tractament que Stadler: `regles` = cap;FT, `ft`=1, `tipus_ft`=c, i 0 a `founderceo_rob_sense_ft`.

## B. Criteri nou: l'hereu que transforma l'empresa

Un hereu que rep el control per successió i transforma l'empresa no és fundador transformador. La Q7 s'aplica a qui pren el control d'una empresa des de fora (LVMH, CTS Eventim, ACS, Stadler, Moncler).

- **Bolloré 2016-2018** (Vincent Bolloré) i **OCI 2016** (Nassef Sawiris) es mantenen a 0.
- Marca `hereu_transformador` a les quatre files, i robustesa nova `founderceo_rob_hereu_transformador_com_1`, que les posa a 1.

## C. Dos consellers amb el càrrec legal: no canvia el CEO

Si l'emissor designa un primer executiu, el CEO és aquesta persona, encara que un altre conseller tingui el mateix càrrec legal o un títol de CEO.

| Empresa i anys | CEO que es manté | L'altra lectura |
|---|---|---|
| Bankia 2016 | José Sevilla, únic «Consejero Delegado» | El president també té facultats delegades |
| Moncler 2019-2024 | Remo Ruffini, «il principale responsabile della gestione della Società» | Santel i Eggs també eren «Amministratori Delegati» |
| Lottomatica 2025 | Guglielmo Angelozzi | Van Lancker té el mateix càrrec legal; l'emissor l'anomena «Deputy CEO» |
| Viscofan 2016-2018 i 2020 | José Domingo de Ampuero, president executiu i «primer ejecutivo» | Canales tenia el títol «Director General / CEO» |

- Marca `ceo_lectura_alternativa` a les 12 files. L'etiqueta no canvia en cap de les dues lectures (a Moncler, per la regla de co-CEO, continuaria sent 1), i per això no cal cap columna de robustesa.
- Viscofan 2016-2018, 2020 i 2023 reben també `ceo_president_exec`, com BME i Telefónica.

## D. Sense canvi d'etiqueta

- **Aedifica 2019-2025:** es manté a 0. Marca `e_matriu_personal` (P3), perquè d'una de les dues societats fundadores no se n'han trobat els fundadors.
- **Lundin Petroleum 2016-2020:** es manté a 0, sense cap canvi.

## Canvis fora de `dades/`

- `estat/robusteses.py`: dues columnes noves, `founderceo_rob_hereu_transformador_com_1` i `founderceo_rob_substitut_per_baixa`.
- `CLAUDE.md` i `AGENTS.md`: secció «Decisions de Jordi del 8/12/2026».

## Pendent

- La robustesa de `dubte_D1` (1&1 Drillisch 2018 a 0, com EssilorLuxottica) es calcula a partir de la marca quan es congeli la base.
- Còpies a Wayback de les entrades `L35-…`: les farà el flux automàtic.

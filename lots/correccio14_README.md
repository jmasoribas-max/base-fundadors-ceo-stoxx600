# Lot de correcció 14: columnes derivades i marques (9/12/2026)

- **Proposta:** Claude, 9/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 9/12/2026: «perfecte, endavant», sobre les set decisions tècniques de `docs/COLUMNES_DERIVADES.md` i el lot de marques.
- **Canvis:** [`correccio14_canvis.csv`](correccio14_canvis.csv), **171 cel·les a 155 files** (`CO14-001` a `CO14-171`), i [`correccio14_derivades_canvis.csv`](correccio14_derivades_canvis.csv), **37 cel·les derivades a 29 files**, generades per `estat/derivades.py --canvis`.
- **Cap canvi a `FounderCEO` ni a `ceos`.** Els recomptes de la base no es mouen: 381 files de fundador-CEO, 5.599 de no fundador i 32 sense CEO.

## Què canvia als camps primaris (171 cel·les)

| Canvi | Files | Per què |
|---|---:|---|
| Es treu la marca `co_ceo` | 50 (14 ISIN) | La fila té un sol CEO a `ceos`. La marca s'havia posat a tots els anys de l'empresa, i el co-CEO només ho era uns quants anys |
| Marca `pre_d37_1`, `pre_d37_nd` o `pre_d37_0` | 49, 18 i 10 | Decisió 4. Les 77 files de fundador per D37 guarden a la marca el valor de `founderceo_rob_pre_d37` (la classificació amb el criteri anterior a la D37). El valor no canvia |
| Marca `ceo_r3` | 26 | Decisió 5. CEO per R3 amb el càrrec vacant; `founderceo_rob_sense_r3` hi val NA. El valor no canvia |
| Marca `r3_president_fundador` | 3 | Decisió 5. Richemont 2017 i Luxottica 2016-2017; `founderceo_rob_r3_president_exec_com_1` hi val 1. El valor no canvia |
| `spinoff` de buit a 1 i `fundador_escissio` de 0 a 1 | 8 | Decisió 1. Dassault Systèmes (`FR0000130650` 2016-2020 i `FR0014003TT8` 2021-2023): escissió de Dassault Aviation del 1981, amb cita de l'emissor al registre (`L7-FR0014003TT8-X01`) |

Empreses on es treu `co_ceo`: Groupe Bruxelles Lambert 2019-2024, Warehouses De Pauw 2024-2025, Partners Group 2021-2025, DSM-Firmenich 2023-2025, Deutsche Bank 2016-2017, Deutsche Börse 2018-2023 i 2025, SAP 2020-2025, TUI 2016-2019 i 2021, GN Store Nord 2018-2022, Marks & Spencer 2024-2025, Investec PLC 2022-2025, Standard Life Aberdeen 2019, Standard Life 2016 i RTL Group 2018. Després del lot, les 83 files que porten `co_ceo` tenen més d'un nom a `ceos`.

## Què canvia a les columnes derivades (37 cel·les)

| Columna | Files | Canvi | Decisió |
|---|---|---|---|
| `founderceo_rob_ft_nomes_ab` | LVMH 2016-2025 | ND → 1 (10) | 3. La Q7 exigeix una transformació documentada en una font A/B; la columna copia l'etiqueta |
| | CTS Eventim 2019-2025 | 0 → 1 (7) | 3. L'FT té fonts de l'emissor al registre (`L20-DE0005470306-F02`) |
| `founderceo_rob_fundacio_corporativa_com_0` | Dassault Systèmes 2016-2023 | 0 → 1 (8) | 1. La fila no porta la marca `fundacio_corporativa` (com Arkema i Cellnex) |
| `founderceo_rob_sense_origen_intern` | Dassault Systèmes 2016-2023 | 0 → 1 (8) | 1. La fila no porta la marca `origen_intern` (com Arkema i Cellnex) |
| `founderceo_rob_cita_contemporania` | Investec 2016-2017 | ND → 0 (2) | 2. Regla 27: sense cita contemporània, 0 |
| | Energean 2023 i Primary Health 2020 | 1 → 0 (2) | 2. El mateix |

A Dassault Systèmes, `founderceo_rob_spinoff_com_0` i `founderceo_rob_fundador_escissio_com_0` ja valien 0 i s'hi queden, ara per la regla (abans era un valor posat a mà).

## Canvi d'script

`estat/derivades.py` ja no té cap llista de files (`R3_PRESIDENT_FUNDADOR`, `CEO_R3`, `FT_SENSE_FONT_AB`) ni cap cel·la amb decisió pendent (`DECISIO_PENDENT` és buit). Llegeix les marques noves. `python3 estat/derivades.py --comprova` dona 0 diferències a les 28 columnes derivades i 0 cel·les pendents.

## Decisions que no canvien cap valor ara

- **Decisió 6.** `founderceo_rob_c_com_nd` es canvia per la versió calculada amb l'evidència en congelar la base, juntament amb la revisió de `regles`.
- **Decisió 7.** `ft_rob_3anys` queda com a històrica congelada i no es fa servir a l'article.

## Reserves

- **Dassault Systèmes.** L'anàlisi aprovada del 24/11/2026 només demanava `fundador_escissio` per a aquest cas. No hi poso `fundacio_corporativa` ni `origen_intern`, perquè les altres dues escissions de referència (Arkema i Cellnex) tampoc no les porten. Si es volgués tractar l'equip sortit de Dassault Aviation com a origen intern, `founderceo_rob_sense_origen_intern` passaria a ND a les 8 files.
- **`pre_d37_*`.** La marca conserva el valor heretat de la columna. El motiu dels 49 valors 1 no és escrit enlloc (probablement, la regla anterior `cita_fundador`).
- **Energean 2023.** Torna a 1 a `founderceo_rob_cita_contemporania` si es troba la cita contemporània a l'informe anual 2022.

## Fora d'aquest lot

- Les marques proposades pels revisors del lot 34 (137 empreses) i la marca `ceo_lectura_alternativa` de Santander 2018: no tenen aprovació explícita.
- Mapfre 2016, 2017 i 2019 (`lots/correccio2_pendents.csv`): passen a R3 si es registren les entrades `revisio_font`.

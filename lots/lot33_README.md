# Lot 33 · Revisió completa de l'evidència dels fundadors-CEO i de les files sense CEO (7/12/2026)

## Per què

L'auditoria final va trobar que les etiquetes eren correctes, però que en una de cada onze files l'evidència registrada era feble o de la mena equivocada. Els fundadors-CEO són la classe positiva de la tesi, i les files sense CEO són poques. Per això aquests dos grups s'han revisat sencers, i no per mostra.

## Què s'ha fet

Cinc agents (model `claude-fable-5-2`), veient la base, han revisat:

- **Les 91 empreses amb fundador-CEO (359 files).** Per a cadascuna:
  - si hi ha una cita literal que fa fundador el CEO de la cotitzada o d'una predecessora vàlida (D37, font B o criteri FT), i no d'una societat absorbida o d'una filial;
  - si hi ha evidència contrària;
  - de quina data és la millor cita;
  - si hi ha una segona font.
- **Les 8 empreses amb files sense CEO (32 files):** si cada any té la frase de l'emissor que ho justifica.

El resultat de cada empresa és a [`lot33_resum.csv`](lot33_resum.csv).

## Resultats

| Resultat | Empreses amb fundador-CEO | Empreses amb files sense CEO |
|---|---:|---:|
| `ok`: l'evidència ja sostenia l'etiqueta | 82 | 4 |
| `reparat`: no la sostenia prou, i s'ha aportat la cita | 5 | 4 |
| `decisio_jordi` | 3 | 0 |
| `no_obert`: no s'han pogut obrir els documents | 1 | 0 |
| `entitat_equivocada` o `expressio_no_valida` | 0 | 0 |

- **Entrades noves al registre:** 171 (`L33-…`), de 67 empreses: 70 de fundador (66 D37 i 4 de font B) i 101 de context. 169 són `[V]`, perquè l'importador ha tornat a baixar el document i hi ha trobat la cita. Dues de context són `[NV]`, perquè la cita no s'ha trobat literalment.
- **Entitat de la millor cita de fundador:** la cotitzada a 83 empreses, una predecessora a 7 i una divisió a 1 (Howden).
- **Cita contemporània:** a 73 empreses la millor cita és de l'any de la fila o anterior, i a 18 és posterior.
- **Un sol document de fundador:** 7 empreses.
- **Entrades antigues:** 3 passen a `[NV]` `no_valida` i 11 porten una nota.
- **Cap fila perd evidència.** Guanyen la prova al registre Bridgepoint 2021-2022, que no en tenia, i tres empreses que només la tenien a la columna antiga de la base.

## Reparacions principals

- **WPP 2016-2017:** no hi havia cap cita de fundador. Comunicat de l'emissor del 26/6/2015: «Sir Martin Sorrell, founder and Chief Executive Officer of WPP».
- **Bridgepoint 2021-2022:** anunci de l'emissor a l'FCA del 6/6/2024: «William Jackson, Bridgepoint's Founder». No és contemporani.
- **Tritax Big Box 2022-2025:** la cita registrada barrejava tres columnes. Ara: «CEO and Co-Founder, Tritax Big Box REIT plc» (informe anual 2025). És l'únic document que ho diu.
- **Alten:** dues cites del document de registre 2020 (AMF), en lloc de les del web de l'emissor, que respon 403.
- **Interpump:** «Dott. Fulvio Montipò, fondatore del Gruppo» (informe anual 2023), en lloc de «su impulso di».
- **CD Projekt:** la cita registrada era de la societat del 1994 que Optimus va comprar el 2010. S'hi afegeix la frase de l'emissor sobre la cotitzada: «Key shareholders of CD PROJEKT S.A. are its co-founders – Marcin Iwiński and Michał Kiciński».
- **Files sense CEO:** BB Biotech 2016, TAG Immobilien 2018-2020, Heineken Holding (sis anys) i Dino Polska 2020-2025 tenen ara la frase de l'informe de cada exercici.

## Decisions per a Jordi

Una de les tres `decisio_jordi` de la taula és Cellnex, que Jordi ja va decidir el 7/12/2026 (lot de correcció 8). Les altres dues són Evraz i Howden. La tercera pregunta d'aquesta llista surt de la revisió de les files sense CEO.

1. **Evraz 2018-2020 (`GB00B71N6K86`, Alexander Frolov), ara 1.** L'1 ve només de premsa: Kommersant (2009) i Business Matters (2022). Cap document de l'emissor l'anomena fundador, i tots donen les parts d'una prova d: fundació el 1992 per un grup liderat per Abramov, entrada de Frolov el 1994 i ocupador anterior (Institut Kurchatov).
   - **Lectura recomanada:** 0 per la prova d, amb `conflicte_fonts` i la robustesa a 1, com Wirecard (P6: preval la prova de l'emissor).
   - **Alternativa:** mantenir l'1, perquè l'emissor no tanca la llista de fundadors.
2. **Howden 2016-2017 (`GB0005576813`, Matthew Ingle), ara 1.** L'emissor diu «its founder and CEO, Matthew Ingle». Però el que va fundar el 1995 era una divisió de MFI, i la cotitzada és l'antiga MFI Furniture Group (1987).
   - **Lectura recomanada:** mantenir l'1 per D37, amb `fundador_transformador`=1 i `fundacio_corporativa`.
   - **Alternativa:** 0, perquè fundar una divisió no fa fundador de la cotitzada.
3. **Heineken Holding i Dino Polska (files sense CEO).** L'emissor descriu una direcció conjunta sense primer executiu: dos consellers executius «charged with the day-to-day management» a Heineken Holding, i un consell de direcció que gestiona «jointly», sense president, a Dino Polska.
   - **Lectura recomanada:** mantenir R-SC, com fins ara.
   - **Alternativa:** co-CEO, i llavors les files passarien a 0.

## Pendents

- **Genmab** (`no_obert`): les tres cites de fundador són de documents de la SEC, que respon 403. La frase només s'ha pogut llegir en un agregador. Cal que la confirmi el flux de Wayback o una còpia de l'emissor. A més, la cita més antiga és del 2019, i les files comencen el 2016.
- **Fonts primes:** alstria, Merlin i Admiral tenen un sol document de fundador obert.

## Marques proposades (per a un lot de correcció; no canvien cap etiqueta)

- **Fundació corporativa amb fundador intern:** alstria, Cellnex, Neoen, Admiral i Besi.
- **`fundador_transformador`:** Darktrace (el fullet diu que el CEO hi va entrar el 2014 i la societat és del 2013).
- **`dubte_D1`:** CD Projekt i ArcelorMittal.
- **`data_fundacio_conflicte`:** Sagax i ArcelorMittal.
- **`holding_interposada`:** Wise, NEX i IWG.
- **Robustesa de cita contemporània:** les 18 empreses amb la millor cita posterior als anys de la fila.
- **Per a Doctorat:** si Mobile Europe compta com a font de nivell B.

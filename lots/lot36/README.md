# Lot 36: repàs sistemàtic del fundador transformador

**Data:** 8/12/2026. **Abast:** les 1.777 parelles CEO-empresa del panell (1.036 empreses). És el pas 1.1 del full de ruta. **No canvia cap etiqueta, cap CEO ni cap cel·la de `dades/`:** els candidats es decideixen un per un.

El protocol (`protocol.md`) es va desar al repositori abans de començar la cerca (commit `2c7ce6c`), perquè els criteris no es poguessin ajustar als resultats.

## Per què calia

El criteri de fundador transformador (Q7) s'havia aplicat quan algú el plantejava, no a tota la base. Moncler va sortir per casualitat. Calia passar-lo per totes les parelles amb el mateix procediment.

## Com s'ha fet

| Etapa | Què | Qui | Resultat |
|---|---|---|---|
| 1 | Cribratge de propietat de les 1.777 parelles, sense veure cap etiqueta. Una pregunta amb font: el CEO, directament, per un vehicle o amb la família propera, té el 5 % o més del capital o dels vots algun dels seus anys? | Model ràpid, 27 paquets | 115 sí, 1.561 no, 101 sense determinar |
| 1b | Segona lectura de les 101 sense determinar i de 23 resoltes amb un document d'un altre any | Model més potent, 4 paquets | 6 sí, 115 no, 3 sense determinar |
| 2 | Avaluació de cada candidat, en aquest ordre: fundador segons l'emissor (D37), hereu, presa de control d'una empresa existent (amb el nivell), primer executiu, transformació documentada | Model més potent, 8 paquets | 85 parelles amb veredicte |
| 3 | Validació: 100 negatius a l'atzar, tornats a comprovar a cegues | Model més potent, 2 paquets | 99 confirmats, 1 sense determinar, 0 errors |

**Resultat final del cribratge:** 121 parelles amb el 5 % o més, 1.653 sense, i 3 sense determinar (Bridgepoint, Actelion i Ackermans & van Haaren).

## Validació del cribratge

- **Casos coneguts.** Els cinc fundadors transformadors ja aprovats (Arnault, Pérez, Schulenberg, Ruffini i Spuhler) i els dos hereus transformadors (Bolloré i Sawiris) han sortit tots com a accionistes rellevants, sense que els lectors sabessin que ho eren.
- **Negatius a cegues.** De 100 parelles amb etiqueta 0 i resposta «no», triades a l'atzar en proporció a la base de la resposta, el segon lector en confirma 99 i no en pot determinar una (Man Group, documents bloquejats). Cap CEO amb el 5 % o més que el cribratge hagués deixat passar.
- **Regla de decisió del protocol.** Amb zero errors, el cribratge s'accepta. La taxa d'error dels negatius queda per sota del 3 % amb un 95 % de confiança.
- **Dos errors del primer lector, corregits a l'etapa 2.** A Kingspan, el 14,88 % és del pare del CEO, que és el fundador. A Sectra, l'emissor només anomena Kronander fundador d'una divisió. Tots dos eren falsos positius, que és l'error que l'etapa 2 està pensada per atrapar.

## Veredictes de l'etapa 2 (85 parelles)

| Veredicte | Parelles | Etiqueta a la base | Efecte |
|---|---:|---|---|
| Hereu, sense transformació documentada | 31 | 0 | Cap |
| Hereu transformador | 18 | 0 | Cap canvi d'etiqueta; marca i robustesa si s'aplica el criteri del 8/12 |
| Directiu amb participació (sense presa de control) | 13 | 0 | Cap |
| Fundador segons l'emissor (D37) | 11 | 1 | Cap: ja són a 1 |
| Candidat a fundador transformador | 10 | 5 a 1 i 5 a 0 | Vegeu les decisions |
| Altres | 2 | — | Sagax (1; la cita de fundador ja és al registre) i Castellum (0; sense transformació) |

**Coherència amb el que ja estava decidit.** Els cinc casos aprovats tornen a sortir com a candidats amb el mateix procediment, i cap fundador amb etiqueta 1 surt com a no fundador.

A més, el segon lector ha identificat cinc hereus entre les parelles pendents (Rocca a Tenaris 2016-2022, Víctor Grifols Roura, Del Prado a ASM, Marc Puig i Elkann a Exor 2016). No han passat per l'etapa 2 perquè la successió familiar ja és a la font.

## Decisions per a Jordi

### A. Candidats nous a fundador transformador (etiqueta 0)

| Cas | Files | Control | Transformació | Recomanació |
|---|---|---|---|---|
| **Naouri, Casino** | 2016, 2017 i 2019 | Majoria dels vots. L'emissor: «il fonde la société Euris, laquelle devient l'actionnaire de contrôle de Rallye à partir de 1991 puis de Casino en 1998». President-director general del 2005 al 2024 | Cerca específica (`cerca_naouri_casino.md`). Emissor, missatge del president del 2005: «Le profil du Groupe en sera modifié en profondeur». Llibre de referència (font B): «Naouri also set in place a new expansion drive for Casino», amb les compres de Franprix i Leader Price | **1 (FT tipus c)**, amb dues reserves: bona part de l'expansió es va fer quan era accionista de control i president del consell, abans de ser-ne el primer executiu; i els documents del 2016-2019 no li atribueixen els canvis pel nom |
| **Leitner, Andritz** | 2016-2021 | 31,5 %, primer accionista individual. Hi va entrar el 1999 amb un 25 %, en una compra amb fons | Fonts de l'emissor: l'estratègia d'adquisicions (unes 80) se li atribueix | **1 (FT tipus c)**, amb la nota que és una compra per la direcció i que ja n'era CEO des del 1994. És tan sòlid com Moncler o ACS |
| **Greidinger, Cineworld** | 2018-2019 | 28 % d'un fideïcomís familiar, rebut quan Cineworld va comprar el negoci de la família el 2014 | Cap font la hi atribueix | **0.** És la família de la part comprada (Q1), no hi ha transformació atribuïda |
| **Lindquist, NIBE** | 2016-2025 | 8 % dels vots; no és el primer accionista. Compra col·lectiva de 18 empleats el 1989 | Premsa, compartida amb els altres inversors | **0.** No pren el control. Els dos lectors no coincideixen (un diu candidat, l'altre directiu) |
| **Tronchetti Provera, Pirelli** | 2018-2019 | 10,1 %; ChemChina en té el 45,5 % | Gendre de Leopoldo Pirelli segons la premsa | **0.** Aquests anys no controla l'empresa. Si de cas, hereu transformador |

Si s'accepten Naouri i Leitner, la base passa de 372 a 381 files F, i de 94 a 96 ISIN amb fundador-CEO.

### B. Hereus transformadors (18 parelles, 12 empreses)

Kering (Pinault), Sodexo (Bellon), Bouygues, Acciona (Entrecanales), Colruyt, Lotus (Boone), JCDecaux (els dos germans), WDP (De Pauw), Lundbergs, Ferrovial (Del Pino), Exor (Elkann) i Sofina (Boël), més Pirelli si s'hi inclou.

La decisió del 8/12 diu que un hereu que transforma l'empresa no és fundador transformador i porta la marca `hereu_transformador`, amb una robustesa que el compta com a 1. Fins ara la marca només la porten Bolloré i OCI (4 files). Aplicar-la a tots aquests casos és coherent, però la robustesa passaria de 4 a unes 85 files i deixaria de ser un detall.

**Recomanació:** parlar-ne divendres amb la directora. Dues opcions: aplicar la marca a tots (i presentar la robustesa com «fundadors més hereus que transformen»), o limitar-la als casos amb una cita de l'emissor que atribueixi la transformació a la persona (Sodexo, Acciona, Colruyt, Lotus, JCDecaux i WDP).

Una incoherència a resoldre: a l'etapa 2, Sawiris (OCI 2016) surt com a hereu sense transformació documentada, i la base el té com a hereu transformador.

### C. Altres punts

- **Spuhler (Stadler):** la premsa diu que estava casat amb una néta del fundador i que la vídua el va triar com a successor. Es manté com a fundador transformador (va comprar una empresa de 18 persones), però convé que ho sàpigues.
- **Tres parelles sense determinar:** Bridgepoint (Jackson) i Actelion (Clozel) ja tenen etiqueta 1. A Ackermans & van Haaren (Bertrand, 2022-2025) no es pot saber qui hi ha darrere de la fundació que controla el 36 %; si hi té part, seria hereu, no candidat.

## El que cal saber sobre aquests fitxers

- **Les cites no són al registre.** Són el resultat d'una cerca i no han passat per l'importador, que torna a baixar el document i hi busca la cita. Quan es decideixi un cas, les seves cites s'importen i es verifiquen com sempre.
- **Accés.** Als documents que rebutgen la descàrrega simple, el segon lector ha fet servir l'eina de lectura de pàgines web, i ho anota a cada fila. No s'ha passat cap captcha ni cap accés amb contrasenya.
- **Nivell de control.** Es desa com a dada (`majoria`, `bloc_20`, `primer_accionista` o `cap`), perquè el resultat es pugui presentar amb els tres llindars de la literatura.
- **Subproducte.** `etapa1_cribratge_propietat.csv` és també la variable de CEO propietari (5 % o més) que l'article 1 necessita per separar el fundador del propietari (hipòtesi H5).

## Fitxers

| Fitxer | Contingut |
|---|---|
| `protocol.md` | El protocol, desat abans de la cerca |
| `etapa1_cribratge_propietat.csv` | 1.777 parelles: resposta final, participació, titular, cita, enllaç i qui l'ha llegit |
| `etapa2_veredictes.csv` | 85 parelles: veredicte, nivell de control i les cites de cada punt |
| `etapa3_validacio_a_cegues.csv` | Els 100 negatius, amb la resposta dels dos lectors |
| `cerca_naouri_casino.md` | Cerca específica de la transformació de Casino atribuïda a Naouri |
| `instruccions_etapa1.md`, `instruccions_etapa1b.md`, `instruccions_etapa2.md` | Les instruccions que han rebut els lectors |

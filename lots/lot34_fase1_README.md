# Lot 34, fase 1 · Revisió empresa per empresa dels no fundadors: tram de risc (7/12/2026)

## Per què

L'auditoria final (198 files a cegues) va trobar les etiquetes correctes, però una de cada onze files tenia l'evidència prima o de la mena equivocada. El lot 33 va revisar sencers els fundadors-CEO i les files sense CEO. Aquest lot fa el mateix amb els no fundadors, empresa per empresa.

La fase 1 cobreix el **tram de risc**: 324 empreses (2.071 files ISIN-any, comptant-hi totes les de cada empresa) amb algun d'aquests senyals: fusió o predecessora a la prova, prova de reserva (c), cita de CEO per interval, marques de `dubte_D1` o `data_fundacio_conflicte`, co-CEO, o defectes trobats pel repàs automàtic de cites. La fase 2 (646 empreses del tram simple) va en un altre PR.

## Què s'ha fet

Tretze agents d'IA, amb el model i l'esforç alt que Jordi va aprovar per a aquest tram després de la prova pilot, veient la base i el registre, han fet per a cada empresa:

1. Obrir cada cita registrada de la prova de fundador i una cita de CEO per any, i comprovar que surt literalment al document.
2. Comprovar que la prova tanca amb les parts que demana la metodologia (a, b, d o e; la P3 sobre la matriu; la data de fundació correcta quan hi ha fusions o holdings).
3. Buscar evidència contrària: que el CEO sigui fundador, o que el CEO de la base no fos el CEO el 31/10.
4. Reparar: aportar la cita que falta o la que substitueix una cita que no s'obre, no és literal o no conté la dada.

Cada cita nova s'ha tornat a baixar i comprovar amb `traspas/importa_entrades.py`. El resultat de cada empresa és a [`lot34_fase1_resum.csv`](lot34_fase1_resum.csv).

## Resultats

| Resultat | Empreses |
|---|---:|
| `ok`: l'evidència registrada ja sostenia el CEO i la prova | 136 |
| `reparat`: hi faltava alguna cosa, i s'ha aportat la cita | 164 |
| `parcial`: s'ha reparat una part, però queda algun any o alguna part sense cita oberta | 16 |
| `no_obert`: no s'han pogut obrir els documents | 1 |
| `decisio_jordi` | 7 |
| **Total** | **324** |

- **Cap CEO ni cap etiqueta ha resultat equivocat**, fora dels casos de la secció de decisions.
- **Cites registrades:** 4.047 obertes i 653 que no s'han pogut obrir (sec.gov, filings.xbrl.org, annualreports.com i alguns webs d'emissors rebutgen la descàrrega). No obrir una cita no vol dir que sigui dolenta.
- **Entrades noves al registre:** 599 (`L34-…`), de 211 empreses: 265 de CEO, 263 de fundador i 71 de context.
  - 589 són `[V]`: el script les ha trobades literalment en tornar a baixar el document.
  - 10 són `[NV]`: 8 `no_valida` (el script no ha trobat la frase seguida; 5 són d'un informe d'Infineon amb el text en columnes) i 2 `pendent_arxiu` (la pàgina no es deixa baixar).
- **Entrades antigues:** 179 passen a `[NV]` `no_valida` (fragments que no anomenen ningú, cites amb «[…]», text barrejat per columnes, o cites que donen una edat i no l'any que etiqueten). 8 més tenen el mateix defecte, però es queden amb una nota perquè el comptador de la fila encara en depèn (vegeu Pendents). 33 reben la nota que parlen d'una altra persona o d'un altre any.

### Efecte sobre l'estat de les files

| | Abans | Després |
|---|---:|---:|
| Files amb cita de CEO (C1) | 5.995 | 6.009 |
| Files P amb prova completa (C2) | 5.586 | 5.587 |
| Files amb CEO i prova (C1 i C2) | 5.962 | 5.975 |
| Files que només tanquen amb la prova de reserva (c) | 112 | 49 |
| Files acabades (amb la cita verificada a la còpia de Wayback) | 2.024 | 1.974 |

- Cap fila perd la cita de CEO ni la prova.
- Les files acabades baixen de 50 perquè ara depenen d'una cita nova, que encara no és arxivada. Tornaran a pujar quan el flux de Wayback arxivi les entrades `L34-…`.
- Queden 3 files sense cita de CEO (Sunrise 2017-2018 i Vivendi 2017), que són del tram simple.

## Decisions per a Jordi

Set empreses porten `decisio_jordi`. Claude ha comprovat cada cas contra la metodologia abans de recomanar. Cap canvi s'ha aplicat a `dades/`.

### Canvis recomanats (3)

1. **1&1 Drillisch 2018 (`DE0005545503`, Ralph Dommermuth), ara 0.**
   - L'informe anual 2018 diu que l'operació del 2017 és una «reverse acquisition»: jurídicament Drillisch adquireix 1&1 Telecommunication, però comptablement 1&1 adquireix Drillisch, i United Internet té el 73,29 % de la societat resultant. El mateix informe diu que Dommermuth va fundar la societat que va esdevenir United Internet.
   - **Recomanació:** 1, amb `dubte_D1` i robustesa a 0. És el mateix raonament que EssilorLuxottica (decisió del 26/11/2026): amb descripció i estructura contradictòries, compta la part on era la persona (J1), i aquesta part la va fundar ell.
   - **Alternativa:** mantenir 0 per la forma jurídica (Q1), amb `dubte_D1` i robustesa D1 àmplia a 1. En tots dos casos la fila necessita la marca `dubte_D1`, que ara no té.
2. **Wise 2023 (`GB00BL9YR756`), ara CEO Harsh Sinha i 0.**
   - Comunicat de l'emissor del 10/5/2023: «Wise CEO, Kristo Käärmann, has announced his intention to take sabbatical leave from September 2023 until December 2023» i «Harsh Sinha, will stand in for Kristo in the interim».
   - **Recomanació:** CEO Kristo Käärmann i 1, com els altres anys. La Q13 diu que un CEO de baixa continua sent el CEO mentre el càrrec no quedi vacant. Robustesa R2 amb Sinha a 0.
   - **Alternativa:** mantenir Sinha per R2, perquè els resultats semestrals del 14/11/2023 li donen el títol d'«Interim Chief Executive Officer».
3. **Stadler Rail 2020 (`CH0002178181`, Peter Spuhler, CEO interí), ara 0.**
   - L'emissor diu que Spuhler va comprar el 1989 una empresa de 18 empleats i que en va ser Group CEO del 1989 al 2018. En té el 42,3 %. El fundador que anomena l'emissor és Ernst Stadler (1942).
   - **Recomanació:** 1 pel criteri de fundador transformador (Q7, tipus c), amb `ft`, `tipus_ft` i 0 a `founderceo_rob_sense_ft`, com LVMH, CTS Eventim i ACS. Queda anotat que falta una cita única que quantifiqui la transformació.
   - **Alternativa:** mantenir 0 per la prova a.

### Es recomana no canviar res (3)

4. **Bankia 2016 (`ES0113307021`):** un agent proposava co-CEO (Goirigolzarri i Sevilla), perquè l'IAGC diu que el president té totes les facultats delegades. Claude recomana mantenir Sevilla sol: el càrrec legal de «Consejero Delegado» només el té Sevilla, i la regla única (punt 2) diu que, si el document no designa cap «primer ejecutivo», mana el càrrec legal. Robustesa amb l'altra persona.
5. **Aedifica 2019-2025 (`BE0003851681`, Stefaan Gielens):** mantenir 0. L'informe del 2006 reserva l'etiqueta «Administrateur - Fondateur» als representants de les dues societats fundadores, i Gielens no n'és cap. Marca `e_matriu_personal`, perquè d'una de les societats fundadores (GVA Finance) no se n'han trobat els fundadors.
6. **Lundin Petroleum 2016-2020 (`SE0000825820`, Alex Schneiter):** mantenir 0. «Adolf H. Lundin, my father and the founder of Lundin Petroleum» és una atribució en singular (P8). «With the business since its inception» descriu antiguitat, no fundació.

### Ja decidit (1)

7. **Michelin (`FR0000121261`):** un agent tornava a plantejar si Yves Chapot, Gérant non Commandité, compta. Jordi ja ho va decidir el 7/12/2026 (lot de correcció 7): no compta.

## Pendents

- **Empreses `parcial` (16) i `no_obert` (1):** Metso, Airbus, Cobham, Azimut, WDP, Vidrala, RPC, Swedbank, CNH, Campari, Orpea, ArcelorMittal, AB InBev, Fluidra, Bouygues, Lonza, STMicroelectronics. En gairebé totes, el motiu és que el web de l'emissor o el dipòsit (sec.gov, filings.xbrl.org) no deixen baixar el document. El detall és al fitxer de resum. Les ha de confirmar el flux de Wayback, que sí que hi arriba.
- **Vuit entrades antigues amb defecte de les quals encara depèn el comptador** (Amrize, Ferrovial, Metso, Natixis, INWIT, Prosus i Adevinta): la revisió diu que la prova tanca per una altra via, però el script encara compta la part antiga (per exemple, una edat en lloc de l'any de naixement). Cal registrar la part nova amb l'etiqueta que el script espera.
- **Marques proposades** (per a un lot de correcció; no canvien cap etiqueta): `fundacio_no_nova` (14 empreses), `e_matriu_personal` (9), `dubte_D1` (5), `llista_exhaustiva=implicita` i `a_fundador_unic` (5), `data_fundacio_conflicte` (2), i correccions de la marca `interi` i de `co_ceo` en files amb un sol CEO. La llista és a la columna `marques_proposades` del resum.
- **Còpies a Wayback** de les 599 entrades noves: les farà el flux automàtic.

## Límits

- La revisió no és a cegues: l'agent veu l'etiqueta i les cites de la base. Serveix per reparar l'evidència. El control a cegues es fa a part, per mostra.
- Els agents són de la mateixa família de models que la resta de la feina. La comprovació independent és la del script (cita literal al document) i, al final, la validació humana de Jordi.

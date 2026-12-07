# Lot 34, fase 2 · Revisió empresa per empresa dels no fundadors: tram simple (7/12/2026)

## Què cobreix

La fase 1 ([`lot34_fase1_README.md`](lot34_fase1_README.md)) va revisar les 324 empreses de risc. Aquesta fase revisa la resta: **646 empreses** (3.644 files ISIN-any, comptant-hi totes les de cada empresa) amb proves simples, sense senyals de fusió, de prova de reserva ni de co-CEO.

Amb les dues fases, **totes les 970 empreses amb files de no fundador han passat una revisió completa de l'evidència**.

## Què s'ha fet

Vint-i-sis agents d'IA, amb el model més ràpid que Jordi va aprovar per a aquest tram després de la prova pilot, han fet la mateixa feina que a la fase 1:

1. Obrir cada cita registrada de la prova de fundador i una cita de CEO per any, i comprovar que surt literalment al document.
2. Comprovar que la prova tanca amb les parts que demana la metodologia.
3. Buscar evidència contrària.
4. Reparar el que falta. Si la qüestió és de fons (una fusió que pot canviar la data de fundació, un CEO que podria ser del grup fundador), l'agent no la resol: l'**escala** a la fase 3, que la fa el model de la fase 1.

Cada cita nova s'ha tornat a baixar i comprovar amb `traspas/importa_entrades.py`. El resultat de cada empresa és a [`lot34_fase2_resum.csv`](lot34_fase2_resum.csv).

### Dues correccions pel camí

- **Massa escalades.** El primer agent va escalar 15 de 25 empreses, perquè les instruccions deien d'escalar qualsevol fusió. Es van corregir: només s'escala si la fusió o la data dubtosa pot canviar el resultat. L'agent va refer la seva passada.
- **Massa parcials.** Els primers agents deixaven com a parcial una empresa quan una cita no s'obria. Des del fitxer 12 tenen la instrucció de buscar-ne una de substitució en un altre dipòsit, i les reparacions van pujar.

## Resultats

| Resultat | Empreses |
|---|---:|
| `ok`: l'evidència registrada ja sostenia el CEO i la prova | 337 |
| `reparat`: hi faltava alguna cosa, i s'ha aportat la cita | 190 |
| `parcial`: queda algun any o alguna part sense cita oberta | 76 |
| `no_obert`: no s'han pogut obrir els documents | 14 |
| `escalar`: qüestió de fons per a la fase 3 | 29 |
| **Total** | **646** |

- **Cap CEO ni cap etiqueta ha resultat equivocat.** Les 29 escalades són preguntes obertes, no errors trobats.
- **Cites registrades:** 6.214 obertes i 1.286 que no s'han pogut obrir (sec.gov, filings.xbrl.org, annualreports.com i webs d'emissors que rebutgen la descàrrega).
- **Entrades noves al registre:** 628 (`L34-…`), de 256 empreses: 332 de CEO, 251 de fundador i 45 de context.
  - 611 són `[V]`: el script les ha trobades literalment en tornar a baixar el document.
  - 17 són `[NV]`: 15 `no_valida` (el script no ha trobat la frase seguida) i 2 `pendent_arxiu`.
  - 19 cites més no han entrat: venien d'un agregador (Moncler i KPN), i l'importador no les admet. Aquestes dues empreses passen a la fase 3.
- **Entrades antigues:** 179 passen a `[NV]` `no_valida`. 32 més tenen un defecte assenyalat per la revisió, però es queden amb una nota perquè la fila encara en depèn. Una bona part són cites que donen l'edat del CEO («53 ans») i no l'any de naixement: l'any de l'etiqueta és deduït, amb un marge d'un any.

### Efecte sobre l'estat de les files (respecte de la fase 1)

| | Després de la fase 1 | Després de la fase 2 |
|---|---:|---:|
| Files amb cita de CEO (C1) | 6.009 | 6.011 |
| Files P amb prova completa (C2) | 5.587 | 5.587 |
| Files amb CEO i prova (C1 i C2) | 5.975 | 5.977 |
| Files acabades (amb la cita verificada a la còpia de Wayback) | 1.974 | 1.939 |

- Cap fila perd la cita de CEO ni la prova.
- Queda una sola fila sense cita de CEO: Vivendi 2017. La cita nova hi és, però el script no l'ha trobada seguida al document (1,5 milions de caràcters) i queda com a `no_valida` fins que es comprovi a mà.
- Les files acabades baixen de 35 perquè ara depenen d'una cita nova que encara no és arxivada.

## Empreses escalades a la fase 3 (29)

Raiffeisen Bank International, Ageas, dormakaba, Aryzta, Helvetia, Varta, Vestas, Siemens Gamesa, Iberdrola, Bolloré, Spie, BP, Shaftesbury, Taylor Wimpey, Victrex, National Grid, Ladbrokes Coral, Cineworld, Safestore, Dixons Carphone, BHP, Diasorin, Tenaris, OCI, Gjensidige, Intrum, Fabege, Wallenstam i Beijer Ref.

Tres tipus de pregunta:

- **Fusió que podria ser una fundació nova (regla 26):** la majoria. Per exemple, BP-Amoco (1998), Kaba-Dorma (2015), Siemens-Gamesa (2017).
- **CEO que podria ser del grup fundador:** Shaftesbury (31 anys de servei, des de la fundació), Victrex (va liderar l'MBO del 1993), Diasorin (va liderar l'MBO del 2000).
- **Possible fundador transformador (Q7):** Bolloré 2016-2018 i Wallenstam 2020-2021.

Les que la fase 3 no pugui tancar amb la metodologia arribaran a Jordi com a decisions.

## Dues dates candidates que no s'han comptat com a fundació

Dues cites noves donaven una data de fundació més recent que la registrada, i amb aquesta data la prova b deixava de tancar. S'han registrat com a context:

- **Frontline 2023-2025:** la reestructuració del 2012. No és una fundació nova, i la societat del 2012 va ser adquirida el 2015 (regla 26).
- **Vestas 2016-2020:** la reorientació del 1987 després de la crisi del 1986. Vestas és a la fase 3, que ha de dir si compta (P1).

## Pendents

- **Fase 3:** les 29 escalades, les 76 parcials, les 14 no obertes, Moncler i KPN (121 empreses).
- **Fonts de nivell B per validar per Doctorat:** lex.dk (enciclopèdia nacional danesa, per a Coloplast) i la còpia web de l'*International Directory of Company Histories* (per a GEA).
- **Control a cegues** d'una mostra de files revisades en aquesta fase, amb un model diferent.
- **Marques proposades** (per a un lot de correcció; no canvien cap etiqueta): `dubte_D1` (21 empreses), `fundacio_no_nova` (9), `llista_exhaustiva=implicita` i `a_fundador_unic` (7), `data_fundacio_conflicte` (6), `spinoff_D10` (6) i `e_matriu_personal` (4). La llista és a la columna `marques_proposades` del resum.

## Límits

- La revisió no és a cegues.
- El model d'aquesta fase és menys potent que el de la fase 1. A la prova pilot va coincidir amb els altres en els casos simples i va fallar un cas de fusió; per això no resol les qüestions de fons i les escala.
- Una empresa `ok` vol dir que l'agent ha obert les cites que ha pogut i les ha trobades literals. Les cites que no s'han pogut obrir (un 17 %) depenen de la verificació a la còpia de Wayback.

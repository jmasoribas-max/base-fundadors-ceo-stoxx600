# Lot 34 · Control a cegues del tram simple (8/12/2026)

## Per què

La fase 2 del lot 34 va revisar 646 empreses amb un model més ràpid i menys potent que el de les fases 1 i 3. Aquest control comprova, a cegues i amb un model diferent, una mostra de les files que aquella fase va donar per bones.

## Resultat

| Què s'ha comparat | Resultat |
|---|---|
| CEO a 31/10 | Coincideix amb la base en **49 de 49** files |
| Etiqueta de fundador | Coincideix en **49 de 49** files (totes 0) |
| Prova completa amb les cites del registre, segons l'auditor | 49 de 49 |
| El document cobreix el 31/10 | 49 de 49 |
| Cites que s'han pogut obrir | 365: **364 literals**, 1 amb diferències de format, cap que no hi sigui |
| Cites que no s'han pogut obrir | 24 de 389 (6 %), per bloqueig del web de l'emissor o del regulador |
| Confiança de l'auditor | 45 alta, 4 mitjana, cap baixa |

- **L'única cita amb diferències** és `L21-GB0004065016-F02` (Hammerson 2018): copia el codi font de la pàgina amb caràcters sense descodificar. El text és el mateix, i `L18-GB0004065016-F01` n'és la versió neta.
- **Les 4 files amb confiança mitjana** no canvien d'etiqueta en cap lectura:
  - Santander 2018: el CEO és Álvarez pel càrrec legal; l'informe diu que la presidenta executiva és «the highest-ranking officer of the Bank». Mereix la marca `ceo_lectura_alternativa`.
  - Prysmian 2023: el 0 depèn que la creació del 2005 (compra per un fons) no sigui una fundació nova (P1).
  - Coloplast 2020: el document de l'exercici no s'ha pogut obrir; el CEO queda cobert per un interval i per la comprovació independent.
  - Tryg 2018: la prova b tanca contra la fusió del 1974-1975; la pàgina d'història diu que TrygVesta es va «formar» el 2002, llegit com una recompra del mateix negoci (P1).
- **La prova que tria l'auditor no sempre és la de la base** (per exemple, b on la base diu a). No és una discrepància: hi ha més d'una prova que tanca.

## Com s'ha fet

- **Mostra:** `mostra.py`, amb llavor fixa (20261208). Població: files de no fundador de les empreses que la fase 2 va classificar `ok` o `reparat`, excloses les de l'auditoria final. 25 files de cada grup, repartides per lletra de prova, i una fila per empresa com a màxim. En surten 49 (`mostra.csv`).
- **Paquets a cegues** (`paquets/`): per a cada fila, l'empresa, l'any i les cites vàlides del registre. No hi ha el CEO de la base, ni l'etiqueta, ni la regla, ni les notes.
- **Instruccions** (`instruccions_auditors.md`): les mateixes de l'auditoria final (`lots/auditoria_final/`).
- **Veredictes:** `resultats/c01.csv` i `c02.csv`, tal com els van escriure els dos auditors.
- **Comparació:** `compara.py` escriu `comparacio.csv`.

## Límits

- Els auditors són de la mateixa família de models que la resta de la feina. No és una verificació amb un model d'un altre proveïdor; els paquets serveixen per repetir-la.
- L'auditor veu les cites de la base, i això el pot condicionar.
- 49 files sense cap error no demostren que no n'hi hagi cap: amb l'auditoria final (198 files), són 247 files sense errors d'etiqueta, i això situa la taxa d'error per sota de l'1,2 %, aproximadament, amb un 95 % de confiança. La mostra és estratificada, no proporcional.

## Altres fitxers desats amb aquest lot

- [`../lot34_instruccions_agents.md`](../lot34_instruccions_agents.md): les instruccions que van rebre els agents de les tres fases del lot 34.

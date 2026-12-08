# Validació humana de la base

Pas 2.2 (Jordi) i 2.4 (segon codificador) del full de ruta (`docs/informes/estat_i_full_de_ruta_20261208.pdf`). Generat per `validacio/genera_fulls.py` amb una llavor fixa (20261209). La mostra queda desada a `mostra.csv`.

## Fitxers

| Fitxer | Per a qui | Què hi ha |
|---|---|---|
| `full_jordi.xlsx` | Jordi | 258 línies amb l'etiqueta, la prova, les cites i els enllaços. Tres columnes grogues per omplir |
| `full_cegues.xlsx` | Directora o un altre codificador | 50 línies sense etiqueta ni cites: empresa, persona i any. Les instruccions són al segon full |
| `mostra.csv` | — | Quines unitats han sortit a cada full i en quin ordre |

## Què es revisa

La unitat no és la fila sinó la parella CEO-empresa, perquè la decisió es pren una vegada per persona i empresa.

| Estrat | Unitats | Com s'han triat |
|---|---:|---|
| Fundador-CEO | 100 | Totes: cada bloc d'empresa i CEO amb etiqueta 1 (372 files, 94 ISIN) |
| Sense CEO | 8 | Totes les empreses amb files NA (32 files) |
| No fundador | 150 | A l'atzar entre les 1.671 parelles amb etiqueta 0, en proporció a la prova que les tanca (a, b, d, e, i c o incompleta) |

**Versió mínima i completa.** La mostra és niuada. La mínima són les línies amb «sí» a la columna «Versió mínima»: els 100 blocs de fundador, les 8 empreses sense CEO i 60 no fundadors. La completa hi afegeix 90 no fundadors més. Es pot començar per la mínima i ampliar-la després sense tornar a sortejar.

**Full a cegues.** 25 blocs de fundador i 25 parelles de no fundador, triats a l'atzar entre els del full de Jordi (15 i 15 a la versió mínima). El codificador no veu cap classificació. Amb les seves respostes es calcula l'acord amb la base i l'índex kappa.

## Regla de decisió, fixada abans de començar

| Resultat | Què es fa |
|---|---|
| Cap discrepància o una | S'accepta. La discrepància es resol amb el document i queda registrada |
| Dues o tres | Es dobla la mostra de l'estrat on han sortit |
| El 5 % o més en un estrat | Es revisa l'estrat sencer |
| El 5 % o més en total | Es revisa tota la base |

Una discrepància és una línia en què, amb el document obert, el CEO o l'etiqueta de la base resulten equivocats. Un «dubte» perquè el document no s'obre no és una discrepància: es resol amb la còpia de l'arxiu o amb una altra font.

## Com es registra

Quan Jordi torni el full omplert, les respostes es desen a `validacio/respostes_jordi.csv` i les discrepàncies passen a un lot de correcció, amb la cita. Els fulls no es tornen a generar un cop començada la validació (l'script demana `--sobreescriu`).

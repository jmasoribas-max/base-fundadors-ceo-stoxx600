# Lot 39: cites noves per a les files que no s'han pogut arxivar (22/12/2026)

Files del lot: 148 files ISIN-any de 46 ISIN (`lots/lot39.csv`). Totes tenien ja la cita de CEO i la prova de fundador (C1 i C2), però alguna de les cites no es podia comprovar a la còpia de Wayback: el lloc no deixa fer la còpia, el PDF arxivat surt tallat o la pàgina ha canviat.

Què s'ha fet:

1. Per a cada cita bloquejada s'ha buscat una altra cita del mateix fet en un document que sí que es pot arxivar. S'ha donat prioritat als registres oficials: AMF (dades obertes de la DILA), AFM, National Storage Mechanism de la FCA i Companies House. Si no hi era, s'ha fet servir un comunicat o un informe de l'emissor.
2. Cada cita s'ha comprovat dues vegades al document original (a la cerca i a la importació, `traspas/importa_entrades.py`).
3. Les cites antigues no s'esborren: continuen al registre amb el seu estat.

Notes:

- No canvia cap `FounderCEO`, cap `ceos` ni cap regla. `dades/` no es toca.
- Severn Trent (GB00B1FH8J72): és la mateixa cita de la Water Act 1973 que ja estava verificada (L34-GB00B1FH8J72-F02). Només se'n precisa l'etiqueta: l'origen és una llei (Estat), prova e.
- Azimut 2017 (IT0003261697): l'ocupador anterior de Sergio Albarelli és de font B (Il Sole 24 Ore, 28/9/2016).
- Scout24 2025 (DE000A12DM80): l'emissor no dona el nom de l'ocupador anterior, igual que a la cita que se substitueix.
- Boliden: l'emissor situa la fusió que dona origen al grup el 1931 i el descobriment del jaciment el 1924. La prova b no canvia amb cap de les dues dates.
- Quatre files queden fora del lot perquè no els falta una còpia, sinó la prova: Azimut 2016 i Swedbank 2016-2018.

## Correcció del verificador de Wayback

La primera execució amb les cites noves (51044336470) va mostrar un error del verificador. `zip_a_text` no llegia els fitxers `.xhtml`, que és on hi ha el text dels informes anuals en format ESEF (AMF/DILA i AFM). Les cites sortien com a «no trobades» tot i ser a la còpia. S'ha corregit així:

- `verifica_cites.py`, `verifica_flexible.py` i `mostra_control.py` llegeixen ara els `.xhtml`. Les cites de possibles ZIP que havien quedat com a no trobades es tornen a comprovar una sola vegada (marca `extractor=xhtml`).
- `refes_captures.py` torna a demanar la còpia quan el ZIP arxivat està tallat, com ja feia amb els PDF.

Prova amb els documents originals: les 27 cites que són en ZIP sencers s'han trobat, també amb el codi independent de control. Cap de les 27 cites alterades a propòsit no s'ha donat per bona. L'error només podia fer perdre cites bones, no donar-ne per bones de falses.

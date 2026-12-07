# Lot de correcció 9: Howden, i Evraz sense aplicar (7/12/2026)

- **Proposta:** Claude, 7/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 7/12/2026: «d'acord amb les tres recomanacions» del lot 33.
- **Canvis:** [`correccio9_canvis.csv`](correccio9_canvis.csv), **13 cel·les a 2 files** (`CO9-001` a `CO9-013`). **Cap fila canvia de `FounderCEO`.**
- **Evidència:** entrades del lot 33 (`L33-GB0005576813-…`), ja a `main`.
- **Com s'ha aplicat:** `python3 estat/aplica_canvis.py lots/correccio9_canvis.csv --aplica --origen correccio9_claude`, sense cap discrepància a la prova en sec. Després s'han regenerat l'estat, les robusteses, el dashboard i el manifest.

## Què canvia: Howden 2016-2017 (`GB0005576813`, Matthew Ingle)

Es manté l'1, ara per D37. L'emissor diu «Howden Joinery Group Plc today announces that its founder and CEO, Matthew Ingle» (comunicat del 7/7/2017) i «Howdens' founder and CEO» (informe anual 2017).

El 1995 Ingle va fundar Howdens com a divisió de MFI («Howdens began trading as a division of MFI»), i la societat cotitzada és l'antiga MFI Furniture Group (1987). Per això:

- `regles` passa de cita_fundador a D37, amb la marca D37;
- `fundador_transformador`=1 (D37b), com Dassault i Investec;
- marca `fundacio_corporativa`, amb `founderceo_rob_fundacio_corporativa_com_0`=0;
- la cita és del 2017: és contemporània per al 2017 i posterior per al 2016, que queda a 0 a la robustesa de cita contemporània.

## Sense canvi: Heineken Holding i Dino Polska

Es mantenen sense CEO (R-SC). L'emissor descriu una direcció conjunta sense primer executiu, i Jordi ha decidit no llegir-la com a co-CEO.

## No aplicat: Evraz 2018-2020 (`GB00B71N6K86`, Alexander Frolov)

Jordi va acceptar la recomanació de passar-lo de 1 a 0 amb `conflicte_fonts`. La recomanació es basava en el fet que els documents de l'emissor donaven una prova d completa, i **això no és cert**. En preparar el canvi s'ha comprovat que:

- **La prova d no tanca.** La fundació és del 1992 (`L21-…-F02`, `L9-…-X01`) i Frolov hi entra el 1994 (`L33-…-X01`: «He joined EvrazMetall in 1994»). Són dos anys, i la prova d demana tres o més (regla 21).
- **La prova a no tanca.** L'emissor diu que Abramov «founded EvrazMetall in 1992», en singular, però una font B (Kommersant) anomena Frolov entre els fundadors, i per la P8 la llista no es pot donar per tancada. A més, l'emissor parla d'«a group of Russian scientists and engineers led by Alexander Abramov».
- **La prova b no tanca.** Frolov era adult el 1992.

Sense una prova de no fundador completa basada en fonts A, la P6 no fa prevaldre res sobre el «sí» de font B. La fila es queda a 1 amb `si_font_B` i la robustesa com a ND, que és com estava. L'evidència contrària de l'emissor ja és al registre com a context (`L33-GB00B71N6K86-X01` a `-X03`).

Aquest cas torna a Jordi: la decisió es va prendre amb una premissa equivocada.

# Lot 30 · Revisió de les cites que no es trobaven a la còpia de Wayback (7/12/2026)

## Per què

El flux de Wayback havia donat `no` a 218 cites vàlides de CEO o de fundador: la còpia arxivada existeix, però la cita no hi surt, ni exacta ni amb la comparació flexible, ni en altres còpies de la mateixa URL. Calia saber si la cita era dolenta o si ho era la còpia.

## Què s'ha fet

Tres agents han obert el document original de cada cita i l'han classificat. El resultat de cada cita és a [`lot30_resum.csv`](lot30_resum.csv).

| Resultat | Cites | Què s'ha fet al registre |
|---|---:|---|
| `captura_diferent`: la cita és literalment al document original | 133 | Nota a l'entrada. Cal una còpia nova |
| `cita_corregida`: el document diu el mateix, però la cita no era literal | 38 | Cita exacta nova (`L30-…`). L'antiga passa a `[NV]` `no_valida` |
| `font_alternativa`: l'enllaç original ja no dona el document | 38 | Cita nova amb un altre enllaç (`L30-…`). Nota a l'antiga |
| `no_resolt`: no s'ha pogut obrir el document | 9 | Nota a l'entrada. Queda pendent |
| `no_valida`: la font no sosté el fet | **0** | |

- **Entrades noves:** 80, totes `[V]`: 34 de CEO, 42 de fundador i 4 de context. L'importador ha tornat a baixar cada document i hi ha trobat la cita literal.
- **Cap fila perd evidència:** s'ha comparat l'estat de totes les files abans i després.
- **Cites no literals, causes més freqüents:** talls «[…]», entitats HTML (`&nbsp;`, `&amp;`), taules llegides en columnes, text de menú enganxat i lligadures o caràcters especials del PDF.

## Dades que canvien

Cap canvia una etiqueta.

- **Thales** (`L21-FR0000121329-F10`): el registre deia que Patrice Caine va néixer el 1969, calculat a partir de «55 ans». El document diu «Né le 7 janvier 1970». La part passa a `naixement_ceo=Patrice Caine:1970`, i l'entrada antiga queda `no_valida`.
- **IMCD** (`L10-NL0010801007-F01` i `-F03`): l'emissor diu «IMCD is founded in Rotterdam by Piet van der Slikke and Hans Kooijmans». La llista nova té els dos fundadors. Les entrades antiges, amb un sol fundador, porten la nota.
- **Altran** (`L7-FR0000034639-F01`): la cita nova diu «the founders of the Company, Mr. Alexis Kniazeff and Mr. Hubert Martigny». Els noms no canvien, però ara la llista és de l'emissor i no de la predecessora.

## Límits i pendents

- **No s'ha pogut obrir cap còpia de Wayback** des de l'entorn dels agents (web.archive.org talla la connexió). A les 133 `captura_diferent` només s'ha comprovat que la cita és al document original d'avui. La causa de cada còpia és una inferència: còpies anys més antigues que la consulta, PDF incomplets, text dins de JavaScript o fitxers ZIP.
- **Cal una còpia nova de 133 URL.** El flux actual torna a buscar les còpies il·legibles, però no en demana una de nova quan la còpia es llegeix i la cita no hi és. És un canvi pendent del flux.
- **Oxford Nanopore** (`L20-GB00BP6S8Z30-F01`): el PDF té un caràcter d'ús privat on es veu un espai, i l'importador no hi troba la cita. Queda pendent.
- **9 sense resoldre:** SFS (2), Carl Zeiss Meditec, Iberdrola, Sodexo, Amrize, Viscofan, Spirax i Wolters Kluwer. Són bloquejos d'accés (403, certificat, pàgines que carreguen les dades amb JavaScript).

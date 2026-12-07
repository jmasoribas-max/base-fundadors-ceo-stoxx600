# Lot de correcció 7: els Gérants de les SCA (Q11) i KBC Ancora (7/12/2026)

- **Proposta:** Claude, 7/12/2026. **Estat:** aplicat en aquesta branca. Jordi l'aprova en fusionar el PR.
- **Aprovació:** Jordi, 7/12/2026: «d'acord amb les tres recomanacions». La columna `aprovacio` de cada fila del fitxer de canvis porta aquesta cita.
- **Canvis:** [`correccio7_canvis.csv`](correccio7_canvis.csv), **20 cel·les a 5 files** (`CO7-001` a `CO7-020`). **Cap fila canvia de `FounderCEO`.**
- **Evidència:** 64 entrades noves al registre (`L29-…`, origen `q11_gerants_sca`), totes `[V]`: 18 de CEO, 3 de fundador (naixements) i 43 de context.
- **Com s'ha aplicat:**
  - Ordre: `python3 estat/aplica_canvis.py lots/correccio7_canvis.csv --aplica --origen correccio7_claude`.
  - Comprovació prèvia: la prova en sec no va trobar cap discrepància entre `valor_actual` i el CSV o l'xlsx de la base.
  - Resultat: 8 entrades `correccio_coherencia` al registre i 2 fitxes.
  - Cites: importades després amb `traspas/importa_entrades.py --lot 29`, que torna a baixar cada document i hi busca la cita literal.
  - Després s'han regenerat l'estat, les robusteses, el dashboard i el manifest.

## D'on surt

En revisar el lot 27b va sortir que Michelin tenia més d'un Gérant. Per la Q11, el Gérant d'una SCA és CEO (R1), i el representant d'una societat Gérante compta si l'emissor l'anomena Gérant. S'han comprovat totes les SCA de la base que tenien un sol CEO: Michelin, Hermès, Lagardère i Elior. Rubis ja estava fet (lots de correcció 2 i 6).

## Què canvia

| Empresa | Files | Canvi |
|---|---|---|
| Michelin `FR0000121261` | 2018 | `ceos`: Senard → Florent Menegaux\|Jean-Dominique Senard. `n_ceos` 2, marca `co_ceo` |
| Lagardère `FR0000130213` | 2016-2019 | `ceos`: Arnaud Lagardère → Arnaud Lagardère\|Pierre Leroy\|Thierry Funck-Brentano. `n_ceos` 3, marca `co_ceo` |

### Michelin

- **2018.** El document de référence diu «Michelin est dirigé par trois Gérants»: Senard («Gérant Associé Commandité et Président de la Gérance»), Menegaux («Gérant Associé Commandité, nommé le 18 mai 2018») i Chapot («Gérant non Commandité, nommé le 18 mai 2018»). Senard i Menegaux són co-CEO el 31/10/2018.
- **Chapot no compta, cap any (2018-2025).** L'emissor diu cada any: «M. Yves Chapot n'est pas le premier dirigeant mandataire social exécutif ; il est soumis à un lien de subordination envers le Président de la Gérance». També diu que la seva posició «peut ainsi être rapprochée de celle d'un Directeur Général Délégué». Per la regla única (punt 5), el DGD no és CEO. Les cites que el fan Gérant són al registre com a context.
- **2019-2025.** Sense canvi: Menegaux.
- **Prova de no fundador.** Es manté el 0 per la prova b: la societat es va constituir el 1863, i Senard va néixer el 1953 i Menegaux el 1962. S'hi afegeix la cita del naixement de Menegaux per al 2018.

### Lagardère 2016-2019

El Gérant formal és la societat Arjil Commanditée-Arco, al costat d'Arnaud Lagardère. Els documents de référence de cada any diuen:

- «En leur qualité de représentants légaux de Arjil Commanditée-Arco, Gérante de Lagardère SCA, Messieurs Pierre Leroy et Thierry Funck-Brentano assument les fonctions de « Co-gérants » de Lagardère SCA et ont, comme Monsieur Arnaud Lagardère, le statut de dirigeant mandataire social exécutif».
- A la fitxa de cadascun: «Il a été nommé Co-gérant de Lagardère SCA en mars 2004» (Leroy) i «en mars 2010» (Funck-Brentano).

És el cas de la Q11, i a diferència de Chapot l'emissor els dona el mateix estatus que Arnaud Lagardère. Dominique D'Hinnin va deixar de ser co-gérant abans del 31/10/2016.

**Prova de no fundador.** Es manté el 0 per la prova a (fundadors: Louis Hachette, 1826, i Marcel Chassagny, 1945). S'hi afegeixen els naixements de Leroy (1948) i de Funck-Brentano (1947), que també tanquen la prova b.

### Sense canvi

- **Hermès 2016-2025.** El segon Gérant és la societat Émile Hermès (SARL, i SAS des del 2021), «représentée par M. Henri-Louis Bauer». L'emissor només anomena Bauer gérant d'aquesta societat, no de la cotitzada. Es manté Axel Dumas.
- **Elior 2016-2017.** «The Company is a société anonyme with a Board of Directors.» La forma SCA era de l'antiga HBI, el 2010. Es manté Philippe Salle.
- **KBC Ancora 2025.** Es manté Frederik Vandepitte per R1: el comunicat de l'emissor del 17/6/2026 diu «Frederik Vandepitte, CEO of Cera and KBC Ancora». L'informe anual 2025/26 diu que «the company is not led by a CEO in the sense of a sole operational and responsible representative of the enterprise». Aquesta frase és de l'apartat de remuneracions i queda al registre com a context. La lectura alternativa seria co-CEO amb Franky Depickere; l'etiqueta també seria 0.

## Efecte

- **Panell i mostra principal:** sense canvi (351 F, 5.621 P, 32 NA i 8 ND; 350 F a la mostra principal).
- **Files amb co-CEO:** 5 més.

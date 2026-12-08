# Lot 36 · Protocol del repàs sistemàtic del fundador transformador (8/12/2026)

**Aquest protocol es desa al repositori abans de llançar la cerca i de veure'n cap resultat.** Si cal canviar-lo després, el canvi es farà en un commit a part, amb el motiu.

## 1. Per què

El criteri de fundador transformador (Q7 de `CLAUDE.md`) s'ha aplicat fins ara cas per cas, quan algú el plantejava (LVMH, CTS Eventim, ACS, Stadler, Moncler). Un criteri aplicat només als casos que algú veu no és vàlid: pot deixar fora casos iguals. Aquest lot l'aplica a **tota la base**, amb un procediment fixat per endavant.

## 2. Definició que s'aplica (no canvia)

És fundador transformador (FT) la persona que compleix les quatre condicions, cadascuna amb cita literal d'una font A o B:

| | Condició | Què ha de dir la font |
|---|---|---|
| E1 | **Pren el control d'una empresa que ja existia** | Que la persona (sola, amb un vehicle seu o amb la seva família) va comprar l'empresa, en va adquirir el control o en va liderar la compra (MBO, LBO, OPA), i que n'és el primer accionista individual |
| E2 | **N'és el primer executiu** | Que és CEO o president executiu després de prendre el control, i CEO el 31/10 de l'any de la fila |
| E3 | **En transforma el negoci** | Que la font li atribueix el canvi: reposicionament, canvi d'activitat, o un canvi d'escala quantificat |
| E4 | **No és hereu** | Que no és descendent de la família que controlava l'empresa (decisió del 8/12/2026). Un hereu que la transforma porta la marca `hereu_transformador` i es queda a 0 |

Abans de l'FT es comprova la D37: si l'emissor anomena la persona fundadora, el cas va per la D37 i no per l'FT.

No són FT: qui arriba a ser accionista només per retribució en accions; el primer CEO d'una escissió (P4); un fons o una societat (ha de ser una persona física).

## 3. Disseny: cens en dues etapes, amb validació

### Etapa 1 · Cribratge de propietat (tota la base, a cegues)

- **Població:** totes les parelles CEO-empresa de la base, 1.777 en 1.036 empreses. Hi entren també les que ja són fundador-CEO: serveixen de control (vegeu l'etapa 3).
- **A cegues:** l'agent rep l'empresa, el CEO i els anys. No veu l'etiqueta, ni la regla, ni si el cas ja s'ha discutit.
- **Pregunta única per parella:** el CEO, directament, amb un vehicle seu o amb la seva família, té el **5 % o més** del capital o dels vots algun any del 2016 al 2025 en què és CEO?
- **Per què el 5 %:** és el llindar de notificació de la Directiva de Transparència (alguns països el tenen al 3 %). És deliberadament baix: l'etapa 1 ha de tenir molta sensibilitat, no precisió.
- **Evidència:** un «sí» exigeix cita literal i URL d'una font A o B (accionistes significatius o participacions dels consellers a l'informe anual, notificació al regulador, web de l'emissor). Un «no» exigeix la URL del document on s'ha mirat. Si no s'ha pogut obrir cap document, el resultat és `no_determinat`, mai «no».
- **Segon senyal:** si algun document obert diu que el CEO va comprar l'empresa, en va prendre el control, en va liderar la compra o la va heretar, s'anota amb cita, tingui o no el 5 %.
- **Model:** el més ràpid dels aprovats (el de la fase 2 del lot 34). La pregunta és un fet concret, i la qualitat del cribratge no es dona per bona: es mesura a l'etapa 3.

### Etapa 2 · Avaluació completa dels candidats

- **Candidats:** tota parella amb «sí» a la pregunta de propietat o amb el segon senyal, i les `no_determinat`.
- **Qui:** el model de les fases 1 i 3 del lot 34, amb esforç alt.
- **Què fa:** busca la cita de cada condició (E1 a E4 i D37) i omple la graella de la secció 4. No decideix l'etiqueta.
- **Els casos ja aprovats** (LVMH, CTS Eventim, ACS, Stadler, Moncler) i els hereus ja decidits (Bolloré, OCI) es tornen a passar per la mateixa graella, sense tracte especial.

### Etapa 3 · Validació del cribratge

El cribratge es valida amb dues mesures, fixades per endavant:

1. **Controls positius.** Les parelles que ja són fundador-CEO o FT a la base són a la població de l'etapa 1 sense marcar. Es mira quantes de les que tenen el 5 % o més (segons les cites ja registrades o l'etapa 2) ha detectat el cribratge.
2. **Mostra de negatius.** 100 parelles a l'atzar (llavor 20261208) entre les que l'etapa 1 ha donat per «no» les torna a comprovar, a cegues, el model de l'etapa 2 amb el document de l'emissor.

**Regla de decisió:**

| Resultat | Què es fa |
|---|---|
| Cap control positiu perdut i cap negatiu equivocat entre 100 | El cribratge es dona per bo. Amb 0 de 100, la proporció de negatius equivocats és inferior al 3 % (95 %) |
| 1 negatiu equivocat | S'amplia la mostra de negatius a 200 |
| 2 o més negatius equivocats, o algun control positiu clar perdut | L'etapa 1 es repeteix sencera amb el model de l'etapa 2 |

## 4. Graella de l'etapa 2 (una fila per candidat)

Cada camp amb cita literal i URL, o buit si no s'ha trobat.

- **D37:** l'emissor l'anomena fundador? (si/no, cita)
- **E1:** com i quan va prendre el control (compra, MBO/LBO, OPA, herència, fundació); percentatge en prendre el control i percentatge l'any de la fila; és el primer accionista individual?
- **E2:** càrrec i des de quan.
- **E3:** frase que li atribueix la transformació; dada d'escala si n'hi ha.
- **E4:** relació amb la família que controlava l'empresa.
- **Nivell de control**, que no és un llindar sinó una dada:
  - `majoria`: més del 50 % en prendre el control (criteri d'Andres 2008);
  - `bloc_20`: 20 % o més dels vots i primer accionista (llindar de Sraer i Thesmar 2007 i de Faccio i Lang 2002);
  - `primer_accionista`: primer accionista individual amb menys del 20 % (criteri Q7 actual).

## 5. Què se'n fa, dels resultats

- **Cap etiqueta canvia en aquest lot.** Surt una taula de candidats amb la graella completa i una proposta per a cadascun.
- **Proposta segons el criteri vigent (Q7):** FT si compleix E1 a E4 amb qualsevol dels tres nivells de control.
- **Tres robusteses, calculades amb el nivell de control:** FT només amb `majoria`; FT amb `majoria` o `bloc_20`; i sense FT (la que ja existeix).
- **Decideix Jordi**, cas per cas, i els canvis s'apliquen en un lot de correcció.
- Si surten més de 10 casos nous, abans de decidir-los es porta a la directora la pregunta de quin nivell de control ha de ser l'especificació principal (`docs/informes/estat_i_full_de_ruta_20261208.pdf`, pas 1.1).

## 6. Subproducte: propietat del CEO

L'etapa 1 deixa, per a cada parella CEO-empresa, si el CEO té el 5 % o més, amb la font. És una variable de control per als articles (CEO amb participació significativa), independent del criteri d'FT.

## 7. Límits que ja se saben

- El cribratge mira la propietat durant el mandat al panell (2016-2025). Qui va prendre el control i després es va diluir per sota del 5 % només surt pel segon senyal.
- Les fonts de propietat no són homogènies entre països (llindars de notificació del 3 % o del 5 %; participacions dels consellers publicades o no).
- Els agents són models de la mateixa família. La validació de l'etapa 3 mesura el cribratge, però no substitueix la validació humana.

# Auditoria final a cegues (7/12/2026)

Auditoria independent d'una mostra estratificada de la base, aprovada per Jordi el 7/12/2026. L'han feta vuit auditors (agents amb el model `claude-fable-5-2`), sense veure l'etiqueta ni el raonament de la base.

## Resultat

| Què s'ha comparat | Resultat |
|---|---|
| CEO a 31/10 | Coincideix amb la base en **198 de 198** files |
| Etiqueta de fundador | Coincideix en **196 de 198** files |
| Cites que s'han pogut obrir | 1.496: **1.495 literals**, 1 amb una lletra diferent, cap que no hi sigui |
| Cites que no s'han pogut obrir | 224 de 1.720 (13 %), per bloqueig del web de l'emissor o del regulador |
| Prova completa amb les cites del registre, segons l'auditor | 181 de 198 |
| El document cobreix el 31/10 | 194 de 198 |
| Confiança de l'auditor | 145 alta, 51 mitjana, 2 baixa |

- **Les 2 etiquetes que no coincideixen** són files on la cita que justifica l'etiqueta no era al registre, i l'auditor, que només veu les cites, ha respost «indeterminat». Són BB Biotech 2016 (sense CEO) i Primary Health Properties 2022 (fundador-CEO). En tots dos casos l'auditor ha trobat la frase de l'emissor que dona la raó a la base, i el lot 31 l'ha registrada.
- **Les 17 proves incompletes** són del mateix tipus: una part de la prova no tenia cita, o la cita no s'ha pogut obrir. L'etiqueta se sosté en totes. El lot 31 les repara.
- **44 cites marcades** perquè no diuen el que haurien de dir: parlen d'una altra persona o d'una altra societat, o són fragments truncats. Cap fila depenia només d'aquestes cites. El lot 31 les revisa una per una.

## Per estrat

| Estrat | Població | Mostra | CEO igual | Etiqueta igual | Prova completa |
|---|---:|---:|---:|---:|---:|
| `ND` | 8 | 2 | 2 | 2 | 0 |
| `NA_sense_ceo` | 32 | 6 | 6 | 5 | 3 |
| `F_FT_o_transformador` | 56 | 8 | 8 | 8 | 8 |
| `F_D37_o_D10b` | 71 | 8 | 8 | 7 | 7 |
| `F_cita_fundador` | 255 | 20 | 20 | 20 | 18 |
| `F_altres` | 351 | 4 | 4 | 4 | 4 |
| `CEO_interval` | 53 | 8 | 8 | 8 | 7 |
| `CEO_R2_R3_president` | 111 | 8 | 8 | 8 | 6 |
| `co_CEO` | 84 | 8 | 8 | 8 | 8 |
| `P_conflicte_o_dubte_D1` | 162 | 8 | 8 | 8 | 8 |
| `P_prova_incompleta` | 35 | 4 | 4 | 4 | 3 |
| `P_depen_regla25` | 972 | 12 | 12 | 12 | 12 |
| `P_prova_c` | 120 | 10 | 10 | 10 | 10 |
| `P_prova_a` | 1.851 | 28 | 28 | 28 | 27 |
| `P_prova_b` | 2.150 | 28 | 28 | 28 | 27 |
| `P_prova_d` | 812 | 18 | 18 | 18 | 16 |
| `P_prova_e` | 653 | 18 | 18 | 18 | 17 |

Les poblacions dels estrats se solapen: una fila pot complir més d'una condició, i entra a la mostra pel primer estrat de la llista que la tria. `F_altres` és un estrat de reserva tret de tots els fundadors-CEO.

## Com s'ha fet

- **Mostra:** `mostra.py`, amb llavor fixa (20261207). 17 estrats i com a màxim una fila per empresa. En surten 198 files (`mostra.csv`): se'n volien 200, però les files indeterminades només són de dos ISIN (tots dos de Cellnex).
- **Paquets a cegues** (`paquets/`): per a cada fila, l'empresa, l'any i les cites vàlides del registre (identificador, tipus, cita, URL original i còpia de Wayback). No hi ha el CEO de la base, ni l'etiqueta, ni la regla, ni la marca de prova, ni les notes.
- **Instruccions** (`instruccions_auditors.md`): l'auditor pot llegir la metodologia, però no pot obrir `dades/`, `estat/`, `empreses/`, `lots/` ni el registre. Per a cada fila:
  1. obre cada document i diu si la cita hi és literalment;
  2. decideix qui era el CEO el 31/10 i si l'evidència cobreix aquesta data;
  3. decideix si és fundador (1, 0, ND o NA), amb quina prova, i si cada part de la prova té cita;
  4. fa una comprovació breu fora de les cites donades: un canvi de CEO a prop del 31/10, o una font que contradigui la classificació.
- **Veredictes:** `resultats/a01.csv` a `a08.csv`, tal com els van escriure els auditors.
- **Comparació:** `compara.py` escriu `comparacio.csv`, amb una fila per fila auditada: base, auditor, cites i raonament de l'auditor.

## Límits

- **Mateixa família de models.** Els auditors són models d'Anthropic, com bona part de l'evidència. No és una verificació amb un model d'un altre proveïdor. Els paquets de `paquets/` serveixen per repetir-la amb un altre model.
- **L'auditor veu les cites de la base.** Això el pot condicionar. La comprovació independent de cada fila ho compensa en part, però és breu.
- **Mida de la mostra.** Zero errors d'etiqueta en 198 files és compatible amb una taxa d'error real de fins a l'1,5 % aproximadament (regla del tres, sense ponderar per estrat). Als estrats petits, la incertesa és més gran.
- **Cites no obertes.** El 13 % de les cites no s'han pogut obrir des de l'entorn dels auditors, que tampoc no arriba a web.archive.org. Aquestes cites les ha de confirmar el flux de Wayback.

## Què en surt

- **Lot 31** (`../lot31_README.md`): repara l'evidència de les 47 files marcades.
- **Decisions per a Jordi** (detall al lot 31): Cellnex 2016-2022 (les vuit files indeterminades de la base) i INWIT 2023-2025 (regla del CEO).

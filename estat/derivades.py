#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recalcula les columnes derivades de la base a partir dels camps primaris (Claude, 8/12/2026).

No toca `dades/`. Escriu `estat/derivades.csv` (isin, any i una columna per a cada columna derivada, amb el
valor recalculat) i `estat/DERIVADES.md` (per columna, les files que difereixen del que hi ha avui a `dades/`,
per transició). Amb `--comprova` no escriu res i surt amb 1 si algun valor recalculat difereix de `dades/`.
No fa cap petició de xarxa i només usa la biblioteca estàndard.

La regla de cada columna, amb la font, és a `docs/COLUMNES_DERIVADES.md`. Resum:

- Mostres: `a_mostra_principal` (J14: fora_panel=0, FounderCEO 0/1, sense dret_temporal);
  `a_mostra_nomes_verificats` (a més, verificacio_documental=verificat); `a_mostra_nomes_certificades`
  (a més, sim_estat_certificacio=certificada). `n_ceos`: nombre de noms a `ceos`.
- Camps de motiu: `motiu_nd`, `detall_motiu_nd`, `motiu_nd_article` i `tancament_nd` buits si la fila no és
  ND; `motiu_na` buit si la fila no és NA (precedent CO1-002; C4 de estat/estat_files.py).
- Robusteses `founderceo_rob_*`: copien FounderCEO llevat de les files que tenen el tret que tracten.
  Tret, per columna: na_com_0 (NA→0), nd_com_0 (ND→0), na_i_nd_com_0 (NA i ND→0), nd_com_1 (ND→1),
  fundacio_corporativa_com_0 (F amb la marca fundacio_corporativa→0), spinoff_com_0 (F amb spinoff=1→0),
  fundador_escissio_com_0 (F amb fundador_escissio=1→0), r2b_com_na (R2b a regles o marca r2b→NA),
  sense_origen_intern (F amb la marca origen_intern→ND), sense_ft (F amb FT a regles→0, Q7),
  ft_nomes_ab (F amb FT sense fonts A/B→el valor sense FT), cita_contemporania (F amb
  d37_cita_contemporania=no→0, D37a), pre_d37 (F per D37→la classificació anterior a la D37),
  sense_fundador_transformador i la còpia sense_fundador_transformador (fundador_transformador=1→pre_d37,
  fórmula v8 r1), r3_president_exec_com_1 (president executiu fundador només per R3→1),
  sense_r3 (CEO per R3 amb el càrrec vacant→NA), c_com_nd (P només per la prova c→ND),
  sense_decisions_doctorat (FounderCEO_v75r2 a les files on encara mana una decisió de Doctorat de la
  llista de la v8 r1).

Tres regles necessiten un fet que no surt de cap altre camp. Des del lot de correcció 14 (9/12/2026) el fet és
una marca de la base: `ceo_r3`, `r3_president_fundador` i `pre_d37_1`, `pre_d37_0` o `pre_d37_nd`. No queda
cap cel·la amb decisió pendent (DECISIO_PENDENT és buit).

  python3 estat/derivades.py              # escriu estat/derivades.csv i estat/DERIVADES.md
  python3 estat/derivades.py --comprova   # surt amb 1 si algun valor recalculat difereix de dades/
"""
from __future__ import annotations

import argparse
import collections
import csv
import glob
import io
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "dades" / "base_isin_any_v8r3.csv"
SORTIDA = ROOT / "estat" / "derivades.csv"
INFORME = ROOT / "estat" / "DERIVADES.md"

ND, NA = "no_determinat", "NA_sense_ceo"


def anys(isin: str, *ys: int) -> set[tuple[str, str]]:
    return {(isin, str(y)) for y in ys}


# Fets que no surten de cap altre camp primari: es llegeixen de marques (decisions de Jordi del 9/12/2026,
# lot de correcció 14):
#   r3_president_fundador   president executiu fundador que només seria CEO per R3 (Richemont 2017, Luxottica)
#   ceo_r3                  el CEO de la fila ho és per R3, amb el càrrec vacant
#   pre_d37_1 / _0 / _nd    classificació de la fila amb el criteri anterior a la D37
#   ft_sense_font_ab        fundador transformador sense fonts A/B (cap fila: la Q7 ja les exigeix)
PRE_D37 = {"pre_d37_1": "1", "pre_d37_0": "0", "pre_d37_nd": "no_determinat"}

# founderceo_rob_sense_decisions_doctorat: decisions de Doctorat que es reverteixen (fórmula v8 r1,
# docs/REGISTRE_CANVIS.md §4). La fila en deixa de dependre si un lot de correcció posterior n'ha canviat
# l'etiqueta (correcció 2, regla de la columna: «si la fila ja no depèn de cap decisió de Doctorat, còpia»).
DECISIONS_DOCTORAT = {"C0220", "C0241", "3_steinhoff", "4_mediclinic", "5_swedbank_b", "5_swedbank_e", "6_unicaja"}

# Cel·les amb una decisió pendent: conserven el valor de dades/ (docs/COLUMNES_DERIVADES.md, «Decisions»).
# Les decisions 1, 2 i 3 es van tancar el 9/12/2026 (lot de correcció 14): no en queda cap.
DASSAULT = anys("FR0000130650", *range(2016, 2021)) | anys("FR0014003TT8", 2021, 2022, 2023)
DECISIO_PENDENT: dict[str, set] = {}

COLS = [
    "a_mostra_principal", "a_mostra_nomes_verificats", "a_mostra_nomes_certificades", "n_ceos",
    "motiu_nd", "detall_motiu_nd", "motiu_nd_article", "tancament_nd", "motiu_na",
    "founderceo_rob_na_com_0", "founderceo_rob_nd_com_0", "founderceo_rob_na_i_nd_com_0",
    "founderceo_rob_nd_com_1", "founderceo_rob_fundacio_corporativa_com_0",
    "founderceo_rob_r3_president_exec_com_1", "founderceo_rob_sense_ft", "founderceo_rob_ft_nomes_ab",
    "founderceo_rob_spinoff_com_0", "founderceo_rob_r2b_com_na", "founderceo_rob_pre_d37",
    "founderceo_rob_sense_origen_intern", "founderceo_rob_sense_r3", "founderceo_rob_cita_contemporania",
    "founderceo_rob_sense_fundador_transformador", "sense_fundador_transformador",
    "founderceo_rob_fundador_escissio_com_0", "founderceo_rob_c_com_nd",
    "founderceo_rob_sense_decisions_doctorat",
]

REGLA = {
    "a_mostra_principal": "1 si fora_panel=0, FounderCEO és 0 o 1 i dret_temporal≠1 (J14, D31, D34)",
    "a_mostra_nomes_verificats": "1 si a_mostra_principal=1 i verificacio_documental=verificat",
    "a_mostra_nomes_certificades": "1 si a_mostra_principal=1 i sim_estat_certificacio=certificada",
    "n_ceos": "nombre de noms de `ceos` (separats per |)",
    "motiu_nd": "buit si FounderCEO no és no_determinat (precedent CO1-002)",
    "detall_motiu_nd": "buit si FounderCEO no és no_determinat (precedent CO1-002)",
    "motiu_nd_article": "buit si FounderCEO no és no_determinat (precedent CO1-002)",
    "tancament_nd": "buit si FounderCEO no és no_determinat (precedent CO1-002)",
    "motiu_na": "buit si FounderCEO no és NA_sense_ceo (C4 de estat/estat_files.py)",
    "founderceo_rob_na_com_0": "NA_sense_ceo → 0; la resta copia FounderCEO",
    "founderceo_rob_nd_com_0": "no_determinat → 0; la resta copia FounderCEO",
    "founderceo_rob_na_i_nd_com_0": "NA_sense_ceo i no_determinat → 0; la resta copia FounderCEO",
    "founderceo_rob_nd_com_1": "no_determinat → 1; la resta copia FounderCEO",
    "founderceo_rob_fundacio_corporativa_com_0": "F amb la marca fundacio_corporativa → 0; la resta copia FounderCEO",
    "founderceo_rob_r3_president_exec_com_1": "marca r3_president_fundador (president executiu fundador que només seria CEO per R3) → 1; la resta copia FounderCEO",
    "founderceo_rob_sense_ft": "F amb FT a `regles` (l'1 ve de l'FT) → 0 (Q7); la resta copia FounderCEO",
    "founderceo_rob_ft_nomes_ab": "F amb FT a `regles` i la marca ft_sense_font_ab → el valor sense FT; la resta copia FounderCEO (cap fila té la marca: la Q7 ja exigeix fonts A/B)",
    "founderceo_rob_spinoff_com_0": "F amb spinoff=1 → 0; la resta copia FounderCEO",
    "founderceo_rob_r2b_com_na": "R2b (a `regles` o marca r2b) → NA_sense_ceo; la resta copia FounderCEO",
    "founderceo_rob_pre_d37": "F per D37 → la classificació amb el criteri anterior, de la marca pre_d37_1, pre_d37_0 o pre_d37_nd; la resta copia FounderCEO",
    "founderceo_rob_sense_origen_intern": "F amb la marca origen_intern → no_determinat; la resta copia FounderCEO",
    "founderceo_rob_sense_r3": "marca ceo_r3 (CEO per R3 amb el càrrec vacant) → NA_sense_ceo; la resta copia FounderCEO",
    "founderceo_rob_cita_contemporania": "F amb d37_cita_contemporania=no → 0 (D37a, regla 27); la resta copia FounderCEO",
    "founderceo_rob_sense_fundador_transformador": "fundador_transformador=1 → founderceo_rob_pre_d37; la resta copia FounderCEO (v8 r1)",
    "sense_fundador_transformador": "còpia de founderceo_rob_sense_fundador_transformador",
    "founderceo_rob_fundador_escissio_com_0": "F amb fundador_escissio=1 → 0; la resta copia FounderCEO",
    "founderceo_rob_c_com_nd": "P amb `regles` = c_AAF64_reserva sola → no_determinat; la resta copia FounderCEO",
    "founderceo_rob_sense_decisions_doctorat": "FounderCEO_v75r2 si la fila porta una decisió de Doctorat de la llista v8 r1 i cap lot de correcció no n'ha canviat l'etiqueta; la resta copia FounderCEO",
}

C2 = "lots/correccio2_README.md («Regla de cada columna derivada»)"
MET = "docs/METODOLOGIA_3_Articles_v0.10.10.md"
FONT = {
    "a_mostra_principal": "docs/DICCIONARI_CAMPS.md (columna 6, J14); " + C2,
    "a_mostra_nomes_verificats": C2,
    "a_mostra_nomes_certificades": "docs/DICCIONARI_CAMPS.md (columna 134); " + C2,
    "n_ceos": "docs/DICCIONARI_CAMPS.md (columna 22)",
    "motiu_nd": C2 + "; precedent CO1-002",
    "detall_motiu_nd": C2 + "; precedent CO1-002",
    "motiu_nd_article": C2 + "; precedent CO1-002",
    "tancament_nd": C2 + "; precedent CO1-002",
    "motiu_na": "estat/estat_files.py (C4: motiu_na a NA)",
    "founderceo_rob_na_com_0": MET + " («Robustesa»: sense CEO codificats com a 0); " + C2,
    "founderceo_rob_nd_com_0": MET + " («Robustesa»: no determinat = 0); " + C2,
    "founderceo_rob_na_i_nd_com_0": MET + " («Robustesa»); " + C2,
    "founderceo_rob_nd_com_1": MET + " («Robustesa», v0.10: límits no_determinat = 1); " + C2,
    "founderceo_rob_fundacio_corporativa_com_0": MET + " (Cook/Harbour, fundacio_corporativa amb robustesa a 0); " + C2,
    "founderceo_rob_r3_president_exec_com_1": "docs/REGISTRE_CANVIS.md §4 (v8 r1); CLAUDE.md, regla 27 (Richemont 2017) i Q10 (Luxottica)",
    "founderceo_rob_sense_ft": "CLAUDE.md, decisions del 24/11/2026 (vespre), Q7; " + MET + " (P5)",
    "founderceo_rob_ft_nomes_ab": C2 + "; lots/correccio6_README.md",
    "founderceo_rob_spinoff_com_0": MET + " («Robustesa»: spin-offs a 0); " + C2,
    "founderceo_rob_r2b_com_na": MET + " (D35/R2b); " + C2,
    "founderceo_rob_pre_d37": MET + " (D37: robustesa amb el criteri antic); " + C2,
    "founderceo_rob_sense_origen_intern": MET + " (regla 5 i robusteses noves: origen intern a no_determinat); " + C2,
    "founderceo_rob_sense_r3": MET + " (v0.10: sense R3 a NA); " + C2,
    "founderceo_rob_cita_contemporania": MET + " (D37a); CLAUDE.md, regla 27 (B&M); " + C2,
    "founderceo_rob_sense_fundador_transformador": "docs/REGISTRE_CANVIS.md §4 (fórmula v8 r1)",
    "sense_fundador_transformador": "docs/DICCIONARI_CAMPS.md (columna 79); docs/REGISTRE_CANVIS.md §4",
    "founderceo_rob_fundador_escissio_com_0": MET + " (v0.10: fundador_escissio a 0); " + C2,
    "founderceo_rob_c_com_nd": MET + " (P8 de la v7.5: prova c com a no determinat); " + C2,
    "founderceo_rob_sense_decisions_doctorat": "docs/REGISTRE_CANVIS.md §4 (v8 r1); " + C2,
}


def llegeix_base() -> tuple[list[str], list[dict]]:
    raw = BASE.read_bytes().decode("utf-8")
    rd = csv.DictReader(io.StringIO(raw, newline=""))
    return list(rd.fieldnames or []), list(rd)


def canvis_etiqueta_lots() -> dict[tuple[str, str], list[str]]:
    """Files amb FounderCEO canviat en algun lot de correcció (lots/correccio*_canvis.csv)."""
    out: dict[tuple[str, str], list[str]] = collections.defaultdict(list)
    for p in sorted(glob.glob(str(ROOT / "lots" / "correccio*_canvis.csv"))):
        with open(p, encoding="utf-8", newline="") as fh:
            for c in csv.DictReader(fh):
                if c.get("camp") == "FounderCEO":
                    out[(c["isin"], c["any"])].append(
                        f"{Path(p).name} ({c['valor_actual']}→{c['valor_proposat']})")
    return out


def conjunt(text: str) -> set[str]:
    return {x.strip() for x in (text or "").replace("|", ";").split(";") if x.strip()}


def recalcula(r: dict, lots_fc: dict) -> dict[str, str]:
    """Valor de cada columna derivada amb la regla recomanada (sense aplicar les decisions pendents)."""
    fc = r["FounderCEO"]
    k = (r["isin"], r["any"])
    m = conjunt(r.get("marques", ""))
    rg = conjunt(r.get("regles", ""))
    v: dict[str, str] = {}

    v["a_mostra_principal"] = "1" if (r["fora_panel"] == "0" and fc in ("0", "1") and r["dret_temporal"] != "1") else "0"
    v["a_mostra_nomes_verificats"] = "1" if (v["a_mostra_principal"] == "1" and r["verificacio_documental"] == "verificat") else "0"
    v["a_mostra_nomes_certificades"] = "1" if (v["a_mostra_principal"] == "1" and r["sim_estat_certificacio"] == "certificada") else "0"
    v["n_ceos"] = str(len([c for c in (r.get("ceos") or "").split("|") if c.strip()]))
    for c in ("motiu_nd", "detall_motiu_nd", "motiu_nd_article", "tancament_nd"):
        v[c] = r[c] if fc == ND else ""
    v["motiu_na"] = r["motiu_na"] if fc == NA else ""

    def si(cond: bool, valor: str) -> str:
        return valor if cond else fc

    f = fc == "1"
    es_ft = f and "FT" in rg
    v["founderceo_rob_na_com_0"] = si(fc == NA, "0")
    v["founderceo_rob_nd_com_0"] = si(fc == ND, "0")
    v["founderceo_rob_na_i_nd_com_0"] = si(fc in (NA, ND), "0")
    v["founderceo_rob_nd_com_1"] = si(fc == ND, "1")
    v["founderceo_rob_fundacio_corporativa_com_0"] = si(f and "fundacio_corporativa" in m, "0")
    v["founderceo_rob_r3_president_exec_com_1"] = si("r3_president_fundador" in m, "1")
    v["founderceo_rob_sense_ft"] = si(es_ft, "0")
    v["founderceo_rob_ft_nomes_ab"] = si(es_ft and "ft_sense_font_ab" in m, v["founderceo_rob_sense_ft"])
    v["founderceo_rob_spinoff_com_0"] = si(f and r["spinoff"] == "1", "0")
    v["founderceo_rob_r2b_com_na"] = si("R2b" in rg or "r2b" in m, NA)
    # La classificació anterior a la D37 es llegeix de la marca pre_d37_* (decisió 4); sense marca, el valor de dades/
    pre = next((PRE_D37[x] for x in PRE_D37 if x in m), r["founderceo_rob_pre_d37"])
    v["founderceo_rob_pre_d37"] = si(f and "D37" in rg, pre)
    v["founderceo_rob_sense_origen_intern"] = si(f and "origen_intern" in m, ND)
    v["founderceo_rob_sense_r3"] = si("ceo_r3" in m, NA)
    v["founderceo_rob_cita_contemporania"] = si(f and r["d37_cita_contemporania"] == "no", "0")
    v["founderceo_rob_sense_fundador_transformador"] = si(r["fundador_transformador"] == "1", v["founderceo_rob_pre_d37"])
    v["sense_fundador_transformador"] = v["founderceo_rob_sense_fundador_transformador"]
    v["founderceo_rob_fundador_escissio_com_0"] = si(f and r["fundador_escissio"] == "1", "0")
    v["founderceo_rob_c_com_nd"] = si(fc == "0" and rg == {"c_AAF64_reserva"}, ND)
    codi = (r.get("sim_decisio_doctorat") or "").split(":")[-1]
    v["founderceo_rob_sense_decisions_doctorat"] = si(codi in DECISIONS_DOCTORAT and k not in lots_fc,
                                                      r["FounderCEO_v75r2"])
    return v


def origen_fila(r: dict, lots_fc: dict) -> str:
    """Per què la fila té una columna derivada desfasada: canvi d'etiqueta documentat o coherència de regla."""
    k = (r["isin"], r["any"])
    if k in lots_fc:
        return "etiqueta canviada a " + "; ".join(lots_fc[k])
    if r.get("sim_canvi") == "1":
        return (f"etiqueta canviada a la v8 i als lots de Doctorat, ND-1 i PR #6 ({r.get('sim_canvi_de')}→"
                f"{r.get('sim_canvi_a')}, decisió {r.get('sim_decisio_doctorat')}), sense recalcular la columna")
    return ""


def calcula() -> tuple[list[dict], list[dict], list[dict], int]:
    cap, base = llegeix_base()
    falten = [c for c in COLS if c not in cap]
    if falten:
        raise SystemExit(f"Columnes que no són a la base: {falten}")
    lots_fc = canvis_etiqueta_lots()
    out, difs, pendents = [], [], []
    n_manual = 0
    for r in base:
        k = (r["isin"], r["any"])
        rec = recalcula(r, lots_fc)
        n_manual += (r["FounderCEO"] == "1" and "D37" in conjunt(r.get("regles", ""))
                     and not conjunt(r.get("marques", "")) & set(PRE_D37))
        fila = {"isin": r["isin"], "any": r["any"]}
        for c in COLS:
            val = rec[c]
            if k in DECISIO_PENDENT.get(c, set()):
                if val != r[c]:
                    pendents.append({"isin": r["isin"], "any": r["any"], "nom": r["nom_panell"], "camp": c,
                                     "actual": r[c], "recomanat": val})
                val = r[c]
            fila[c] = val
            if val != r[c]:
                difs.append({"isin": r["isin"], "any": r["any"], "nom": r["nom_panell"], "camp": c,
                             "actual": r[c], "nou": val, "origen": origen_fila(r, lots_fc)})
        out.append(fila)
    return out, difs, pendents, n_manual


def escriu_csv(out: list[dict]) -> None:
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=["isin", "any"] + COLS, lineterminator="\r\n")
    w.writeheader()
    w.writerows(out)
    SORTIDA.write_bytes(buf.getvalue().encode("utf-8"))


def informe(out: list[dict], difs: list[dict], pendents: list[dict], n_manual: int) -> str:
    L = ["# Columnes derivades recalculades", "",
         "Generat per `estat/derivades.py` a partir dels camps primaris de `dades/base_isin_any_v8r3.csv`. "
         "No toca `dades/`. Regles i fonts: `docs/COLUMNES_DERIVADES.md`. Valors recalculats: `estat/derivades.csv`.", "",
         f"Cel·les que difereixen de `dades/`: **{len(difs)}** a {len({(d['isin'], d['any']) for d in difs})} files. "
         f"Cel·les amb una decisió pendent (conserven el valor de `dades/`): {len(pendents)}.", "",
         "## Diferències per columna", "",
         "| Columna | Regla | Cel·les que canvien | Transicions |", "|---|---|---:|---|"]
    per = collections.defaultdict(collections.Counter)
    for d in difs:
        per[d["camp"]][f"{d['actual'] or '(buit)'}→{d['nou'] or '(buit)'}"] += 1
    for c in COLS:
        t = ", ".join(f"`{k}`: {n}" for k, n in sorted(per[c].items(), key=lambda x: -x[1])) or "—"
        L.append(f"| `{c}` | {REGLA[c]} | {sum(per[c].values())} | {t} |")
    sense = [d for d in difs if not d["origen"]]
    L += ["", "## Per què difereixen", "",
          f"- Files on l'etiqueta va canviar sense recalcular la columna (lots de correcció o canvis de la v8): "
          f"{len(difs) - len(sense)} cel·les.",
          f"- Diferències sense canvi d'etiqueta (coherència de la regla): {len(sense)} cel·les."]
    if sense:
        L += ["", "| ISIN | Any | Empresa | Columna | Ara | Recalculat |", "|---|---|---|---|---|---|"]
        for d in sense:
            L.append(f"| `{d['isin']}` | {d['any']} | {d['nom'][:30]} | `{d['camp']}` | {d['actual'] or '(buit)'} | {d['nou'] or '(buit)'} |")
    L += ["", "## Decisions pendents", "",
          "Cel·les que conserven el valor de `dades/` fins que Jordi decideixi. Valor amb la regla recomanada:", ""]
    if pendents:
        L += ["| ISIN | Any | Empresa | Columna | Ara | Amb la regla recomanada |", "|---|---|---|---|---|---|"]
        for p in pendents:
            L.append(f"| `{p['isin']}` | {p['any']} | {p['nom'][:30]} | `{p['camp']}` | {p['actual']} | {p['recomanat']} |")
    else:
        L.append("Cap.")
    L += ["", "## Entrades manuals", "",
          f"- Files F per D37 sense la marca `pre_d37_*` (el valor de `founderceo_rob_pre_d37` es pren de `dades/`): "
          f"{n_manual}.",
          "- Les llistes que l'script portava (CEO per R3, president executiu fundador per R3 i classificació "
          "anterior a la D37) són ara marques de la base: `ceo_r3`, `r3_president_fundador` i `pre_d37_1`, "
          "`pre_d37_0` o `pre_d37_nd` (lot de correcció 14)."]
    return "\n".join(L) + "\n"


def escriu_canvis(path: Path, difs: list[dict], prefix: str, aprovacio: str) -> None:
    """Una línia per cel·la de dades/ que canvia, en el format de estat/aplica_canvis.py."""
    cap = ["id_canvi", "isin", "any", "nom", "camp", "valor_actual", "valor_proposat", "motiu", "font_decisio", "aprovacio"]
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=cap, lineterminator="\r\n")
    w.writeheader()
    ordre = {c: i for i, c in enumerate(COLS)}
    for i, d in enumerate(sorted(difs, key=lambda d: (d["isin"], d["any"], ordre[d["camp"]])), start=1):
        per_que = d["origen"] or "sense canvi d'etiqueta: la columna no seguia la regla"
        w.writerow({"id_canvi": f"{prefix}-{i:03d}", "isin": d["isin"], "any": d["any"], "nom": d["nom"],
                    "camp": d["camp"], "valor_actual": d["actual"], "valor_proposat": d["nou"],
                    "motiu": f"Columna derivada recalculada per estat/derivades.py. Regla: {REGLA[d['camp']]}. Per què: {per_que}",
                    "font_decisio": f"docs/COLUMNES_DERIVADES.md; {FONT[d['camp']]}",
                    "aprovacio": aprovacio})
    path.write_bytes(buf.getvalue().encode("utf-8"))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--comprova", action="store_true", help="surt amb 1 si algun valor recalculat difereix de dades/")
    ap.add_argument("--canvis", help="escriu també un fitxer de canvis per a estat/aplica_canvis.py (p. ex. lots/correccio12_canvis.csv)")
    ap.add_argument("--prefix", default="CO12", help="prefix dels id_canvi del fitxer de canvis")
    ap.add_argument("--aprovacio", default="Pendent de l'OK de Jordi (lot de correcció 12, lots/correccio12_README.md)",
                    help="text de la columna aprovacio del fitxer de canvis")
    args = ap.parse_args()
    out, difs, pendents, n_manual = calcula()
    if args.comprova:
        if difs:
            per = collections.Counter(d["camp"] for d in difs)
            print(f"ERROR: {len(difs)} cel·les de columnes derivades no coincideixen amb la regla: {dict(per)}")
            return 1
        print(f"OK: les {len(COLS)} columnes derivades coincideixen amb la regla ({len(out)} files; "
              f"{len(pendents)} cel·les amb decisió pendent).")
        return 0
    escriu_csv(out)
    if args.canvis:
        escriu_canvis(ROOT / args.canvis, difs, args.prefix, args.aprovacio)
    INFORME.write_text(informe(out, difs, pendents, n_manual), encoding="utf-8")
    print(f"Escrit {SORTIDA.relative_to(ROOT)} ({len(out)} files) i {INFORME.relative_to(ROOT)}: "
          f"{len(difs)} cel·les difereixen de dades/, {len(pendents)} amb decisió pendent.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

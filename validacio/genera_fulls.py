#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Fulls per a la validació humana de la base (pas 2.2 i 2.4 del full de ruta).

Unitat: per als fundadors-CEO, el bloc (ISIN, CEO o CEO de la fila) amb tots els seus anys; per a les files
sense CEO, l'empresa; per als no fundadors, la parella CEO-empresa.

  - Full de Jordi (`full_jordi.xlsx`): tots els blocs de fundador-CEO, totes les empreses amb files sense CEO i
    una mostra aleatòria de parelles de no fundador, estratificada per la prova que tanca la fila. Porta
    l'etiqueta, la prova i les cites, amb els enllaços. La mostra és niuada: les files amb «mínima = sí» són la
    versió curta; totes juntes, la completa.
  - Full a cegues (`full_cegues.xlsx`): una submostra dels mateixos blocs i parelles, sense etiqueta, prova ni
    cites. Només l'empresa, la persona, un any i un document on comprovar qui era el CEO.

La mostra surt d'una llavor fixa i queda desada a `mostra.csv`. Només llegeix fitxers locals. Si els fulls ja
existeixen no els torna a escriure (hi pot haver respostes): cal `--sobreescriu`.

  python3 validacio/genera_fulls.py [--sobreescriu]
"""
from __future__ import annotations

import collections
import csv
import random
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation

ROOT = Path(__file__).resolve().parent.parent
LLAVOR = 20261209
N_P, N_P_MIN = 150, 60          # parelles de no fundador: completa i mínima
N_CEG_F, N_CEG_P = 25, 25        # full a cegues: completa
N_CEG_F_MIN, N_CEG_P_MIN = 15, 15
WEB = "https://jmasoribas-max.github.io/base-fundadors-ceo-stoxx600/empreses/{}.html"


def llegeix(p: str) -> list[dict]:
    with (ROOT / p).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def anys_txt(anys: list[str]) -> str:
    ys = sorted(int(a) for a in anys)
    trams, i = [], 0
    while i < len(ys):
        j = i
        while j + 1 < len(ys) and ys[j + 1] == ys[j] + 1:
            j += 1
        trams.append(str(ys[i]) if i == j else f"{ys[i]}-{ys[j]}")
        i = j + 1
    return ", ".join(trams)


def main() -> int:
    import sys
    if (ROOT / "validacio" / "full_jordi.xlsx").exists() and "--sobreescriu" not in sys.argv:
        print("Els fulls ja existeixen i poden tenir respostes. Per tornar-los a generar: --sobreescriu.")
        return 1
    est = llegeix("estat/estat_files.csv")
    base = {(r["isin"], r["any"]): r for r in llegeix("dades/base_isin_any_v8r3.csv")}
    reg = {r["id_document_o_font"]: r for r in llegeix("docs/REGISTRE_CANVIS.csv")}
    rnd = random.Random(LLAVOR)

    def cites(ids: str, n: int = 3) -> list[dict]:
        out = [reg[i] for i in ids.split(";") if i in reg]
        out.sort(key=lambda e: (e.get("cita_verificada_a_captura") not in ("si", "si_flexible"),))
        return out[:n]

    def text_cites(es: list[dict]) -> tuple[str, str]:
        t = "\n\n".join(f"«{(e['cita_literal'] or '').strip()}»" for e in es)
        u = "\n".join((e.get("url_wayback") or e.get("url_font") or "").strip() for e in es)
        return t, u

    F = [e for e in est if e["FounderCEO"] == "1"]
    NA = [e for e in est if e["FounderCEO"].startswith("NA")]
    P = [e for e in est if e["FounderCEO"] == "0"]

    unitats = []
    blocs = collections.defaultdict(list)
    for e in F:
        blocs[(e["isin"], e["ceos"])].append(e)
    for (isin, ceos), fs in sorted(blocs.items()):
        unitats.append({"estrat": "Fundador-CEO", "isin": isin, "ceo": ceos.replace("|", " | "), "files": fs,
                        "fila": min(fs, key=lambda x: x["any"])})
    emp_na = collections.defaultdict(list)
    for e in NA:
        emp_na[e["isin"]].append(e)
    for isin, fs in sorted(emp_na.items()):
        unitats.append({"estrat": "Sense CEO", "isin": isin, "ceo": "(cap CEO individual el 31/10)", "files": fs,
                        "fila": min(fs, key=lambda x: x["any"])})
    persones_f = {(e["isin"], c.strip()) for e in F for c in e["ceos"].split("|")}
    parelles = collections.defaultdict(list)
    for e in P:
        for c in e["ceos"].split("|"):
            if c.strip() and (e["isin"], c.strip()) not in persones_f:
                parelles[(e["isin"], c.strip())].append(e)
    # Mostra de no fundadors, proporcional a la prova que tanca la primera fila de la parella
    per_prova = collections.defaultdict(list)
    for k, fs in sorted(parelles.items()):
        prova = fs[0]["c2_fundador"].split("|")[0].replace("ok_prova_", "")
        per_prova["c o incompleta" if prova in ("c", "prova_incompleta") else prova].append(k)
    tria = []
    total = sum(len(v) for v in per_prova.values())
    for prova, ks in sorted(per_prova.items()):
        n = max(3, round(N_P * len(ks) / total))
        tria += [(prova, k) for k in rnd.sample(ks, min(n, len(ks)))]
    rnd.shuffle(tria)
    tria = tria[:N_P]
    for i, (prova, k) in enumerate(tria):
        fs = parelles[k]
        unitats.append({"estrat": "No fundador", "isin": k[0], "ceo": k[1], "files": fs, "fila": rnd.choice(fs),
                        "prova_estrat": prova, "minima": i < N_P_MIN})

    # Full a cegues: submostra dels blocs F i de les parelles P
    idx_f = [i for i, u in enumerate(unitats) if u["estrat"] == "Fundador-CEO"]
    idx_p = [i for i, u in enumerate(unitats) if u["estrat"] == "No fundador"]
    ceg_f = rnd.sample(idx_f, N_CEG_F)
    ceg_p = rnd.sample(idx_p, N_CEG_P)
    cegues = [(i, j < N_CEG_F_MIN) for j, i in enumerate(ceg_f)] + [(i, j < N_CEG_P_MIN) for j, i in enumerate(ceg_p)]
    rnd.shuffle(cegues)

    cap = Font(bold=True, color="FFFFFF")
    fons = PatternFill("solid", fgColor="1F4E79")
    groc = PatternFill("solid", fgColor="FFF7D6")
    wrap = Alignment(wrap_text=True, vertical="top")

    def full(ws, capcalera, amples, files, cols_resposta):
        ws.append(capcalera)
        for c in range(1, len(capcalera) + 1):
            x = ws.cell(row=1, column=c)
            x.font, x.fill, x.alignment = cap, fons, Alignment(wrap_text=True, vertical="center")
            ws.column_dimensions[get_column_letter(c)].width = amples[c - 1]
        for f in files:
            ws.append(f)
        for row in ws.iter_rows(min_row=2):
            for x in row:
                x.alignment = wrap
                if x.column in cols_resposta:
                    x.fill = groc
        ws.freeze_panes = "E2"
        ws.auto_filter.ref = ws.dimensions

    # ---- Full de Jordi
    wb = Workbook()
    ws = wb.active
    ws.title = "Validació"
    capc = ["Núm.", "Estrat", "Versió mínima", "Empresa", "ISIN", "CEO", "Anys", "Etiqueta de la base", "Regla o prova",
            "Marques", "Any que es revisa", "Cita del CEO", "Enllaç de la cita del CEO", "Cites de fundador o de la prova",
            "Enllaços de la prova", "Fitxa al dashboard", "El CEO és correcte? (sí / no / dubte)",
            "L'etiqueta és correcta? (sí / no / dubte)", "Comentari"]
    amples = [6, 13, 9, 30, 15, 26, 13, 14, 14, 22, 9, 60, 38, 70, 38, 30, 14, 14, 40]
    files, mostra = [], []
    for n, u in enumerate(unitats, 1):
        f = u["fila"]
        b = base[(f["isin"], f["any"])]
        c_ceo = cites(f["c1_ids"], 1)
        t_ceo, u_ceo = text_cites(c_ceo)
        t_fun, u_fun = text_cites(cites(f["c2_ids"], 3))
        etiqueta = {"Fundador-CEO": "1 (fundador-CEO)", "No fundador": "0 (no fundador)", "Sense CEO": "NA (sense CEO)"}[u["estrat"]]
        prova = f["c2_fundador"].replace("ok_prova_", "prova ").replace("ok_registre", "cita de fundador").replace("rsc_documentat", "R-SC documentat")
        minima = "sí" if u["estrat"] != "No fundador" or u.get("minima") else "no"
        files.append([n, u["estrat"], minima, f["nom"], u["isin"], u["ceo"], anys_txt([x["any"] for x in u["files"]]), etiqueta,
                      (b.get("regles") or "") + (" · " + prova if prova else ""), (b.get("marques") or "").replace(";", "; "),
                      int(f["any"]), t_ceo, u_ceo, t_fun, u_fun, WEB.format(u["isin"]), "", "", ""])
        mostra.append({"num": n, "estrat": u["estrat"], "versio_minima": minima, "isin": u["isin"], "ceo": u["ceo"],
                       "anys": anys_txt([x["any"] for x in u["files"]]), "any_revisat": f["any"],
                       "prova_estrat": u.get("prova_estrat", ""), "a_cegues": ""})
    full(ws, capc, amples, files, {17, 18, 19})
    dv = DataValidation(type="list", formula1='"sí,no,dubte"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"Q2:R{len(files) + 1}")
    wi = wb.create_sheet("Com es fa")
    for linia in [
        "Què s'ha de fer a cada fila",
        "1. Obre l'enllaç de la cita del CEO i comprova que el document diu que aquesta persona era el primer executiu l'any que es revisa (a 31/10).",
        "2. Obre els enllaços de la prova i comprova que les cites hi són i que justifiquen l'etiqueta.",
        "   Fundador-CEO: l'emissor (o una font de premsa de qualitat) diu que la persona va fundar o cofundar l'empresa o una predecessora.",
        "   No fundador: la prova és completa (a: llista de fundadors sense el CEO; b: no havia nascut o era menor; d: va entrar-hi anys després, des d'una altra empresa; e: la va crear l'Estat o una altra empresa).",
        "   Sense CEO: el document diu que l'empresa no tenia cap primer executiu individual aquella data.",
        "3. Omple les tres columnes grogues. «dubte» si el document no s'obre o no n'estàs segur; explica-ho al comentari.",
        "",
        "Versió mínima: les files amb «sí» a la columna C. Versió completa: totes.",
        "Què es fa amb el resultat (fixat abans de començar): cap error o un, s'accepta; dos o tres, es dobla la mostra de l'estrat; un 5 % o més en un estrat, es revisa l'estrat sencer; un 5 % o més en total, es revisa tota la base.",
    ]:
        wi.append([linia])
    wi.column_dimensions["A"].width = 150
    wi["A1"].font = Font(bold=True)
    wb.save(ROOT / "validacio" / "full_jordi.xlsx")

    # ---- Full a cegues
    wb2 = Workbook()
    w2 = wb2.active
    w2.title = "A cegues"
    capc2 = ["Núm.", "Versió mínima", "Empresa", "ISIN", "Persona", "Any", "Document suggerit per comprovar el CEO",
             "Era el primer executiu el 31/10 d'aquest any? (sí / no / no ho sé)",
             "És fundador o cofundador de l'empresa? (sí / no / no ho sé)", "Font (enllaç)", "Frase del document", "Comentari"]
    amples2 = [6, 9, 32, 15, 28, 7, 45, 16, 16, 40, 60, 40]
    files2 = []
    for n, (i, minima) in enumerate(cegues, 1):
        u = unitats[i]
        f = u["fila"]
        c_ceo = cites(f["c1_ids"], 1)
        persona = u["ceo"]
        files2.append([n, "sí" if minima else "no", f["nom"], u["isin"], persona, int(f["any"]),
                       (c_ceo[0].get("url_font") or "").strip() if c_ceo else "", "", "", "", "", ""])
        mostra[i]["a_cegues"] = str(n)
    full(w2, capc2, amples2, files2, {8, 9, 10, 11, 12})
    dv2 = DataValidation(type="list", formula1='"sí,no,no ho sé"', allow_blank=True)
    w2.add_data_validation(dv2)
    dv2.add(f"H2:I{len(files2) + 1}")
    wj = wb2.create_sheet("Instruccions")
    for linia in [
        "Codificació independent de 50 casos (30 a la versió mínima)",
        "Per a cada fila hi ha una empresa, una persona i un any. No es dona cap classificació: cal buscar-la.",
        "Pregunta 1. Aquesta persona era el primer executiu de l'empresa (CEO, conseller delegat, PDG, Vorstandsvorsitzender o equivalent) el 31 d'octubre d'aquell any?",
        "Pregunta 2. Aquesta persona és fundadora o cofundadora de l'empresa, o d'una empresa predecessora que s'hi va fusionar com a igual?",
        "Compta com a fundador: l'empresa mateixa (informe anual, web, fullet, comunicat) diu que la persona la va fundar, cofundar, crear o establir, o l'anomena «founder», «co-founder», «fondateur», «Gründer» o similar.",
        "No compta: «founder-led», «founding CEO» o «CEO fundador» sense res més (vol dir primer CEO), «founding shareholder», ni haver fundat una altra empresa que després va ser comprada.",
        "Fonts vàlides: documents de l'empresa o d'un regulador, i premsa econòmica de qualitat. No valen Wikipedia, LinkedIn ni Crunchbase (serveixen de pista).",
        "Si no es troba cap font, s'hi posa «no ho sé». No s'ha de forçar un sí ni un no.",
        "Cal anotar l'enllaç i la frase del document que justifica la resposta de la pregunta 2.",
    ]:
        wj.append([linia])
    wj.column_dimensions["A"].width = 150
    wj["A1"].font = Font(bold=True)
    wb2.save(ROOT / "validacio" / "full_cegues.xlsx")

    with (ROOT / "validacio" / "mostra.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(mostra[0].keys()))
        w.writeheader()
        w.writerows(mostra)
    c = collections.Counter((m["estrat"], m["versio_minima"]) for m in mostra)
    print("Unitats:", dict(c), "| a cegues:", len(cegues))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

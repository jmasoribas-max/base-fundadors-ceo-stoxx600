#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Marca per tornar a buscar les captures de Wayback que no són el document (Claude, 24/11/2026).

La verificació (`verifica_cites.py`) dona `captura_no_llegible` quan la captura `id_` no és
el document: Wayback la va desar amb una resposta d'error (`http_404`, `http_410`, `http_403`),
el fitxer arxivat no s'obre (`pdftotext_error`, `binari_no_llegible`, `html_sense_text`) o no
s'ha pogut baixar (`http_5xx`, `xarxa`, `temps_max`).
Per a cada URL en aquesta situació:
  1. s'anota a l'historial (`--historial`) la captura dolenta i el motiu;
  2. es treu la URL dels resultats d'arxiu, perquè `wayback_arxiva.py --refes` la torni a
     buscar (una altra captura desada amb resposta 200 o, si no n'hi ha, una de nova);
  3. es treuen de la verificació els parells d'aquesta URL, perquè es tornin a verificar.
Cada URL es refà com a molt `--max-intents` vegades. Si després continua sense una captura
bona, queda pendent (la cita no es dona per verificada a la captura) i surt al resum.

Captura nova quan la cita no hi és (Claude, 10/12/2026). Amb `--flexible`, també es marquen les
URL del registre la captura de les quals es llegeix però no conté la cita, ni exacta ni amb la
comparació flexible, ni en cap altra captura existent (`no_trobada` a `verifica_flexible.py`).
El lot 30 va trobar que, en sis de cada deu casos, la cita és literalment al document d'avui i
la captura és d'una altra versió. Per a aquestes URL es demana **una captura nova** (Save Page
Now), una sola vegada per URL (motiu `cita_no_trobada` a l'historial), i només es tornen a
verificar els parells que no eren `cita_ok`: els que ja ho eren conserven la captura on es van
trobar. Com a molt `--max-noves` URL per execució.

Escriu `--sortida` (url, timestamps_exclosos, forca_nova) amb totes les URL de l'historial: els
timestamps dolents no es tornen a triar mai (els de motiu `cita_no_trobada` no són dolents i no
s'exclouen), i `forca_nova`=1 vol dir que `wayback_arxiva.py` ha de demanar una captura nova
sense buscar-ne cap d'existent.
No fa cap consulta a la xarxa.

  python scripts/wayback/refes_captures.py --resultats treball/resultats_arxiu.csv \
      --verificacio treball/verificacio_cites.csv --historial treball/captures_refetes.csv \
      --sortida treball/refes.csv
"""
from __future__ import annotations

import argparse
import collections
import csv
import re
from datetime import datetime, timezone
from pathlib import Path

# Des del 10/12/2026 (Claude) també es tornen a buscar les captures amb resposta 403 (el web va
# rebutjar el rastrejador de l'arxiu i es va desar la pàgina de rebuig) i les que han fallat per
# un error de xarxa, del servidor o de temps en baixar-les (una altra captura del mateix document
# sol baixar bé). Com la resta, com a molt `--max-intents` vegades per URL.
MOTIUS = ("http_404", "http_410", "pdftotext_error", "binari_no_llegible", "html_sense_text",
          "http_403", "http_429", "http_5", "xarxa", "temps_max",
          "zip_sense_text_extractible")  # 22/12/2026: ZIP tallat (p. ex. a 1 MB) que no s'obre
RE_ZIP = re.compile(r"(?i)\.zip(\?|$)|downloadregisterfile")
CAMPS_HIST = ["url", "url_wayback_dolenta", "timestamp_dolent", "motiu", "data", "intent"]
MOTIU_CITA = "cita_no_trobada"  # la captura es llegeix, però la cita no hi és: se'n demana una de nova


def timestamp(url_wb: str) -> str:
    m = re.search(r"/web/(\d{8,14})", url_wb or "")
    return m.group(1) if m else ""


def llegeix(path: Path) -> tuple[list[str], list[dict]]:
    if not path.is_file() or path.stat().st_size == 0:
        return [], []
    with path.open(newline="", encoding="utf-8") as f:
        r = csv.DictReader(f)
        return list(r.fieldnames or []), list(r)


def escriu(path: Path, camps: list[str], files: list[dict]) -> None:
    with path.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=camps, extrasaction="ignore")
        w.writeheader()
        w.writerows(files)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--resultats", required=True)
    ap.add_argument("--verificacio", required=True)
    ap.add_argument("--historial", required=True)
    ap.add_argument("--sortida", required=True)
    ap.add_argument("--max-intents", type=int, default=2)
    ap.add_argument("--flexible", default="", help="resultats de verifica_flexible.py (captura nova si la cita no hi és)")
    ap.add_argument("--max-noves", type=int, default=120, help="URL per execució amb captura nova per cita no trobada")
    a = ap.parse_args()

    camps_r, resultats = llegeix(Path(a.resultats))
    camps_v, verificacio = llegeix(Path(a.verificacio))
    _, historial = llegeix(Path(a.historial))

    # Captura vigent de cada URL (l'última fila dels resultats).
    vigent = {}
    for r in resultats:
        vigent[(r.get("url") or "").strip()] = (r.get("url_wayback") or "").strip()

    intents = collections.Counter((h.get("url") or "").strip() for h in historial)
    dolentes = {}
    for v in verificacio:
        if v.get("estat") != "captura_no_llegible":
            continue
        motiu = next((m for m in MOTIUS if (v.get("detall") or "").startswith(m)), "")
        if motiu == "binari_no_llegible" and "application/json" in (v.get("detall") or ""):
            continue  # un JSON és llegible des del 10/12/2026 (verifica_cites.py el torna a verificar)
        url = (v.get("url") or "").strip()
        wb = (v.get("url_wayback") or "").strip()
        # Només si la verificació és de la captura vigent (no d'una d'anterior).
        if motiu and url and wb and timestamp(vigent.get(url, "")) == timestamp(wb):
            dolentes.setdefault(url, (wb, motiu))

    ara = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    refer, exhaurides = set(), []
    for url, (wb, motiu) in sorted(dolentes.items()):
        if intents[url] >= a.max_intents:
            exhaurides.append(url)
            continue
        historial.append({"url": url, "url_wayback_dolenta": wb, "timestamp_dolent": timestamp(wb),
                          "motiu": motiu, "data": ara, "intent": intents[url] + 1})
        refer.add(url)

    # Captura nova quan la captura vigent es llegeix i la cita no hi és (vegeu la capçalera).
    noves: set[str] = set()
    candidates_noves = 0
    if a.flexible:
        _, flex = llegeix(Path(a.flexible))
        sense = {((f.get("url_wayback") or "").strip(), f.get("cita") or "")
                 for f in flex if f.get("estat_flexible") == "no_trobada"}
        ja_demanades = {(h.get("url") or "").strip() for h in historial if h.get("motiu") == MOTIU_CITA}
        cand = {}
        for v in verificacio:
            if v.get("estat") not in ("cita_no_trobada", "cita_parcial"):
                continue
            if not (v.get("camp") or "").startswith("registre."):
                continue
            url = (v.get("url") or "").strip()
            wb = (v.get("url_wayback") or "").strip()
            if not url or not wb or url in dolentes or url in ja_demanades:
                continue
            # Un possible ZIP jutjat sense llegir els `.xhtml` (abans del 22/12/2026): primer es torna a
            # verificar la mateixa captura (verifica_cites.py); no cal demanar-ne cap de nova.
            if RE_ZIP.search(url) and "extractor=xhtml" not in (v.get("detall") or ""):
                continue
            if timestamp(vigent.get(url, "")) != timestamp(wb):
                continue
            if (wb, v.get("cita") or "") in sense:
                cand.setdefault(url, wb)
        candidates_noves = len(cand)
        for url, wb in sorted(cand.items())[: max(0, a.max_noves)]:
            historial.append({"url": url, "url_wayback_dolenta": wb, "timestamp_dolent": timestamp(wb),
                              "motiu": MOTIU_CITA, "data": ara, "intent": intents[url] + 1})
            noves.add(url)

    if refer or noves:
        resultats = [r for r in resultats if (r.get("url") or "").strip() not in refer | noves]
        # De les URL amb captura nova es conserven els parells `cita_ok` (amb la captura on es van trobar).
        verificacio = [v for v in verificacio
                       if (v.get("url") or "").strip() not in refer
                       and not ((v.get("url") or "").strip() in noves and v.get("estat") != "cita_ok")]
        escriu(Path(a.resultats), camps_r, resultats)
        if camps_v:
            escriu(Path(a.verificacio), camps_v, verificacio)
    escriu(Path(a.historial), CAMPS_HIST, historial)

    excl = collections.defaultdict(set)
    for h in historial:
        url_h = (h.get("url") or "").strip()
        if not url_h:
            continue
        excl[url_h]  # totes les URL de l'historial surten a la sortida
        # Una captura que es llegeix (motiu `cita_no_trobada`) és un document bo: no s'exclou, i
        # s'hi pot tornar si la captura nova falla.
        if h.get("timestamp_dolent") and h.get("motiu") != MOTIU_CITA:
            excl[url_h].add(h["timestamp_dolent"])
    # `forca_nova`: URL amb una captura nova demanada per cita no trobada que encara no tenen cap
    # fila als resultats d'arxiu (d'aquesta execució o d'una d'anterior que no hi va arribar).
    amb_fila = {(r.get("url") or "").strip() for r in resultats}
    forcades = {(h.get("url") or "").strip() for h in historial if h.get("motiu") == MOTIU_CITA} - amb_fila
    escriu(Path(a.sortida), ["url", "timestamps_exclosos", "forca_nova"],
           [{"url": u, "timestamps_exclosos": " ".join(sorted(t)), "forca_nova": "1" if u in forcades else ""}
            for u, t in sorted(excl.items())])

    per_motiu = collections.Counter(dolentes[u][1] for u in refer)
    print(f"Captures que no són el document (captura vigent): {len(dolentes)} URL")
    print(f"  es tornen a buscar ara: {len(refer)} {dict(per_motiu)}")
    print(f"  intents exhaurits ({a.max_intents}), queden pendents: {len(exhaurides)}")
    print(f"  URL a l'historial: {len(excl)}")
    if a.flexible:
        print(f"Captures que es llegeixen però no tenen la cita (ni flexible ni en altres captures): {candidates_noves} URL")
        print(f"  se'n demana una captura nova ara: {len(noves)}; pendents de fer en total: {len(forcades)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

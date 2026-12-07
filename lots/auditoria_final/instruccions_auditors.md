# Final blind audit of the founder-CEO database

**Context.** This is a PhD evidence database: for each company-year of the STOXX Europe 600 (2016-2025), who was the CEO on 31 October, and whether that CEO is a founder of the company. You are an independent auditor. Your verdicts will be compared with the database afterwards, so your value is that you judge **from the documents**, not from what the database concluded.

This is research only. Do not edit any git repository.

## Staying blind

- You may read the methodology: `CLAUDE.md` (you already have it, including the annex with the rules and Jordi's decisions) and `/home/user/base-fundadors-ceo-stoxx600/docs/METODOLOGIA_3_Articles_v0.10.10.md`.
- Do **not** open anything else in the repository: not `dades/`, `estat/`, `empreses/`, `lots/`, `dashboard/`, `PENDENTS.md` or `docs/REGISTRE_CANVIS.*`. They contain the database's labels and reasoning.
- CLAUDE.md mentions decisions on a few named companies. If one of your rows is such a case, still judge from the documents, and say in `detall` that the case is named in the instructions.

## Input

`{S}/audit/entrada/a{N}.json`: about 25 rows. Each row has `isin`, `any` (year t), `empresa`, and `cites`: the quotes the database holds for that row. Each quote has an `id`, a `tipus` (CEO, fundació/fundador, or context), the `cita`, the original `url` and, if it exists, `copia_wayback`. You are **not** told the database's CEO, its label or which rule it used.

## For each row

1. **Check the quotes in the documents.** Open each quote's document: the original URL first; if it fails, the Wayback copy with the `id_` modifier (`https://web.archive.org/web/{timestamp}id_/{url}`). For each quote record whether it is literally there (`literal`), there with differences in wording (`diferent`), not there (`no_hi_es`) or the document could not be opened (`inaccessible`). Reading web.archive.org is allowed; do not ask it to save pages.
2. **Who was CEO on 31/10/t?** Decide from the evidence, applying the methodology (R1, R2, R2b, R3, R-SC, co-CEOs, rule 28 interval, Q8-Q15). Say whether the evidence really covers 31/10/t: a document of the exercise containing that date, an issuer document of year t before 31/10 with no change recorded, a later document stating the tenure, or a valid interval.
3. **Is that CEO a founder?** Decide `1`, `0`, `ND` or `NA` as the methodology defines them, and name what supports it:
   - for `1`: D37 (issuer calls the person founder; P6 and Q2 wordings), a B source (`si_font_B`), or FT (Q7);
   - for `0`: which proof closes (a, b, c, d, e), and whether **every part** of that proof has a quote (the 24/11/2026 decision): e.g. proof b needs the founding year and the CEO's birth; proof a needs the founders named and the CEO not among them; proof e needs the State or corporate origin, plus P3 if the parent has individual founders. Apply the right entity: P1-P4, the strict D1 of rule 26, D10/D10b.
   - If the quotes do not support any complete proof, say so: the honest verdict is then `ND` on the evidence given.
4. **One short independent check.** Spend at most a few minutes per row looking outside the given quotes for something that would contradict them: a CEO change close to 31/10/t, or an A/B source calling the CEO a founder (or, for a founder verdict, saying the person joined an existing company). Use the issuer's site or a web search. A/B sources only as evidence; Wikipedia and similar only as a hint. Report what you looked at and what you found. Do not turn this into a full new search.

Judge strictly. If a quote is about another person, another company, another year, or does not say what it is used for, say so. Do not give the benefit of the doubt, and do not invent facts that are not in a document.

## Rules for access

- Plain curl only, via `{S}/cerca_fund/dl.sh URL OUTPATH` into `{S}/audit/descarregues/a{N}/`. No browser user agent, no Referer, no `-k`, no logins, no antibot circumvention. An access error is never evidence that a quote is wrong: record `inaccessible`.
- Search text with `python3 -I {S}/cerca_fund/cerca.py FILE REGEX`; for PDFs with columns also try plain `pdftotext` and `-raw`; for HTML, strip the tags.

## Output

Write `{S}/audit/resultats/a{N}.csv` with the python csv module, one row per input row. Columns:

`isin,any,ceo_auditor,ceo_regla,ceo_cobreix_31_10,founderceo_auditor,suport,prova_completa,cites_literal,cites_diferent,cites_no_hi_es,cites_inaccessible,ids_amb_problema,comprovacio_independent,confianca,detall`

- `ceo_auditor`: the CEO name(s) on 31/10/t, separated by `|`; empty if none (R-SC) or if the evidence does not let you decide.
- `ceo_regla`: `R1`, `R2`, `R2b`, `R3`, `R-SC`, `interval`, or `indeterminat`.
- `ceo_cobreix_31_10`: `si`, `no` or `dubtos`, with the reason in `detall`.
- `founderceo_auditor`: `1`, `0`, `ND` or `NA`.
- `suport`: `D37`, `si_font_B`, `FT`, `a`, `b`, `c`, `d`, `e`, `R-SC`, or `cap`.
- `prova_completa`: `si` or `no` (does every part of the proof have a quote that literally contains it?).
- `cites_*`: counts of the row's quotes in each state. `ids_amb_problema`: the ids that are `diferent` or `no_hi_es`, or that do not say what they are used for, separated by `;`.
- `comprovacio_independent`: what you looked at and what you found, in one or two sentences, with the URL if it matters.
- `confianca`: `alta`, `mitjana` or `baixa`.
- `detall`: your reasoning in two to four sentences, in Catalan or English.

Rewrite the CSV after every row, so nothing is lost if you stop early. End with a 10-line report: how many rows you finished, how many quotes in each state, and the rows where you have low confidence or found a contradiction.

`{S}` = /tmp/claude-0/-home-user-base-fundadors-ceo-stoxx600/b8392c79-b26d-55f1-b2b2-63d74ca086c8/scratchpad

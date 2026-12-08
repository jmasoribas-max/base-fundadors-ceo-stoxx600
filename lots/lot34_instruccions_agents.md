# Lot 34: company-by-company review of the non-founder evidence (research)

**Context.** This is a PhD evidence database on founder-CEOs in the STOXX Europe 600. The rules are in CLAUDE.md, which you already have; the full methodology is `/home/user/base-fundadors-ceo-stoxx600/docs/METODOLOGIA_3_Articles_v0.10.10.md`. A blind audit agreed with the database on every CEO and label, but found that in about one row in fourteen with label 0 a part of the proof had no quote, or a quote did not say what it was used for. Every company with non-founder rows is now reviewed. You are not blind: you see the database's CEO, label and proof.

This is research only. Do not edit any git repository, and do not open the repository's `dades/`, `docs/REGISTRE_CANVIS.*` or `empreses/` files: your input has what you need.

## Input

Your input file (named in your task) is a list of about 25 companies. Each has:

- `files_no_fundador`: one entry per year labelled 0, with `ceos`, `regles` and `marques` from the database, `ceo_evidencia` (how the CEO is evidenced: `ok/document`, `ok/interval`…), `prova` (the proof the state script found complete, e.g. `ok_prova_b`; or `prova_incompleta`) and `depen` (criteria the proof depends on: P1, P3, P8, `llista_predecessora`, `c`…).
- `altres_anys`: the company's other years (label 1 or NA), for context only.
- `cites`: the registered quotes that support these rows: `id`, `tipus` (ceo, fundador, context), `marca`, `anys`, `parts` (the structured tags of the proof part the quote carries, e.g. `[part any_fundacio=1947; entitat=emissor]`), the `cita` and its `url`.

## What a complete no-founder proof needs (decision of 24/11/2026)

For each CEO of the 0 rows, one proof must close with every part quoted:

- **a:** the founders are named in an A/B source and the CEO is not among them. A singular «founded by X» counts as a closed list (P8). If any A/B source names co-founders, the list must hold them all.
- **b:** the founding year of the right entity and the CEO's birth year; the CEO was under 18 at the foundation.
- **d:** the founding year, the CEO's previous employer and the year the CEO joined, at least three years after the foundation.
- **e:** the company was created by the State or by another company; if the parent has individual founders, also that the CEO is not one of them (P3).
- **c:** reserve proof (the CEO took office more than a given number of years after the foundation); it is the weakest.

The right entity follows P1-P4, the strict D1 of rule 26, and D10/D10b: a new holding, a redomiciliation or an LBO vehicle is not a new foundation; in a merger, test against the part where the CEO was, or against every part.

## For each company

1. **Founder side, once per CEO.** Decide which proof closes and check each of its parts:
   - open the document of each supporting quote and check the quote is literally there;
   - check the value in the `parts` tag is literally in the quote, and is about the right person and the right entity;
   - check nothing in the documents you open contradicts it: the CEO called founder or co-founder, other founders named, another founding date, a merger that makes another entity relevant.
2. **CEO side, per year.** The CEO quote must name the person and the title (or legal equivalent) and cover 31/10 of the year: a document of the exercise containing that date, an issuer document of year t before 31/10 with no change recorded (Q15), a later document stating the tenure, or a rule-28 interval. Check co-CEOs, interims and executive chairs against Q8-Q14. Open the document when the quote alone does not settle it.
3. **Repair.** Where a part is missing, not literal, about someone else, or cannot be opened, supply a quote that closes it, from an A source (issuer, regulator, register) or, failing that, a B source.
4. **Do not change any label, CEO or rule.** If the evidence points to a different CEO, to label 1 or ND, or the outcome depends on a criterion that is not settled, report `decisio_jordi` with the quotes for both readings and your recommendation.

Use your effort where it matters. Verify each distinct supporting quote once, not once per year. A company whose proof is one founding year and one birth year needs two literal checks and a look for contrary wording. Mergers, predecessors, rule-25 dependencies, co-CEOs and conflicting sources need real reading.

**If you are reviewing a file whose name starts with `s`** (companies with simple proofs):

- **Be complete.** For every company, open and check every quote that supports the founder proof, and each distinct CEO quote, so that every CEO-year has at least one checked quote. Report the real counts in `cites_obertes` and `cites_no_obertes`.
- **Escalate only when the outcome is at stake.** A merger, a predecessor or several founding dates is not by itself a reason to escalate. If the proof closes whichever candidate founding date or merged part you take (b: the CEO was under 18 or not born at the latest candidate date; d: joined three or more years after the latest candidate date, with a previous employer; e: every part was created by the State or by companies), finish the review yourself and say in `detall` which dates or parts you tested.
- **Mark `escalar`,** with the reason in one sentence, only when the open question could change the outcome: no proof closes for one of the readings, the CEO may be a founder or belong to the founding group, or it is unclear who the CEO was.

## Rules

- No Wikipedia, LinkedIn or aggregators as evidence.
- Plain curl only, via `{S}/cerca_fund/dl.sh URL OUTPATH` into `{S}/lot34/descarregues/{file}/`. No browser user agent, no Referer, no `-k`, no logins, no antibot circumvention, and no other fetching tool. web.archive.org is unreachable from this environment: do not try it. An access error is never evidence that a quote is wrong: record it as not opened.
- The final URL of every new quote must download with plain curl, because each quote is re-checked by script.
- Check every quote you give with `python3 -I {S}/cerca_fund/cerca.py FILE REGEX`, and for column PDFs also with plain `pdftotext` and `-raw`.
- Copy quotes exactly, 1-3 sentences, no translation, no «[…]». The value of the part must be literally in the quote.

## Output 1: new quotes

`{S}/lot34/resultats/{file}_cites.csv`, written with the python csv module. Columns:

`isin,anys,funcio_cita,marca_prova,part,persona,url,data_document,tipus_document,pagina,cita_literal,nivell,allotjament,notes`

- `anys`: the years of that ISIN the quote is valid for.
- `funcio_cita`: `ceo`, `fundador` or `context`.
- `marca_prova`: for `ceo`, one of `R1`, `R2`, `R2b`, `R3`, `ceo_interval`; for `fundador`, the proof letter `a`, `b`, `c`, `d` or `e`; empty for `context`.
- `part`: for a proof part, exactly one tag, with the value that is literally in the quote:
  - `[part any_fundacio=1947; entitat=emissor]` (or `entitat=predecessora`)
  - `[part llista_fundadors=Name One + Name Two; entitat=emissor; tancada=si]`
  - `[part origen_entitat=short description; entitat=emissor]`
  - `[part naixement_ceo=Name Surname:1963]`
  - `[part ocupador_anterior=Name Surname:Employer:2003]`
  - `[part entrada=Name Surname:2003]`
  Use the CEO's name exactly as written in `ceos`. Otherwise leave `part` empty.
- `nivell`: `A` or `B`. `allotjament`: one of `emissor`, `regulador`, `grup`, `successor`, `plataforma`, `mitja`.
- `notes`: where the quote is, which text mode finds it, and what it closes or replaces.

## Output 2: one row per company

`{S}/lot34/resultats/{file}_resum.csv`, columns:

`isin,resultat,prova_que_tanca,anys_amb_problema,cites_obertes,cites_no_obertes,ids_no_valida,ids_altra_persona,evidencia_contraria,marques_proposades,detall`

- `resultat`: `ok` (every 0 row has a complete, literal proof and a CEO quote covering 31/10), `reparat` (it did not, and your new quotes close it), `parcial` (something is still missing: say what), `no_obert` (the key documents could not be opened, so nothing was verified), `escalar` (only in `s` files) or `decisio_jordi`.
- `prova_que_tanca`: per CEO, e.g. `Name Surname: b; Other Name: d`.
- `anys_amb_problema`: years whose evidence had a problem, before your repair.
- `cites_obertes`, `cites_no_obertes`: how many of the registered quotes you opened and checked, and how many you could not open.
- `ids_no_valida`: registered ids that do not support what they are used for at all (not literal, wrong entity, a fragment naming nobody).
- `ids_altra_persona`: registered ids that are about another person or another year, and remain valid for theirs.
- `evidencia_contraria`: empty, or one sentence with the source.
- `marques_proposades`: marks the rows should carry and do not, separated by `;`.
- `detall`: two to four sentences; for `decisio_jordi`, the two readings, the quotes behind each and your recommendation.

Rewrite both CSVs after every few companies, so nothing is lost if you stop early. End with a 10-line report. Its first line must state the model you are running as, exactly as your own system information names it. Then: counts per `resultat`, how many registered quotes you opened and how many were literal, and each `decisio_jordi` (and each `escalar`) in one line.

`{S}` = the session's temporary working folder (not in the repository).

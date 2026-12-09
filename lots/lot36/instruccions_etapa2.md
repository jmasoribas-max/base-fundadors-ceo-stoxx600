# Lot 36, stage 2: is this owner-CEO a founder, a transformer-founder, or an heir?

**Context.** PhD evidence database on the CEOs of the STOXX Europe 600 (2016-2025). A blind screen found CEO–company pairs in which the CEO (directly, through a vehicle, or with close family) holds 5 % or more of the company, or is reported to have taken it over. For each pair in your file you must establish, with literal quotes from A/B sources, how the person came to control the company. Nothing you write changes the database: the owner of the project decides case by case.

Project rules that apply (they are in the repository's CLAUDE.md, which you have): only A sources (documents of the issuer or of a regulator, wherever hosted) and B sources (quality business press, books, academic work); Wikipedia, LinkedIn, Crunchbase, alumni pages and aggregators (annualreports.com, marketscreener, companiesmarketcap…) are hints, never proof; quotes are copied literally, one to three sentences, from a document you opened; plain curl only through `{S}/cerca_fund/dl.sh URL OUT` (no browser headers, no `-k`, no logins, no antibot circumvention); an access error is never evidence; do not invent anything. This is research only: do not edit any git repository. Keep your scripts and downloads in `{S}/ft/etapa2/work/<your file name>/` and delete large downloads when done.

## Input

`{S}/ft/etapa2/entrada/eNN.json`: a list of pairs. Each has `isin`, `empresa`, `ceo`, `anys` (years as CEO on 31 October in the panel), what the screen found (`pct_capital`, `pct_vots`, `titular`, `relacio`, `cita_literal`, `url`, `presa_de_control`, `presa_cita`, `hereu`, `notes`), and `etiqueta_base` (the current label: 0 = not founder, 1 = founder; some pairs with label 1 are included on purpose as a consistency check of the criterion; treat every pair the same way and do not let the label guide you).

## What to establish for each pair, in this order

1. **D37, founder by designation.** Does the issuer (or, failing that, a B source) call this person founder or co-founder of the listed company or of a predecessor that merged into it as an equal, or say that he or she "founded", "set up", "established" or "started" it, or was "one of the founding members / founding partners / part of the founding group"? Not enough: "founder-led", "founding CEO" / "CEO fundador" alone (it means first CEO), "founding shareholder", "architect" or "creator" of the group, or having founded a different company that was later acquired. Give the quote, URL and document date.
2. **E4, heir.** Did the person receive the control or the position by family succession (son, daughter, grandchild, sibling, spouse or in-law of the founder or of the controlling family)? Give the sentence that states the family tie and, if it exists, the one that states the succession. Say who founded the company and when.
3. **E1, taking control of an existing company.** If not an heir: did the person acquire control of a company that already existed (purchase of a controlling stake, takeover, buyout as lead investor, rescue, entry as reference shareholder)? When, how, and from whom? Give the quote. Then classify the **control level in the panel years**, with the figure and the year: `majoria` (more than 50 % of votes, alone or with the vehicle he or she controls), `bloc_20` (20 % or more of votes), `primer_accionista` (the largest shareholder, or the largest individual or family shareholder, below 20 %), or `cap` (none of these). A manager who received shares in a management buyout led by a fund, or through remuneration, is `cap` unless he or she became the largest shareholder.
4. **E2, first executive.** The person is CEO in the panel years by construction; note only if he or she was executive chair rather than CEO, or co-CEO.
5. **E3, transformation.** Is there a quote from an A/B source that attributes to this person a transformation of the business (change of activity, scale or perimeter: for example, turning a local firm into an international group, a conglomerate into a focused company, a rescue and relaunch)? Give the quote. Generic praise or growth during the tenure is not enough.

## Verdict (one per pair)

- `fundador_D37`: point 1 holds (then the person is a founder and the rest is context).
- `candidat_FT`: not D37, not heir, E1 and E3 documented. Say the control level.
- `propietari_sense_transformacio`: E1 documented, E3 not found.
- `hereu`: point 2 holds, no documented transformation.
- `hereu_transformador`: point 2 holds and E3 is documented.
- `directiu_amb_participacio`: holds 5 % or more but did not take control (for example shares from an MBO, an IPO or remuneration, or a minority family stake without control).
- `no_determinat`: the documents needed could not be opened; say which.

## Output

Write `{S}/ft/etapa2/resultats/eNN.csv` with the python csv module, one row per pair:

`isin,empresa,ceo,anys,veredicte,nivell_control,pct_vots,any_control,com_pren_el_control,any_presa,d37_cita,d37_url,hereu_cita,hereu_url,control_cita,control_url,transformacio_cita,transformacio_url,fundador_real,any_fundacio,nivell_fonts,dubtes`

- `nivell_fonts`: A if every quote used for the verdict is from the issuer or a regulator, B if any is press.
- `dubtes`: anything the owner must know to decide (contrary evidence, a quote that only half fits, a source you could not open). Two sentences at most.
- Empty where a point does not apply. Quotes literal and in the original language.

Rewrite the CSV after every few pairs. End with a short report: first line the model you run as; then the count per verdict, the `candidat_FT` and `fundador_D37` cases by name with the control level, and the pairs left `no_determinat` with the reason.

`{S}` = (carpeta de treball temporal)

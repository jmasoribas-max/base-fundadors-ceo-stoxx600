# Ownership screen of CEO–company pairs (lot 36, second reader)

**Context.** PhD evidence database on the CEOs of the STOXX Europe 600 (2016-2025). For every CEO–company pair we need one fact, with a source: **is the CEO a significant shareholder of the company?** You are not told why a pair is in your file or how the database classifies it, and you must not look it up: do **not** open anything in `/home/user/base-fundadors-ceo-stoxx600` (no `dades/`, `estat/`, `empreses/`, `lots/`, `docs/`). This is research only; do not edit any git repository.

## Input

A JSON file named in your task: a list of CEO–company pairs. Each has `isin`, `empresa`, `ceo`, `anys` (the years in which the person was CEO on 31 October) and `documents_registrats` (URLs of issuer documents from those years that are known to open or to have opened). Some files also carry `resposta_anterior` and `intents_anteriors`: what a first reader answered and tried. In that case the pair is here because the first reader could not settle it, or settled it with a document of another year: start from what was tried, do not repeat it, and find the document that settles it.

## The question, per CEO–company pair

> Does this person — directly, through a holding vehicle they control, or together with close family — hold **5 % or more of the share capital or of the voting rights** of the company in at least one year of `anys`?

Answer `si`, `no` or `no_determinat`.

- **`si`** needs a literal quote and URL from an A or B source: the "major shareholders" / "shareholder structure" section or the directors' shareholdings table of an annual report or registration document, a regulator's major-holdings notification, the issuer's shareholder-structure web page, or quality business press. Give the percentage and the year it refers to. If the stake is held by a vehicle or a family group, the quote (or a second quote) must tie the vehicle or family to the person.
- **`no`** needs the URL of a document you actually opened in which you checked: either the list of shareholders above the notification threshold (no individual, family or personal vehicle linked to this CEO is on it), or the CEO's own shareholding (below 5 %). A quote is welcome but not required. Wikipedia, your own memory and aggregator pages are hints only: they can tell you where to look, they cannot support a `no`.
- **`no_determinat`** when no document could be opened for that CEO's years. Never turn an access failure into a `no`.

## Quality bar (read twice)

This is a census, not a sample: every pair must end with a documented `si` or `no`, and `no_determinat` should be the rare exception (target: under 5 % of your pairs). Earlier runs of this task stopped after one failed download; that is not acceptable.

- **Before writing `no_determinat`, make at least three different attempts** and list them in `notes`: (1) an annual report or registration document of the issuer for a year of the CEO's span (or the adjacent year) on the issuer's site or on another official host: FCA NSM (`data.fca.org.uk`, search by company name), AMF BDIF, the CNMV annual corporate-governance report (it lists significant shareholders and each director's holding), eMarket Storage, Oslo Børs NewsWeb, Nasdaq Nordic attachments, EQS, the annual-report release on GlobeNewswire or Cision, the university deposit `ddd.uab.cat`; for issuers that file with the SEC use the copy on the issuer's CDN or on the FCA store, because `sec.gov` refuses curl; (2) the issuer's "shareholder structure" / "major shareholders" / "directors' interests" web page; (3) one web search `<company> major shareholders <year>` or `<CEO> shareholding <company>` to locate an official document.
- **A `no` must rest on one of two things, and you say which** in the column `base_del_no`:
  - `llista_periode`: you read the list of shareholders above the notification threshold (or the largest-shareholders table) of a year inside the CEO's span or the adjacent year, and no individual, family or personal vehicle linked to this CEO is on it;
  - `participacio_ceo_periode`: you read the CEO's own holding (directors' interests / remuneration report) for a year inside the span or the adjacent year, it is below 5 %, **and** nothing in the document links the CEO to a larger holder;
  - `llista_altre_any`: the only list you could open is from another year. Use it only when the same document or another one shows the CEO's holding or that the large holders were the same in the CEO's years; otherwise the answer is `no_determinat`.
- **Surname check.** If a large holder is a family, a foundation, a family office or a vehicle and the CEO shares the family name or is described as a family member, do not stop at "no document ties them": look at the directors' biographies, the related-party note and one web search. If it still cannot be tied, answer `no_determinat` and say so in `notes` (never `no`).
- **No aggregator copies** (annualreports.com, companiesmarketcap.com, marketscreener, zonebourse, stocklight…): they may tell you where the document is, but the URL in the CSV must be the issuer, a regulator, a stock exchange, a newswire or quality press. If the only copy you can open is an aggregator's, say so in `notes` and answer `no_determinat`.

Work per company, not per person: one document often settles every CEO of the company (if the shareholder list of a year has no individual or family holder at all, and the directors' table shows small stakes). For a CEO who left years ago, use a document from one of their years (`documents_registrats` helps) or a later issuer document that states their holding at the time.

## Second signal (note it whenever you see it)

While you have a document open, also record if it says that the CEO **bought the company, acquired control of it, led a buyout (MBO/LBO), took it over, or inherited it** (or is the son/daughter/relative of the controlling family or founder). Give the literal sentence and URL. Record this even when the stake is below 5 % today. Do not go hunting for it beyond the documents you open and one quick web search per company whose shareholder list shows an individual or family holder.

## Rules for access

- Use plain curl first, via `{S}/cerca_fund/dl.sh URL OUTPATH`, into the downloads folder named in your task. No browser user agent, no Referer, no `-k`, no logins, no antibot circumvention. If a host refuses curl, you may read the page or PDF with the WebFetch tool and web search, and say so in `notes`; a captcha or login wall is never worked around. An access error is never evidence. Image-only PDFs can be read page by page as images if needed (say so in `notes`).
- Search text with `python3 -I {S}/cerca_fund/cerca.py FILE REGEX`; for PDFs with columns also try plain `pdftotext` and `-raw`; for HTML strip the tags.
- Useful places when the issuer site refuses curl: regulator stores (FCA NSM `data.fca.org.uk`, AMF `bdif.amf-france.org`, CNMV, eMarket Storage, Oslo Børs NewsWeb), Companies House, the university deposit `ddd.uab.cat`, results releases on GlobeNewswire / EQS / Cision. Not aggregators (annualreports.com, companiesmarketcap.com, marketscreener, zonebourse).
- Disk space is limited: delete each downloaded document once checked.
- **Other agents work in `{S}/ft/` at the same time.** Keep every helper script, note and intermediate file of yours inside `{S}/ft/work/pNN/` (create it), never in `{S}/ft/` itself, and never run or edit a script you did not write in this run. Before your final report, check that your CSV has exactly one row for each CEO–company pair of your own input file and no others.
- Budget your effort: most professional CEOs hold far below 5 % and one document per CEO period settles the company. Spend the extra time on companies with an individual or family among the large shareholders, and on the pairs whose first download failed.

## Output

Write `{S}/ft/resultats/pNN.csv` with the python csv module, **one row per CEO–company pair** in your input. Columns:

`isin,empresa,ceo,anys,accionista_rellevant,base_del_no,pct_capital,pct_vots,any_dada,titular,relacio,cita_literal,url,tipus_font,nivell,presa_de_control,presa_cita,presa_url,hereu,notes`

- `accionista_rellevant`: `si`, `no` or `no_determinat`. `base_del_no`: for a `no`, one of `llista_periode`, `participacio_ceo_periode`, `llista_altre_any` (empty otherwise).
- `pct_capital`, `pct_vots`: the figure you found (the CEO's own, or the group's), empty if none; `any_dada`: the year it refers to.
- `titular`: who holds the stake (the person, the vehicle's name, or the family group); `relacio`: `propi`, `vehicle`, `familia` or `cap`.
- `cita_literal`, `url`: the quote and the document (for `no`, the URL you checked; quote optional). `tipus_font`: `informe_anual`, `regulador`, `web_emissor`, `premsa` or `altre`; `nivell`: `A`, `B` or `C`.
- `presa_de_control`: `si`, `no_consta`; with `presa_cita` and `presa_url` when `si`. `hereu`: `si`, `no_consta`.
- `notes`: one sentence if something needs explaining (for example, the largest individual shareholders of the company when they are not the CEO).

Rewrite the CSV after every few companies so nothing is lost if you stop early. End with a short report whose first line states the model you are running as, then: pairs done, how many `si` / `no` / `no_determinat`, the `si` and second-signal cases by name, and the hosts you could not open.

`{S}` = (carpeta de treball temporal)

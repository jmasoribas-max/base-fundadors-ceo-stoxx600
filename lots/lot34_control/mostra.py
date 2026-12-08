#!/usr/bin/env python3
"""Mostra de control a cegues de la fase 2 del lot 34 (llavor fixa): files P d'empreses que la fase 2 va donar per ok o reparades."""
import csv, json, random, re, collections, sys
WT, OUT, AUD = sys.argv[1], sys.argv[2], sys.argv[3]
random.seed(20261208)
base = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/dades/base_isin_any_v8r3.csv', encoding='utf-8'))}
est = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/estat/estat_files.csv', encoding='utf-8'))}
csv.field_size_limit(10**9)
reg = list(csv.DictReader(open(f'{WT}/docs/REGISTRE_CANVIS.csv', encoding='utf-8', newline='')))
f2 = {r['isin']: r['resultat'] for r in csv.DictReader(open(f'{WT}/lots/lot34_fase2_resum.csv', encoding='utf-8'))}
ja = {(r['isin'], r['any']) for r in csv.DictReader(open(f'{AUD}/mostra.csv', encoding='utf-8'))}
def lletra(k):
    m = re.match(r'ok_prova_([a-e])', est[k]['c2_fundador']); return m.group(1) if m else 'x'
P = [k for k in sorted(base) if base[k]['FounderCEO'] == '0' and f2.get(k[0]) in ('ok', 'reparat') and k not in ja]
mostra, per_isin = [], set()
for res, n in (('ok', 25), ('reparat', 25)):
    pobl = [k for k in P if f2[k[0]] == res]
    # repartit per lletra de prova, en proporció
    per_ll = collections.defaultdict(list)
    for k in pobl: per_ll[lletra(k)].append(k)
    quota = {l: max(1, round(n * len(v) / len(pobl))) for l, v in per_ll.items()}
    agafades = 0
    for l in sorted(per_ll, key=lambda l: -len(per_ll[l])):
        cand = per_ll[l][:]; random.shuffle(cand); q = 0
        for k in cand:
            if q == quota[l] or agafades == n: break
            if k[0] in per_isin: continue
            per_isin.add(k[0]); q += 1; agafades += 1
            mostra.append(dict(isin=k[0], any=k[1], estrat=f'fase2_{res}_prova_{l}', poblacio_estrat=len(per_ll[l])))
    print(res, 'població', len(pobl), 'files de', len({k[0] for k in pobl}), 'empreses; agafades', agafades, dict(quota))
with open(f'{OUT}/mostra.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['isin', 'any', 'estrat', 'poblacio_estrat']); w.writeheader(); w.writerows(mostra)
def anys_de(t):
    out = set()
    for x in re.split(r'[;,\s]+', t or ''):
        if re.fullmatch(r'\d{4}-\d{4}', x): a, b = x.split('-'); out |= set(range(int(a), int(b) + 1))
        elif re.fullmatch(r'\d{4}', x): out.add(int(x))
    return out
per = collections.defaultdict(list)
for e in reg:
    if (e.get('cita_literal') or '').strip() and (e.get('url_font') or '').lower().startswith('http') and e.get('marca_veritat') == '[V]' \
            and 'no_valida' not in (e.get('notes') or '') and e.get('funcio_cita') in ('ceo', 'fundador', 'context'):
        per[e['isin']].append(e)
paquets = []
for m in mostra:
    k = (m['isin'], m['any']); suport = set((est[k]['c1_ids'] + ';' + est[k]['c2_ids']).split(';'))
    es = [e for e in per[m['isin']] if int(m['any']) in anys_de(e['anys']) or e['id_document_o_font'] in suport]
    es.sort(key=lambda e: (e['id_document_o_font'] not in suport, e['funcio_cita'] == 'context', e['id_document_o_font']))
    cites = [dict(id=e['id_document_o_font'], tipus={'ceo': 'CEO', 'fundador': 'fundació/fundador', 'context': 'context'}[e['funcio_cita']],
                  cita=e['cita_literal'], url=e['url_font'], copia_wayback=e.get('url_wayback', '')) for e in es[:30]]
    paquets.append(dict(isin=m['isin'], any=m['any'], empresa=base[k]['nom_panell'], cites=cites))
random.shuffle(paquets)
N = 2
for i in range(N):
    json.dump(paquets[i::N], open(f'{OUT}/entrada/c{i+1:02d}.json', 'w'), ensure_ascii=False, indent=1)
print(len(mostra), [len(paquets[i::N]) for i in range(N)], 'cites per fila (mitjana):', round(sum(len(p['cites']) for p in paquets) / len(paquets), 1), 'files sense cap cita:', sum(not p['cites'] for p in paquets))

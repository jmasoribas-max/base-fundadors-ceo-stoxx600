#!/usr/bin/env python3
"""Mostra estratificada de l'auditoria final (llavor fixa) i paquets a cegues per als auditors."""
import csv, json, random, re, collections, sys
WT, OUT = sys.argv[1], sys.argv[2]
random.seed(20261207)
base = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/dades/base_isin_any_v8r3.csv', encoding='utf-8'))}
est = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/estat/estat_files.csv', encoding='utf-8'))}
reg = list(csv.DictReader(open(f'{WT}/docs/REGISTRE_CANVIS.csv', encoding='utf-8')))
def marques(k): return set(base[k]['marques'].split(';')) - {''}
def c2(k): return est[k]['c2_fundador']
def lletra(k):
    m = re.match(r'ok_prova_([a-e])', c2(k)); return m.group(1) if m else ''
K = sorted(base)
P = [k for k in K if base[k]['FounderCEO'] == '0']
F = [k for k in K if base[k]['FounderCEO'] == '1']
# Estrats, en ordre de prioritat (una fila només entra en un estrat: el primer que la tria)
ESTRATS = [
 ('ND', [k for k in K if base[k]['FounderCEO'] == 'no_determinat'], 4),
 ('NA_sense_ceo', [k for k in K if base[k]['FounderCEO'] == 'NA_sense_ceo'], 6),
 ('F_FT_o_transformador', [k for k in F if base[k]['ft'] == '1' or base[k]['fundador_transformador'] == '1' or 'FT' in base[k]['regles']], 8),
 ('F_D37_o_D10b', [k for k in F if 'D37' in base[k]['regles'] or 'D10b' in base[k]['regles']], 8),
 ('F_cita_fundador', [k for k in F if base[k]['regles'].startswith('cita_fundador')], 20),
 ('F_altres', F, 4),
 ('CEO_interval', [k for k in K if est[k]['c1_tipus'] == 'interval'], 8),
 ('CEO_R2_R3_president', [k for k in P if marques(k) & {'interi', 'ceo_president_exec', 'co_ceo_titol_funcional'}], 8),
 ('co_CEO', [k for k in P if base[k]['n_ceos'] not in ('0', '1')], 8),
 ('P_conflicte_o_dubte_D1', [k for k in P if marques(k) & {'conflicte_fonts', 'dubte_D1', 'data_fundacio_conflicte'}], 8),
 ('P_prova_incompleta', [k for k in P if c2(k) in ('prova_incompleta', 'falta')], 4),
 ('P_depen_regla25', [k for k in P if 'regla25' in est[k]['c2_depen'] or 'llista_predecessora' in est[k]['c2_depen']], 12),
 ('P_prova_c', [k for k in P if lletra(k) == 'c'], 10),
 ('P_prova_a', [k for k in P if lletra(k) == 'a'], 28),
 ('P_prova_b', [k for k in P if lletra(k) == 'b'], 28),
 ('P_prova_d', [k for k in P if lletra(k) == 'd'], 18),
 ('P_prova_e', [k for k in P if lletra(k) == 'e'], 18),
]
triades, per_isin, mostra = set(), collections.Counter(), []
for nom, pobl, n in ESTRATS:
    cand = [k for k in pobl if k not in triades]
    random.shuffle(cand)
    agafades = 0
    for k in cand:
        if agafades == n: break
        if per_isin[k[0]] >= 1: continue          # com a màxim una fila per empresa
        triades.add(k); per_isin[k[0]] += 1; agafades += 1
        mostra.append(dict(isin=k[0], any=k[1], estrat=nom, poblacio_estrat=len(pobl)))
    print(f'{nom}: {agafades}/{n} (població {len(pobl)})')
print('total', len(mostra))
with open(f'{OUT}/mostra.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=['isin', 'any', 'estrat', 'poblacio_estrat']); w.writeheader(); w.writerows(mostra)

# Paquets a cegues: només empresa, any i cites (id, tipus, cita, URL, còpia). Sense etiqueta, CEO, regla, marca ni notes.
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
N = 8
for i in range(N):
    json.dump(paquets[i::N], open(f'{OUT}/entrada/a{i+1:02d}.json', 'w'), ensure_ascii=False, indent=1)
print([len(paquets[i::N]) for i in range(N)], 'cites per fila (mitjana):', round(sum(len(p['cites']) for p in paquets) / len(paquets), 1), 'files sense cap cita:', sum(not p['cites'] for p in paquets))

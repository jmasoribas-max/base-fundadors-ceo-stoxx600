#!/usr/bin/env python3
"""Compara els veredictes dels auditors amb la base (després de l'auditoria; els auditors no ho veuen)."""
import csv, glob, sys, collections, importlib.util
WT, A = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("ef", f"{WT}/estat/estat_files.py"); EF = importlib.util.module_from_spec(spec); spec.loader.exec_module(EF)
base = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/dades/base_isin_any_v8r3.csv', encoding='utf-8'))}
est = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{WT}/estat/estat_files.csv', encoding='utf-8'))}
mostra = {(r['isin'], r['any']): r for r in csv.DictReader(open(f'{A}/mostra.csv', encoding='utf-8'))}
LAB = {'1': '1', '0': '0', 'no_determinat': 'ND', 'NA_sense_ceo': 'NA'}
out = []
for f in sorted(glob.glob(f'{A}/resultats/a0*.csv')):
    for r in csv.DictReader(open(f, encoding='utf-8')):
        k = (r['isin'], r['any']); b = base[k]
        noms_b = [x for x in b['ceos'].split('|') if x]; noms_a = [x.strip() for x in r['ceo_auditor'].split('|') if x.strip()]
        def cas(a, bs): return any(EF.anomena(EF.norm(a), x) or EF.anomena(EF.norm(x), a) for x in bs)
        if not noms_a and not noms_b: ceo = 'igual'
        elif not noms_a: ceo = 'auditor_sense_ceo'
        elif all(cas(a, noms_b) for a in noms_a) and all(cas(x, noms_a) for x in noms_b): ceo = 'igual'
        elif any(cas(a, noms_b) for a in noms_a): ceo = 'parcial'
        else: ceo = 'diferent'
        fb, fa = LAB[b['FounderCEO']], r['founderceo_auditor'].strip()
        et = 'igual' if fa == fb else (f'auditor_ND' if fa == 'ND' else 'diferent')
        out.append(dict(isin=k[0], any=k[1], empresa=b['nom_panell'], estrat=mostra[k]['estrat'], ceos_base=b['ceos'], ceo_auditor=r['ceo_auditor'],
                        ceo=ceo, etiqueta_base=fb, etiqueta_auditor=fa, etiqueta=et, regles_base=b['regles'], c2_base=est[k]['c2_fundador'],
                        suport_auditor=r['suport'], prova_completa=r['prova_completa'], cobreix_31_10=r['ceo_cobreix_31_10'],
                        cites=f"{r['cites_literal']}/{r['cites_diferent']}/{r['cites_no_hi_es']}/{r['cites_inaccessible']}",
                        ids_amb_problema=r['ids_amb_problema'], confianca=r['confianca'], comprovacio_independent=r['comprovacio_independent'], detall=r['detall']))
with open(f'{A}/comparacio.csv', 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, fieldnames=list(out[0].keys())); w.writeheader(); w.writerows(out)
print(len(out), 'files;', 'CEO', dict(collections.Counter(o['ceo'] for o in out)), '; etiqueta', dict(collections.Counter(o['etiqueta'] for o in out)))
for o in out:
    if o['ceo'] != 'igual' or o['etiqueta'] != 'igual':
        print(f"- {o['isin']} {o['any']} {o['empresa'][:28]} [{o['estrat']}] CEO {o['ceo']}: base «{o['ceos_base']}» / auditor «{o['ceo_auditor']}»; etiqueta base {o['etiqueta_base']} / auditor {o['etiqueta_auditor']} ({o['suport_auditor']}); c2 {o['c2_base']}")

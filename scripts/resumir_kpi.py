#!/usr/bin/env python3
"""Resumen de KPI por modelo/operación/escenario de mediciones aportadas por el usuario.
No interpreta los XML de ArcGIS ni inventa tiempos.
"""
import csv, sys, math, statistics
from collections import defaultdict

def percentile95(xs):
    xs=sorted(xs)
    if len(xs)==1:return xs[0]
    r=.95*(len(xs)-1)
    lo=math.floor(r);hi=math.ceil(r)
    return xs[lo]+(r-lo)*(xs[hi]-xs[lo])

def main(path):
    groups=defaultdict(list)
    with open(path,encoding='utf-8-sig',newline='') as f:
        reader=csv.DictReader(f)
        for row in reader:
            raw=(row.get('duracion_segundos') or '').strip()
            if not raw:continue
            try: val=float(raw)
            except ValueError:raise SystemExit(f"Duración inválida: {raw!r}")
            if not math.isfinite(val) or val<0:raise SystemExit('Duraciones deben ser números finitos no negativos')
            key=(row.get('modelo',''),row.get('operacion',''),row.get('escenario',''))
            groups[key].append(val)
    if not groups:
        print('No hay tiempos capturados; el CSV incluido es una plantilla vacía.')
        return
    print('modelo,operacion,escenario,n,min_s,media_s,p95_s,max_s')
    for key,xs in sorted(groups.items()):
        print(','.join([*key,str(len(xs)),f'{min(xs):.6f}',f'{statistics.mean(xs):.6f}',f'{percentile95(xs):.6f}',f'{max(xs):.6f}']))

if __name__=='__main__':
    if len(sys.argv)!=2:raise SystemExit('Uso: python scripts/resumir_kpi.py ruta/resultados.csv')
    main(sys.argv[1])

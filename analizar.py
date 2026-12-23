from pathlib import Path
import csv
import json

ROOT = Path(__file__).resolve().parent

def load():
    with (ROOT / 'data/indicadores.csv').open(encoding='utf-8', newline='') as f:
        rows = [{k: int(v) if v.strip() else None for k, v in r.items()} for r in csv.DictReader(f)]
    if [r['year'] for r in rows] != list(range(2021, 2026)):
        raise ValueError('Período incompleto o desordenado')
    for r in rows:
        if any(v < 0 for v in r.values() if v is not None):
            raise ValueError('Valor negativo')
        if r['ros_fin'] + r['ros_nonfin'] != r['ros_total'] or r['ros_and_officio'] < r['ros_total']:
            raise ValueError('Identidad de reportes no válida')
    return rows

def change(a,b):
    return round(100 * (b-a)/a, 2)

def analyze(rows):
    a,b = rows[0],rows[-1]
    return {'period':[a['year'],b['year']],
            'ros_change_pct':change(a['ros_total'],b['ros_total']),
            'referrals_change_pct':change(a['referrals'],b['referrals']),
            'ros_total_period':sum(r['ros_total'] for r in rows),
            'referrals_total_period':sum(r['referrals'] for r in rows),
            'convicted_persons_period':sum(r['persons_convicted'] for r in rows),
            'ros_2025':b['ros_total'], 'referrals_2025':b['referrals'],
            'officio_2025':b['ros_and_officio']-b['ros_total'],
            'judicial_requests_change_24_25_pct':change(rows[-2]['judicial_requests'], b['judicial_requests']),
            'ros_growth_24_25_pct':change(rows[-2]['ros_total'],b['ros_total'])}

if __name__ == '__main__':
    result = analyze(load())
    (ROOT/'resultados.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))

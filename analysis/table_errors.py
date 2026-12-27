"""Why do some Table A1 values differ from their sources? Offset per nucleon, for the source each value was cited to."""
import csv, os
from masses import *
src = {'104Y': -53995, '112Mo': -57449, '115Tc': -55099, '95Ag': -59743.3, '152Ce': -58891, '153Ce': -54718}
A = load('20'); q = {r['nuclide']: r for r in csv.DictReader(open(os.path.join(D, 'qu2025_all.csv')))}
print('new column'); 
for n, v in src.items():
    r = q[n]; a = int(r['Z']) + int(r['N']); d = v - float(r['mass_excess_keV']); print(f'  {n}: offset {d:.1f} keV, per nucleon {d/a:.3f}')
print('all rows where a column or the difference is off by 0.9 to 1.4 keV per nucleon')
for r in q.values():
    a = int(r['Z']) + int(r['N'])
    for lab, x in (('AME column', -float(r['ame_check_keV'])), ('difference column', 1000 * float(r['sum_check']))):
        if .9 < abs(x) / a < 1.4: print(f"  {r['nuclide']:6} {lab}: {x:+.1f} keV, per nucleon {x/a:+.3f}")

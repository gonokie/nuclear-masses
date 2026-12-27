"""Replace Table A1 values with values read from the original papers. Writes data/verified_masses.csv."""
import csv, os
from masses import *
o = {r['nuclide']: r for r in csv.DictReader(open(os.path.join(D, 'original_values.csv')))}
A = load('20'); out = []
for r in csv.DictReader(open(os.path.join(D, 'new_masses.csv'))):
    n, k = r['nuclide'], (int(r['Z']), int(r['N'])); v = o.get(n)
    old = float(r['mass_excess_keV'])
    if v and abs(float(v['mass_excess_keV']) - old) > 6:
        print(f"{n}: table {old:.0f}, original {v['mass_excess_keV']}, shift {old-A[k][0]:+.0f} becomes {float(v['mass_excess_keV'])-A[k][0]:+.0f}")
    out.append(dict(nuclide=n, Z=k[0], N=k[1], mass_excess_keV=v['mass_excess_keV'] if v else old,
                    unc_keV=v['unc_keV'] if v else r['unc_keV'], source=v['source'] if v else 'Table A1 only'))
with open(os.path.join(D, 'verified_masses.csv'), 'w', newline='') as f:
    w = csv.DictWriter(f, out[0]); w.writeheader(); w.writerows(out)
print('from originals', len(o), 'table only', [r['nuclide'] for r in out if r['source'] == 'Table A1 only'])
rows = [(r['Z'], r['N'], *A[r['Z'], r['N']][:2], float(r['mass_excess_keV']), float(r['unc_keV'])) for r in out]
seen = {(58,94),(58,95),(59,97),(59,98)}
reg = [r for r in rows if in_region(*r[:2]) and r[:2] not in seen]
print('region shifts', [(r[0], r[1], round(r[4]-r[2])) for r in reg])
score('region without Ce-154 and Zr-106', [r for r in reg if r[:2] not in {(58,96),(40,66)}])
checked = {(r['Z'], r['N']) for r in out if r['source'] != 'Table A1 only'}
score('region, original values only', [r for r in reg if r[:2] in checked])
linked = {(71,83),(72,85),(74,87),(76,89),(78,91),(80,93),(73,85),(75,87),(77,89),(79,91),(71,80)}
score('all, linked counted once', [r for r in rows if r[:2] not in linked])
print('\n--- stress tests')
score('all, without Ir-165 (not measured in its source)', [r for r in rows if r[:2] != (77, 88)])
never = [r for r in reg if r[:2] in checked and r[:2] not in {(58,96),(40,66)}]
score('strictest: original value AND not seen beforehand', never)
flip = [r if r[:2] != (43,72) else (*r[:4], -56320.0, 316.0) for r in reg]
score('region, older Tc-115 value instead', flip)
print('chance each region shift is really positive, from measurement error alone:',
      [(r[0], r[1], round(.5 * (1 + math.erf((r[4]-r[2]) / r[5] / 2**.5)), 2)) for r in reg])

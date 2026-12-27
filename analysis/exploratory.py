"""Checks NOT in the preregistration: suspect rows and row listing."""
import csv, os, math
from masses import *
A = load('20'); R = []
for x in csv.DictReader(open(os.path.join(D, 'new_masses.csv'))):
    k = int(x['Z']), int(x['N']); e = A[k]
    R.append((x['nuclide'], (*k, e[0], e[1], float(x['mass_excess_keV']), float(x['unc_keV'])), float(x['sum_check']) * 1000, float(x['ame_check_keV'])))
print('nuclide shift err_est err_meas z region internal_mismatch ame_mismatch')
for n, r, s, a in sorted(R, key=lambda q: q[1][:2]):
    d = r[4] - r[2]
    print(f'{n:7}{d:+8.0f}{r[3]:6.0f}{r[5]:6.0f}{d/math.hypot(r[3],r[5]):+6.2f}  {"R" if in_region(*r[:2]) else " "} {s:+8.1f}{a:+9.1f}')
ok = [q[1] for q in R if abs(q[2]) <= 40 and abs(q[3]) <= 60]
print('dropped as suspect:', [q[0] for q in R if q[1] not in ok])
score('all, suspect rows dropped', ok)
score('region, suspect and known dropped', [r for r in ok if in_region(*r[:2]) and r[:2] not in {(58, 94), (58, 95), (59, 97), (59, 98)}])
nr = lambda r: r[0] < z_stable(r[0] + r[1])
score('neutron-rich, any mass', [r for r in ok if nr(r)]); score('proton-rich, any mass', [r for r in ok if not nr(r)])
print('\n--- blindness and independence checks')
KNOWN = {(58, 94), (58, 95), (59, 97), (59, 98)}
base = [q[1] for q in R if in_region(*q[1][:2]) and q[1][:2] not in KNOWN]
score('region, also dropping Ce-154 and Zr-106 (seen in searches beforehand)', [r for r in base if r[:2] not in {(58, 96), (40, 66)}])
linked = {(72,85),(74,87),(76,89),(78,91),(80,93),(73,85),(75,87),(77,89),(79,91),(71,80)}
score('all, decay-linked nuclei counted once', [q[1] for q in R if q[1][:2] not in linked])

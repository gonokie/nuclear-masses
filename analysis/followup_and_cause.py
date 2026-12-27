"""Score the 2024-2026 regional follow-up set, element-level sign test, and cause checks."""
import csv, math, os, statistics as st
from masses import D, C, load, in_region, score

A12, A16, A20 = load('12'), load('16'), load('20')

ver = [r for r in csv.DictReader(open(os.path.join(D, 'verified_masses.csv'))) if r['nuclide'] != '165Ir']
p24 = list(csv.DictReader(open(os.path.join(D, 'post2024_region.csv'))))

def to_rows(records):
    return [(int(r['Z']), int(r['N']), *A20[int(r['Z']), int(r['N'])][:2],
             float(r['mass_excess_keV']), float(r['unc_keV'])) for r in records]

r54 = to_rows(ver)
reg13 = [r for r in r54 if in_region(*r[:2])]
r12 = to_rows(p24)
comb25 = reg13 + r12
comb23 = [r for r in comb25 if r[:2] not in {(58, 94), (58, 95)}]

print('=== 2021-2024 independent H1 (dropping 11 Yb-linked and 5 Sn-linked) ===')
linked_yb = {(71,80),(71,83),(72,85),(73,85),(74,87),(75,87),(76,89),(77,89),(78,91),(79,91),(80,93)}
linked_sn = {(51,53),(52,55),(53,55),(54,57),(55,57)}
indep = [r for r in r54 if r[:2] not in linked_yb and r[:2] not in linked_sn]
score('H1 independent', indep)

print('\n=== 2024-2026 regional follow-up (n=12) ===')
score('Post-2024 follow-up', r12)
mae_raw = st.mean(abs(r[4] - r[2]) for r in r12)
mae_cor = st.mean(abs(r[4] - r[2] - C * r[3]) for r in r12)
print(f'Post-2024 MAE: raw={mae_raw:.1f} keV, corrected={mae_cor:.1f} keV, gain={mae_raw - mae_cor:+.1f} keV')

print('\n=== Combined 2021-2026 regional set ===')
score('Combined 25 (incl. 152,153Ce)', comb25)
score('Combined 23 (excl. 152,153Ce)', comb23)

by_z = {}
for r in comb25:
    by_z.setdefault(r[0], []).append(r[4] - r[2])
el_up = sum(st.mean(v) > 0 for v in by_z.values())
el_n = len(by_z)
p_el = sum(math.comb(el_n, k) for k in range(el_up, el_n + 1)) / 2 ** el_n
unanimous = sum(all(x > 0 for x in v) or all(x < 0 for x in v) for v in by_z.values())
multi = [v for v in by_z.values() if len(v) > 1]
multi_unanimous = sum(all(x > 0 for x in v) or all(x < 0 for x in v) for v in multi)
print(f'Element-level sign test: {el_up}/{el_n} heavier (one-sided p={p_el:.4f}), '
      f'unanimous chains: {unanimous}/{el_n} (multi-nuclide: {multi_unanimous}/{len(multi)})')

print('\n=== Cause check: nearest measured isotopic anchor uncertainty (post-2003, n=50) ===')
all_post03 = []
for name, X, Y in (('12->16', A12, A16), ('16->20', A16, A20)):
    for k, v in X.items():
        if v[2] and k in Y and not Y[k][2] and in_region(*k):
            z, n = k
            u_near = next((X[z, n - dn][1] for dn in (1, 2, 3, 4) if (z, n - dn) in X and not X[z, n - dn][2]), 999)
            all_post03.append((name, z, n, Y[k][0] - v[0], u_near))
for r in comb25:
    z, n = r[0], r[1]
    u_near = next((A20[z, n - dn][1] for dn in (1, 2, 3, 4) if (z, n - dn) in A20 and not A20[z, n - dn][2]), 999)
    all_post03.append(('20->26', z, n, r[4] - r[2], u_near))

trap = [x for x in all_post03 if x[4] <= 20]
nontrap = [x for x in all_post03 if x[4] > 20]
print(f'Anchor <= 20 keV: n={len(trap)}, heavier={sum(x[3] > 0 for x in trap)}/{len(trap)}, median={st.median(x[3] for x in trap):+.0f} keV')
print(f'Anchor >  20 keV: n={len(nontrap)}, heavier={sum(x[3] > 0 for x in nontrap)}/{len(nontrap)}, median={st.median(x[3] for x in nontrap):+.0f} keV')

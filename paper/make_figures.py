"""Builds the figures, the prediction table and the numbers quoted in the paper."""
import csv, os, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, '..', 'analysis'))
from masses import *
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
plt.rcParams.update({'font.family': 'serif', 'mathtext.fontset': 'cm', 'font.size': 8, 'axes.spines.top': False, 'axes.spines.right': False,
    'axes.edgecolor': '#666666', 'xtick.color': '#666666', 'ytick.color': '#666666', 'axes.labelcolor': '#191919', 'text.color': '#191919', 'pdf.fonttype': 42})
UP, DOWN, MUTED = '#f47230', '#257de0', '#666666'
SYM = dict(zip(range(36, 60), 'Kr Rb Sr Y Zr Nb Mo Tc Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr'.split()))
A = load('20')
new = [(r['nuclide'], int(r['Z']), int(r['N']), float(r['mass_excess_keV']), float(r['unc_keV'])) for r in csv.DictReader(open(os.path.join(D, 'verified_masses.csv'))) if r['nuclide'] != '165Ir']
KNOWN = {(58, 94), (58, 95)}
reg = sorted([(n, z, k, m - A[z, k][0], A[z, k][1], u) for n, z, k, m, u in new if in_region(z, k)], key=lambda r: (r[1], r[2]))
name = lambda n: r'$^{%s}$%s' % (''.join(c for c in n if c.isdigit()), ''.join(c for c in n if c.isalpha()))
# figure 1: shifts in the region
fig, ax = plt.subplots(figsize=(3.4, 3.1))
for i, (n, z, k, d, s, u) in enumerate(reversed(reg)):
    ax.barh(i, 2 * s, left=-s, height=.62, color='#e4e4e4', lw=0)
    ax.errorbar(d, i, xerr=u, fmt='o', ms=5, color=UP, mfc='white' if (z, k) in KNOWN else UP, elinewidth=1.2, capsize=0)
ax.axvline(0, color=MUTED, lw=.8); ax.set_yticks(range(len(reg)), [name(r[0]) for r in reversed(reg)]); ax.tick_params(axis='y', length=0)
ax.set_xlim(-560, 860); ax.set_xlabel('measured minus estimated mass (keV)')
i = len(reg) - 1 - [r[0] for r in reg].index('115Tc'); ax.annotate(r'error $\pm$874', (697, i), (697, i + .45), ha='center', fontsize=6.5, color=MUTED)
fig.tight_layout(pad=.4); fig.savefig(os.path.join(H, 'fig', 'region.pdf')); fig.savefig(os.path.join(H, 'fig', 'region.png'), dpi=170)
# figure 2: chart of nuclides, later tables only
pts = [(k[1], k[0], m - v[0]) for z0 in [None] for (_, zz, nn, m, u) in new for k, v in [((zz, nn), A[zz, nn])]]
hist = {}
for a, b in (('03', '12'), ('12', '16'), ('16', '20')):
    X, Y = load(a), load(b); q = [(k, Y[k][0] - v[0], v[1], Y[k][1]) for k, v in X.items() if v[2] and k in Y and not Y[k][2]]; hist[a] = q
    if a != '03': pts += [(k[1], k[0], d) for k, d, *_ in q]
fig, ax = plt.subplots(figsize=(3.4, 2.7))
meas = [k for k, v in A.items() if not v[2]]; ax.scatter([k[1] for k in meas], [k[0] for k in meas], s=1.6, marker='s', color='#dedede', lw=0)
for lab, c, mk, f in (('heavier than estimated', UP, '^', lambda d: d > 0), ('lighter than estimated', DOWN, 'v', lambda d: d <= 0)):
    q = [p for p in pts if f(p[2])]; ax.scatter([p[0] for p in q], [p[1] for p in q], s=17, zorder=3, marker=mk, color=c, edgecolor='white', lw=.4, label=lab)
rg = [k for k in A if in_region(*k)]; ax.scatter([k[1] for k in rg], [k[0] for k in rg], s=1.6, marker='s', color='#8a8a8a', lw=0, zorder=1.5)
ax.text(98, 38, 'test region\n(darker grey)', fontsize=7, color=MUTED)
ax.legend(frameon=False, fontsize=7, loc='upper left', handletextpad=.2); ax.set_xlabel('neutrons $N$'); ax.set_ylabel('protons $Z$')
fig.tight_layout(pad=.4); fig.savefig(os.path.join(H, 'fig', 'chart.pdf')); fig.savefig(os.path.join(H, 'fig', 'chart.png'), dpi=170)
# predictions
done = {(z, k) for _, z, k, *_ in new}
pred = [(SYM[k[0]], k[0], k[1], sum(k), v[0], v[1], round(v[0] + C * v[1])) for k, v in sorted(A.items()) if v[2] and in_region(*k) and k not in done]
with open(os.path.join(D, 'predictions.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow('element Z N A ame2020_estimate_keV quoted_error_keV corrected_keV note'.split())
    for p in pred: w.writerow([*p[:4], round(p[4]), round(p[5]), p[6], 'measured in arXiv:2612.07157, known before' if p[1:3] == (56, 95) else ''])
print('predictions', len(pred), 'elements', len({p[1] for p in pred}))
for n, z, k, d, s, u in reg: print(f'{name(n)} & {A[z,k][0]:.0f} & {s:.0f} & {A[z,k][0]+d:.0f} & {u:.1f} & {d:+.0f}')
for a, q in hist.items():
    for lab, qq in (('all', q), ('region', [x for x in q if in_region(*x[0])])): print(a, lab, len(qq), 'within', sum(abs(d) <= math.hypot(s, u) for _, d, s, u in qq), 'heavier', sum(d > 0 for _, d, *_ in qq))
r = [x for x in reg if (x[1], x[2]) not in KNOWN]; print('MAE', st.mean(abs(x[3]) for x in r), st.mean(abs(x[3] - C * x[4]) for x in r), 'median', st.median(x[3] for x in r))
out = [(n, z, k, m - A[z, k][0]) for n, z, k, m, u in new if not in_region(z, k)]; print('outside region', len(out), 'heavier', sum(x[3] > 0 for x in out))

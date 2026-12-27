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
p24 = [(r['nuclide'], int(r['Z']), int(r['N']), float(r['mass_excess_keV']), float(r['unc_keV']), r['source']) for r in csv.DictReader(open(os.path.join(D, 'post2024_region.csv')))]
KNOWN = {(58, 94), (58, 95)}
reg24 = [(n, z, k, m - A[z, k][0], A[z, k][1], u, '2021-24') for n, z, k, m, u in new if in_region(z, k)]
reg26 = [(n, z, k, m - A[z, k][0], A[z, k][1], u, '2024-26') for n, z, k, m, u, _ in p24]
reg_all = sorted(reg24 + reg26, key=lambda r: (r[1], r[2]))
name = lambda n: r'$^{%s}$%s' % (''.join(c for c in n if c.isdigit()), ''.join(c for c in n if c.isalpha()))

# figure 1: shifts for all 25 regional nuclei (2021-2024 test set + 2024-2026 follow-up)
fig, ax = plt.subplots(figsize=(3.45, 5.1))
for i, (n, z, k, d, s, u, grp) in enumerate(reversed(reg_all)):
    ax.barh(i, 2 * s, left=-s, height=.64, color='#e6e6e6', lw=0)
    col = UP if d > 0 else DOWN
    mk = 'o' if grp == '2021-24' else 'D'
    ms = 4.6 if grp == '2021-24' else 4.2
    mfc = 'white' if (z, k) in KNOWN else col
    ax.errorbar(d, i, xerr=u, fmt=mk, ms=ms, color=col, mfc=mfc, elinewidth=1.1, capsize=0, zorder=3)
ax.axvline(0, color=MUTED, lw=.8)
ax.set_yticks(range(len(reg_all)), [name(r[0]) for r in reversed(reg_all)])
ax.tick_params(axis='y', length=0, labelsize=7.5)
ax.set_xlim(-560, 860); ax.set_xlabel('measured minus estimated mass (keV)')
i = len(reg_all) - 1 - [r[0] for r in reg_all].index('115Tc')
ax.annotate('error \u00b1874 keV (clipped)', (697, i), (565, i + .48), ha='center', fontsize=6.3, color=MUTED)
# legend entries
ax.plot([], [], 'o', ms=4.6, color=UP, label='2021-2024 test')
ax.plot([], [], 'o', ms=4.6, color=UP, mfc='white', label='excluded (known)')
ax.plot([], [], 'D', ms=4.2, color=UP, label='2024-2026 (heavier)')
ax.plot([], [], 'D', ms=4.2, color=DOWN, label='2024-2026 (lighter)')
ax.legend(frameon=False, fontsize=6.3, loc='lower right', handletextpad=.25, borderpad=.2)
fig.tight_layout(pad=.4); fig.savefig(os.path.join(H, 'fig', 'region.pdf')); fig.savefig(os.path.join(H, 'fig', 'region.png'), dpi=170)

# figure 2: chart of nuclides, post-2003 tables + 2021-2026 data
pts = [(k[1], k[0], m - v[0]) for (_, zz, nn, m, u) in new for k, v in [((zz, nn), A[zz, nn])]]
pts += [(nn, zz, m - A[zz, nn][0]) for (_, zz, nn, m, u, _) in p24]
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

# predictions table (keeping all 120 post-2024 rows, flagging the 12 measured in 2024-2026)
done = {(z, k) for _, z, k, *_ in new}
p24_notes = {(z, k): f'measured in {src} (2024-2026 follow-up)' for _, z, k, _, _, src in p24}
pred = [(SYM[k[0]], k[0], k[1], sum(k), v[0], v[1], round(v[0] + C * v[1])) for k, v in sorted(A.items()) if v[2] and in_region(*k) and k not in done]
with open(os.path.join(D, 'predictions.csv'), 'w', newline='') as f:
    w = csv.writer(f); w.writerow('element Z N A ame2020_estimate_keV quoted_error_keV corrected_keV note'.split())
    for p in pred: w.writerow([*p[:4], round(p[4]), round(p[5]), p[6], p24_notes.get(p[1:3], '')])
print('predictions', len(pred), 'flagged as measured in 2024-2026:', sum(p[1:3] in p24_notes for p in pred))

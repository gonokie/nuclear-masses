"""Extract Table A1 of arXiv 2505.09914v2 into data/qu2025_all.csv and data/new_masses.csv.

usage: python3 extract_qu.py saved_page.html
The table gives binding energies in MeV. Mass excess = Z*7288.971 + N*8071.318 - B (keV).
"""
import csv, html, os, re, statistics as st, sys
import masses
SYM = ('n H He Li Be B C N O F Ne Na Mg Al Si P S Cl Ar K Ca Sc Ti V Cr Mn Fe Co Ni Cu Zn Ga Ge As Se Br Kr Rb Sr Y Zr Nb Mo Tc '
 'Ru Rh Pd Ag Cd In Sn Sb Te I Xe Cs Ba La Ce Pr Nd Pm Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta W Re Os Ir Pt Au Hg Tl Pb Bi Po At '
 'Rn Fr Ra Ac Th Pa U Np Pu Am Cm Bk Cf Es Fm Md No Lr Rf Db Sg Bh Hs Mt Ds Rg Cn Nh Fl Mc Lv Ts Og').split()
def text(x):
    x = re.sub(r'<annotation.*?</annotation>', '', x, flags=re.S)
    return re.sub(r'\s+', '', html.unescape(re.sub('<[^>]+>', '', x))).replace('−', '-')
t = open(sys.argv[1], encoding='utf8').read()
tab = [x for x in re.findall(r'<table[^>]*ltx_tabular.*?</table>', t, re.S) if 'Nucl' in x][0]
ame, rows, bad = masses.load('20'), [], []
for r in re.findall(r'<tr.*?</tr>', tab, re.S)[1:]:
    c = [text(x) for x in re.findall(r'<t[dh].*?</t[dh]>', r, re.S)]
    m = re.match(r'(\d+)([A-Z][a-z]?)$', c[0]) if c else None
    a = re.match(r'#?([\d.]+)\(([\d.]+)\)', c[1]) if m else None
    b = re.match(r'(#?)([\d.]+)#?\(([\d.]+)#?\)', c[2]) if m else None
    if not (m and a and b): bad.append(c); continue
    A = int(m[1]); Z = SYM.index(m[2]); N = A - Z
    me = lambda B: Z * 7288.971 + N * 8071.318 - 1000 * float(B)
    rows.append(dict(nuclide=c[0], Z=Z, N=N, mass_excess_keV=round(me(a[1]), 2), unc_keV=round(1000 * float(a[2]), 2),
                     ame_est=int(b[1] == '#'), ame_check_keV=round(me(b[2]) - ame[Z, N][0], 2),
                     sig_check_keV=round(1000*float(b[3]) - ame[Z, N][1], 2), sum_check=round(float(b[2])+float(c[3])-float(a[1]),5)))
print(len(rows), 'rows,', len(bad), 'unparsed', bad[:5])
print('estimated by paper', sum(r['ame_est'] for r in rows), 'by our table', sum(ame[r['Z'], r['N']][2] for r in rows),
      'disagree', [r['nuclide'] for r in rows if r['ame_est'] != ame[r['Z'], r['N']][2]])
print('duplicates', len(rows) - len({(r['Z'], r['N']) for r in rows}))
ch = [r['ame_check_keV'] for r in rows]
print('AME column minus our AME mass, keV: median', st.median(ch), 'min', min(ch), 'max', max(ch))
print('large mismatches', [(r['nuclide'], r['ame_check_keV'], r['ame_est']) for r in rows if abs(r['ame_check_keV'] - st.median(ch)) > 20])
print('sigma mismatches', [(r['nuclide'], r['sig_check_keV']) for r in rows if abs(r['sig_check_keV']) > 2])
print('difference column mismatches', [(r['nuclide'], r['sum_check']) for r in rows if abs(r['sum_check']) > .001])
d = os.path.join(masses.D)
for name, q in (('qu2025_all.csv', rows), ('new_masses.csv', [r for r in rows if ame[r['Z'], r['N']][2]])):
    with open(os.path.join(d, name), 'w', newline='') as f:
        w = csv.DictWriter(f, rows[0]); w.writeheader(); w.writerows(q)

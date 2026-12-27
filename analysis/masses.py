"""Load AME tables and score estimated ('#') masses against later measurements.

python3 masses.py seen            reproduce the exploratory numbers
python3 masses.py test new.csv    score AME2020 estimates (columns: Z,N,mass_excess_keV,unc_keV)
"""
import csv, math, os, random, statistics as st, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data')
FILES = {'03': 'mass.mas03', '12': 'mass.mas12', '16': 'mass16.txt', '20': 'mass_1.mas20.txt'}
C = 0.57   # frozen correction, in units of the quoted sigma. See docs/preregistration.md

def load(y):
    m1, u1 = (42, 54) if y == '20' else (41, 52)
    out = {}
    for l in open(os.path.join(D, FILES[y]), encoding='latin1'):
        try:
            N, Z, A = int(l[4:9]), int(l[9:14]), int(l[14:19])
            if N + Z != A: continue
            m, u = l[28:m1], l[m1:u1]
            out[Z, N] = (float(m.replace('#', '.')), float(u.replace('#', '.')), '#' in m)
        except ValueError:
            continue
    return out

def z_stable(A):
    return min(range(1, A), key=lambda z: abs(z - A / (1.98 + 0.0155 * A ** (2 / 3))))

def in_region(Z, N):
    A = Z + N
    return 101 <= A <= 160 and Z < z_stable(A)

def score(name, rows):
    """rows: (Z, N, estimate, sigma, measured, sigma_measured)"""
    n = len(rows)
    if not n: print(name, 'n=0'); return
    d = [r[4] - r[2] for r in rows]
    z = [x / math.hypot(r[3], r[5]) for x, r in zip(d, rows)]
    up = sum(x > 0 for x in d); nz = sum(x != 0 for x in d)
    p = sum(math.comb(nz, k) for k in range(up, nz + 1)) / 2 ** nz
    gain = [abs(x) - abs(x - C * r[3]) for x, r in zip(d, rows)]
    el = {}
    for r, g in zip(rows, gain): el.setdefault(r[0], []).append(g)
    rnd = random.Random(1); ks = list(el); bs = []
    for _ in range(10000):
        s = [g for k in rnd.choices(ks, k=len(ks)) for g in el[k]]
        bs.append(sum(s) / len(s))
    bs.sort()
    print(f'{name}: n={n}, elements={len(el)}, within 1 sigma={100*sum(abs(x)<=1 for x in z)/n:.0f}%, '
          f'beyond 2={100*sum(abs(x)>2 for x in z)/n:.0f}%, heavier={up}/{nz} (one-sided p={p:.3g}), '
          f'median shift={st.median(d):+.0f} keV, mean abs error={st.mean(map(abs, d)):.0f} keV, '
          f'gain from correction={st.mean(gain):+.0f} keV [{bs[250]:+.0f}, {bs[9749]:+.0f}]')

if __name__ == '__main__':
    if sys.argv[1:] == ['seen']:
        for a, b in (('03', '12'), ('12', '16'), ('16', '20')):
            A, B = load(a), load(b)
            r = [(*k, v[0], v[1], *B[k][:2]) for k, v in A.items() if v[2] and k in B and not B[k][2]]
            score(f'AME{a}->AME{b} all', r)
            score(f'AME{a}->AME{b} region', [x for x in r if in_region(*x[:2])])
    elif len(sys.argv) == 3 and sys.argv[1] == 'test':
        A = load('20'); r = []
        for x in csv.DictReader(open(sys.argv[2])):
            k = int(x['Z']), int(x['N'])
            if k in A and A[k][2]:
                r.append((*k, *A[k][:2], float(x['mass_excess_keV']), float(x['unc_keV'])))
        seen = {(58, 94), (58, 95), (59, 97), (59, 98)}
        score('H1 all', r)
        reg = [x for x in r if in_region(*x[:2])]
        score('H2/H3 region', [x for x in reg if x[:2] not in seen])
        score('region including the 4 already-known nuclei', reg)
    else: sys.exit(__doc__)

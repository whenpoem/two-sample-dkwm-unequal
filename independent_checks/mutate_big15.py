import sys, csv
from fractions import Fraction as Q
sys.path.insert(0, ".")
import middle_certificate as mc
rows=list(csv.DictReader(open("middle_witnesses.csv",newline="")))
def run(mut):
    worst=None; fails=0
    for r in rows:
        m=int(r['m']); a,b,lo,hi,k=(Q(r[x]) for x in ('a','b','lo','hi','kappa')); j=bool(int(r['joint']))
        if mut=="m10000": m=10000
        if mut=="m12000": m=12000
        try:
            C,D=mc.localized_effective(m,a,b,lo,hi,k,retain_entropy=True)
            x,y=mc.middle_band(m,a,b,lo,hi,k,j)
            if mut=="noO":
                O=mc.window_gain(m,a,b,lo,hi,D,k); y=y-O
        except AssertionError:
            fails+=1; continue
        ratio=float(y/x)
        if ratio<=1: fails+=1
        if worst is None or ratio<worst[0]: worst=(ratio,r['a'],r['b'],r['lo'],r['hi'])
    print(mut, "bands:",len(rows),"failing:",fails,"min gain/cost:",worst)
for mut in sys.argv[1:]: run(mut)

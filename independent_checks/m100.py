import math, sys
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from engine import scan
for m in (50, 100, 150, 200):
    r2 = scan(m, 2*m, math.log(2), 8.0, "two")
    r1 = scan(m, 2*m, 0.05, 8.0, "one")
    print(m, 2*m, r2, r1)

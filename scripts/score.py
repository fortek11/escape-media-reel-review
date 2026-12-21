"""Compute an editorial score from the reviewer's observations."""
import argparse
from decimal import Decimal as D, ROUND_HALF_UP

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("duration", type=D)
p.add_argument("marks", nargs=20, choices=["0", "2.5", "5", "auto", "?"])
p.add_argument("--beats", nargs="*", type=D, default=[])
a = p.parse_args()
times = [D(0), *a.beats, a.duration]
if not all(t.is_finite() for t in times) or any(x >= y for x,y in zip(times,times[1:])):
    p.error("Require 0 < ordered renewal times < positive duration")
if a.marks[8] not in ("auto","?") or "auto" in a.marks[:8]+a.marks[9:]:
    p.error("Only check 9 uses auto or ?")
if a.marks[8] == "auto":
    gaps = [y-x for x,y in zip(times,times[1:])]
    overdue = sum(max(0,g-10) for g in gaps)
    a.marks[8] = str(5*(a.duration-overdue)/a.duration)
    print("Gaps (s)", *gaps, "Overdue (s)", overdue)
def report(name, values, step):
    lower = sum((D(x) for x in values if x != "?"),D(0))
    upper = lower + 5*values.count("?")
    bounds = [lower,upper] if lower != upper else [lower]
    print(name, "–".join(str(x.quantize(D(step), rounding=ROUND_HALF_UP)) for x in bounds), "/", 5*len(values))
for name,start,end in [('Hook',0,4),('Body',4,8),('Pacing',8,11),('Sharing',11,15),('Trust',15,17),('CTA',17,20)]:
    report(name,a.marks[start:end],"0.01")
report("Provisional" if "?" in a.marks else "Total",a.marks,"1")
print("Known checks",20-a.marks.count("?"),"/ 20")

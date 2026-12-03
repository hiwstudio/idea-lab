import json, statistics as st, sys
sys.stdout.reconfigure(encoding="utf-8")
C = json.load(open("channels.json"))
def med(x): return int(st.median(x)) if x else 0
print("%-26s %-10s %8s %5s %6s %9s %9s %9s %5s" % ("channel","created","subs","n","short%","med_last50","dec_med","off_med","dec/off"))
for c in sorted(C, key=lambda c: -c["subs"]):
    v = [x for x in c["vids"] if x["pub"] >= "2025-01-01"]
    if len(v) < 10: continue
    last = c["vids"][:50]
    dec = [x["views"] for x in v if x["pub"][5:7] in ("12",) or x["pub"][5:10] <= "01-06" and x["pub"][5:7]=="01"]
    off = [x["views"] for x in v if x["pub"][5:7] in ("02","03","05","06","07","08","09","10")]
    sh = sum(1 for x in last if x["sec"] <= 180) / max(1, len(last))
    r = (med(dec) / med(off)) if med(off) and dec else 0
    print("%-26s %-10s %8d %5d %5.0f%% %9d %9d %9d %5.1f %s" % (c["title"][:26], c["created"], c["subs"], len(v), sh*100, med([x["views"] for x in last]), med(dec), med(off), r, ",".join(c["lanes"])))

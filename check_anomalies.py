import csv, glob, os

for path in sorted(glob.glob(os.path.join("data", "raw", "*.csv"))):
    with open(path, "r", encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f))
    headers = rows[0]
    data = rows[1:]
    ws = {h: 0 for h in headers}
    for r in data:
        for i, h in enumerate(headers):
            if i < len(r) and r[i] != r[i].strip():
                ws[h] += 1
    print(os.path.basename(path), "whitespace_cells:", {k: v for k, v in ws.items() if v > 0})

with open(os.path.join("data", "raw", "order_lines.csv"), "r", encoding="utf-8-sig", newline="") as f:
    ol = list(csv.reader(f))
ol_h = ol[0]
q_idx = ol_h.index("Quantity")
p_idx = ol_h.index("UnitPriceKES")
d_idx = ol_h.index("DiscountPct")
s_idx = ol_h.index("ShippingKES")
print("order_lines bad/zero qty:", sum(1 for r in ol[1:] if float(r[q_idx]) <= 0))
print("order_lines bad/zero price:", sum(1 for r in ol[1:] if float(r[p_idx]) <= 0))
print("order_lines neg shipping:", sum(1 for r in ol[1:] if float(r[s_idx]) < 0))
print("order_lines blank discount:", sum(1 for r in ol[1:] if r[d_idx].strip() == ""))

with open(os.path.join("data", "raw", "returns.csv"), "r", encoding="utf-8-sig", newline="") as f:
    ret = list(csv.reader(f))
ret_h = ret[0]
rq_idx = ret_h.index("ReturnQty")
rr_idx = ret_h.index("ReturnReason")
print("returns bad/zero qty:", sum(1 for r in ret[1:] if float(r[rq_idx]) <= 0))
print("returns reasons:", sorted(set(r[rr_idx] for r in ret[1:])))
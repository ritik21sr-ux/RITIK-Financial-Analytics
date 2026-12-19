"""Generate a small, seeded, fictional month-end dataset with planted issues.

Everything here is synthetic. Run:  python scripts/generate_data.py
"""
import csv
import random
from datetime import date, timedelta
from pathlib import Path

SEED = 2026
OUT = Path(__file__).resolve().parents[1] / "data"
OUT.mkdir(exist_ok=True)
rng = random.Random(SEED)
MONTH_START = date(2026, 10, 1)


def d(offset):
    return MONTH_START + timedelta(days=offset)


def write(name, header, rows):
    with open(OUT / name, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


# ---------- cash book vs bank statement ----------
vendors = ["Eastern Packaging", "Ganga Logistics", "Howrah Steel", "Sunrise Stationers",
           "Delta Cloud Services", "Metro Utilities", "Anand Facility Mgmt", "Orbit Print"]
book, bank = [], []
for i in range(1, 61):
    day = rng.randint(0, 27)
    amt = -round(rng.uniform(8_000, 160_000), 2)
    ref = f"PAY{i:04d}"
    desc = f"{rng.choice(vendors)} invoice payment"
    book.append([d(day), ref, desc, amt])
    bank.append([d(day + rng.randint(0, 2)), ref, desc, amt])
for i in range(1, 26):
    day = rng.randint(0, 27)
    amt = round(rng.uniform(25_000, 400_000), 2)
    ref = f"RCT{i:04d}"
    desc = f"Customer receipt {i}"
    book.append([d(day), ref, desc, amt])
    bank.append([d(day + rng.randint(0, 1)), ref, desc, amt])

# planted: 4 cheques issued, not yet presented (in book, not in bank)
for i, amt in enumerate([-45_200.00, -118_750.00, -32_400.00, -76_000.00], start=1):
    book.append([d(27 + i % 3), f"CHQ{i:04d}", "Cheque issued, not presented", amt])
# planted: 2 deposits in transit
for i, amt in enumerate([210_000.00, 96_500.00], start=1):
    book.append([d(29), f"DIT{i:04d}", "Deposit in transit", amt])
# planted: bank items not in books
bank.append([d(30), "BNK-CHG", "Bank charges incl GST", -1_180.00])
bank.append([d(30), "BNK-INT", "Interest credited", 850.00])
bank.append([d(18), "UPI-7781", "UPI credit unidentified", 23_600.00])
# planted: 2 amount mismatches (keying errors in the book)
for idx in (7, 31):
    book[idx][3] = round(book[idx][3] + 900.00 if book[idx][3] < 0 else book[idx][3] - 900.00, 2)

book.sort(key=lambda r: (r[0], r[1]))
bank.sort(key=lambda r: (r[0], r[1]))
write("cash_book.csv", ["date", "ref", "description", "amount"], book)
write("bank_statement.csv", ["date", "ref", "description", "amount"], bank)

# ---------- vendor payments (with planted duplicates) ----------
pay = []
for i in range(1, 71):
    v = rng.choice(vendors)
    amt = round(rng.uniform(10_000, 150_000), 2)
    pay.append([f"PV{i:04d}", v, f"INV-{rng.randint(1000, 9999)}", d(rng.randint(0, 27)), amt])
dup_src = [pay[4], pay[22]]
for n, src in enumerate(dup_src, start=1):
    pay.append([f"PV{70 + n:04d}", src[1], src[2], src[3] + timedelta(days=rng.randint(2, 6)), src[4]])
write("vendor_payments.csv", ["voucher", "vendor", "invoice_no", "pay_date", "amount"], pay)

# ---------- budget vs actual, 3 months x cost centres ----------
lines = [("Revenue", "Sales", 9_000_000), ("COGS", "Direct materials", 5_400_000),
         ("Opex", "Salaries", 1_300_000), ("Opex", "Marketing", 380_000),
         ("Opex", "Cloud and software", 220_000), ("Opex", "Travel", 110_000),
         ("Opex", "Utilities", 90_000), ("Opex", "Professional fees", 150_000)]
rows = []
for m in (8, 9, 10):
    for kind, name, base in lines:
        budget = base * (1 + 0.01 * (m - 8))
        drift = rng.uniform(-0.04, 0.04)
        if (name, m) == ("Marketing", 10):
            drift = 0.27
        if (name, m) == ("Cloud and software", 10):
            drift = 0.18
        if (name, m) == ("Sales", 10):
            drift = -0.12
        actual = budget * (1 + drift)
        rows.append([f"2026-{m:02d}", kind, name, round(budget), round(actual)])
write("budget_vs_actual.csv", ["month", "type", "line", "budget", "actual"], rows)
print("data written to", OUT)

"""Generate fictitious sample bank, GL and AP data for the demo."""
import csv, random
from pathlib import Path

def write(path, rows):
    path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
    with path.open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

def generate(out="data"):
    rng=random.Random(20261220);bank=[];gl=[]
    for i in range(1,16):
        ref=f"NSR-202610-{i:03d}";amt=rng.randint(2500,85000)
        bank.append({"id":f"B{i:03d}","reference":ref,"amount_inr":amt,"counterparty":f"Counterparty {i%5+1}"})
        if i not in (4,9): gl.append({"id":f"G{i:03d}","reference":ref,"amount_inr":amt-(150 if i==7 else 0),"counterparty":f"Counterparty {i%5+1}"})
    bank.append({**bank[2],"id":"B016"})
    gl.append({"id":"G016","reference":"","amount_inr":6400,"counterparty":"Unknown"})
    ap=[]
    for i in range(1,10):
        ap.append({"payment_id":f"PAY-{i:03d}","vendor_id":f"VEN-{i%4+1}","invoice_no":f"INV-{i:04d}","amount_inr":rng.randint(3000,50000)})
    ap.append({**ap[3],"payment_id":"PAY-010"})
    base=Path(out);write(base/"bank_statement.csv",bank);write(base/"gl_ledger.csv",gl);write(base/"ap_payments.csv",ap)
    return base

if __name__=="__main__": print("Generated demo data in",generate())

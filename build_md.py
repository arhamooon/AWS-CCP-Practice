#!/usr/bin/env python3
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON = ROOT / "dist" / "questions.json"
OUT = ROOT / "dist" / "bank-lengkap.md"

DOMAINS = {
    1: "Cloud Concepts (24%)",
    2: "Security & Compliance (30%)",
    3: "Cloud Technology & Services (34%)",
    4: "Billing, Pricing & Support (12%)",
}

def main():
    bank = json.loads(JSON.read_text(encoding="utf-8"))
    lines = ["# Bank Soal AWS CLF-C02\n",
             f"Total: {len(bank)} soal\n"]
    for d, name in DOMAINS.items():
        sub = [q for q in bank if q["d"] == d]
        lines.append(f"\n## Domain {d} — {name} ({len(sub)} soal)\n")
        for q in sub:
            lines.append(f"\n### {q['id']} · Objektif {q['o']}\n")
            lines.append(q["q"] + "\n")
            for o in q["opts"]:
                lines.append(f"- {o['k']}. {o['v']}")
            lines.append(f"\n**Jawaban:** {', '.join(q['a'])}\n")
            lines.append(f"**Pembahasan:** {q['e']}\n")
    OUT.write_text("\n".join(lines), encoding="utf-8")
    print(f"✓ {OUT}")

if __name__ == "__main__":
    main()

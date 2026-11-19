#!/usr/bin/env python3
"""Suntik dist/questions.json ke template practice.html."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
JSON = ROOT / "dist" / "questions.json"
HTML = ROOT / "practice.html"

def main():
    if not JSON.exists():
        raise SystemExit("Jalankan tools/parse_bank.py dulu.")
    bank = json.loads(JSON.read_text(encoding="utf-8"))
    html = HTML.read_text(encoding="utf-8")
    start = "const BANK = ["
    i = html.find(start)
    if i < 0:
        raise SystemExit("Marker 'const BANK = [' tidak ditemukan di practice.html.")
    j = html.find("];", i) + 2
    new = "const BANK = " + json.dumps(bank, ensure_ascii=False, separators=(",",":")) + ";"
    HTML.write_text(html[:i] + new + html[j:], encoding="utf-8")
    print(f"✓ {len(bank)} soal disuntik ke {HTML}")

if __name__ == "__main__":
    main()

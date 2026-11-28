"""Detect short chains of transfers through intermediary accounts."""

from __future__ import annotations

from collections import defaultdict

def analyze(rows, threshold=24):
    out = defaultdict(list)
    for i, row in enumerate(rows):
        out[str(row.get("from", ""))].append((row.get("to"), abs(float(row.get("amount", 0))), i))
    chains = []
    for sender, edges in out.items():
        for mid, amount, i1 in edges:
            for final, amount2, i2 in out.get(mid, []):
                if mid == sender or final == sender:
                    continue
                if abs(amount2 - amount) / max(amount, 1e-9) <= 0.1:
                    chains.append({"path": [sender, mid, final], "amount": round(amount, 2),
                                   "steps": [i1, i2]})
    return {"summary": f"{len(chains)} layering chains", "chains": chains[:50]}

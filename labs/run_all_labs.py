#!/usr/bin/env python3
"""Run all deterministic Zero-GPU labs and export data/exports/lab-verification-results.json."""
from __future__ import annotations

import importlib.util
import json
from datetime import datetime, timezone
from pathlib import Path


def main() -> int:
    labs_dir = Path(__file__).resolve().parent
    root = labs_dir.parent
    results = []
    for path in sorted(labs_dir.glob("lab*.py")):
        spec = importlib.util.spec_from_file_location(path.stem, path)
        if spec is None or spec.loader is None:
            continue
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        res = mod.simulate()
        results.append(res)
        print(f"PASS {res['lab_id']}: {res['metrics']}")

    out_path = root / "data" / "exports" / "lab-verification-results.json"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    payload = {
        "generated_at": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "labs_passed": len(results),
        "labs": results,
    }
    out_path.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(results)} lab results to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

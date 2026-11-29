"""Create a synthetic JSON fixture for local UI/API development."""

import json
from pathlib import Path


def main() -> None:
    output = Path("db/seeds/demo-patients.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    cases = [
        {
            "patient_id": f"DEMO-{index:03d}",
            "display_name": f"Synthetic Patient {index}",
            "note": "Synthetic fixture only; not for clinical use.",
        }
        for index in range(1, 4)
    ]
    output.write_text(json.dumps(cases, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {len(cases)} synthetic fixtures to {output}")


if __name__ == "__main__":
    main()

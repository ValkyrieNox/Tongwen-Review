from __future__ import annotations

import json
import sys
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parent
DATASET_ROOT = SCRIPT_ROOT.parent
if str(DATASET_ROOT) not in sys.path:
    sys.path.insert(0, str(DATASET_ROOT))

from pipeline.l2 import build_l2


def main() -> None:
    summary = build_l2(DATASET_ROOT)
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()


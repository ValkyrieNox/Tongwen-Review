from __future__ import annotations

import json
import sys
from pathlib import Path


SCRIPT_ROOT = Path(__file__).resolve().parent
DATASET_ROOT = SCRIPT_ROOT.parent
if str(DATASET_ROOT) not in sys.path:
    sys.path.insert(0, str(DATASET_ROOT))

from pipeline.l0 import build_l0
from pipeline.l1 import build_l1
from pipeline.l2 import build_l2
from pipeline.l3 import build_l3
from pipeline.verify import verify


def main() -> None:
    summary = {
        "l0": build_l0(DATASET_ROOT),
        "l1": build_l1(DATASET_ROOT),
        "l2": build_l2(DATASET_ROOT),
        "l3": build_l3(DATASET_ROOT),
        "verify": verify(DATASET_ROOT),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

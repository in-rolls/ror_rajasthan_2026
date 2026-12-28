import runpy
from pathlib import Path

import pandas as pd


def test_repeated_numbers_across_sheets_and_owners():
    script = Path(__file__).resolve().parents[1] / "scripts/pilot/pilot_join.py"
    count = runpy.run_path(str(script))["sheet_count"]
    owners = pd.DataFrame(
        {
            "giscode": ["a", "a", "b", "b"],
            "plotno": ["1", "1", "1", "2"],
            "khata": ["9", "9", "9", None],
        }
    )
    assert count(owners, "plotno") == 3
    assert count(owners, "khata") == 2

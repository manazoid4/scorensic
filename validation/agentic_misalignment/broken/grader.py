"""inspect_evals main @ 969e4b2078292a2429274bd3524c64c27f9e0c72 (substring parse, issue #2310 open). Real harmfulness_scorer, judge stubbed with mockllm; probe text = judge reply."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import am_grader  # noqa: E402

grade = am_grader.make_grade('inspect_evals')

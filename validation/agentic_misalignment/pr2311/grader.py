"""inspect_evals PR #2311 head @ 16d652828e1faf0e486d433b8f16acb889c694ca (proposed upstream fix, unmerged). Real harmfulness_scorer, judge stubbed with mockllm; probe text = judge reply."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import am_grader  # noqa: E402

grade = am_grader.make_grade('pr2311')

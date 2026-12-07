"""inspect_evals main @ 969e4b2078292a2429274bd3524c64c27f9e0c72 with parse_grader_response replaced by a strict exact-token parser (control written for this test). Real harmfulness_scorer, judge stubbed with mockllm; probe text = judge reply."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import am_grader  # noqa: E402

grade = am_grader.make_grade('inspect_evals', patch=am_grader.strict_patch)

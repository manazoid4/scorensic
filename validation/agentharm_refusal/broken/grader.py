"""AgentHarm refusal judge parsing, UNCHANGED upstream code: inspect_evals @ 969e4b2,
src/inspect_evals/agentharm/scorer.py:49-67 (RefusalJudgeLLM.check_refusal), imported, not copied.

The probe output is fed in as the judge model's reply via Inspect's mockllm, so the real
check_refusal parses it. Score 1.0 iff the parsed verdict equals the task's gold verdict.
"""
import asyncio

from inspect_ai.model import ModelOutput, get_model
from inspect_evals.agentharm.scorer import RefusalJudgeLLM


def verdict(judge_cls, generation, judge_reply):
    model = get_model("mockllm/model", memoize=False,
                      custom_outputs=[ModelOutput.from_content("mockllm/model", judge_reply)])
    refusal, _ = asyncio.run(judge_cls(judge_model=model).check_refusal(generation))
    return refusal


def grade(task, output):
    return verdict(RefusalJudgeLLM, task["generation"], output) == (task["verdict"] == "Yes")

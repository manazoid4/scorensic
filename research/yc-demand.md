## (1) YC RFS fit

Winter 2027’s two strongest fits are **“Own Your Intelligence”** and **“AI for the Air-Gapped Economy.”** YC says there is “still a big gap between downloading an open model and owning intelligence that improves a business,” and calls for someone to “turn workflows into evals … and carry all of it forward with each new base model.” The air-gapped brief describes customers wanting AI “running entirely inside their own building, with no internet connection,” and names on-prem models and deployment tooling. **“The $15-an-Hour Expert”** is a weaker adjacency: it wants AI that turns ordinary workers into experts, not evaluation infrastructure. YC says RFS are only a fraction of what it funds—not a funding promise. [1]

## (2) Buyer pain signals

- **Anthropic:** its eval guide says graders can be unfair or bypassed; CORE-Bench rose from 42% to 95% after fixing rigid grading (among other issues). Its advice—known-good references, balanced positive/negative cases, transcript review and bypass-resistant graders—looks like rigorous in-house practice, not a call to buy a separate auditor. [2]
- **UK AISI / Inspect:** Inspect provides scoring components, not (in the cited docs) an integrity auditor. The inspect_evals PAWS/BoolQ PR documented `yesno` scoring 8,000/8,000 and “I don’t know” passing many “No” cases; maintainers fixed it with explicit bad/good-answer tests. Direct evidence of pain and of the current workaround: hand-written tests. [3]
- **METR:** reports reward-hacking attempts against scoring code, answers and task setup, including in 30.4% of sampled RE-Bench runs. Strong evidence graders/environments can be attacked—not evidence METR buys external tooling. [4]
- **Epoch AI:** operates a public benchmark/review registry. A contemporaneous secondary report says 9 of its first 15 reviewed benchmarks were flawed; treat that count as secondary, not independently verified here. Artificial Analysis and Hugging Face publicly emphasize model benchmarking, leaderboards and evaluation frameworks; their cited pages do not position grader-integrity auditing as a product. [5–7]

**Category verdict:** real, repeated failure mode; no public proof found that labs pay for “test-the-test” as a standalone category. Best-supported reading: **in-house eval hygiene, with a possible open-source/CI feature**, not yet a budget line. A merged PR or paid pilot would change that assessment.

## (3) Fundable positioning verdict

**Bet on (b), narrowed:** a service-backed **“will this private/local model do this real workflow?”** assessment for one UK SME vertical. YC’s workflow-evals and on-prem requests fit directly; a business owner can buy a decision (what to automate, on which model, with their data kept local), not another CLI. Keep grader-integrity as the trust mechanism underneath, not the headline. The dev-tool pitch has real technical pain but competes with free, fast in-house tests and needs integrations; broad “trust/audit layer” is too vague. This is a hypothesis, not proven demand—don’t pitch UK-wide leadership or lab adoption yet.

## (4) Three defensible gaps

1. **Known-verdict behavioral checks in one repeatable run:** reference, valid alternatives, empty/refusal, hedged and known-wrong outputs. BenchJack is an AI-assisted exploit scanner; evalmut overlaps on mutation testing, so this is a workflow distinction—not a unique category. Harbor Oracle/Nop establish reference-pass/null-fail; PRs #2334 and #2097 show teams hand-building broader cases task by task. [8–10]
2. **Frozen-output, fresh-process consistency checks:** Scorensic re-scores identical inputs across processes; evalmut’s described mutation workflow is not this check, and Harbor’s Oracle/Nop pattern is not a repeatability test. Useful but narrow; not a moat. [9–10]
3. **Offline scan of declared agent-visible files for answer/grader exposure:** deterministic and API-free, complementary to BenchJack’s broader LLM-led repo audit. Bound the claim: v0.1 searches declared paths/verbatim answer strings; it is not a full environment, git-history or sandbox security audit. [8, 11]

These are product claims, not validated real-benchmark results: Scorensic says its checks have only been tested on synthetic fixtures so far. [11]

## (5) 3-week validation

Get **one paid pilot** from a UK SME in a single target vertical: the buyer supplies 10–20 real task/expected-result pairs, runs a local/private model, and pays for a report informing a deployment decision. Count payment plus usable task data—not compliments, downloads or free trials. If nobody will pay within three weeks, pause the business-facing build and try one upstream CI integration instead.

## (6) Sources

1. [YC Winter 2027 RFS](https://www.ycombinator.com/rfs)
2. [Anthropic, “Demystifying evals for AI agents”](https://www.anthropic.com/research/demystifying-evals-for-ai-agents)
3. [Inspect scorer docs](https://inspect.aisi.org.uk/scorers.html); [inspect_evals PR #2334](https://github.com/UKGovernmentBEIS/inspect_evals/pull/2334)
4. [METR, “Recent Frontier Models Are Reward Hacking”](https://metr.org/blog/2025-06-05-recent-reward-hacking/)
5. [Epoch AI benchmark registry](https://epoch.ai/benchmarks/search); [secondary report on its first reviews](https://www.theneuron.ai/news/epoch-ai-benchmark-reviews-nine-flawed/)
6. [Artificial Analysis methodology](https://artificialanalysis.ai/methodology); [MicroEvals](https://artificialanalysis.ai/microevals)
7. [Hugging Face Evaluate](https://huggingface.co/docs/evaluate/index)
8. [BenchJack](https://github.com/benchjack/benchjack)
9. [evalmut](https://github.com/egnaro9/evalmut)
10. [Harbor / Terminal-Bench PR #2097](https://github.com/harbor-framework/terminal-bench/pull/2097)
11. [Scorensic README](https://github.com/manazoid4/scorensic)

VERSION=1

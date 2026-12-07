# Research V2: live-search check (1 Nov 2026)

Tags: **V** = primary source read this session. **P** = partly read, or an absence claim. **H** = hypothesis. Sources: open-websearch (Bing errored), Parallel search/fetch, GitHub API. Evidence: `evidence-v2-proposed.json` (E24-E36).

## (a) Kill question: do the big eval tools already test the grader?

**Short answer: they test LLM judges against human labels. None of the ones I checked ships automatic adversarial probing of a deterministic scorer.** (I mean feeding it junk, refusals, prompt echoes and valid format variants, then checking that the same input always gets the same score.)

| Tool | What ships that tests the scorer | Tag |
|---|---|---|
| LangSmith | **Align Evals**: calibrate an LLM-as-judge evaluator against human expert feedback. https://www.langchain.com/blog/introducing-align-evals ; https://docs.langchain.com/langsmith/improve-judge-evaluator-feedback | V |
| Arize / Phoenix | Guide to measuring judge-vs-human alignment (precision, recall, F1) and a labeling-queue workflow. https://arize.com/blog/measuring-human-llm-judge-alignment/ (22 Jul 2026); https://arize.com/llm-as-a-judge | V |
| Confident AI / DeepEval | Platform feature "Align metrics with humans": compares metric scores with human annotations to find false positives and negatives. https://www.confident-ai.com/frameworks/deepeval | V |
| Promptfoo | Judge-calibration *guide* (golden set, holdout set, `echo` provider), not a built-in check. https://www.promptfoo.dev/docs/guides/llm-as-a-judge | V |
| Braintrust | "Test scorers" in the UI: try a scorer on one dataset row or log at a time. Manual. https://www.braintrust.dev/docs/evaluate/write-scorers | V |
| OpenAI | Graders guide: "evaluate your model grader" against expert-graded answers, plus a warning about grader hacking. This is advice; the `graders/validate` endpoint seen there checks grader configs (its purpose is inferred from the URL path, not read in full). https://developers.openai.com/api/docs/guides/graders | V (advice) / P (endpoint) |
| Inspect AI | Has a `krippendorff_alpha()` multi-judge agreement metric (https://inspect.aisi.org.uk/metrics.html). Grader panels with majority vote, and advice to run multiple epochs for reproducible grading (https://inspect.aisi.org.uk/model-graded.html). Scoring Policy reason codes: `refusal`, `invalid_response_format`, `no_response` (https://inspect.aisi.org.uk/scoring-policy.html). **Inspect Scout validation sets** report a scanner's precision and recall against human-labelled transcripts, with dev/test splits (https://meridianlabs-ai.github.io/inspect_scout/validation.html). | V |
| W&B Weave | Human-annotation scorers and an evaluation compare view (https://docs.wandb.ai/weave/guides/tracking/feedback). I saw no judge-agreement metric and no scorer-stress feature. | P |
| HF lighteval / evaluate | Custom metrics; lighteval now prefers Inspect as its backend (https://huggingface.co/docs/lighteval/index). I found no scorer validation. | P |

**What this means:** judge-human agreement is a commodity; do not build it. **Inspect is the most likely to add our feature**: it already has refusal/format reason codes, multi-judge alpha and Scout validation sets, so a `scorer_must_reject` / `must_accept` helper is a small step (**H**). The defensible position is not "a feature they lack". It is contributing it upstream first, and owning the probe/fixture library and the evidence report that standards ask for (b).

## (b) Attested or signed eval results, and who would use them

- **Signing tools exist, but nobody signs grader integrity.** Sigstore `model-signing` v1.0 signs model weights (https://blog.sigstore.dev/model-transparency-v1.0, 4 Apr 2025). SLSA uses in-toto statements for provenance attestations (https://slsa.dev/spec/v1.0/attestation-model). "Attestable Audits" runs safety benchmarks inside TEEs (trusted execution environments) and proves which model was audited (https://arxiv.org/abs/2506.23706). An FSE '26 paper signs LLM training/release claims as in-toto predicates through Sigstore (https://arxiv.org/html/2603.28988v1). **None of these attests that the grader rejects wrong answers.** **P** (absence)
- **Closest precedent, and a direct competitor:** BenchJack issue #6, opened 15 Apr 2026 by BenchJack contributor `moogician` and still open (updated 18 Oct 2026). It proposes a *deterministic* Harbor verification oracle with "a signed summary (hash of benchmark commit + PoC + results) for citation". https://github.com/benchjack/benchjack/issues/6 **V**. So the attestation idea is already on a competitor's roadmap, but it has not shipped.
- **Possible consumers: standards that already list our checks.**
  - **Scorecard of AI Benchmark Quality** (AI Standards Lab, EvalEval 2026). Its correctness dimension requires: "Validate that the automated output parser produces consistent results on identical inputs", "Measure parser accuracy against a set of manually verified outputs", and "Conduct adversarial testing of the scoring pipeline". It also says scoring must handle "correct answers in unexpected formats, and refusals". Intended assessors range "from evaluation developers to third-party auditors". https://aclanthology.org/2026.evaleval-1.25.pdf **V**. This maps onto Scorensic's repeat-determinism check and empty/refusal/echo/format-variant probes; "parser accuracy against manually verified outputs" is only partly covered (synthetic probes plus hand-supplied known_wrong/valid alternatives, not a human-labelled sample).
  - **ABC** (NeurIPS 2025). Items include O.c.1 (judge accuracy and self-consistency), O.c.2 (resist adversarial inputs), O.d.1 (verify test cases) and R.13 (report trivial-agent results). https://arxiv.org/pdf/2507.02825 **V**
  - **NIST AI 800-2 ipd** (CAISI, Jan 2026). Lists evaluation cheating through "grader gaming" as an emerging-practice concern. https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-2.ipd.pdf **P** (excerpt truncated)
- **Likely consumers:** Scorecard/ABC assessors, Epoch-style reviewers, FCA-regulated firms (d). **H**: no buyer has said so.

## (c) Benchmark-bug publications that spread

- **OpenAI stopped reporting SWE-bench Verified** (23 Feb 2026). Of 138 audited problems, 59.4% had flawed tests or descriptions. OpenAI recommended SWE-bench Pro and urged others to stop too. https://openai.com/index/why-we-no-longer-evaluate-swe-bench-verified/ **V**. A follow-up post found "breaking issues in a significant portion" of SWE-bench Pro. https://openai.com/index/separating-signal-from-noise-coding-evaluations **V**
- **Berkeley RDI, "We Scored 100% … Without Solving a Single Problem"** (Apr 2026). The advice includes: "Fuzz your evaluation scripts. Run them on intentionally wrong submissions." https://rdi.berkeley.edu/blog/trustworthy-benchmarks **V**. Even so, BenchJack has only 53 stars and no push since 25 May 2026 (GitHub API) **V**.
- **Why they spread (H):** a headline number, a famous benchmark, a credible author, and a named fix. Berkeley shows **attention is not tool adoption**: the paper spread, the tool barely did.

## (d) UK angle

- **AISI money:** the Challenge Fund (up to GBP 200k per project) is **closed** (https://www.aisi.gov.uk/grants). The evals bounty pays for new dangerous-capability evals, not tooling (https://aisi.smartergrants.org/). I found no procurement for eval-integrity tooling. **P**
- **Inspect Evals is now maintained by Generality Labs**, a London-based nonprofit. https://ukgovernmentbeis.github.io/inspect_evals **V**. That makes them the Door A contact, not AISI.
- **FCA, "AI in financial services: good practice and areas for improvement"** (published 19 Oct 2026). Good practice: "Using structured evaluation frameworks to assess generative AI outputs"; auditable records that help "complaints handling"; "Stress-testing AI tools before deployment". Poor practice: "Overreliance on untested vendor assurances"; "Assuming AI outputs are clear without testing them". https://www.fca.org.uk/publications/good-poor-practice/ai-financial-services **V**. This gives Door B a citable regulator hook. It is not evidence that anyone will pay.

## (e) Competitor updates (GitHub API, 1 Nov 2026)

- BenchJack: 53 stars, last push 25 May 2026; issue #6 (signed deterministic oracle) still open. **V**
- BenchProbe: 3 stars, last push 8 Jun 2026. **V**
- evalmut: **active** (push 1 Nov 2026, weekly "grader-drift findings" commits; README now reports four holes in gradecore graders). **V**
- muteval: v0.12.0 on PyPI 4 Oct 2026 (tag only, no GitHub release), 12 stars. **V**
- Harbor: 6,688 stars, very active. **V**
- **New since Sep 2026** (descriptions only, not run): FreakyAdy/EvalGuard (4 stars; "dynamic mutation probes", wraps SWE-bench/Terminal-Bench), vipul21435/graderguard (0 stars; "mutation-test grader strength"), medhaja/grader-audit-bench (0 stars, created 27 Oct 2026; no-op/paraphrase probes). **V** that they exist, **P** on what they do.

## What changes the strategy

1. Drop the judge-alignment angle; it is commodity (a).
2. Map each probe to Scorecard/ABC/NIST items and output "evidence for item X": an existing consumer (b).
3. Attestation is not novel (BenchJack #6); ship only a hash-pinned receipt.
4. Grader-mutation repos are multiplying; upstream adoption speed (Generality Labs, Harbor) beats features.
5. The FCA paper is the strongest Door B hook so far.

VERSION=2

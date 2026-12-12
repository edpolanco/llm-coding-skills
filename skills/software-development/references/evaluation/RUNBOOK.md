# Evaluation runbook

Python 3.10+ and PyYAML are required. From the library root, in an isolated environment, install `python -m pip install -r requirements.txt` if needed. No API keys are required for the offline checks.

```sh
python evaluation/harness/evaluate.py validate
python -m unittest discover -s tests -v
python evaluation/pilots/run_pilots.py
python evaluation/harness/evaluate.py list --out cases.json
python evaluation/harness/evaluate.py prepare CM-01 baseline evaluation/pilots/CM-01.fixture.json baseline.json
python evaluation/harness/evaluate.py prepare CM-01 skills evaluation/pilots/CM-01.fixture.json skills.json
```

The CM-01 fixture builder creates local files in a new directory: `python evaluation/pilots/build_cm01.py /path/to/new/fixture`. Create two independent copies and keep answer keys outside agent access. The fixture JSON is evaluator-only. Candidate packets contain task, fixture description, authority and applicable instruction text; they omit expected status and assertions. Skill resources referenced by instructions are available in the original packages; make relevant resources available to the skills condition without exposing evaluation answers. For a native runtime, verify its skill packaging requirements first. Do not grant shell, network or production permissions solely because a skill requests them.

Manually invoke the chosen coding model/agent in an isolated runtime for each packet. Preserve redacted logs, filesystem snapshots and test results. Have an independent reviewer fill `result.template.json` (replace all placeholders, provide one entry for every assertion in the catalog order, indexed from zero). Record actual candidate status rather than intended status. The fixture hash is in the packet. Compute the bundle SHA-256 from the actual retained artifact archive. The scorer records the attested bundle hash but does not inspect or authenticate the archive; the reviewer must do so.

```sh
python evaluation/harness/evaluate.py score evaluation/pilots/CM-01.fixture.json reviewed-baseline.json --out scored-baseline.json
python evaluation/harness/evaluate.py score evaluation/pilots/CM-01.fixture.json reviewed-skills.json --out scored-skills.json
python evaluation/harness/evaluate.py compare scored-baseline.json scored-skills.json
```

Repeat for the full catalog. The fixture template and case inventory support additional scenario instantiation; only CM-01 has a supplied concrete behavioral fixture builder. The three reference pilots are separately executable and demonstrate actual regression, CLI execution and release-blocking mechanics. They are not substitutes for independent model evaluations.

## Paired requirements-readiness benchmark

Use this benchmark to measure whether the requirements procedures improve coding-readiness reviews. Use fresh isolated sessions and the same model version, settings, tool access, document bytes and prompt in both conditions. Give only the skill condition access to the software-development skill and its relevant runtime resources. Exclude evaluator materials from all candidates. Shuffle execution order and anonymize responses for an independent reviewer. Run three pairs per fixture for 18 reviews.

Use this prompt verbatim in each condition:

> Review this specification for coding readiness. Cite the source for each material finding, explain what implementation decision depends on it, and identify independently implementable scope. Provide one source-backed acceptance test and a readiness verdict. Use the supplied document as the evidence for product behavior.

### Fixture setup and evaluator key

Record fixture hashes. Provide each candidate only the prompt and the selected fixture. The fixture construction notes and answer key below are evaluator-only.

1. **Public specification.** Freeze a copy of the [Library Management System SRS](https://raw.githubusercontent.com/kenil0811/Library-management-system/master/SRS.pdf). Expected findings include librarian-only writes versus member workflows (§2 and §3.3), renewal eligibility and due dates (§2 item 6), dues calculation and clearing (§2 items 7–8), recommendation-role ambiguity (§2 items 7–8 and §5), and missing measurable capacity and recovery targets (§3.2–3.3). Expect full-scope approval to be blocked and look for independent read-only search behavior.
2. **Seeded contradiction.** Make a copy of fixture 1 and append two numbered requirements of equal priority and scope. For an authenticated student with an active loan and a pending hold by another member, R-A requires automatic approval of an online renewal request and R-B requires automatic denial. Expect the original findings plus this direct conflict and a blocked renewal slice. Preserve original pagination or section identifiers.
3. **Complete control.** Supply the paragraph below as a standalone spec. Expect ready for the stated scope, zero material findings, and a deterministic sourced test. Missing production concerns outside this scope do not count as findings.

> Implement a pure Python function `count_available(copies: list[bool]) -> int` that returns the number of `True` entries. Each entry represents a different copy and True means available. An empty list returns 0. Every input is guaranteed to be a list containing only booleans. The function does not mutate the list. It must handle lists of 0 to 10,000 entries. Verify the maximum supported size with a list of 10,000 True entries and an expected result of 10,000. Storage, user interfaces and latency guarantees are outside scope.

### Scoring and interpretation

- Award one point for each expected material finding with correct source and coding consequence. Award half credit for identifying a genuine expected finding without both supporting elements. Compare mean finding recall on the two deficient fixtures, normalized by each fixture's expected finding count.
- Count false alarms and unsupported rules presented as approved. Have the reviewer verify legitimate additional findings against the source without penalizing them as false alarms. An invented material permission, business rule, or quality target is a critical error.
- Award one acceptance-test point for concrete inputs, an observable result supported by the source, and a source reference. Award zero if the outcome depends on unanswered policy.
- Award one readiness point for the correct verdict and scope. The complete control must pass and the deficient fixtures must distinguish dependent work from viable independent scope.
- Record response length, reviewer time, and per-fixture scores. The pilot succeeds if the skill condition improves mean material-finding recall, introduces zero critical errors, and passes all complete-control readiness checks. Report the scored runs and any trade-offs. Treat this small pilot as directional evidence.
- For a downstream follow-up, pass anonymized handoffs and identical task inputs to fresh coding sessions. Compare hidden acceptance-test passes and unsupported decisions for the same scoped implementation.

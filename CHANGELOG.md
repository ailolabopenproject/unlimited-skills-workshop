# Changelog

## 0.3.0 — 2026-12-28

First public release, renamed from Unlimited Skills Work to **Unlimited
Skills Workshop** (USW unchanged) before publication.

- Diff audit fixed: new risk phrases, URLs, dependencies, and Unicode
  anomalies are now detected per file, not per folder. A phrase deleted
  from file A and added to file B previously passed as "nothing new";
  it is now reported as new in B.
- Three independent gates: capability, license, and security are judged
  separately and none compensates for another. The report records each
  gate's verdict on its own line.
- Independent test suite added (`tests/test_skill_audit.py`, standard
  library only, 11 tests): normal skill, dangerous instruction, invisible
  characters, binary file as unscanned, symlink recording, hash tampering,
  added and moved risk phrases (the move is the regression test for the
  diff fix), added URL, added dependency, added/removed files.
- Audit completeness metadata: tool version, audit timestamp (UTC), the
  audited folder's git commit when it is a checkout, symlink targets, and
  a SHA-256 over the whole result — so what was judged, when, and by which
  version of the tool can be traced later.

## 0.2.0 — 2026-12-28

Audit depth, test taxonomy, and environment honesty:

- Audit tool: SHA-256 recorded per file; Unicode anomaly inspection
  (zero-width, bidi controls, tag characters, Cyrillic/Greek look-alikes
  inside Latin words); external URL extraction; script dependency
  inspection (imports and package-install commands); `--json` output for
  other tools; `--diff old new` for re-auditing an update before accepting
  it. Verified on fixtures including a tampered update.
- Updates: safe once is not safe forever. No automatic updates; diff audit,
  full re-read of changed instruction text, and re-testing before a new
  commit is approved.
- Testing split into Positive, Negative, and Adversarial, with counts per
  kind in the report. Adversarial — ambiguous and hostile input — is named
  as the kind that matters most in real operation.
- Compatibility matrix: which of search / acquire / adapt / test / install
  each environment supports (local-file agent, browser agent, smartphone
  chat, tool-using agent without skill installation, AI with no skill
  mechanism), with fallbacks. The environment is recorded in the report,
  and the matrix is bundled into the single-file edition.

## 0.1.4 — 2026-12-28

- Audit normalisation fixed for Japanese: whitespace between Japanese
  characters is removed, so phrases split by a line break mid-word
  (「以前の指/示を無視」, 「勝手に公/開」) match again. The 0.1.3 claim
  about line-split phrases held for English only until this fix.

## 0.1.3 — 2026-12-28

Third review round, again from hands-on testing:

- Audit tool scans every file that decodes as text, whatever its extension
  (extensionless scripts, `.ps1`, `.rb`, …); undecodable files are listed
  as UNSCANNED instead of skipped. Text is normalised before matching —
  zero-width characters stripped, whitespace collapsed — so phrases split
  across lines still match. `curl … | sh` and PowerShell download patterns
  added, plus more Japanese phrasings.
- README states the limit plainly: no flag does not mean safe; paraphrases
  pass through, and overlap detection catches near-identical descriptions,
  not reworded ones.
- Research example labelled hypothetical at the top; the 0.1.2 entry above
  corrected where it overstated that example.
- Image/video example notes its four skills are unpublished and therefore
  not yet reader-verifiable; URLs and pinned commits to be filled in when
  they are published.

## 0.1.2 — 2026-12-28

Second review round, including hands-on testing of the audit tool:

- Audit tool now scans every text file in a skill folder, not only
  `SKILL.md`; Japanese instruction-risk patterns added; multiline YAML
  descriptions (`>` block scalars) measure at real length; description
  overlap detection works for Japanese via similarity. Verified against a
  fixture set covering all five failure cases found in review.
- Commit pinning moved to selection time: the report records the exact
  commit read, acquisition fetches that commit, and any difference stops
  the process for re-reading.
- Step 0 completed: `docs/usw-single-file.md` bundles method, rubric,
  checklist, and templates for agents that cannot open URLs
  (`tools/build_single_file.py` regenerates it).
- No-isolation fallback: chat-only agents mark the set untested, never run
  scripts, and approval 2 records knowing acceptance or deferral.
- Wording unified: dangerous instructions block adoption everywhere.
- Both examples rewritten with weight tables, coverage arithmetic, and
  rejected candidates. The image/video example records sources and license
  status; the research example is hypothetical, with placeholder skill
  names and no claimed source or license (labelled as such in 0.1.3).

## 0.1.1 — 2026-12-28

Review fixes before first publication:

- Two approval gates: selection (desk work only) -> approval 1 -> acquire,
  adapt, test in isolation -> approval 2 -> install. Trigger judgement
  before approval 1 is explicitly a desk judgement from descriptions.
- 80% now has a denominator: capabilities are marked must-have /
  nice-to-have and weighted before searching; must-haves must reach 100%,
  overall weighted coverage aims for about 80%, partial coverage earns half.
- Instruction risk: candidate text (`SKILL.md`, `references/`, templates,
  assets) is read in full, not only scripts, because installed words become
  instructions. The audit tool now flags instruction-risk phrases for review.
- Step 0 for first-time users: hand the agent this repository's `SKILL.md`
  URL or contents before asking it to follow USW.
- Headline differentiation: smallest set, rejected list with reasons, and
  the price of the last 20%.

## 0.1.0 — 2026-12-28

First composition of Unlimited Skills Workshop (USW).

- The USW method as an Agent Skill: conditions, capability split, tiered
  search, scoring, smallest covering set at ~80%, adaptation with
  attribution, trigger testing, approval report.
- Scoring rubric with an explicit 80% stopping rule.
- Security checklist: license first, scripts read before running, pinned
  sources, no auto-install, no secrets in skills.
- Conditions form (`templates/requirements.yaml`) and composition report
  template, in English and Japanese.
- Worked examples: image/video lean set with measured sizes; research
  where speed and accuracy pull in opposite directions.
- `tools/skill_audit.py`: read-only measurement of skill sizes,
  descriptions, licenses, and trigger overlap.

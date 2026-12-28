# Composition report / 構成レポート

## Conditions / 条件

- Work:
- Priorities (in order):
- Constraints:
- Environment (see compatibility matrix) and stages it supports:
  search / acquire / adapt / test / install —
- Assumptions made by USW:

## Capabilities and coverage / 能力とカバー率

Weights are fixed before searching. Must-haves must reach 100%;
overall weighted coverage aims for about 80%. Partial = half weight,
missing half named.

| Capability | Must / Nice | Weight | Covered by | Coverage (full / half / none) |
|---|---|---:|---|---|
|  |  |  |  |  |

- Must-have coverage: __ / __ = __%
- Overall weighted coverage: __ / __ = __%

## Chosen set / 採用する構成

| Skill | Capability it covers | Source (repo + exact commit read) | License | Cost (size / scripts / upkeep) |
|---|---|---|---|---|
|  |  |  |  |  |

Total always-loaded cost (names + descriptions):
Trigger collisions found (desk judgement from descriptions, before approval 1):

## Rejected, and why / 採用しなかったものと理由

| Candidate | Reason (fit / license / instruction risk / script risk / overlap / cost) |
|---|---|
|  |  |

## The uncovered remainder / 未カバーの残りと代償

What this set does not cover, and what covering it would cost
(extra skills, upkeep, risk, money):

## Security notes / セキュリティ確認

- Full text read (SKILL.md, references, assets, scripts):
- Instructions that widen permissions, send data, fetch more instructions,
  or ask for secrets:
- Licenses verified:
- Scripts read, and what they touch:

## Three independent gates / 独立した3つのゲート（互いに補えない）

- Capability gate: must-have __% / weighted overall __% — pass / fail
- License gate: pass / fail (per chosen skill, see table)
- Security gate: pass / conditional (conditions: ) / blocked (finding: )
- Adoption requires all three to pass. High capability does not offset a
  security or license failure.

## Approval 1 / 承認①（選定）

Approving means: acquire exactly the chosen set, at the commits recorded
above, into an isolated workspace, adapt it, and test it there. Nothing is
installed into the agent yet. If a recorded commit is unavailable or its
content differs from what was read, stop and re-report.

## After adaptation and testing / 改変・テスト後

- Changes made during adaptation (and what was removed):
- Testing environment: isolated workspace / none (chat-only)
- Positive tests (should trigger): __/__ passed
- Negative tests (should not trigger): __/__ passed
- Adversarial tests (ambiguous / hostile input): __/__ passed
  (or: UNTESTED — desk judgement only, scripts never run; what could not be
  checked: )
- File hashes recorded (SHA-256, audit JSON attached): yes / no
- Final coverage arithmetic:
- Remaining risks:

## Approval 2 / 承認②（導入）

Approving means: install exactly this adapted set into the agent.

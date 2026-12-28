# Example: research, fast and accurate

A hypothetical example showing the reasoning. The skill names are
placeholders — no real source, license, or commit is claimed here. A real
composition report would record all three for every chosen skill.

Conditions: research where both speed and accuracy matter. The trap is
buying a "deep research" skill and a "quick search" skill that trigger on
the same requests and fight. USW composes by capability instead.

## Capabilities and coverage

Weights fixed before searching: must-haves 3, nice-to-haves 1.

| Capability | Must / Nice | Weight | Covered by | Coverage |
|---|---|---:|---|---|
| Query strategy: a few sharp searches, not many vague ones | Must | 3 | Research workflow skill | Full |
| Source hierarchy: official and primary before summaries | Must | 3 | Evidence standards skill | Full |
| Verification: dates, quantities, claims checked at the source | Must | 3 | Evidence standards skill | Full |
| Stopping rule: know when it is good enough, name what is unverified | Nice | 1 | Research workflow skill | Full |
| Domain packs (medicine, law, markets) | Nice | 1 | — | None |
| Exhaustive literature review, paywalled sources | Nice | 1 | — | None |

- Must-have coverage: 9 / 9 = **100%**
- Overall weighted coverage: 10 / 12 = **83%**

## Composition logic

- One skill owns the workflow (query strategy, stopping rule). Speed lives
  here: fewer, better queries, and an explicit stopping rule instead of
  endless browsing.
- One skill owns evidence standards (source hierarchy, verification).
  Accuracy lives here.
- Domain packs are added only for domains the user actually researches,
  one at a time, when the uncovered 1/12 starts to hurt.

## Rejected, and why

| Candidate shape | Reason |
|---|---|
| Speed skill that skips verification | Trades away the accuracy half of the conditions |
| Skill requiring API keys pasted into chat or files | Security rule; blocks adoption |
| Near-duplicate search skills under different names | Overlap, not coverage; trigger collisions |
| General "expert" skill for every domain | Broad trigger, shallow coverage, high collision risk |

## The uncovered remainder, priced

Domain packs and exhaustive review are the uncovered 2/12. Covering them
adds accounts, cost, and upkeep out of proportion to how often they are
needed — until the user's work changes, at which point the weights are
re-set and the composition is redone, not patched by accumulation.

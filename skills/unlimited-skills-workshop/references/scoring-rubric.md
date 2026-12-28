# Scoring rubric

Score each candidate 0–2 per row. The total matters less than the pattern: a zero on license or script safety is disqualifying regardless of fit.

| Criterion | 0 | 1 | 2 |
|---|---|---|---|
| Fit | Adjacent to the capability | Covers part of it | Covers it directly |
| License | None stated | Stated, restrictive or unclear | Clear permissive license (MIT, Apache-2.0, CC-BY) |
| Freshness | Unmaintained, or unknown | Updated within a year | Actively maintained |
| Size | Large body, everything always loaded | Moderate | Lean body, detail in `references/` |
| Script risk | Scripts that touch network/credentials, unread | Scripts, read and bounded | No scripts, or read-only helpers |
| Trigger clarity | Vague or overlapping description | Clear what, unclear when | Clear what, when, and when not |
| Overlap | Duplicates a chosen/existing skill | Partial overlap, mergeable | Fills a gap nothing else covers |
| Upkeep | Needs frequent updates or accounts | Occasional updates | Stable, self-contained |

## Coverage arithmetic — the denominator

80% is only meaningful with a denominator, fixed before searching:

1. List capabilities. Mark each **must-have** or **nice-to-have**, and give
   each a weight (for example, must-haves 3, nice-to-haves 1, adjusted to
   the user's priorities). Record the table before looking at candidates.
2. Must-have coverage must reach 100%. If it cannot, report the gap; do not
   move a must-have to nice-to-have after the fact to make the number work.
3. Overall coverage = covered weight / total weight. A capability covered
   fully earns its weight; partially earns half, with the missing half
   named; not at all earns zero. Aim for about 80% overall.
4. If must-haves alone are more than 80% of total weight, full must-have
   coverage is the target and overall coverage will exceed 80%. Say so.

Worked shape: capabilities weighted 3+3+3 (must) and 1+1+1 (nice) total 12.
Covering all must-haves (9) and one nice-to-have (1) gives 10/12 = 83%.
The uncovered 2/12 is named, with its price.

## The 80% stopping rule

Add skills in order of weighted-coverage gain per cost. Stop when the
coverage target is reached, or when the next candidate:

- covers a case the user rarely hits, or
- mostly duplicates coverage already chosen, or
- costs more in upkeep, risk, or always-loaded text than the cases it saves.

Then write down the uncovered remainder and what covering it would cost. The user may still choose it — knowingly.

## Cost, concretely

Every installed skill costs something on every turn: its name and description are shown to the agent so it can choose. Overlapping descriptions also cause wrong-skill selection. So cost is not just file size; it is description length, trigger collision with neighbours, scripts to trust, and updates to follow.

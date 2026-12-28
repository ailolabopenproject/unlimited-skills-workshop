# Example: image & short-video production, lean set

A worked composition in the full report format. The skills are the author's
own, built during real production; sizes are measured, not estimated. They
are not yet published, so readers cannot verify them yet — when they are,
this table gains their repository URLs and pinned commits, and the example
becomes fully checkable.

## Conditions

- Work: smartphone-centred production of character-consistent images and
  short anime.
- Priorities: quality (consistency, physical plausibility), upkeep, cost.
- Constraints: no PC-only tooling.

## Capabilities and coverage

Weights fixed before composing: must-haves 3, nice-to-haves 1.

| Capability | Must / Nice | Weight | Covered by | Coverage |
|---|---|---:|---|---|
| Keep the character the same across generations | Must | 3 | Character Consistency Sheet | Full |
| Vary pose and gesture without breaking the character | Must | 3 | Pose Prompt Library | Full |
| Stage animation one approved step at a time, with physical weight | Must | 3 | Staged Short Animation | Full |
| Check a build before anyone else tests it | Nice | 1 | AI Trial Release Check | Full |
| Audio and lip-sync | Nice | 1 | — | None |
| Colour grading and distribution | Nice | 1 | — | None |

- Must-have coverage: 9 / 9 = **100%**
- Overall weighted coverage: 10 / 12 = **83%**

## Chosen set

| Skill | Source | License | Lines | Role |
|---|---|---|---:|---|
| Character Consistency Sheet | Author's own, local, unpublished | To be MIT on publication; others should not reuse until then | 75 | What never changes: 9 fixed points (proportions, silhouette, expressions, hand acting, mouth shapes, colours, angles, gaze, eye variants) |
| Pose Prompt Library | Author's own, local, unpublished | Same as above | 169 | What changes: 100 poses, one variable slot, fixed character prompt |
| Staged Short Animation | Author's own, local, unpublished | Same as above | 74 | Order of work and physics: storyboard, gates, mass and inertia |
| AI Trial Release Check | Author's own, local, unpublished | Same as above | 79 | Pre-release inspection: security, limits, teardown |

Total: 4 skills, 397 lines, no scripts. Each skill owns one question —
what stays, what varies, in what order, and is it safe to show — so
descriptions do not collide and nothing is stated twice.

Note the license column doing its job: even the author's own unpublished
work is recorded as not-yet-licensed for others, instead of assumed free.

## Rejected, and why

| Candidate shape | Reason |
|---|---|
| One all-in-one "anime production" skill | Broad trigger collides with everything; physical conditions and character points buried in one body |
| A second pose collection | Overlap, not coverage; doubles upkeep of the fixed character prompt |
| Auto-posting / distribution skill | Widens what the agent may do without asking; blocked by the security rules |

## Deliberate duplication, recorded

The pose library embeds the fixed character prompt in every entry, because
generation needs it inline. The character sheet remains the source of
truth; the pose library holds a copy. If the character changes, update the
sheet first, then refresh the copy. Duplication you know about is a tool;
duplication you forgot is a bug.

## The uncovered remainder, priced

Audio/lip-sync and grading/distribution are the uncovered 2/12. Covering
them means two more skills to maintain, two more triggers to keep from
colliding, and tooling this smartphone workflow hits rarely. They can be
bought later, one capability at a time, with the same scoring — knowingly.

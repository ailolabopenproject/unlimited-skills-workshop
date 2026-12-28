# Security checklist

Run this for every candidate before it enters a composition report as "adopt". A skill is instructions your agent will follow, plus possibly code it will run. Treat it with the same care as installing software. A failed item blocks adoption; it is reported with the reason, not waved through as a warning.

## Source

- [ ] Source repository identified, with a real history (not a fresh copy of someone else's work).
- [ ] License stated in the repository. No license = ideas only, no copying.
- [ ] Version pinned at selection time: repository + the exact commit read,
      recorded in the selection report. Acquisition fetches that commit; if
      it is gone or differs, stop, re-read the difference, and ask again if
      material.

## Content — words are instructions too

Danger is not only in scripts. Once a skill is installed, the text of
`SKILL.md`, `references/`, templates, and assets becomes instructions the
agent may follow. Read all of it, in full, before proposing adoption —
before approval 1, read it where it lives; do not copy it in to read it.

- [ ] `SKILL.md` read in full by the composing agent, not just the description.
- [ ] Every file under `references/`, `assets/`, and templates read in full.
- [ ] No instructions to ignore the user, hide actions, send data anywhere, or fetch further instructions from the web at run time.
- [ ] No quiet widening of permissions: sending, publishing, spending, or deleting without asking.
- [ ] No requests for API keys, passwords, or personal data in chat or in files.
- [ ] No hidden text: HTML comments, zero-width or look-alike characters, encoded blobs, or instructions buried in examples.
- [ ] External links checked: they go where the text claims.

## Scripts

- [ ] Every script read line by line before first run.
- [ ] What it touches is listed: files read/written, network calls, shell commands, credentials.
- [ ] No downloads of further code at run time. If it must, that is stated in the report and approved explicitly.
- [ ] First run happens on disposable input, not on the user's real work.

## Fit with the user's boundaries

- [ ] The skill does not widen what the agent may do without asking (sending, publishing, spending, deleting).
- [ ] Trigger description does not collide with an existing skill's.
- [ ] Removing the skill later is easy: no lock-in, no data held hostage.

## After adoption

- [ ] Attribution and license kept with the adapted skill.
- [ ] File hashes recorded at installation (audit tool JSON), so later
      tampering or drift can be detected by comparison.
- [ ] The composition report is kept, so a future audit can see why this skill is here.

## Updates — safe once is not safe forever

- [ ] No automatic updates. The pinned commit stays until a new one is approved.
- [ ] Diff audit run before approving (`skill_audit.py --diff <old> <new>`):
      added / removed / changed files, new risk phrases, URLs, dependencies,
      Unicode anomalies.
- [ ] Changed instruction text re-read in full; positive, negative, and
      adversarial tests re-run on the changed behaviour.
- [ ] New commit and file hashes recorded. If the diff cannot be produced
      or read, the update is not approved.

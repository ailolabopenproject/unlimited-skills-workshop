# Compatibility matrix — what each environment can actually do

USW's stages are search, acquire, adapt, test, install. Not every agent
environment can perform every stage. Establish the environment first, state
which stages are possible, and use the fallback for the rest. Never present
a stage as done when the environment could not do it.

| Environment | Search | Acquire | Adapt | Test | Install | Fallback |
|---|---|---|---|---|---|---|
| Agent with local files and shell (coding agent, desktop) | Yes | Yes, pinned commit into isolated workspace | Yes | Yes, positive / negative / adversarial | Yes, after approval 2 | Full method as written |
| Agent with browser operation, no local files | Yes, read in place | Partial: read and quote, no isolated copy | Proposed text only | Desk judgement only | Only if the product has a skill store; otherwise hand the user the adapted text | Mark untested; scripts never run |
| Chat-only AI on a smartphone | Only if it can browse; otherwise the user pastes candidates | No | Proposed text only | Desk judgement only | No | Use the single-file edition; mark untested; approval 2 records knowing acceptance or deferral |
| Agent with external tools (MCP, APIs) but no skill installation | Yes, within tool limits | Partial, through tools | Proposed text, or tool-side configuration | Partial: tool calls can be tried, skill triggering cannot | No skill install; configuration change instead, with the same approval gates | Treat configuration as installation for approval purposes |
| AI with no skill mechanism at all | If it can browse | No | A prompt pack: the composed instructions as one document | Desk judgement only | No — the user pastes the pack per session | Say plainly that this is a prompt pack, not installed skills; keep it lean because it is re-read every session |

## Rules that follow from the matrix

- Record the environment and the possible stages in the composition report.
- A stage the environment cannot perform is marked as such, with its
  fallback named. Desk judgement is never reported as a test result.
- Scripts run only where there is an isolated workspace and a line-by-line
  read has happened. Everywhere else, scripts are read and described, not run.
- Where installation is impossible, the deliverable is the adapted text plus
  the report, so the user can install later in an environment that supports it.

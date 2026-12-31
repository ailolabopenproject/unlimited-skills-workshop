# Unlimited Skills Workshop (USW)

**The smallest skill set that does your work — with the rejected list, and the price of the last 20%.**

> **skillを入れたいけど、どれを選んで何を捨てればいいか分からない人へ。**
> 知らない人のskillを入れるのが怖い人にも。最小構成と、不採用の理由と、残り20%の代償を示します。
> 日本語の使い方は [「日本語で使う」](#日本語で使う) へ。

Anyone can search for skills. USW composes: it takes your conditions, finds existing Agent Skills on GitHub and the web, and builds the leanest set that covers your must-haves completely and about 80% of everything you asked for, weighted so you can check the arithmetic. What it leaves out is not hidden — rejected candidates come with reasons, and the uncovered remainder comes with its price, so you can buy the last 20% knowingly, or not.

> 100% original is not the goal. A lean set you understand, can maintain, and can trust is the goal.

## Start here

**Step 0 — give your AI the method.** Your agent does not know USW yet, and `SKILL.md` alone references a scoring rubric, a security checklist, and a report format it would not have. So either paste the URL of this repository, install the `skills/unlimited-skills-workshop/` folder if your agent supports Agent Skills, or — for agents that cannot open URLs — paste [`docs/usw-single-file.md`](docs/usw-single-file.md), which bundles the method, rubric, checklist, and templates into one file. Then say "follow this".

**Step 1 — say your conditions in one sentence.**

- "I make short anime on a smartphone. Character consistency and physical plausibility matter most."
- "I want faster, more accurate research with sources I can check."
- "I am building a small game. I need planning, assets, code, and playtesting."

Copy-paste prompt:

```text
Follow Unlimited Skills Workshop (the SKILL.md I just gave you).
My conditions: [your sentence].
Priorities: [speed / accuracy / cost / quality — your order].
Constraints: [device, tools you have, things you cannot use].
Split my needs into must-have and nice-to-have capabilities with weights,
search existing skills, and propose the smallest set that covers all
must-haves and about 80% overall. Show rejected candidates with reasons,
and what the uncovered remainder would cost.
Do not copy, install, or run anything until I approve the selection report.
```

**Step 2 — approve twice, on purpose.** Approval 1 lets the agent acquire the chosen candidates into an isolated workspace, adapt them, and test them. Approval 2, with test results in hand, lets it install the set. Nothing enters your agent before that.

Prefer a form? Fill in [`templates/requirements.yaml`](templates/requirements.yaml) instead of the sentence.

## How it works

```text
your conditions
  -> capabilities, marked must-have / nice-to-have, weighted before searching
  -> search registries, official repos, GitHub, and the web
  -> read candidates in full; score fit, license, freshness, size, risk, overlap
  -> smallest set: must-haves 100%, weighted coverage about 80%
  -> selection report  ->  approval 1
  -> acquire, adapt, test in isolation
  -> final report      ->  approval 2  ->  install
```

The 80% is arithmetic, not a feeling: weights are fixed before searching, coverage is covered weight divided by total weight, and partial coverage earns half, with the missing half named.

## Safety rules (non-negotiable)

- **Two gates.** Selection is approved before anything is copied; installation is approved after testing. Before approval 1, all work is desk work — reading and scoring where candidates live.
- **Words are instructions too.** Once installed, `SKILL.md` and `references/` steer your agent, so candidates are read in full, not just their scripts. Anything that widens permissions, sends data out, fetches more instructions, or asks for secrets is reported and blocks adoption.
- **License first.** A skill with no license is read for ideas only — never copied.
- **Scripts are guilty until read**, line by line, with what they touch stated in the report.
- **Pin at selection time.** The selection report records the exact commit that was read, and acquisition fetches that commit — not whatever the branch points to later. If it moved, the difference is re-read before proceeding.
- **No isolated workspace? Say so.** A chat-only agent cannot truly test. Then the set is marked untested, scripts are never run, and approval 2 means knowingly accepting that — or waiting until testing is possible. Which stages an environment supports — search, acquire, adapt, test, install — is spelled out in the [compatibility matrix](skills/unlimited-skills-workshop/references/compatibility-matrix.md).
- **Three independent gates.** Capability, license, and security are judged separately and none compensates for another: 95% capability with a serious security problem is not adoptable, and neither is a secure set that misses a must-have. Each gate gets its own verdict line in the report.
- **Safe once is not safe forever.** Updates are never automatic. Before an update is approved, a diff audit compares old and new by SHA-256 and surfaces new risk phrases, URLs, dependencies, and Unicode anomalies; changed instruction text is re-read and re-tested (positive, negative, and adversarial prompts).
- **Secrets never enter a skill** — no keys, passwords, or personal data in skills, templates, or reports.

Details: [`skills/unlimited-skills-workshop/references/security-checklist.md`](skills/unlimited-skills-workshop/references/security-checklist.md)

## What is in this repository

| Path | What it is |
|---|---|
| `skills/unlimited-skills-workshop/SKILL.md` | The USW method itself, as an Agent Skill |
| `skills/unlimited-skills-workshop/references/` | Scoring rubric, security checklist, and environment compatibility matrix, read only when needed |
| `templates/requirements.yaml` | Your conditions, as a fill-in form |
| `templates/composition-report.md` | The report format: coverage arithmetic, chosen, rejected, approvals |
| `examples/` | Worked compositions (image/video, research) |
| `docs/usw-single-file.md` | The whole method in one file, for pasting to agents that cannot open URLs |
| `tools/skill_audit.py` | Read-only audit of every file in a skill folder: SHA-256 per file, instruction-risk hints (English and Japanese), Unicode anomalies (invisible characters, bidi controls, look-alike letters), external URLs, script dependencies, description overlap. `--json` for other tools; `--diff old new` to re-audit an update before accepting it. Undecodable files are listed as unscanned |
| `tests/test_skill_audit.py` | The audit tool's own test suite (standard library only): `python3 -m unittest discover -s tests -v` |

**No flag does not mean safe.** The audit tool matches phrasings; paraphrases, other languages, and novel tricks pass through it. Overlap detection catches near-identical descriptions, not reworded ones. The tool tells you where to read — the full-text read in the method is the actual check. / **検出なしは安全の意味ではありません。** 言い換えはすり抜けます。全文を読むことが本体の確認です。

## Examples

- [`examples/image-video-lean-set.md`](examples/image-video-lean-set.md) — a four-skill set for character-consistent image and short-video work, with measured sizes.
- [`examples/research-fast-and-accurate.md`](examples/research-fast-and-accurate.md) — composition logic for research where speed and accuracy pull in opposite directions.

## 日本語で使う

USWは「skillを探せます」ではなく、**最小構成・不採用の理由・未カバー20%の代償**まで示す設計手法です。必須の能力は100%カバーし、全体は重み付きで約80%。残り20%は、代償を知ったうえで買うかどうか選べます。

1. **Step 0**：まず自分のAIに、このリポジトリのURLを渡す。URLを読めないAIには、採点表・チェックリスト・様式まで束ねた `docs/usw-single-file.md` を貼る（AIはまだUSWを知りません）
2. 条件を一文で言う（例：「スマホでショートアニメを作る。キャラの一貫性と物理的な自然さが最優先」）
3. **承認は二段階**。承認①で取得・改変・テスト、承認②で導入。承認①の前は机上判定のみで、コピーも実行もインストールもしません

危険はスクリプトだけではありません。導入後は `SKILL.md` や参照資料の文章もAIへの指示になるため、採用候補は全文を読みます。ライセンスのないskillはコピーしません。

## Philosophy

USW is part of the AI Literacy Open Lab line of work: the 4D framework (how to delegate), prompt-cleaner (how to inspect), USW (how to compose), and System skyclad (a worked implementation). The shared idea is simple — state the scope of delegation, keep uncertainty visible instead of forcing a conclusion, and leave a record a human can check.

## License

MIT. See [LICENSE](LICENSE). Skills composed with USW keep their own licenses; the composition report records them.


## 関連ツール

「AIに任せる前の点検」をテーマにした姉妹ツールです。

- [OHAYOチェック](https://github.com/ailolabopenproject/ohayo-check) — 会話の前に、AIの指示やメモリが矛盾・重複・期限切れで散らかっていませんか。健康診断書の形で点検し、掃除は承認してから行います。
- [Prompt Cleaner](https://github.com/ailolabopenproject/prompt-cleaner) — プロンプトを直すたびに古い指示が残って矛盾していませんか。重複・矛盾・デッドコードを、自動削除せず確認候補として出します。
- [Between Cuts](https://github.com/ailolabopenproject/between-cuts) — カットとカットの間で、髪色や小道具が変わっていませんか。複数カットの継続性の破綻を生成前に見つけます。
- [AI Literacy Open Lab](https://github.com/ailolabopenproject/ai-literacy-openproject-) — これらの道具の土台にある、AIリテラシーと4Dフレームワークの教材・研究です。

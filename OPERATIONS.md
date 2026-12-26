# Puzzlday portable operations workflow

The objective is a repeatable, evidence-led directory workflow that can be resumed on any authorized computer. This is a **runbook and audited starting point**, not an unattended production deployment. The catalog is already public; credentials, visitor correspondence and publishing approval remain private.

## 1. Architecture

| Component | Single authoritative purpose |
| --- | --- |
| Website engine inbox | Original submissions, private conversations, actual sent replies |
| `SUBMISSIONS.md` | Public game-level progress and recorded reasons |
| `README.md` | Public catalog, actual site listing, live standalone review and origin |
| GitHub issues | Public, sanitized issue for one game when review work is needed; issue #1 is legacy reconciliation, issue #2 is a subscriber announcement thread |
| Website engine and public site | Drafts, actual published version, live game board, published game detail pages |
| `scripts/audit_catalog.py` | Read-only, reproducible Markdown and public-site consistency check |
| Authorized Codex runner | Review and execute one selected mode using authorized adapters |

No second game database, generated JSON catalog, duplicated game hosting, or game development is needed. A public tracker entry is not an approval to embed the game. The live site is the truth for publication, not the GitHub file.

## 2. Setup on a trusted Windows, macOS or Linux computer

Install Git and Python 3.10+ (no Python packages are required for the validator). Clone the public repository:

```sh
git clone https://github.com/Haizhilingyu/awesome-daily-puzzle-games.git
cd awesome-daily-puzzle-games
python scripts/audit_catalog.py
python scripts/audit_catalog.py --live
```

Use `python3` if that is your system's command. The first command checks files locally; the second makes only read-only HTTPS requests to the official Puzzlday homepage and sitemap. It does not contact developers, read email, change GitHub or alter the website.

For agent-driven operations, sign in to Codex on that computer, connect the authorized GitHub account and the owner's website-engine MCP connection, and ensure an approved clean cloud browser is available for review. Verify access with read-only calls before enabling any mutation. Configure credentials in the computer's trusted credential storage or authorized connector; never put them in this repository. If a computer cannot connect to the engine or the clean browser, it can still run the public validator and prepare research, but it cannot approve or publish games.

Open the checkout with Codex and use:

```text
Read AGENTS.md and OPERATIONS.md, then run AUDIT mode for Puzzlday.
Report differences only. Do not send, write, or publish.
```

A signed-in Codex CLI can also run a read-only initial check, for example:

```sh
codex exec --sandbox read-only "Read AGENTS.md and OPERATIONS.md; run AUDIT mode only; report differences. Do not write, send, or publish."
```

For an owner-selected writer, a bounded **SYNC-only** invocation may instead use this instruction in an authorized Codex session:

```text
Run SYNC mode once. I have designated this computer as the sole writer for this run.
Reconcile only already-documented decisions and verified live publication.
Update SUBMISSIONS.md and README.md if needed, validate, verify the commit, and announce only material changes to issue #2.
Do not reopen intake, review new games, change the website, or send email.
```

For the first review pilot after the owner authorizes it, specify exactly one public candidate and REVIEW mode; make no site release or email action. Review the resulting proposal before enabling RELEASE.

The CLI consumes the user's available Codex allowance or configured API billing. Do not assume a free or unlimited model. Do not enable an unrestricted sandbox or paste credentials into prompts. If running from another computer, use the same repository and the same rules, not someone else's saved private browser session.

## 3. Execution modes

| Mode | Allowed actions | When |
| --- | --- | --- |
| AUDIT | Read local Git, public site and authorized metadata. Report only. | Safe on any computer; default; may run while intake paused |
| SYNC | Reconcile already documented decisions/publication; update tracker and catalog; announce material verified change to issue #2 if authorized. | One designated writer; no new review or site changes; allowed while intake paused |
| REVIEW | For a selected, eligible public candidate, investigate and complete guest-browser playtest, record factual evidence and review proposal. | Only when owner permits review; neither approval nor publication is automatic |
| HANDOFF | Reviewer records a reproducible observation as a deduplicated engine issue or evidence note via restricted authorized MCP. | Explicitly authorized issue-only scope; see [GLM_HANDOFF.md](GLM_HANDOFF.md); no site write |
| RELEASE | Apply an approved site change through the engine, preview, check, publish if explicitly authorized, verify live, reconcile GitHub. | One designated publisher; only when intake or the specific change is authorized |
| REPLY | Draft or send the factual outcome via engine inbox when separately authorized and supported. | After actual decision; no promises of inclusion or unverified action |

A broad "run the workflow" instruction defaults to AUDIT. Do not infer production permission from a public repository contributor or from a visitor's message. A runner may review a candidate only when the owner authorizes that mode; do not initiate new intake while submissions are paused.

## 4. One workflow cycle

```mermaid
flowchart TD
    A[Read latest repository and live intake policy] --> B[Read authorized changed submissions or public discovery]
    B --> C{Duplicate public game?}
    C -->|Yes| D[Reconcile existing record]
    C -->|No| E[Public URL and eligibility triage]
    E --> F{Review permitted and all gates verified?}
    F -->|No| G[Queued or needs information]
    F -->|Yes| H[Record review evidence and proposal]
    H --> I{Approved to publish?}
    I -->|No| G
    I -->|Yes| J[Engine draft, preview, check]
    J --> K[Verify live publication]
    D --> L[Update public Markdown]
    G --> L
    K --> L
    L --> M[Validate and verify commit]
    M --> N[One issue 2 update if status changed]
    K --> O[Authorized factual reply when required]
```

### Intake and review

1. Pull the latest commit. Check the actual live site submission policy and any current engine work. Compare new or changed inbox conversations since the last successful check; if a different task already handled them, do not repeat it. Source public editorial discoveries only if the owner has asked for that work.
2. Deduplicate by normalized official play URL and title/creator evidence. Remove only known tracking parameters; preserve meaningful game path, reset-mode parameter and fragment. A renamed domain may be the same game. A similar title on a different domain is not automatically the same game.
3. Identify the current public tracker row or review issue before starting. Do not expose private mail or URLs to the public repository. Use an actual public game identifier and, where needed, one sanitized issue per game; private records stay in the authorized engine.
4. Apply the four current eligibility gates in the website's [published criteria](https://puzzlday.com/submit): original official custom-domain HTTPS game, free daily guest round, shared daily reset and independently verifiable rules, complete clean cloud-browser guest playtest. Record actual result reached, guest/login/payment status, reset evidence, observed mobile scope, and any blocking overlay or redirect. HTTP 200 alone is not a pass. If mobile/touch was not tested, say so. Do not bypass a challenge. Stop if you cannot verify an essential requirement. Use the current policy rather than treating legacy shared-host entries as precedent.
5. Keep the public status at Queued, Needs information or re-test, or Not listed as supported by evidence. A requested optional screenshot for featured consideration does not mean directory eligibility failed. Acknowledgement does not equal acceptance. Use neutral, specific reasons from actual reviewer evidence rather than speculation. A withdrawn or private title must not be propagated publicly.

### Publish and reconcile

6. When the owner permits a specific change, read the current engine guide and site/issue state. Check existing organic traffic first. Make the smallest authorized change in the site theme/page/settings; do not edit engine code. If using the engine issue list, set doing before work, preview and check, then mark done with a note about the actual change. Respect the release approval; preserve unrelated drafts and protected SEO fields. Do not create standalone detail pages automatically for every catalog game: feature selection follows the existing rubric and owner plan.
7. After a successful authorized publish, verify the live board, individual detail URL (if any), canonical/sitemap status and that the published version contains the intended game. A draft or success message alone is not evidence that the site is live. If the site publish succeeded but GitHub failed, the next writer reconciles from the live site rather than publishing the same change again.
8. Update `README.md` and `SUBMISSIONS.md` from the verified state. Update table counts, origin markers, real detail links, and dates. Run the offline validator on staged files, then the live check. Review the diff, commit, and verify the resulting GitHub file contents. With only a tracker-status change, a public site release is not necessary.
9. Issue #2 is the public announcement thread: post one short English status summary only after a real change is committed; refer users to the tracker. Check the last announcement for duplicates. No mailing visitors, @-mentions, paid placements, or promotional links to rejected titles. Draft/reply through the engine only when authorization covers the specific response.

## 5. Multi-computer safety and scheduling

- One production writer at a time. Multiple computers can do AUDIT and prepare read-only proposals, but the owner must choose the writer before SYNC or RELEASE. If unsure whether another runner is operating, do not write. A GitHub issue or comment alone is not an atomic distributed lock.
- Before writes, record the latest commit SHA and engine draft revision. Pull again, ensure the state has not changed, use the engine's supported base revision checks and Git fast-forward/normal conflict resolution. Never force-push. If the state changes, stop, re-read, and replan. Don't overwrite an owner's draft or a pending publication. Prefer one review batch of at most five candidates, then hand off with outcome and remaining queue.
- Do not schedule the same writer on multiple computers. The owner currently has a separate daily cloud tracker sync: it only synchronizes already documented outcomes and does not reopen intake. Run local AUDIT freely, but coordinate or pause that sync before transferring writer duties to a local computer. If switching machines, stop or pause the previous writer, verify it is idle, and start the next from current `main` and live engine status. Never store tokens or machine-specific secrets in the public repository.
- After the manual audit and a successful authorized one-game pilot, choose one trusted scheduler (e.g. Windows Task Scheduler or Linux cron) with a current checkout and signed-in Codex environment. For a zero-model-cost recurring audit on Linux, schedule the equivalent of `python3 scripts/audit_catalog.py --live` in the checked-out repository; on Windows, configure Task Scheduler to launch the local Python executable with the script's full path and `--live` argument. Exit code 0 means the checked records agree, 1 means reconciliation is needed, and 2 means verification was blocked. These commands do not modify records. Start with AUDIT-only daily runs; enable a mutating mode only when the owner explicitly chooses a single writer, validates engine/browser access and defines publication/communication permissions. Do not run GitHub Actions with production secrets on public/fork-triggered content. GitHub Actions can be added later for public Markdown validation without private access.

## 6. Failure and recovery rules

| Situation | Action |
| --- | --- |
| Inbox, GitHub or browser unavailable | Report missing coverage, retain old status, and do not invent a result |
| Already in live board | Reconcile GitHub; do not publish again |
| Same game under new domain | Verify creator and actual playable page; only one canonical game record |
| No guest complete-play evidence | Leave queued/needs information; no approval |
| Engine revision or Git commit conflict | Never overwrite; re-read and merge or hand off |
| Site published, repo still stale | Reconcile from the actual live board, without another site publication |
| Repo updated but site not published | Record pending, not Listed; resume only after approval |
| Tracker committed but issue announcement failed | Verify latest issue comments and commit, then send one authorized update; no duplicate |
| Withdrawal, private/invite-only or unverified public URL | Keep private; do not expose or grow the public queue from it |
| No material change | Stop silently for a scheduled watcher; do not emit repeated issue comments |

## 7. Acceptance criteria for the pilot

- Both Markdown files pass the validator; all original legitimate records preserved.
- Public board and detail status agree with the live website. Discrepancies are reported, not silently fixed.
- Review evidence is accurately scoped; one public game has at most one canonical record, and no private data is committed.
- A real approved publication is verified only once; a GitHub commit is read back; a subscriber update is posted only after an actual material tracker change.
- The next authorized machine can resume from the repository and engine without relying on a previous AI conversation.

For Codex setup and non-interactive run examples, see [OpenAI's official workflow guide](https://developers.openai.com/cookbook/examples/codex/iterating-development-workflows-with-codex).

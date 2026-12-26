# Contributing

Puzzlday is an independent directory of daily browser puzzles. This repository records published games, their origins where known, and editorial review decisions. Read the live [submission policy](https://puzzlday.com/submit) for the current rules.

## Intake status

New submissions are temporarily paused while the existing queue is reviewed. Check [SUBMISSIONS.md](SUBMISSIONS.md) for public progress and subscribe to [issue #2](https://github.com/Haizhilingyu/awesome-daily-puzzle-games/issues/2) for material status updates. Do not send repeat submissions or open new game-suggestion issues while intake is paused. You can still report a broken link or a material rule change in an existing public listing. Unpublished emails, personal information, and private or invite-only play links must stay out of this public repository.

## Review a game

Maintainers use a single issue per unique public game. Check the README, legacy section, and existing issues before starting. Record the official URL (including meaningful query parameters), title, category, and source: community submission, community contact (initial origin not proven), confirmed editorial discovery, or unknown historical origin. Match the origin key in the README. Store only public facts and a public reference when available, never private correspondence or sender details.

Mandatory eligibility checks:

- Original creator's independent HTTPS custom domain; not a clone, mirror, forced download, or shared-platform-only link.
- Today's shared challenge can be played through to a result as a guest without payment or an account.
- A genuine scheduled daily reset and understandable, verifiable game rules.
- Complete guest playtest in the cloud browser; check loading, mobile usability, overlays and redirects. State the actual test scope and date. Do not claim phone/touch or mobile verification if it wasn't done.

Record progress and evidence in the issue (suggested labels: `submitted`, `discovered`, `reviewing`, `accepted`, `rejected`, `broken`). A new title stays off the README until the eligibility checks pass. If it fails, record a neutral reason; do not link or publicize private games.

For approved games, add one alphabetically sorted table row under the appropriate README category, using:

```md
| [**Game name**](<https://official.example/game>) | ✅ Listed | — None | Mechanics<br><sub>Free daily scope; optional modes</sub> | 3 min | 🔵 Discovered | YYYY-MM-DD |
```

Use actual estimates, dates, origin and official links. Use the origin labels 🟢 Submitted, 🟡 Contact, 🔵 Discovered, or ⚪ Unrecorded exactly as defined in README. Recompute the category, standalone detail page, and origin totals in the Browse by category table. Verify the Puzzlday status against its live board, and use ✅ Listed only when present there; use ⚠️ Listed for live legacy entries or ❌ Not listed if a recorded historical game is no longer listed. Only link a published, successful individual `/games/...` review in the Detail page column; a comparison guide, category hub, preview drawer, or unpublished draft does not count. Use — None when no individual live review is found; keep legacy entries inside the collapsed review section. Escape any vertical bars in game text with a backslash. Preserve meaningful URL parameters and creator-provided referral details. Explain changes to the catalog in the commit message. Verify that the live site listing and README match when the site is published; do not count a draft as live. Close a review issue after the outcome is recorded. The live Puzzlday site remains subject to its own publication and approval process.

## Maintain the public submission tracker

Keep [SUBMISSIONS.md](SUBMISSIONS.md) synchronized with actual editorial outcomes and live catalog publication. Deduplicate the same public game; treat different games with the same name separately. Acknowledged mail or optional featured-review materials are not a listing decision. Use Queued, Needs information or re-test, Not listed, and Listed as defined in the tracker. Record neutral, concise reasons grounded in actual editorial replies or documented playtests; do not infer a rejection from silence or a draft. Do not publish private correspondence, sender contact details, non-public links, or withdrawn submissions. Verify a public game page before writing an unlisted record; identify nonlisted games by plain code-form public domain/path rather than promotional hyperlinks. Update totals and the last reconciliation date. When a substantive status changes, post one concise update on [the subscription issue](https://github.com/Haizhilingyu/awesome-daily-puzzle-games/issues/2) after the tracker commit is verified. Do not solicit new submissions while intake remains paused.

## Featured picks

Directory approval does not guarantee a feature. The site selects Friday Featured Picks using its published six-factor scorecard, with a minimum 8.0/10 for featured treatment. No paid placements or rankings. Do not advertise a game as featured before it is actually selected.

## Maintenance

Re-check existing public links regularly and report unavailable games, sign-in/paywall changes, and domain migrations. Move ambiguous older shared-host listings to the legacy review section rather than silently calling them compliant. Retain the historical verification date until a new real test is completed.

Contribute original factual catalog annotations under CC0. You must have the rights to contribute them. No copying of third-party game code, assets, or proprietary text.

## Maintainer operations

Authorized maintainers: see [OPERATIONS.md](OPERATIONS.md) for portable audit, queue review, synchronization and release modes. The [read-only validator](scripts/audit_catalog.py) can be run on any Python-enabled computer. [AGENTS.md](AGENTS.md) records repository-specific agent safeguards. A contributor is not authorized to publish the website or send email merely by opening an issue or reading the runbook.

# CodeBuddy v1.1 — ConstructEd 2026 Final Report

## Delivery status

All eight implementation phases are complete on branch `constructed-update`, created from `main` at `98634c9`. The branch has been pushed to `origin/constructed-update`. No commits or pushes were made to `main`, and the existing production branch behavior was left untouched.

## What was built

- **Phase 1 — Misconception labels:** added a fixed beginner taxonomy, validated model-selected IDs, and deterministic error-type fallback labels.
- **Phase 2 — Level-1 leak guard:** added a deterministic checker, retained prompt v1, added stricter prompt v2 as the default, retried one leaking hint once, and added a safe fallback nudge.
- **Phase 3 — Evaluation harness:** added 20 AI-drafted Python and JavaScript cases, offline mock mode, and a live v1/v2 runner. Mock results are marked MOCK and never saved as evaluation results.
- **Phase 4 — Evaluation section:** added saved summary, per-case table, leak details, study limits, and a pending state in the app.
- **Phase 5 — What's new:** added a Keep a Changelog file, a parser, a version derived from the newest changelog entry, a sidebar release panel, and a version badge.
- **Phase 6 — Guided demo:** extended the sample-only demo with misconception, leak-guard, What's new, and Evaluation examples. The leak-guard illustration is labeled as a sample, and narration remains off by default.
- **Phase 7 — Documentation:** updated the README and added the ConstructEd write-up, pilot plan, testing guide, and evaluation-to-write-up builder.
- **Phase 8 — Final report:** this report and the outstanding author actions in `BLOCKERS.md`.

## Tests and evaluation status

The final local suite passed **42 tests** with `python -m unittest discover -s tests -v`. Python syntax parsing passed for **22 Python files**. Offline mock mode emitted **40 visibly marked canned records** across both prompt versions and did not create `eval/results.json`.

The live comparison was attempted for both prompt versions, but all requests failed during DNS resolution before Gemini returned an HTTP status or model response. The saved report records 20 generation errors for v1 and 20 for v2, with zero hints checked; there is no valid leak-rate comparison. No learner pilot has been run. The mock records are harness checks, not evaluation results.

## Remaining author review

Review `eval/cases.json` first, especially each expected misconception ID and `fix_tokens`. Codex reviewed and corrected code/behavior mismatches, but the cases remain AI-drafted. Outstanding actions are listed in `BLOCKERS.md`.

## Commands for the author

Run the full local test suite:

```sh
python -m unittest discover -s tests -v
```

Run the offline harness check. It does not call Gemini or write `eval/results.json`:

```sh
python eval/run_leak_test.py --mock
```

After reviewing `eval/cases.json` and setting `GEMINI_API_KEY` locally, run the live evaluation for both prompt versions:

```sh
python eval/run_leak_test.py --live
```

The current environment could not resolve the Gemini API host. Rerun this command from a network where Gemini is reachable; do not interpret generation errors as successful or non-leaking hints.

Build the write-up from the resulting `eval/results.json`:

```sh
python tools/build_writeup.py
```

To publish later evaluation artifacts on the feature branch:

```sh
git switch constructed-update
git add eval/results.json eval/RESULTS.md docs/CONSTRUCTED_WRITEUP.md
git commit -m "Record live level-one evaluation"
git push origin constructed-update
```

The branch is already published. To deploy it on Render, the deployment owner must select `constructed-update` in the Render service settings; the repository contains no Render CLI or deployment configuration. Do not switch the judged `main` service as part of this work.

The second Render service and Devpost submission still require the author's authenticated accounts and the new service URL. See `BLOCKERS.md`.

## Files to review

- `eval/cases.json` — AI-drafted cases, expected misconceptions, and leak tokens.
- `debug_mode.py`, `misconceptions.py`, `leak_guard.py` — hint labels and level-one safety behavior.
- `eval/run_leak_test.py`, `eval/RESULTS.md`, `evaluation_view.py` — harness and pending/results presentation.
- `demo_script.py`, `CHANGELOG.md`, `release_notes.py` — guided sample and release panel.
- `docs/CONSTRUCTED_WRITEUP.md`, `docs/PILOT_PLAN.md`, `docs/TESTING.md` — submission and evaluation plan.
- `BLOCKERS.md` and `PROGRESS.md` — remaining owner actions and phase tracking.

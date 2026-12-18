# Testing CodeBuddy v1.1

## Automated unit tests

Run the local suite from the repository root:

```sh
python -m unittest discover -s tests -v
```

The tests cover misconception ID validation and fallback, deterministic level-one leak detection and retry behavior, evaluation case loading and mock mode, saved-results rendering helpers, release-note parsing and version selection, and the added demo data.

## Offline evaluation harness

```sh
python eval/run_leak_test.py --mock
```

Mock output is labeled MOCK, uses canned hints, makes no model call, and does not write `eval/results.json`. It verifies the harness path only; its leak counts are not evaluation results.

## Live evaluation

After the author sets `GEMINI_API_KEY` in the environment or local `.env`, run:

```sh
python eval/run_leak_test.py --live
```

This runs the real level-one generator once per case for both prompt versions and writes the observations to `eval/results.json` and `eval/RESULTS.md`. It may call Gemini and use free-tier quota. No live calls have been made as part of preparing this branch.

## Manual review still needed

Review every draft in `eval/cases.json`, confirm its expected misconception and fix tokens, inspect live results, and test the Streamlit app in a browser. No classroom pilot has been run.

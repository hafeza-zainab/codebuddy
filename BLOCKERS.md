# Outstanding Author Actions

These items need the repository owner or deployment owner. No secrets are requested or recorded here.

- The cases in `eval/cases.json` were reviewed and corrected for code/behavior mismatches, including the undefined list, JavaScript `NaN` behavior, and the uncommon Python walrus example. They remain AI-drafted; the author should review expected misconception IDs and fix tokens before treating live comparisons as meaningful.
- `eval/verify_report.md` reports 19 matching cases and one mismatch: `js_shared_reference` changes a shared array but has no output or assertion, so the stated behavior cannot be confirmed by running the snippet. The case was not changed automatically; add observable output/assertion or revise the expectation before relying on it.
- The project `.env` has a key available in the project venv, and the live comparison was attempted for both prompt versions. All requests failed during DNS resolution before any HTTP status or model response; `eval/RESULTS.md` therefore reports 20 generation errors per version and no hints checked. Rerun `python eval/run_leak_test.py --live` from a network environment that can reach Gemini. The key was never printed or stored in results.
- Create a second free Render service from `constructed-update`, copy the existing service's environment variables using the Render dashboard, and open the new URL in an incognito window. This needs authenticated Render account access; no Render deployment configuration or CLI is present in the repository. The existing judged `main` service was left untouched.
- Submit the write-up to Devpost and add the new service URL. This requires the author's authenticated Devpost account and the eventual Render URL; neither was available here.

After live evaluation, run `python tools/build_writeup.py` to copy the saved result counts and failures into the ConstructEd write-up. Then review and commit the generated evaluation artifacts on `constructed-update`.

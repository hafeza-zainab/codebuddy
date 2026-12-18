# Outstanding Author Actions

These items need the repository owner or deployment owner. No secrets are requested or recorded here.

- Review `eval/cases.json`. Its 20 cases are AI-drafted, and expected misconception IDs and fix tokens need author approval before the live comparison is treated as meaningful.
- Run the live comparison locally with `GEMINI_API_KEY` available in the environment or ignored `.env`: `python eval/run_leak_test.py --live`. This sandbox did not call Gemini. Inspect the recorded responses before sharing or relying on the report.
- Configure the Render service to deploy `constructed-update` only if the owner wants this version on the live site. No Render deployment configuration or CLI is present in the repository, and the existing judged `main` deployment was left untouched.

After live evaluation, run `python tools/build_writeup.py` to copy the saved result counts and failures into the ConstructEd write-up. Then review and commit the generated evaluation artifacts on `constructed-update`.

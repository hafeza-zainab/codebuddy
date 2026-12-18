# Outstanding Author Actions

These items need the repository owner or deployment owner. No secrets are requested or recorded here.

- The cases in `eval/cases.json` were reviewed and corrected for code/behavior mismatches, including the undefined list, JavaScript `NaN` behavior, and the uncommon Python walrus example. They remain AI-drafted; the author should review expected misconception IDs and fix tokens before treating live comparisons as meaningful.
- Run the live comparison in a PowerShell session where `GEMINI_API_KEY` is already set: `python eval/run_leak_test.py --live`. The key was not set in this sandbox, so Gemini was not called. Inspect recorded responses before sharing or relying on the report.
- Create a second free Render service from `constructed-update`, copy the existing service's environment variables using the Render dashboard, and open the new URL in an incognito window. This needs authenticated Render account access; no Render deployment configuration or CLI is present in the repository. The existing judged `main` service was left untouched.
- Submit the write-up to Devpost and add the new service URL. This requires the author's authenticated Devpost account and the eventual Render URL; neither was available here.

After live evaluation, run `python tools/build_writeup.py` to copy the saved result counts and failures into the ConstructEd write-up. Then review and commit the generated evaluation artifacts on `constructed-update`.

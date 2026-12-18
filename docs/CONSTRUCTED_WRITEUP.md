# CodeBuddy — ConstructEd 2026 Write-up

## Educational problem and why it matters

Students and first-time contributors can understand individual syntax rules yet still get stuck when an unfamiliar program fails. A direct corrected answer may get the code running without helping a beginner recognize the underlying idea next time. CodeBuddy focuses on helping learners inspect an error in stages and name a likely misconception.

## Inspiration

CodeBuddy combines a repository explainer with a debugging tutor. The ConstructEd direction emphasizes building understanding rather than only returning a right answer: a learner receives a nudge, a location to inspect, then a full explanation if needed.

## Solution

Debug mode offers three hint levels: a general nudge, a file-and-line pointer, and a full explanation with corrected code. A fixed misconception taxonomy adds a likely learning concept after the hint. A deterministic level-1 guard checks for code and fix details, retries a leaking hint once, and uses a safe nudge if the retry also leaks. Explain mode and repository-aware debugging remain available.

## Process

The work was organized into phases on the `constructed-update` branch. Existing repository loading, explain mode, and staged debug behavior were retained as the base. The new evaluation harness separates offline mock checks from live Gemini calls. The demo uses sample content and makes no model calls.

## Evaluation

<!-- EVALUATION_START -->
RESULTS PENDING
<!-- EVALUATION_END -->

The evaluation uses drafted cases and a deterministic leak check. It does not establish whether learners understand or retain the concepts.

## Challenges

Level one has to be useful without naming a fix. A prompt alone cannot guarantee that, so the prototype combines the prompt with a deterministic check and a safe fallback. The taxonomy is a first pass and should be reviewed for clarity and overlap.

## Limitations

The evaluation cases are AI-drafted and require author review. The automated check only looks for selected leak patterns and fix tokens; it cannot judge whether a hint is clear or pedagogically effective. No user study has been run. Live Gemini results remain pending until the author runs the live harness.

## Planned classroom pilot

**Planned, not done.** Invite three to five learners with informed consent. Do not collect names, account details, repository credentials, or other personal data. Ask each learner to explain what they think caused a sample error before and after using the hints. Observe whether they can describe the likely misconception and choose a next debugging step without copying a complete fix.

Success criteria for the pilot should be agreed before recruiting: learners can explain the cause in their own words, can identify a useful next step after a nudge, and report that the hint levels are understandable. Record only anonymous observations and aggregate feedback. This pilot has not been conducted, and no results are claimed here.

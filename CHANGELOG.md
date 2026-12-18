# Changelog

All notable changes to CodeBuddy are documented here.

## [1.1.0] - 2026-12-18

### Added

- Fixed beginner misconception labels in debug responses, with deterministic fallback labels.
- A deterministic level-1 leak guard, a second generation attempt, and a safe nudge fallback.
- A 20-case Python and JavaScript level-1 evaluation harness with offline mock mode and a live mode for prompt versions v1 and v2.
- An Evaluation section that displays saved results or clearly reports that results are pending.
- A “What's new” panel and a version badge derived from this changelog.
- Additional recorded demo steps for misconception labels, leak-guard behavior, What's new, and Evaluation.
- ConstructEd write-up, pilot plan, testing notes, and final report materials.

### Changed

- The level-1 prompt now has selectable v1 and v2 wording, with v2 selected by default.
- The demo retains its existing sample-only behavior and narration remains off by default.

### Evaluation status

- Live Gemini evaluation results are pending. No learner pilot has been run.

## [1.0.0] - 2026-11-12

### Added

- Beginner-friendly explanations for public GitHub repositories.
- Three staged debugging hint levels, including repository-aware code context and a mismatch check.
- A sample conversation demo, optional narration, and a session-only Gemini key field.
- GitHub repository loading through the REST API and Gemini responses with retries and model fallback.

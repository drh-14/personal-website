## 1. Preparation

- [x] 1.1 Initialize OpenSpec using the installed CLI without new dependencies or overwritten instructions; verify generated files remain under `openspec/`.
- [x] 1.2 Review proposal, specification, design, and tasks before implementation; verify strict OpenSpec validation passes and material choices have user approval.
- [x] 1.3 Obtain proportionate rendered approval under the required UI workflow; verify the approved view uses the specified copy and existing presentation.

## 2. Content implementation

- [x] 2.1 Add section-scoped biography and education assertions derived from the specification, preserving existing regression checks; run the focused tests and record expected RED failures against the unchanged page.
- [x] 2.2 Replace the About Me placeholder and authorized Education date only; run the focused tests and record GREEN results, then inspect the diff for unchanged styles, scripts, links, résumé, and unrelated content.

## 3. Verification and handoff

- [x] 3.1 Run repository checks and real-browser desktop/mobile scenarios; record readable, overflow-free biography, preserved navigation/interactions, and screenshots for each tested user-visible scenario in ignored output locations.
- [x] 3.2 Archive the change after verified implementation; verify OpenSpec validation succeeds and the archived tasks accurately reflect completed implementation work.

## Verification evidence

The UI delivery owner supplied the following evidence before archive. The documentation owner read the RED/GREEN and full Python logs; browser and Node results below are the delivery owner's report. Local evidence lives in ignored `__pycache__/` output and is not committed.

- Preparation: strict OpenSpec validation passed before implementation. The parent confirmed user approval of the rendered four-paragraph layout, wording, and education date before the tests were changed. The user separately approved the stale hero-heading assertion correction.
- RED: `biography-red.log` records a rendered WebKit failure comparing the original placeholder with four expected paragraphs. `education-red.log` records the expected failure comparing “Expected Dec 2026” with “Dec 2026”.
- GREEN: `profile-green.log` records both rendered content tests passing. `all-tests.log` records all six Python tests passing, including contact layout and résumé identity checks.
- Regression checks: the owner reported successful theme and motion Node tests, `git diff --check`, and an empty Impeccable changed-file detection result.
- Browser: Chromium at 1280×900 and 390×900 showed four visible paragraphs, no horizontal overflow, in-viewport bounds, and the expected education content. About, Education, and Contact anchors, dark-theme switching, unchanged contact destinations, and résumé retrieval (HTTP 200, PDF content type) passed.
- Screenshots: the owner captured light About Me and dark Education at both viewport sizes, plus mobile dark Contact, under `__pycache__/ui-preview/`. The owner visually inspected mobile light About Me and desktop dark Education and reported readable text without clipping.
- Scope: only biography and education text changed in production markup; styles, scripts, résumé, and other production content remained unchanged. The approved stale hero-test fix changes an assertion only.

Full no-mistakes validation, screenshot attachment, draft publication, PR-body cleanup, and final-head CI remain the delivery owner's post-archive obligations. Archive completion does not certify those later gates.

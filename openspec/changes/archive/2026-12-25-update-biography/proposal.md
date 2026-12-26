## Why

The About Me section contains placeholder copy. Darren supplied a biography and authorized updating the education date to reflect graduation.

## What Changes

- Replace the About Me placeholder with the supplied biography, lightly edited for grammar and readability.
- Replace the Education date “Expected Dec 2026” with “Dec 2026”.
- Update content assertions to verify the biography and graduation date rather than placeholder copy. Correct the separately approved stale hero-heading assertion without changing the hero content.
- Initialize the installed OpenSpec workflow for this repository without adding dependencies or changing site behavior.

## Capabilities

### New Capabilities

- `profile-content`: Defines the biography and education content visitors read, plus preservation of existing navigation and interactions. This records an existing page capability for the first time.

### Modified Capabilities

None; the repository had no existing OpenSpec specifications.

## Impact

Application changes are limited to text in `index.html` and relevant content tests in `tests/test_site.py`. OpenSpec artifacts document the change. Styles, scripts, links, résumé, experience dates, and hosting remain unchanged. No dependencies, APIs, credentials, or data migrations are introduced.

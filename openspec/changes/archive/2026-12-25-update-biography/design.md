## Context

See [proposal.md](proposal.md) for motivation and [profile-content](specs/profile-content/spec.md) for the content contract. The page is static HTML with existing CSS and JavaScript. The current content test requires the placeholder word “biography” and the old education date.

## Goals / Non-Goals

Keep the implementation a text replacement with corresponding content-test updates. Preserve existing markup conventions and classes; paragraph grouping must not require new styling. The work does not redesign the page or revise other biography-adjacent facts.

## Decisions

- Keep biography content in the existing About Me section rather than introduce a content system or dependency. The static page already supports this scope.
- Use the supplied copy with light grammatical edits. Describe the ambiguous school web-development involvement without inventing a club name. Retain the supplied relative dates.
- Change only the authorized Education date. Preserve the degree label, experience dates, and résumé even where further editorial alignment might be useful.
- Initialize OpenSpec using its installed CLI and `--tools none`, keeping workflow artifacts in `openspec/` without generating unrelated integration files or overwriting agent instructions.
- Derive focused content tests from the specification before changing the page. Preserve existing landmark, contact, résumé, theme, and motion checks. The user separately approved correcting the stale hero-heading assertion to match the existing heading; the hero itself remains unchanged.

## Risks / Trade-offs

- Longer copy may expose overflow or cramped layout → obtain the required rendered approval and verify desktop/mobile readability in a real browser; escalate styling needs instead of expanding this copy-only scope.
- Relative dates will age → preserve the user's wording now; future date maintenance is a separate request.
- A test could pass because matching text appears elsewhere → scope assertions to About Me and Education rather than only the whole page.

## Delivery and Rollback

The delivery owner records RED and GREEN evidence, runs repository checks and the full required gate, and archives the change after verified implementation. Publication is a draft PR with exactly one commit relative to the approved base and final-head CI verification. No production action is part of this change. A future rollback can restore the prior copy and associated content assertions together without data migration.

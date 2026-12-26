# profile-content Specification

## Purpose
Present Darren's supplied professional background and graduation date while preserving the personal website's established navigation and interactions.

## Requirements

### Requirement: About Me biography

The website SHALL replace the About Me placeholder with the following copy in exactly four paragraphs, one for each block below, in reading order. Typographic apostrophes and whitespace MAY vary without changing wording.

> I’m Darren, a recent graduate of Stony Brook University, where I studied computer science and applied mathematics and statistics. During my time there, I got into software engineering through a brief involvement in web development at school and a few hackathons.
>
> Last summer, I interned at AWS on the Amazon Connect team, working on a contact center as a service. I developed an interactive chat interface for creating rules that trigger contact center actions based on events such as specific words being spoken or sentiment detected through semantic analysis.
>
> This winter, I’m returning to AWS as a full-time software engineer based in NYC, rejoining Amazon Connect. I’m interested in how AI agents can contribute to this space and how advances in AI are opening up new business challenges and solutions across different fields.
>
> Feel free to connect with me on LinkedIn or shoot me an email!

#### Scenario: Visitor reads About Me

- **WHEN** a visitor reads the About Me section
- **THEN** the section presents the specified biography in exactly four paragraphs in reading order
- **AND** the placeholder “Your biography goes here” and its instruction to add paragraphs are absent

### Requirement: Completed graduation date

The Education section SHALL display “Dec 2026” instead of “Expected Dec 2026”. Its school and degree text SHALL remain unchanged.

#### Scenario: Visitor reads Education

- **WHEN** a visitor reads the Education section
- **THEN** the graduation date is “Dec 2026” without “Expected”
- **AND** the existing school and degree text remain visible

### Requirement: Existing presentation and interactions remain available

The page SHALL preserve existing section anchors, navigation and contact destinations, résumé access, theme controls, and motion behavior. The longer biography SHALL remain readable at desktop and mobile viewport widths without horizontal page overflow or obscured text.

#### Scenario: Visitor navigates the updated page

- **WHEN** a visitor follows About Me, Education, résumé, or contact navigation
- **THEN** the existing destinations remain unchanged and usable

#### Scenario: Visitor reads on desktop or mobile

- **WHEN** the updated biography is displayed at desktop or mobile widths
- **THEN** all biography text is readable without horizontal page overflow or obscured content
- **AND** the established theme and motion interactions remain available

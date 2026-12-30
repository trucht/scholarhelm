# Visual decisions

For a full assessment or requested diagram, lead with the recommendation and show one small, readable diagram using the applicant's actual choices. For a request about how the skill works, diagram how the three roles combine. For a simple lookup, omit the diagram unless requested. Respect preferred formats.

- For "Should I apply?", distinguish three decisions in order. Check binding eligibility, whether all essential costs can be covered and whether the earliest required action is still possible. A missing fact leads to a specific verification step. A confirmed shortfall calls for a realistic alternative. If all three pass, identify the first piece of application evidence to prepare. Never label a feasible application a guaranteed award.
- For a visual or printable version, use [the offline decision map](../assets/decision.html) as a self-contained HTML/SVG template. It is adapted from Cathryn Lavery's [Diagram Design](https://github.com/cathrynlavery/diagram-design) and requires no separate installation. Work on a copy. Keep the embedded MIT notice. Translate the page language, headings, SVG title, description, labels and notes together. Adapt the branches to the evidence. For an unknown cutoff, route to checking it instead of ruling out the cycle. Put each relevant source, checked date and supporting detail outside the SVG. Keep personal identifiers out.
- Keep diagrams legible on a narrow screen with local scrolling and a short text equivalent. Use short labelled branches, one prominent next action, no remote resources and no executable markup from external sources. Escape applicant text, inspect the rendered copy for clipped labels or ambiguous arrows and run the [custom HTML checks](slides.md#check-customised-layouts). When HTML cannot be delivered or a chat answer suffices, use the same decision logic inline.

- Use a top-down Mermaid flowchart when supported. Keep labels short and in the user's language. Use roughly 5–9 nodes with a meaningful branch or convergence. Keep source links, figures, long labels and caveats outside the diagram. When Mermaid is unavailable, provide a rendered diagram if possible, otherwise a compact decision table.
- Adapt the pattern below. Replace every generic label with the specific goal, target, criterion, evidence or action. Distinguish missing evidence from a proven shortfall. Only show branches relevant to the case. A cleared gate leads to the next check, never to a guaranteed offer.
- Follow with a short comparison where useful, the simulated review and one next step with the greatest effect. Don't duplicate all diagram text. If asked only for a visual, let the diagram stand on its own.

```mermaid
flowchart TD
    A["Goal and constraints"] --> B["Programme and institution"]
    A --> C["Scholarship and intake"]
    B --> D{"Decisive requirement"}
    C --> D
    D -->|Supported| E["Next application step"]
    D -->|Unclear| F["Request specific evidence"]
    D -->|Shortfall| G["Check alternative"]
```

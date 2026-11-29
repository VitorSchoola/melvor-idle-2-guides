# Guide redesign reference

The Route Library uses the Specimen Index design. Its visual tokens, type scale and component states are recorded in the design system and its Impeccable sidecar. Use the guide page design for the implemented reading layout and authoring workflow. [Rendered library](../guides/index.html) · [Design system](../DESIGN.md) · [Component examples](../.impeccable/design.json) · [Landing page brief](../.impeccable/surfaces/guides-index-html.md) · [Guide page design](guide-page-design.md)

## What shipped on the landing page

- **Frame.** A deep pine masthead with the game name and a Browse guides link leads into the title, introduction and forest-trail image. The trail represents progression across the catalog as guide topics change. The decorative image has empty alt text and ships with the page. [Cover artwork](../guides/assets/forest-trail.jpg)
- **Typography and color.** Locally hosted Alegreya sets the titles. System sans sets prose, labels and controls. Cool paper carries the index, ink and muted green separate primary text from metadata, and citron marks wayfinding and focus on pine.
- **Comparison.** Each ruled row puts the title and level range first, the summary and update details second, and the guide and calculation links last. The Topic select shares a column with the guide actions at desktop and tablet widths.
- **Responsive layout.** The content wrapper caps at `74rem` with fluid gutters. The index moves to two columns at `48rem` and one at `34rem`. The cover stacks independently at `42rem`. On phones the guide and calculation links can sit beside each other below the summary.
- **Behavior.** Search and the native topic selector filter the pre-rendered list. The result count updates, a zero-results state offers recovery, and Clear filters returns focus to search. The list and its links are available with JavaScript disabled. Print uses a light layout and hides the decorative cover image and filters.
- **Build.** The index builder reads guide metadata and produces `guides/index.html` and `guides/catalog.json`. The Pages packager includes the catalogued public guides and explicitly listed assets. [Index template](../.agents/skills/route/scripts/index.html) · [Index builder](../.agents/skills/route/scripts/build_index.py) · [Pages packager](../tools/build_pages.py)

## Carry the design into reading pages

Use the pine and paper surfaces, Alegreya heading hierarchy, fine rules, tabular numerals and visible focus states to connect the guides to the library. A compact masthead can carry the game name and library link while leaving room for the guide title, level range, recommendation and section navigation. The split cover, forest image and search controls belong to the library.

Keep explanations near a `60–75ch` reading measure. Give route, materials and GP tables the width they need. On narrow screens, confine horizontal scrolling to the table where needed and keep its column headings and units available. Use the library's labels, focus treatment and button states for guide controls such as the GP/h calculator.

Make build, assumptions, limitations, sources and calculation JSON easy to reach. Preserve the meaning and units of rates and estimates, the existing section anchors, and the distinction between public estimates and saved-character results. Personal views also need their save timestamp, audit data and links back to the public reference where provided. [Product context](../PRODUCT.md)

## Source files and comparison cases

| Surface | Where the markup comes from | What to exercise in the redesign |
| --- | --- | --- |
| [Public Fletching](../guides/fletching/1-50/guide.html) | The checked-in HTML is the public page. | Find the recommended stages and materials, compare alternatives, open calculations and check print layout. |
| [Public Early money-making](../guides/money-making/1-40/guide.html) | The [public builder](../tools/character_state/build_money_guide.py) calls the [renderer](../tools/character_state/render_money_making.py) and uses the [shared money-making template](../tools/character_state/money-making.html). | Move from the recommended methods to rate and combat comparisons. Expand a method table and submit the offline GP/h calculator. Check that print includes collapsed tables. |
| Personalized Fletching | The [character guide writer](../tools/character_state/update_guides.py) uses the [personal leveling template](../tools/character_state/personal-guide.html). | Find the remaining stages, materials and snapshot details. Exercise the calculation download and the opt-in reload control. |
| Personalized money-making | The character guide writer calls the same money-making renderer and template as the public page. | Verify saved-character requirements, estimate status, the public reference link, the audit download and the calculator. |

Start review with public Fletching for long-form reading and Early money-making for dense tables and interaction. Shared money-making template changes affect both variants. Personalized outputs are written under `data/character/guides/` and stay local. [Character guide workflow](../README.md#personalize-a-guide)

## Verification reference

- The landing page was checked at `1440×900`, `768×1024`, `390×844` and `320×740`. The final trail image was checked at desktop and phone widths. Reproduce those views from the project root with the following command.

  ```powershell
  .\.agents\skills\impeccable\scripts\impeccable.cmd shot guides/index.html --viewport 1440x900,768x1024,390x844,320x740 --full --out .impeccable/review/guide-redesign-reference
  ```

- For guide changes, review those widths with the longest table, keyboard navigation, section anchors, the local calculator and print preview. Open public pages from disk and from a Pages package to check relative links and assets.
- For generated money-making pages, run the public builder and its `--check` using the repository's documented environment. Regenerate the library index when its inputs change, then run the index `--check` and build the Pages package. [Money-making build commands](../README.md#update-or-extend-the-money-making-guide) · [Pages workflow](../.github/workflows/pages.yml)

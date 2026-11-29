# Guide page design

Use this pattern for public leveling and GP guides and their saved-character views. The reading pages share the Route Library's palette and typography. [Design system](../DESIGN.md) · [Landing page reference](guide-redesign-reference.md) · [Reading page brief](../.impeccable/surfaces/guide-reading-pages.md)

## Page order

1. **Masthead and opening.** Show the game name and Route library link. Use one Alegreya heading that identifies the skill and level range or the task. Start with the recommendation or current progress. Put the assumption or prerequisite that can change the decision next to it.
2. **Facts.** Use the ruled definition list for facts the reader needs at a glance, such as the full-chain time, Combat and non-combat ranges, or remaining XP. Make scope and units clear. Identify local results with the save timestamp and the age of the data at generation.
3. **Contents and files.** List section links in reading order. Keep the public reference, calculation JSON or print action below the section links as applicable. Preserve published anchor IDs when editing a guide. The contents rail stays beside the article above `60rem` and moves above it at `60rem`. At `42rem` and below, keep the primary section link visible and put the other links and files in the native disclosure. Start with the disclosure open in the HTML so the links are immediately available without JavaScript.
4. **Main route or comparison.** Give the first table the article's full width. For a leveling guide, show the method, effective XP/h and time for each level band. For GP, show the method, its requirements and which rate or scenario applies. Keep nearby advice next to the decision it explains.
5. **Supporting detail.** Give materials, alternatives and bonuses, worked examples, assumptions and sources descriptive headings. Use the calculation file for auditable inputs and results. Keep the measured GP/h calculator beside its instructions.

The opening follows the short recommendation and early milestone table used in the Melvor2 Runecrafting and Mining guides. The contents rail gives preparation and leveling stages distinct entry points, as in WoW-Professions' Alchemy guide. These examples informed page structure. Use the project's research rules for game values. [Runecrafting](https://melvor2.com/guides/melvor-idle-2-runecrafting-guide/) · [Mining](https://melvor2.com/guides/melvor-idle-2-mining-guide/) · [Alchemy](https://www.wow-professions.com/guides/wow-alchemy-leveling-guide)

## Author or update a page

- Start with the public Fletching markup for a new static route. Keep the skip link, guide cover, contents and article. Link `../../assets/guide.css` and load `../../assets/guide.js` with `defer` from `guides/<skill>/<start>-<end>/guide.html`. The stylesheet loads Alegreya from the local assets directory and caps running prose at `70ch`. The script initializes the phone disclosure and adds a visible cue to tables with overflowing columns. [Public Fletching markup](../guides/fletching/1-50/guide.html) · [Shared stylesheet](../guides/assets/guide.css) · [Shared script](../guides/assets/guide.js)
- For generated GP pages, edit the money-making template and renderer. The public builder regenerates the checked-in HTML. The local guide writer uses the same renderer for personalized GP pages and the leveling template for personalized routes. Those outputs resolve the library under `../../../guides/` from `data/character/guides/`. [Money-making template](../tools/character_state/money-making.html) · [Renderer](../tools/character_state/render_money_making.py) · [Local leveling template](../tools/character_state/personal-guide.html)
- Put each table inside a named, keyboard-focusable `.table-wrap` region. Use column headers and row headers where a cell identifies its row. Apply `.num` to the headers and cells for right-aligned numeric columns. Use `.table-wrap--wide` for dense comparisons with five or more columns. It preserves a usable table width and pins the row labels on phones. Keep units in the headers and reserve horizontal scrolling for the table region.
- Use native links, labels and disclosures. Keep the core guide readable offline with JavaScript disabled. Provide the calculation formula when the interactive calculator is unavailable. Use print styles that let wide tables fit the paper and omit navigation and form controls. Include the contents of printed disclosures.
- Follow the route workflow for each guide's metadata and calculation files. Store the files next to the HTML. Publish through the library index and Pages packager. [Route workflow](../.agents/skills/route/SKILL.md) · [Pages packager](../tools/build_pages.py)

## Check before committing

Open the guide at `1440×900`, `768×1024`, `390×844` and `320×740`. Follow the skip link and contents with the keyboard, scroll the widest table to its last column, and confirm the page itself stays within the viewport. Open the calculation file and return to the library. For generated pages, check the local variant with a representative save or fixture, including missing prerequisites and empty results where applicable. For money-making, submit the calculator and confirm collapsed comparison tables are included in print.

Run the index builder and validator, then build the Pages artifact into a fresh output directory. Open a guide from the package to confirm the stylesheet and fonts load and local links resolve. For money-making, also run the public builder and its `--check` against the reference game package. [Build commands](../README.md#update-or-extend-the-money-making-guide)

```powershell
python -X utf8 .agents/skills/route/scripts/build_index.py
python -X utf8 .agents/skills/route/scripts/build_index.py --check
```

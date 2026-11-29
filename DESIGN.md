---
name: Melvor Idle 2 Route Library
description: A specimen index in deep pine and cool paper.
colors:
  accent: "#d9e58e"
  paper: "#eff1e8"
  field: "#f8f9f3"
  pine: "#142b2b"
  ink: "#172c28"
  muted: "#485b53"
  link: "#285641"
  link-hover: "#13382a"
  line: "#b6c0b4"
  control: "#74877a"
  cover-text: "#f7f5e8"
  cover-muted: "#d6e0d7"
  cover-line: "#657d74"
  focus: "#366845"
  print-paper: "#ffffff"
typography:
  display:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "clamp(3.1rem, 7.25vw, 6rem)"
    fontWeight: 500
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "clamp(2.15rem, 4vw, 3rem)"
    fontWeight: 500
    lineHeight: 1
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "clamp(1.75rem, 2.9vw, 2.25rem)"
    fontWeight: 500
    lineHeight: 1.02
    letterSpacing: "-0.025em"
  body:
    fontFamily: "system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.55
  label:
    fontFamily: "system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 650
    lineHeight: 1.55
  guide-display:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "clamp(2.65rem, 5.2vw, 4.8rem)"
    fontWeight: 500
    lineHeight: 0.98
    letterSpacing: "-0.04em"
  guide-headline:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "clamp(1.95rem, 3.5vw, 2.75rem)"
    fontWeight: 500
    lineHeight: 1.05
    letterSpacing: "-0.025em"
  guide-title:
    fontFamily: "Alegreya, Georgia, serif"
    fontSize: "1.5rem"
    fontWeight: 500
    lineHeight: 1.14
  guide-body:
    fontFamily: "system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 400
    lineHeight: 1.6
  guide-lead:
    fontFamily: "system-ui, sans-serif"
    fontSize: "clamp(1rem, 1.6vw, 1.125rem)"
    fontWeight: 400
    lineHeight: 1.6
  guide-table-text:
    fontFamily: "system-ui, sans-serif"
    fontSize: "0.9375rem"
    fontWeight: 400
    lineHeight: 1.6
    fontFeature: '"tnum"'
  guide-formula:
    fontFamily: "ui-monospace, Consolas, monospace"
    fontSize: "0.92rem"
    fontWeight: 400
    lineHeight: 1.65
rounded:
  control: "0.25rem"
spacing:
  label-gap: "0.375rem"
  control-inset: "0.75rem"
  row-padding: "1.375rem"
  page-gutter: "clamp(1.25rem, 5vw, 4rem)"
components:
  browse-link:
    textColor: "{colors.accent}"
    typography: "{typography.label}"
    height: "2.75rem"
  search-field:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: "0.625rem 0.75rem 0.625rem 2.5rem"
    height: "2.875rem"
  topic-select:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: "0.625rem 0.75rem"
    height: "2.875rem"
  guide-action:
    backgroundColor: "{colors.pine}"
    textColor: "{colors.cover-text}"
    typography: "{typography.label}"
    rounded: "{rounded.control}"
    padding: "0 0.75rem"
    height: "2.75rem"
  guide-action-hover:
    backgroundColor: "{colors.link-hover}"
    textColor: "{colors.cover-text}"
  guide-action-active:
    backgroundColor: "{colors.accent}"
    textColor: "{colors.pine}"
  clear-filters:
    textColor: "{colors.link}"
    typography: "{typography.label}"
    height: "2.75rem"
  guide-entry:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.ink}"
    padding: "1.375rem 0"
  guide-cover:
    backgroundColor: "{colors.pine}"
    textColor: "{colors.cover-text}"
    typography: "{typography.guide-display}"
  guide-contents:
    backgroundColor: "{colors.paper}"
    textColor: "{colors.link}"
    width: "11.5rem"
  guide-table:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    typography: "{typography.guide-table-text}"
  session-calculator:
    backgroundColor: "{colors.field}"
    textColor: "{colors.ink}"
    padding: "1rem"
---

# Design System: Melvor Idle 2 Route Library

## Overview

**Creative North Star: "The Specimen Index"**

Deep pine and landscape photography suggest the cover of a natural-history reference. Cool paper, fine rules and a steady type hierarchy bring the same care to scanning and comparing entries.

The route library uses the landscape cover to introduce the collection. Reading pages carry the same palette and type hierarchy into a compact pine masthead, ruled facts and wide comparison tables. [Route library](guides/index.html) · [Library brief](.impeccable/surfaces/guides-index-html.md) · [Reading page brief](.impeccable/surfaces/guide-reading-pages.md)

**Key Characteristics:**

- Pine cover, cool paper and a focused citron accent.
- Locally hosted Alegreya for headings and system sans for reading and controls.
- Ruled rows and shared column alignment for comparison.

## Colors

### Primary

Citron marks wayfinding, text selection, the cover edge and the pressed guide action. Pine supports the cover and the resting guide action.

### Neutral

Paper holds the index and the guide article. The lighter field tone identifies controls, tables and formulas, with a darker control border for field edges. Ink and muted green carry body text and supporting details, with warm and muted ivory serving those roles on pine. Fine rules change tone with their surface. Print uses white paper and the existing ink for the cover and table headings.

**The Focus Rule.** Draw a 2px outline with a 4px offset in forest green on paper and citron on pine.

## Typography

Use the Alegreya hierarchy for the page, section and entry titles. System sans carries descriptions, labels, links and dates. Use the body style for prose, the semibold label style for actions and field labels, and the same label size at regular weight for quiet metadata.

Reading pages use the guide display, headline and title roles for the page heading, sections and subsections. Guide prose uses a 70ch measure with 1.6 line height. Table text is slightly smaller, with semibold headings and end-aligned numeric columns. Set displayed formulas in monospace on field paper and let long expressions wrap.

**The Comparison Rule.** Use tabular figures for counts, level ranges, update dates and numeric table values.

## Layout

Follow a centered measure (maximum 74rem) and fluid side gutters. Align controls and entries to the same columns, keeping the action column easy to find. Shift from three columns to two at 48rem and stack the index at 34rem. The image-and-title section has its own stacking threshold at 42rem.

On reading pages, pair an 11.5rem sticky contents rail with a flexible article. At 60rem move the rail above the article and wrap the links. At 42rem stack the cover facts and keep the primary section link visible above a disclosure for the other links and files. Let tables span the article and keep horizontal scrolling inside the table region. Print uses the full page width, removes interface controls and lets the tables fit the paper.

## Elevation & Depth

The system uses flat surfaces, fine rules and a thin accent edge. The library gets depth from landscape photography. Reading pages use tone and rule weight to separate the masthead, sections and totals.

## Shapes

Square edges frame the photography and index. Use a small radius on fields and filled actions. Thin, straight rules separate entries.

## Components

- **Browse link.** Citron text with a down arrow on pine. Hover changes it to ivory and adds an underline.
- **Search and topic fields.** Visible labels above matching controls. A search icon marks the text field and the topic field uses the native select. Hover deepens the border to ink.
- **Guide action and supporting links.** The solid pine guide link turns forest green on hover and citron on press. The calculations link and clear-filters button use underlined text.
- **Guide entry.** A full-width ruled row groups the title and range, the summary and metadata, and the actions. The three groups retain their reading order when stacked.
- **Guide cover.** A compact game masthead and citron library link sit on pine. The recommendation and its qualifying context sit beside a ruled list of facts with end-aligned values. On narrow screens the facts follow the recommendation.
- **Guide contents.** A labeled list links to article sections. A rule separates section links from calculation and print resources. On phones, the primary link is underlined and the native **More sections and files** disclosure starts collapsed when JavaScript runs. Secondary links form two columns when expanded. The links remain visible with JavaScript disabled.
- **Comparison table.** Pine column headings carry units, and fine rules separate rows on field paper. Use bold text and a stronger rule for totals. Use a labeled, keyboard-focusable scroll region, and show a muted instruction above it when the table overflows. Wide tables keep the first column visible on phones.
- **Calculation details.** Native disclosures keep supporting tables or assumptions near the comparison. Use a field-paper block for a formula or a rule above and below a supporting note.
- **Session calculator.** Visible labels sit above native inputs in a wrapping grid on field paper. The action follows the pine, forest green and citron states. Place the result below the fields.

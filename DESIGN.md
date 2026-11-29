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
---

# Design System: Melvor Idle 2 Route Library

## Overview

**Creative North Star: "The Specimen Index"**

Deep pine and landscape photography suggest the cover of a natural-history reference. Cool paper, fine rules and a steady type hierarchy bring the same care to scanning and comparing entries.

The [route library](guides/index.html) is the reference surface. Its composition and content priorities belong in the [surface brief](.impeccable/surfaces/guides-index-html.md). Individual guides have separate styles.

**Key Characteristics:**

- Pine cover, cool paper and a focused citron accent.
- Locally hosted Alegreya for headings and system sans for reading and controls.
- Ruled rows and shared column alignment for comparison.

## Colors

### Primary

Citron marks wayfinding, text selection, the cover edge and the pressed guide action. Pine supports the cover and the resting guide action.

### Neutral

Paper holds the index. The lighter field tone identifies form controls, with a darker control border for their edges. Ink and muted green carry body text and supporting details, with warm and muted ivory serving those roles on pine. Fine rules change tone with their surface.

**The Focus Rule.** Draw a 2px outline with a 4px offset in forest green on paper and citron on pine.

## Typography

Use the Alegreya hierarchy for the page, section and entry titles. System sans carries descriptions, labels, links and dates. Use the body style for prose, the semibold label style for actions and field labels, and the same label size at regular weight for quiet metadata.

**The Comparison Rule.** Use tabular figures for counts, level ranges and update dates.

## Layout

Follow a centered measure (maximum 74rem) and fluid side gutters. Align controls and entries to the same columns, keeping the action column easy to find. Shift from three columns to two at 48rem and stack the index at 34rem. The image-and-title section has its own stacking threshold at 42rem.

## Elevation & Depth

The system uses flat surfaces, fine rules and a thin accent edge with depth in the landscape photography.

## Shapes

Square edges frame the photography and index. Use a small radius on fields and filled actions. Thin, straight rules separate entries.

## Components

- **Browse link.** Citron text with a down arrow on pine. Hover changes it to ivory and adds an underline.
- **Search and topic fields.** Visible labels above matching controls. A search icon marks the text field and the topic field uses the native select. Hover deepens the border to ink.
- **Guide action and supporting links.** The solid pine guide link turns forest green on hover and citron on press. The calculations link and clear-filters button use underlined text.
- **Guide entry.** A full-width ruled row groups the title and range, the summary and metadata, and the actions. The three groups retain their reading order when stacked.

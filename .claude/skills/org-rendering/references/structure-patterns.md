# Structural patterns for Org rendering

Use these patterns after source content has been classified.  They complement
the EPUB-specific patterns in `epub2org/PATTERNS.org`; they are deliberately
about structural evidence and output, rather than a particular extractor's
regular expressions.

## P1 — ordinary prose only: safe unfill

**Evidence:** consecutive lines share the same body-text region and do not
carry list, caption, heading, table, note, bibliography, or index signals.

**Output:** join source-wrapped lines into one Org paragraph.  Keep deliberate
paragraph breaks.

**Do not apply to:** any line with an indentation or column position that has
structural meaning.  A global “join all lines” step is a data-loss operation.

## F4 — page footnotes without HTML anchors

**Evidence:** a page has all of the following:

1. a superscript or otherwise identifiable note marker in body text;
2. a separated note-number/text region near the page footer;
3. layout/page evidence that establishes its number and reading order.

**Output:** use a stable Org footnote identifier and pair reference with
definition only when the association is supported.  Source page + note number
is an acceptable internal identifier when no durable anchor exists, e.g.
`[fn:p016-1]`.

**Failure mode:** a bare digit is not proof of a footnote relationship.  Keep
an unmatched marker or definition visible and place it in the conversion
diagnostic rather than guessing a link.

## B1 — hanging-indent bibliography

**Evidence:** a back-matter section has a first line at a page-relative x-position
and its continuation lines at a repeatably deeper x-position.  A new first-line
indent starts the next record.  EPUB/HTML may instead provide explicit record
elements.  Compare each line to the current page's text baseline: facing pages
often shift the whole text area, so absolute x-coordinates are not record IDs.

**Output:** make one logical Org record per entry.  Preserve the source's
punctuation and line-level information necessary to distinguish the record; do
not infer missing authors, dates, or BibTeX keys.  A plain Org list is suitable
when the entries are semantically list-like.  If a bibliography explicitly
indents repeated-author entries in place of repeating the name, preserve that
visible inheritance as a nested item rather than inventing the omitted name.

```org
* Bibliography

- Chang, Hasok. 2022. /Realism for Realistic People/...
- Longino, Helen. 1990. /Science as Social Knowledge/...
```

**Validation:** entry-start count is stable, and each continuation belongs to
the preceding entry—not to an adjacent one.

## X1 — multi-column index

**Evidence:** an index region has two or more x-separated text columns;
main entries and subentries often use distinct x offsets.  Raw extraction often
interleaves them horizontally or fuses them into a single prose paragraph.
Determine each column's baseline per page; facing-page margins may shift both
columns together.

**Reading order:** complete the left column from top to bottom, then the next
column, before continuing to the next page.  Do not sort extracted strings to
repair a broken order: that can erase ranges, cross-references, and subentries.

**Output:** use the simplest lossless, searchable representation.  If the
index grammar is reliably parsed, retain main-entry/subentry indentation.  If
not, an example block preserves an index more faithfully than invented lists:

```org
* Index

#+begin_example
abduction, 46, 52
  inference to the best explanation, 52
accuracy, 75–78
#+end_example
```

**Validation:** verify a sample across both columns and pages; alphabetic order
should be plausible within a physical column, and no right-column entries may
appear between two left-column entries.

## Escalation rule

When a structure cannot be proven with its source evidence, render it
losslessly, note the uncertainty, and leave a small reproducible diagnostic.
Never hide the uncertainty by flattening it into smooth prose.

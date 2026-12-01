---
status: accepted
date: 2026-12-01
decision-makers: depuschm
---

# Cover the churches by family, help readers find their church, and describe groups outside the creeds on pages of their own

## Context and Problem Statement

The Center for the Study of Global Christianity counts 53,000 denominations and 4,700,000 congregations in 2026 ([Status of Global Christianity, 2026, lines 34 and 35](https://worldchristiandatabase.org/static/downloads/Status-of-Global-Christianity-2026.pdf)). A page for every church is impossible, and most churches share the teaching of a family that already has a page ([ADR-0007](0007-describe-churches-on-their-own-terms.md), [ADR-0010](0010-distinguish-church-families-from-movements.md)). Readers still need to find the page that describes their own church, and contributors need to know when a church deserves a page of its own.

The same statistics count some groups as Christians whose teaching stands outside the historic creeds, such as the Church of Jesus Christ of Latter-day Saints, Jehovah's Witnesses and the Oneness Pentecostal churches. The guidelines are built on what the churches teach together, beginning with the creeds ([What the churches confess together](../../general/beliefs.md)), and the World Council of Churches describes itself as "a fellowship of churches which confess the Lord Jesus Christ as God and Saviour according to the scriptures and therefore seek to fulfil together their common calling to the glory of the one God, Father, Son and Holy Spirit" ([Constitution and Rules of the World Council of Churches, I](https://www.oikoumene.org/sites/default/files/2026-03/Constitution-and-Rules-of-the-WCC-June%202023.pdf)). Readers ask about these groups, and leaving them out would leave those questions unanswered.

## Decision Drivers

* Coverage: every reader should find a page that describes their church.
* A collection that can be maintained: pages only where they add something.
* Accuracy and respect: describe every group in its own terms, without presenting groups outside the creeds as one of the church families, and without judging them ([ADR-0007](0007-describe-churches-on-their-own-terms.md)).

## Considered Options

* A page for every church that asks for one
* Church family pages only, with no help to find them, and no pages for groups outside the creeds
* Church family pages, a lookup of the largest churches, a rule for when a church gets its own page, and brief descriptive pages for the largest groups outside the creeds, in a group of their own

## Decision Outcome

Chosen option: "Church family pages, a lookup, a rule, and brief pages for groups outside the creeds".

* **Church families** keep their pages. A church is described on its family's page, under "Differences within the tradition" where it differs, unless it has teaching or practice that no existing page describes and is either large (more than about one million members) or often asked about. Then it gets a page of its own.
* **A lookup**, [Which page covers my church?](../../traditions/find-your-church.md), maps the largest and most-asked-about churches to the page that describes them, each with a source. The `ask-guidelines` skill uses it, and for a church that isn't listed, works out its family from the church's own statement of faith or its world body, and says so.
* **Groups outside the historic creeds**, that describe themselves as Christian but whose teaching departs from the creeds the churches share, get brief pages of their own, from [`traditions/_outside-creeds-template.md`](../../traditions/_outside-creeds-template.md), listed in a separate group of the index. Each page describes the group in its own terms, from its own statements; says first, from those statements, how its teaching differs from the creeds; and reports how the churches regard it, attributed. These pages have no key rules and map nothing to the general rules, which state what the churches teach together.

### Consequences

* Good, because every reader can find a page for their church, and readers asking about groups outside the creeds get a sourced, neutral answer.
* Good, because the number of pages stays manageable, and contributors have a clear rule.
* Bad, because a reader whose church is described on its family's page may find less about it than they hope. The family pages show the differences within each tradition, and the lookup names the page to read.
* Bad, because describing groups outside the creeds risks either offending them or seeming to treat them as one of the churches. The pages use the groups' own statements for their teaching and the churches' own statements for how the churches regard them, and judge neither.

### Confirmation

`scripts/check_citations.py` requires a source link in every list item and table row of the lookup and of every page. `scripts/rank.py check` fails if a page for a group outside the creeds has key rules, or names a rule ID that doesn't exist.

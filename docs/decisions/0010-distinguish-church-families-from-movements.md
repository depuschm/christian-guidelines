---
status: accepted
date: 2026-11-30
decision-makers: depuschm
---

# Distinguish church families from movements across the churches, and describe teaching, not membership

## Context and Problem Statement

The church pages ([ADR-0007](0007-describe-churches-on-their-own-terms.md)) describe church families: formally organised churches, such as the Catholic Church or the Lutheran churches, each with its own teaching documents. A reviewer pointed out two gaps:

* Many Christians identify less with a church than with a tendency that runs across the churches, such as evangelical, charismatic or post-evangelical. These tendencies have no membership and no official teaching, so they don't fit a page that describes a church's official teaching.
* The members of a church don't all believe what it officially teaches. In many large churches, members hold a wide range of beliefs, so a church page can't tell a reader what a given member believes.

Scholarship draws the same line. The St Andrews Encyclopaedia of Theology distinguishes denominational traditions, "that shape a particular church over an extended period", from spiritual traditions "crossing denominational lines", such as evangelical and charismatic traditions, and from contextual traditions ([Christian Theology, 5](https://www.saet.ac.uk/Christianity/ChristianTheology#section5)). The Pew Research Center calls evangelicalism "a trans-denominational movement", and notes that such movements overlap ([Christian Movements and Denominations](https://www.pewresearch.org/religion/2011/12/19/global-christianity-movements-and-denominations/)). Surveys show the range of belief within churches: in Western Europe, "many non-practicing Christians say they do not believe in God 'as described in the Bible'", while most church-attending Christians do ([Pew Research Center, Being Christian in Western Europe](https://www.pewresearch.org/religion/2018/05/29/being-christian-in-western-europe/)).

How should the guidelines cover movements, and make clear what church pages can and can't say?

## Decision Drivers

* Accuracy: a page shouldn't present a loose tendency as an organised group, or a church's official teaching as what all its members believe.
* Usefulness: readers who see themselves in a movement rather than a church should find a description of it.
* Respect and neutrality: movements, like churches, are described in their own terms and not ranked or judged ([ADR-0007](0007-describe-churches-on-their-own-terms.md)).

## Considered Options

* Leave movements out, and keep the church pages as they are
* Treat movements as church traditions, with the same page format
* Keep church families and movements apart: church pages for church families, and a separate kind of page for movements across the churches, with their own template; and state on the index that church pages describe official teaching, not what every member believes

## Decision Outcome

Chosen option: "Keep church families and movements apart".

* **Church families** (denominational traditions) keep their pages and template. Each page describes the family's official teaching, from its own teaching documents. The index of church traditions says plainly that the pages describe teaching, not membership: members of a church may hold a wide range of beliefs.
* **Movements across the churches** (spiritual traditions in the encyclopaedia's terms) get pages of their own, in `traditions/` under a separate heading of the index, from [`traditions/_movement-template.md`](../../traditions/_movement-template.md). A movement page says first that it describes a tendency, not an organised group with members or official teaching. It describes the movement through scholarship and through the movement's own statements, attributed; shows which churches it is found in and how it differs within itself; and maps its characteristic convictions to the general rules where they match. Like church pages, movement pages have no key rules and no scores for convictions.
* Where a church family and a movement overlap, as with Pentecostal churches and the charismatic movement in other churches, the pages link to each other rather than repeat each other.

### Consequences

* Good, because readers can find movements they identify with, described without being forced into the shape of a church.
* Good, because the church pages no longer suggest that every member of a church holds its official teaching.
* Bad, because movements are harder to describe than churches: they have no official texts, their boundaries are disputed, and their names are sometimes used as labels by others. Movement pages rely on scholarship and the movements' own statements, show the range within each movement, and attribute every description.
* Bad, because a reader may belong to a church and also to one or more movements. The pages link to each other so that both can be read together.

### Confirmation

`scripts/check_citations.py` requires a source link in every list item and table row on church and movement pages. `scripts/rank.py check` fails if either kind of page has key rules, or names a rule ID that doesn't exist.

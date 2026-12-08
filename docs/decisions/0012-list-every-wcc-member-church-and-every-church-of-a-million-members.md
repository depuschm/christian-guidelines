---
status: accepted
date: 2026-12-08
decision-makers: depuschm
---

# List every member church of the World Council of Churches, and every church of a million members, in the church finder

## Context and Problem Statement

[ADR-0011](0011-cover-churches-by-family-and-describe-groups-outside-the-creeds.md) set up a lookup, [Which page covers my church?](../../traditions/find-your-church.md), of "the largest and most-asked-about churches". That gave no way to tell whether the lookup was complete. When it was compared with the World Council of Churches' [list of member churches](https://www.oikoumene.org/member-churches), most member churches were missing, and so were several churches outside the Council with more than a million members. A reader in one of those churches found no row for it, and contributors could not say which churches were still missing.

## Decision Drivers

* Coverage that can be checked: a contributor should be able to test the lookup against a published list.
* Every row backed by a source that shows the church's family, as for every other list in the guidelines.
* Neutrality: no choice between churches that depends on a contributor's own view of which churches matter.
* A lookup that can be maintained as churches join, merge and grow.

## Considered Options

* Keep "the largest and most-asked-about churches"
* Every member church of the World Council of Churches only
* Every member church of the World Council of Churches, and every other church of at least about one million members
* Every member church of the world communions, such as the Lutheran World Federation and the World Communion of Reformed Churches

## Decision Outcome

Chosen option: "Every member church of the World Council of Churches, and every other church of at least about one million members", because both parts can be checked against published figures, and together they cover the churches inside and outside the ecumenical movement.

The lookup lists:

* **every member church of the World Council of Churches**, with the church's page on the Council's website as its source, which states its church family;
* **every other church of at least about one million members**, by its own count or a reference work's, with a source that shows its family, such as the Catholic Church, the Southern Baptist Convention and the Assemblies of God;
* **other churches that readers often ask about**, as before;
* **groups outside the historic creeds** that the guidelines describe, in their own table ([ADR-0011](0011-cover-churches-by-family-and-describe-groups-outside-the-creeds.md)).

Membership figures differ between sources and change over time, so "about one million" is a guide, not a cut-off: a church near the line may be listed. A church in the lookup still gets a page of its own only under the rule of ADR-0011.

### Consequences

* Good, because a contributor can find the missing churches by comparing the lookup with the Council's list, and readers in most churches find a row for theirs.
* Good, because the Council's own pages give a consistent source for the family of every member church.
* Bad, because the lookup becomes long. It is sorted by region and alphabetically, so a reader can still find a church.
* Bad, because the Council's membership changes. Changes are made when the sources are re-verified.
* Neutral, because membership of the Council is not a judgement on churches outside it: churches of a million members or more are listed on the same terms, and the lookup doesn't rank churches.

### Confirmation

`scripts/check_citations.py` requires a source link in every row of the lookup. When sources are re-verified, the lookup is compared with the Council's list of member churches.

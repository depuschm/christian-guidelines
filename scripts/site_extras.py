"""What this website adds to the shared build_site.py (https://github.com/depuschm/guidelines-tooling): its icons,
the Bible section and the grouped church traditions.

build_site.py passes itself to the functions as `site`, so that they can use its functions."""

import re
from pathlib import Path

import bible_refs

SPECIFIC_LABEL = "Areas of life"
# Sidebar icons from the Lucide set bundled with Zensical, for the general topics and the domains.
# Pages without an entry get the default icon of their kind, so the sidebar stays even.
NAV_ICONS = {
    "general/beliefs.md": "lucide/sun",
    "general/scripture.md": "lucide/book-open-text",
    "general/love.md": "lucide/heart",
    "general/prayer.md": "lucide/hand-heart",
    "general/worship.md": "lucide/church",
    "general/discipleship.md": "lucide/sprout",
    "general/church.md": "lucide/users",
    "general/repentance.md": "lucide/handshake",
    "general/family.md": "lucide/house",
    "general/money.md": "lucide/wheat",
    "general/work.md": "lucide/hammer",
    "general/justice.md": "lucide/scale",
    "general/creation.md": "lucide/leaf",
    "general/suffering.md": "lucide/sunrise",
    "general/mission.md": "lucide/globe",
    "general/public-life.md": "lucide/landmark",
    "general/discernment.md": "lucide/compass",
    "general/reading-list.md": "lucide/library",
    "church-leadership": "lucide/church",
    "safeguarding": "lucide/shield",
    "parents-and-children": "lucide/baby",
    "marriage": "lucide/heart-handshake",
    "workplace": "lucide/briefcase",
    "online": "lucide/message-circle",
    "ai": "lucide/bot",
    "healthcare": "lucide/stethoscope",
    "education": "lucide/graduation-cap",
    "arts": "lucide/palette",
    "politics": "lucide/landmark",
    "missions": "lucide/globe",
}
# One icon for every church tradition, so that none is singled out.
TRADITION_ICON = "lucide/church"
# Bible book pages, by group.
BIBLE_ICONS = {"old-testament": "lucide/scroll", "deuterocanon": "lucide/scroll-text", "new-testament": "lucide/book-open"}
# The cards at the top of the site's home page: General, each group of specific/README.md, the
# checklists and the skills. An area that isn't listed here gets DEFAULT_AREA_ICON.
AREA_ICONS = {
    "General": "lucide/compass",
    "The Bible": "lucide/book-open-text",
    "Church life": "lucide/church",
    "Home and family": "lucide/house",
    "Work and public life": "lucide/briefcase",
    "Church traditions": "lucide/church",
    "Checklists": "lucide/list-checks",
    "AI skills": "lucide/sparkles",
}
BIBLE_GROUPS = [("old-testament", "Old Testament"), ("deuterocanon", "Deuterocanon"), ("new-testament", "New Testament")]


def cards(site):
    """The cards of the home page between General and Checklists: (title, link, body)."""
    bible = site.SEPARATOR.join(f"[{heading}](bible/README.md#{site.heading_slug(heading)})" for _, heading in BIBLE_GROUPS)
    churches = site.card_links(site.list_under("traditions/README.md", "Church traditions"), "traditions/")
    return [
        ("The Bible", "bible/README.md", bible),
        *site.specific_cards(),
        ("Church traditions", "traditions/README.md", churches or "Not written yet."),
    ]


def page_icon(staged):
    """The sidebar icon of a page outside general/ and specific/, or None."""
    parts = staged.parts
    if len(parts) == 2 and parts[0] == "traditions" and staged.name != "README.md":
        return TRADITION_ICON
    if len(parts) == 3 and parts[0] == "bible" and staged.name != "README.md":
        return BIBLE_ICONS.get(parts[1])
    return None


def grouped_section(site, index, heading):
    """An index page, then its pages grouped by the ### subsections under its ## heading.

    The church traditions index lists church families and movements across the churches under
    separate ### subsections (ADR-0010), and the navigation keeps them apart in the same way. A ###
    subsection may group its pages further under #### headings, which become nested groups. Pages
    of the folder that no subsection links to come last, as in section().
    """
    text = (site.STAGE / index).read_text(encoding="utf-8")
    part = text.split(f"\n## {heading}\n", 1)[1].split("\n## ", 1)[0]
    grouped = {index}

    def linked_pages(body):
        pages = []
        for target in re.findall(r"^- \[[^\]]+\]\(([^)#\s]+\.md)", body, re.M):
            parts = []
            for piece in (index.parent / target).parts:
                if piece == ".." and parts:
                    parts.pop()
                elif piece != ".":
                    parts.append(piece)
            path = Path(*parts)
            if path.parent == index.parent and (site.STAGE / path).exists() and path not in pages:
                pages.append(path)
        grouped.update(pages)
        return [site.toml_string(path.as_posix()) for path in pages]

    def group(label, entries):
        return f"{{ {site.toml_string(label.strip())} = [{', '.join(entries)}] }}"

    items = [site.toml_string(index.as_posix())]
    pieces = re.split(r"^### (.+)$", part, flags=re.M)
    # Pages that the text before the first ### subsection links to, such as a lookup, come first.
    for target in re.findall(r"\]\(([^)#\s]+\.md)\)", pieces[0]):
        parts = []
        for piece in (index.parent / target).parts:
            if piece == ".." and parts:
                parts.pop()
            elif piece != ".":
                parts.append(piece)
        path = Path(*parts)
        if path.parent == index.parent and (site.STAGE / path).exists() and path not in grouped:
            grouped.add(path)
            items.append(site.toml_string(path.as_posix()))
    for label, body in zip(pieces[1::2], pieces[2::2]):
        subpieces = re.split(r"^#### (.+)$", body, flags=re.M)
        entries = linked_pages(subpieces[0])
        for sublabel, subbody in zip(subpieces[1::2], subpieces[2::2]):
            pages = linked_pages(subbody)
            if pages:
                entries.append(group(sublabel, pages))
        if entries:
            items.append(group(label, entries))
    items += [site.toml_string(p.as_posix()) for p in site.section(index) if p not in grouped]
    return items


def navigation(site):
    """The sections of the navigation between General and Checklists. The Bible section lists the book pages in
    the order of the canon (scripts/bible_refs.py)."""
    groups = [site.toml_string("bible/README.md")]
    for group, heading in BIBLE_GROUPS:
        pages = [Path("bible") / group / f"{slug}.md" for code, _, _, book_group, slug, _ in bible_refs.BOOKS
                 if book_group == group and (site.STAGE / "bible" / group / f"{slug}.md").exists()]
        if pages:
            groups.append(site.nav_entry(heading, pages))
    churches = grouped_section(site, Path("traditions/README.md"), "Church traditions")
    return [site.nav_group("Bible", groups), site.specific_navigation(), site.nav_group("Churches", churches)]

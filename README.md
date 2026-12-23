# Christian Guidelines

Christian faith and life, written ecumenically: source-linked guidelines where the churches agree, a guide to every book of the Bible, what each church tradition teaches, and AI skills that apply them.

**Read it as a website:** [depuschm.github.io/christian-guidelines](https://depuschm.github.io/christian-guidelines/), with search, dark mode and a link to every rule.

The repo is **reference-first**, like its sister projects, the [Architecture Guidelines](https://github.com/depuschm/architecture-guidelines) and the [Moral Guidelines](https://github.com/depuschm/moral-guidelines). Where a good source already exists (Scripture, the creeds, a church's catechism or confession, an agreement between churches, or a scholarly reference work), we link to it and adopt it. We only write our own short rules where nothing suitable exists, and every rule we write links to its sources.

The guidelines are **ecumenical**: they are written for Christians of every church, and for anyone who wants to understand Christianity. Rules state **what the churches broadly agree on**, and every rule cites Scripture and the teaching of more than one church family. Where the churches disagree, for example on the baptism of infants or the ordination of women, the guidelines don't take a side: they list the question under "Open questions", with each church's position and its sources ([ADR-0006](docs/decisions/0006-write-rules-only-where-the-churches-agree.md)). The [church pages](traditions/README.md) describe what each church teaches in its own terms.

**Every book of the Bible** gets a page: the 39 books of the Old Testament, the 27 of the New Testament, and the deuterocanon, the further books that the Catholic and Orthodox churches read in their Old Testament. Each page describes the book, its structure and themes, and how the churches read it, and links its teaching to the rules ([ADR-0008](docs/decisions/0008-one-descriptive-page-per-bible-book.md)). Every Bible reference links to the passage in the public domain [World English Bible British Edition](https://ebible.org/eng-webbe/) ([ADR-0009](docs/decisions/0009-quote-and-link-one-public-domain-translation.md)).

Every source and every rule has a **score from 1 to 10**, and lists are sorted by it, so the most important entries come first. Books of the Bible, passages and churches are never scored.

| Score | Sources | Rules |
| --- | --- | --- |
| 9–10 | Start here | Fundamental |
| 6–8 | Recommended | Recommended |
| 1–5 | Further reading | Situational |

[RANKING.md](RANKING.md) explains the criteria, and [SOURCES.md](SOURCES.md) lists every source in one place, ranked, with the date each was last verified.

Every rule also has a **stable ID**, such as `LOVE-1`, so studies, reviews and discussions can cite it. [RULES.md](RULES.md) lists all rules by ID. On the website, `https://depuschm.github.io/christian-guidelines/RULES/#LOVE-1` is a permanent link to a rule. Where a practice helps people follow a rule, the guideline file names it under **How to apply**.

These guidelines draw on Scripture and the churches' teaching. They don't replace a church, a pastor or a priest, and they aren't legal, medical or financial advice.

## Structure

```
general/            Christian life for everyone: the creeds, love, Scripture, prayer, worship, forgiveness, family, justice, …
bible/              One page per book of the Bible: Old Testament, deuterocanon, New Testament
bible/_template.md  Starting point for a book page
specific/<area>     One folder per role, stage of life or field of work (planned)
specific/_template  Starting point for a new area folder
traditions/         What each church tradition teaches, in its own terms
skills/             AI skills (Agent Skills format) that apply these guidelines
checklists/         One checklist per area, for reflection, studies and reviews (generated)
docs/decisions/     Decision records for this repository
RANKING.md          How sources and rules are scored from 1 to 10
SOURCES.md          Every linked source, ranked (generated from sources.csv)
RULES.md            Every rule by ID (generated)
GLOSSARY.md         Abbreviations and their meanings
sources.csv         Score and last-verified date of every source
rules.csv           Registry of rule IDs, including retired ones (never reused)
.claude-plugin/     Makes this repo installable as a Claude Code plugin and marketplace
scripts/            Repository checks (citations, scores, IDs, Bible references, source freshness) and tooling
zensical.toml       The website's name, addresses and logo; scripts/build_site.py builds it
```

## General guidelines

| Topic | What it covers |
| --- | --- |
| [What the churches confess together](general/beliefs.md) | The faith of the Nicene and Apostles' Creeds, article by article, and where the churches differ |
| [Love of God and neighbour](general/love.md) | The two great commandments, the Golden Rule, who my neighbour is, love of enemies, love in deeds |
| [Reading Scripture](general/scripture.md) | Reading the Bible regularly, in context and as a whole, with others and in prayer, and doing what it says |
| [Prayer](general/prayer.md) | Praying every day, the Lord's Prayer, praying for others, thanksgiving, lament, praying together and humbly |
| [Worship and the sacraments](general/worship.md) | The Lord's Day, baptism, the Lord's Supper and preparing for it, a day of rest, worship with your whole life |
| [Repentance and forgiveness](general/repentance.md) | Repenting and confessing sin, forgiving others, reconciliation, no revenge, helping those who fall |
| [Growing as a disciple](general/discipleship.md) | Following Jesus, the fruit of the Spirit, spiritual disciplines, using your gifts, mentors, perseverance |
| [Belonging to a church](general/church.md) | The local church, unity, serving and giving, leaders and accountability, disagreements, safeguarding |
| [Honest and kind speech](general/speech.md) | Truthfulness, no gossip or slander, words that build up, the tongue and anger, keeping your word, confidences |
| [Marriage, family and singleness](general/family.md) | Parents, faithfulness, children, self-giving love, singleness, no abuse at home |
| [Money, possessions and generosity](general/money.md) | Honesty, generosity, greed, contentment, debts, stewardship |
| [Work and rest](general/work.md) | Working well, fair wages, dignity of work, rest for workers, vocation |
| [Justice and the poor](general/justice.md) | The poor and the stranger, equal dignity, honest justice, migrants, just structures, prisoners |
| [Care for creation](general/creation.md) | Caring for the earth, simple living, pollution, animals, praise, future generations |
| [Suffering, death and hope](general/suffering.md) | Trust in suffering, comfort, care for the sick and dying, hope in the resurrection, suicide |
| [Sharing the faith](general/mission.md) | Witness in word and deed, no coercion, integrity, respect for other faiths, service, mission |
| [Public life and citizenship](general/public-life.md) | Authorities, laws and taxes, obeying God first, peace, religious freedom, the common good |
| [Discernment and decisions](general/discernment.md) | Prayer, Scripture and church teaching, conscience, wise advice, fruit, care for others |
| [Reading list](general/reading-list.md) | Complete guides, Bible introductions, courses, classics and church history |


## The Bible

The [Bible section](bible/README.md) explains which books each church reads, recommends translations for reading and study, and lists every book with its page:

[Old Testament](bible/README.md#old-testament) · [Deuterocanon](bible/README.md#deuterocanon) · [New Testament](bible/README.md#new-testament)

Every book has a page: the 39 books of the Old Testament, the 27 of the New Testament and the 15 books and additions of the deuterocanon, listed in the [table of books](bible/README.md#books).

## Areas of life

Guidance for particular roles and stages of life, which adopts the churches' published guidance for each area and adds a few rules of its own. See [specific/README.md](specific/README.md).

- **Church life**: [Leading a church and pastoral care](specific/church-leadership/README.md) (`LEAD`) · [Safeguarding children and vulnerable adults](specific/safeguarding/README.md) (`SAFE`)
- **Home and family**: [Marriage](specific/marriage/README.md) (`MARR`) · [Parents and children](specific/parents-and-children/README.md) (`PAR`)
- **Work and public life**: [Work and business](specific/workplace/README.md) (`BIZ`) · [Online life and technology](specific/online/README.md) (`TECH`) · [Healthcare and the end of life](specific/healthcare/README.md) (`HEALTH`) · [Politics and public service](specific/politics/README.md) (`POL`) · [Education and schools](specific/education/README.md) (`EDU`) · [The arts and culture](specific/arts/README.md) (`ARTS`) · [Mission abroad and development](specific/missions/README.md) (`ABROAD`)

## Church traditions

Each church family is described in its own terms, from its own teaching documents ([ADR-0007](docs/decisions/0007-describe-churches-on-their-own-terms.md)). The pages describe what a church officially teaches, not what every member believes. Movements that run across the churches, such as the evangelical movement, get pages of their own ([ADR-0010](docs/decisions/0010-distinguish-church-families-from-movements.md)):

Catholic: [The Catholic Church](traditions/catholic.md)

Orthodox: [The Eastern Orthodox churches](traditions/eastern-orthodox.md) · [The Oriental Orthodox churches](traditions/oriental-orthodox.md) · [The Assyrian Church of the East](traditions/assyrian.md)

Protestant, Anglicans included: [The Pentecostal and charismatic churches](traditions/pentecostal.md) · [The Anglican churches](traditions/anglican.md) · [The Methodist churches](traditions/methodist.md) · [The Reformed and Presbyterian churches](traditions/reformed.md) · [The Lutheran churches](traditions/lutheran.md) · [The Baptist churches](traditions/baptist.md) · [The Seventh-day Adventist Church](traditions/adventist.md) · [The Holiness churches](traditions/holiness.md) · [The Stone-Campbell churches](traditions/stone-campbell.md) · [The Anabaptist churches](traditions/anabaptist.md) · [The Brethren assemblies (Plymouth or Christian Brethren)](traditions/brethren.md) · [The Mar Thoma Syrian Church](traditions/mar-thoma.md) · [The Salvation Army](traditions/salvation-army.md) · [The Moravian Church (Unitas Fratrum)](traditions/moravian.md) · [The Religious Society of Friends (Quakers)](traditions/quaker.md) · [The Free Evangelical and Covenant churches](traditions/free-evangelical.md) · [The United and uniting churches](traditions/united.md)

Independent: [The independent and non-denominational churches](traditions/non-denominational.md) · [The African-initiated churches](traditions/african-initiated.md) · [The New Apostolic Church](traditions/new-apostolic.md) · [The Old Catholic churches](traditions/old-catholic.md) · [The Protestant churches in China](traditions/china.md)

Movements across the churches: [The evangelical movement](traditions/evangelical.md) · [The charismatic movement](traditions/charismatic.md) · [The Word of Faith movement and prosperity teaching](traditions/word-of-faith.md) · [The liturgical movement](traditions/liturgical.md) · [The contemplative tradition](traditions/contemplative.md) · [Monastic life and the new monasticism](traditions/monastic.md) · [Pietism](traditions/pietism.md) · [The ecumenical movement](traditions/ecumenical.md) · [Fundamentalism](traditions/fundamentalism.md) · [New Calvinism](traditions/new-calvinism.md) · [The Messianic Jewish movement](traditions/messianic.md) · [Christian Zionism](traditions/christian-zionism.md) · [Post-evangelicalism](traditions/post-evangelical.md) · [Progressive Christianity](traditions/progressive.md) · [The Social Gospel](traditions/social-gospel.md) · [Liberation theology](traditions/liberation.md) · [Feminist and womanist theology](traditions/feminist.md) · [Black theology and the Black church tradition](traditions/black-theology.md) · [African theology](traditions/african-theology.md) · [Asian theologies](traditions/asian-theology.md) · [Indigenous theologies](traditions/indigenous-theology.md) · [Latino/a theology](traditions/latino-theology.md) · [Disability theology](traditions/disability-theology.md)

Groups outside the historic creeds: [The Christadelphians](traditions/christadelphians.md) · [Christian Science (the Church of Christ, Scientist)](traditions/christian-science.md) · [The Church of Almighty God](traditions/almighty-god.md) · [The Church of Jesus Christ of Latter-day Saints](traditions/latter-day-saints.md) · [Iglesia ni Cristo (Church of Christ)](traditions/iglesia-ni-cristo.md) · [Jehovah's Witnesses](traditions/jehovahs-witnesses.md) · [La Luz del Mundo (Iglesia del Dios Vivo, Columna y Apoyo de la Verdad, La Luz del Mundo)](traditions/la-luz-del-mundo.md) · [The Oneness Pentecostal churches](traditions/oneness-pentecostal.md) · [Shincheonji Church of Jesus, the Temple of the Tabernacle of the Testimony](traditions/shincheonji.md) · [The Unification movement (Family Federation for World Peace and Unification)](traditions/unification.md) · [The Unitarian churches](traditions/unitarian.md) · [World Mission Society Church of God](traditions/world-mission-society.md) · [The Worldwide Church of God and its successor churches](traditions/worldwide-church-of-god.md)

To find the page that describes your own church, see [Which page covers my church?](traditions/find-your-church.md). How large each church family and movement is, and what share of the world's Christians it represents, is compared in [How large are the churches?](traditions/README.md#how-large-are-the-churches). Many other churches still need pages. See [traditions/README.md](traditions/README.md).

## Checklists

Every rule of an area in one list, grouped by level and sorted by score, with the practices that support each rule. Use one for personal reflection, in a small group, or to review a church's life and practice:

[General](checklists/general.md)

## AI skills

The [`skills/`](skills) folder uses the [Agent Skills](https://agentskills.io/specification) format (a folder with a `SKILL.md`), which Claude Code and other agent tools can load.

| Skill | Use it to |
| --- | --- |
| [`ask-guidelines`](skills/ask-guidelines/SKILL.md) | Answer "what does the Bible say about X?", "what is this book about?" or "what do the churches teach?" with rule IDs, Bible references and sources, and each church's position where they differ |
| [`bible-study`](skills/bible-study/SKILL.md) | Prepare a study of a passage, for yourself or a group: its context, what it says, how the churches read it, the rules it bears on, and questions for discussion and prayer |
| [`reading-plan`](skills/reading-plan/SKILL.md) | Make a plan for reading the whole Bible or part of it, in your church's canon, with even daily readings linked to the WEBBE (made by [`plan.py`](skills/reading-plan/plan.py)) |
| [`discernment-record`](skills/discernment-record/SKILL.md) | Work through a decision prayerfully with the discernment rules and the churches' practices, and record it in a discernment record |
| [`rule-of-life`](skills/rule-of-life/SKILL.md) | Write a realistic rule of life for a person, family or group, for a season or for ordinary time, each commitment labelled with its rule ID |
| [`church-review`](skills/church-review/SKILL.md) | Review a church's safeguarding, leadership, money and accountability against the guidelines, in a findings report that cites each rule and its source |

The skills come with [evals](evals/README.md) that compare runs with and without the plugin. They haven't been run against real models yet: start the **Skill evals** workflow once the repository has an `ANTHROPIC_API_KEY` secret.

Maintainers also get two project skills: [`add-guideline`](.claude/skills/add-guideline/SKILL.md) adds guidelines, Bible book pages and church pages the reference-first way, and [`reverify-sources`](.claude/skills/reverify-sources/SKILL.md) re-checks stale or retired sources.

### Install in Claude Code

The repo is a [Claude Code plugin](https://code.claude.com/docs/en/plugins) and its own marketplace:

```bash
claude plugin marketplace add depuschm/christian-guidelines
claude plugin install christian-guidelines@christian-guidelines
```

The skills then run as `/christian-guidelines:ask-guidelines` and so on. Claude also loads them on its own when a request matches.

The plugin has no fixed version, so every commit to `main` is a new release. To receive updates automatically, open `/plugin`, go to **Marketplaces**, select `christian-guidelines` and choose **Enable auto-update**. Otherwise, update by hand with `claude plugin update christian-guidelines@christian-guidelines`. To try the plugin from a local clone without installing it, run `claude --plugin-dir ./christian-guidelines`.

### Use with other agents

Tools that read [`AGENTS.md`](AGENTS.md) or support Agent Skills can use the `skills/` folders directly. The skills find the guideline files relative to their own location (`../../general`, `../../specific`, `../../bible`, `../../traditions`), so keep the repo layout intact.

## Roadmap

1. **Foundations** (done): the repository's decisions, scoring criteria, templates, checks and website, the Bible reference tooling, and one page of each kind to prove the format: [Love of God and neighbour](general/love.md) and [James](bible/new-testament/james.md).
2. **General topics and church pages** (done): eighteen topics, from the creeds to discernment, with 106 rules, a reading list, and ten church pages (Catholic, Eastern Orthodox, Oriental Orthodox, Lutheran, Reformed, Anglican, Methodist, Baptist, Pentecostal, Anabaptist).
3. **Bible book pages** (done): a page for every book of the Bible, 81 in all: the 39 books of the Old Testament, the 27 of the New Testament and the 15 books and additions of the deuterocanon.
4. **Areas of life, more skills and evals** (done): eleven areas of life, from church leadership and safeguarding to education, the arts and mission abroad, and six skills with their evals.
5. **Movements and more churches** (done): pages for the movements that run across the churches ([ADR-0010](docs/decisions/0010-distinguish-church-families-from-movements.md)), [the evangelical movement](traditions/evangelical.md), [post-evangelicalism](traditions/post-evangelical.md) and [progressive Christianity](traditions/progressive.md), and pages for 23 church families: every family on the World Council of Churches' list (its evangelical churches are described on the page on the evangelical movement), [the independent and non-denominational churches](traditions/non-denominational.md) and [the Protestant churches in China](traditions/china.md). See [Church traditions](traditions/README.md).

Other next steps are to run the evals against real models, re-verify the oldest sources each year, and add areas and pages as they are asked for: suggest one by opening an issue.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md). The short version:

1. **Reference first.** Link to Scripture, a creed, a church's teaching document or an ecumenical agreement before writing a new rule.
2. **Agreement, not sides.** Every rule cites Scripture and either an ecumenical text or at least two church families. Contested questions go under "Open questions", with each church's position.
3. **Every statement has a source.** Each list item and table row in `general/`, `specific/`, `traditions/` and `bible/` must contain a link. CI enforces this with [`scripts/check_citations.py`](scripts/check_citations.py).
4. **Bible references are created, not typed.** `python3 scripts/bible_refs.py link "John 3:16"` creates a link to the WEBBE, and [`scripts/bible_refs.py`](scripts/bible_refs.py) checks every reference in CI.
5. **Every entry has a score.** Score sources in `sources.csv` and rules inline, following [RANKING.md](RANKING.md). Then run `python3 scripts/rank.py fix`, which also gives new rules their ID, sorts the lists and updates SOURCES.md, RULES.md, the checklists and the table of books.
6. **Links must work and stay current.** CI runs [lychee](https://lychee.cli.rs/) and [`scripts/verify_sources.py`](scripts/verify_sources.py) on every push and once a week. The script also catches retired pages, and the job summary lists sources not verified in the last year.

### Automation

| What runs | When | Where |
| --- | --- | --- |
| Citation, score, rule ID and Bible reference checks | Every push and pull request | [`checks.yml`](.github/workflows/checks.yml) |
| Workflow security audit with [zizmor](https://docs.zizmor.sh/) | Every push and pull request | [`checks.yml`](.github/workflows/checks.yml) |
| Plugin and marketplace manifest validation | Every push and pull request | [`checks.yml`](.github/workflows/checks.yml) |
| Link check and retired-page detection | Every push and pull request, and weekly | [`checks.yml`](.github/workflows/checks.yml) |
| Sources not verified for a year fail the weekly run, and a failed weekly run opens (or updates) an issue | Weekly | [`checks.yml`](.github/workflows/checks.yml) |
| Website build in strict mode (broken links fail it), deployed to GitHub Pages | Pull requests build it, pushes to `main` deploy it | [`site.yml`](.github/workflows/site.yml) |
| Updates of the GitHub Actions and the site generator, tested on this repository before they apply | Weekly | [guidelines-tooling](https://github.com/depuschm/guidelines-tooling), which holds the steps of these workflows |
| Skill evals against real models | When started by hand (needs an `ANTHROPIC_API_KEY` secret) | [`evals.yml`](.github/workflows/evals.yml) |

Issue templates cover suggesting a source, disputing a score, reporting an outdated source and requesting a new area, church or Bible book page. The decisions behind how this repository works are recorded in [docs/decisions](docs/decisions/README.md).

## License

- **Guideline content and documentation** (`general/`, `specific/`, `traditions/`, `bible/` and the Markdown files at the root) is licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Bible quotations come from the World English Bible British Edition, which is in the public domain. Other short quotations from sources remain under their own terms.
- **Code and AI skills** (`scripts/`, `skills/`, `.claude/`, `.claude-plugin/`, `.github/` and config files) are licensed under the [MIT License](LICENSE-CODE).
- Linked third-party sources keep their own licenses. This repository links to them and summarises them. It doesn't copy them.

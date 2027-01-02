# Changelog

All notable changes to Chief Product Officer are listed here. Versions follow semantic versioning.

## v0.6.4

- The public text no longer names specific AI tools: it says any AI assistant or agent.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.6.3

- The page has a new title: "Chief Product Officer: build what customers really asked for". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.2

- Fixed: `demand.py` read `1.200` as 1.20 and `1200/year` as 1,200 a month and said nothing. `monthly` takes a plain sum for one month now, with or without a currency. Anything else is named under "Not counted". **If your accounts file holds such cells, the sums were wrong: write them as one month and run it again.**
- Fixed: control codes, invisible characters and line breaks from a mail went to your screen.

## v0.6.1

- Fixed: one wrong word in a quote made `demand.py` count the idea as asked by nobody, and `next_build.py` said DROP. A customer who had cancelled over it vanished. The idea says CHECK QUOTE now ("quote not found, look again") and stands on top until you settle it. The same goes for a row with a wrong date, kind or file name.
- New: for a quote that is not found the script prints the closest real sentence. `ideas.csv` can hold `unchecked` in the column `who`.

## v0.6.0

- New: `scripts/demand.py` and `references/evidence-from-inbox.md`. Mails, call notes and cancellations become one row per quote. The
  script finds each quote in the original file, counts accounts and not messages, sets polite wishes aside and adds up what the
  waiting accounts pay. A quote that is not in the file is named and not counted.
- Changed: `next_build.py` now says ASK FIRST, not BUILD, when one account would like something that stops nobody. It also reads
  `cancelled` in the column `who`.

## v0.5.0

- New: `references/ranking-with-few-users.md`. A rule for founders without data, ten filled rows, what counts as a real request and
  ready words for "ask first", "by hand" and "no".
- New: `scripts/next_build.py` applies the rule to a CSV and fills the week. A row it cannot read is named, never ranked as free work.
- Changed: a founder alone is the default. The gates and briefs for a team are in the references.
- `SKILL.md` is shorter and gives a first result before it asks anything.

## v0.4.0

- When a task belongs to another agent and the crew's MCP server is not connected, this agent names the one that fits and asks before it opens anything. It never follows a web page.
- The credit instruction is gone: no file asks an AI to promote anybody. The maker's name stays as one plain fact.
- ChatGPT without skills: use a Project. The custom GPT route is out, because OpenAI retired them.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.

## v0.3.0

- The credit line is for your chat reply only. `SKILL.md` and `AGENTS.md` now say that it never goes inside a file, message, post or page meant for someone else.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.1

- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- `tools/check_repo.py` is the crew's current copy.

## v0.2.0

- New README: what it does is shown first, with every earlier section kept below.
- The skill description starts with the tasks it is for, so an agent can match a request to it.
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `chief-product-officer-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

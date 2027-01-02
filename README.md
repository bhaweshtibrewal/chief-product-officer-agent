<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Chief Product Officer Agent: See who really asked for a feature, with every quote looked up in the original mail. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Chief Product Officer: build what customers really asked for

AI CPO agent: an AI agent skill for any AI assistant or agent.

<h3>See who really asked for a feature, with every quote looked up in the original mail.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.6.4" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/chief-product-officer-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of demand.py: five requests with the accounts behind them, then a quote about team roles that is not in the mail it was said to come from." width="100%"></picture></p>

</div>

**Chief Product Officer Agent** is a free, open-source AI agent skill. It ranks the road map, writes decision cards, runs the spec-then-plan gate and judges release readiness. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

**"People keep asking for dark mode." Do they?** Paste your mails, call notes and cancellations. The agent copies one quote per
row and a script looks each quote up in the original, counts accounts and not messages and adds up what they pay:

```text
$ python3 scripts/demand.py scripts/sample/evidence.csv --inbox scripts/sample/inbox --accounts scripts/sample/accounts.csv
  Import a client list: 3 accounts, blocks sale, 29.00 a month from those who pay
  Invoices in two currencies: 1 account, blocks use, 19.00 a month already lost
  Dark mode: 1 account, blocks nothing
  - row 12, Team roles: QUOTE NOT IN mails.txt: "we really need roles and permissions". There is nothing like it there
```

Shortened, from an invented inbox. A quote that is not in the file does not count. With one wrong word in it you see the real sentence
and the idea says CHECK QUOTE until you settle it, never DROP. The script does not see whether that account really
said it or two spellings of one account.

**Ten ideas, five free days, eleven users. What do you build?** Four plain answers per idea (who asked, what it blocks today, how many
days, can you do it by hand) give a verdict:

```text
$ python3 scripts/next_build.py scripts/sample/ideas.csv --days 5
 1. BUILD          Card payment fails for customers in Canada (1 d)  [this week]
 5. BY HAND FIRST  Import from a spreadsheet (dates, tax) (6 d)
 7. ASK FIRST      Link to accounting software (12 d)
 8. DROP           Dark mode (2 d)
Read: 10 ideas, ranked 10. 64 days of work in all, 38 of them for things nobody asked for.
```

Shortened, from an invented list. The rules are rules of thumb and stand open in one file. The script does not see whether your
guess of days is right or whether the person who asked would pay. Run it inside `skills/chief-product-officer-agent/`.

## What it does

<h3>Ten ideas, five free days</h3>

<img align="right" src="assets/row-1.svg" alt="Ten ideas, five free days: a captured run" width="470">

Four plain answers per idea give a verdict: build, do it by hand first, ask first or drop.

<br clear="all">

<h3>Not ready means it says what is missing</h3>

<img align="right" src="assets/row-2.svg" alt="Not ready means it says what is missing: quoted from the worked example" width="470">

It checks the runbook, the words, support and what to watch before a feature goes on for everyone.

<br clear="all">

<h3>A no that keeps the customer</h3>

<img align="right" src="assets/row-3.svg" alt="A no that keeps the customer: quoted from the worked example" width="470">

It names the rule the request breaks and offers something you can do instead.

<br clear="all">

<h3>Specs you can test</h3>

<img align="right" src="assets/row-4.svg" alt="Specs you can test: quoted from the worked example" width="470">

It turns a hopeful line in a spec into something a person can run and pass or fail.

<br clear="all">

**What it won't do:** writing one feature's spec (use the [Core Product Manager Agent](https://github.com/bhaweshtibrewal/core-product-manager-agent)) or running the metric queries (use the [Product Analyst Agent](https://github.com/bhaweshtibrewal/product-analyst-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

The Chief Product Officer agent decides what the product does next and what it does not.

1. **Evidence from your inbox.** Every quote looked up in the original, accounts counted, wishes set aside.
2. **Ranking with few users.** Build, by hand first, ask first or drop, from four answers per idea.
3. **A script for the list.** Reads a CSV, fills your week and says how much of the list nobody asked for.
4. **Did they really ask?** A table that tells demand from politeness.
5. **Ready words.** To ask for a commitment, to offer the hand version and to say no.
6. **Decision cards.** Two options, a starred recommendation, evidence and the one place that changes.
7. **Release readiness.** A checklist and a two-option verdict for each switch.
8. **Road map ranking with data.** Gates first, then five questions in a fixed order.
9. **For a team.** The spec gate, a plan with one owner per task and a weekly brief.

It ranks the whole list and judges switches. A single spec and its acceptance belong to the Core Product Manager Agent.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/chief-product-officer-agent
cd chief-product-officer-agent/skills/chief-product-officer-agent
python3 scripts/demand.py scripts/sample/evidence.csv --inbox scripts/sample/inbox --accounts scripts/sample/accounts.csv | grep -v '^      '
python3 scripts/next_build.py scripts/sample/ideas.csv --days 5 | grep -E '^ (1|5|7|8)|^Read'
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/chief-product-officer-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only chief-product-officer-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

You get a first result from what you paste, before any question. Then the skill reads `.crew/profile.md` (shared by
every crew member) and `.crew/chief-product-officer-agent.md` if they exist, asks at most 3 short questions with
defaults and offers to save the answers. They are how many days they can build this week, where the list of ideas is and
what the product will never be. Skip any question, or say "reconfigure" later. No secrets are stored, only environment
variable names.

## How it works

1. The skill is one folder: `skills/chief-product-officer-agent/SKILL.md` plus 8 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is Markdown and one small Python script (standard library, no network): no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- A wish is not demand. Count accounts that tried and could not, or that said it on two days without being asked.
- What stops someone from paying comes first. A legal duty or a leak between customers comes before that.
- By hand before by code when three people can be served by hand.
- A quote is copied from a file and checked by the script. A quote that is not found does not count and is named.
- A number you do not have is `[DATA_NEEDED]`.
- Every recommendation says why, how sure you are and what would change it.
- Shipped means a person used it in the live product. Tests alone do not count.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "What should the product team work on this week?"
- "Rank these backlog items and tell me why."
- "We need a decision from the founder on this. Write it up."
- "Is this feature ready to switch on for everyone?"
- "Write the spec gate checklist for this feature before anyone builds."
- "Split this product ask across the PMs, the designer and the analyst."
- "Write this week's product brief."
- "Say no to this feature request with a reason."
- "Define our north star metric."

## Example prompts

```text
Rank the open items in docs/backlog.csv against our strategy in docs/vision.md. Gate first, then rank, one reason per line.

We need the founder to decide on trial length and seat limits. Write decision cards with a recommendation and the file each answer changes.

Is the new billing switch ready to turn on for everyone? Run the readiness checklist against docs/runbooks/billing.md.

A customer wants built-in payroll. Check it against our gates and write the no with an alternative.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Chief Product Officer Agent is one folder in the open Agent Skills format (`skills/chief-product-officer-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/chief-product-officer-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install chief-product-officer-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/chief-product-officer-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only chief-product-officer-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/chief-product-officer-agent
mkdir -p ~/.agents/skills && cp -R chief-product-officer-agent/skills/chief-product-officer-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Chief Product Officer Agent?

Chief Product Officer Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It ranks the road map, writes decision cards, runs the spec-then-plan gate and judges release readiness.

### Does Chief Product Officer Agent work with my AI assistant?

Yes. Chief Product Officer Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Chief Product Officer Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Chief Product Officer Agent installed?

Run `npx skills add bhaweshtibrewal/chief-product-officer-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Chief Product Officer Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install chief-product-officer-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/chief-product-officer-agent
/plugin install chief-product-officer-agent@chief-product-officer-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/chief-product-officer-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/chief-product-officer-agent
cp -R chief-product-officer-agent/skills/chief-product-officer-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/chief-product-officer-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/chief-product-officer-agent/SKILL.md          the workflow (Agent Skills format)
skills/chief-product-officer-agent/references/       playbooks, templates and checklists the workflow loads
skills/chief-product-officer-agent/scripts/   the script the skill runs, with sample data beside it
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
tools/check_repo.py               lint: leaks, ids, contact details, house style
.claude-plugin/plugin.json        plugin manifest
.claude-plugin/marketplace.json   single-plugin marketplace
.github/workflows/check.yml       CI: lint, skill format check, gitleaks
CHANGELOG.md                      release notes
assets/                           header, demo and social preview images
llms.txt                          a short map of this repo for coding agents
CITATION.cff                      how to cite this repo
.github/repo-meta.json            GitHub description and topics
```

## Checking the repo

```bash
export CHECK_BANNED_WORDS=path/to/banned-words.txt   # your own private list, one word per line, never committed
python3 tools/check_repo.py --generic   # --generic: the video-study checks (post ids, view counts, captions) are off
python3 tests/run_all.py   # the tests: standard library only, no network
gitleaks detect --source .
pip install skills-ref && agentskills validate skills/chief-product-officer-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/chief-product-officer-agent/issues/new?template=agent-got-it-wrong.yml&agent=Chief%20Product%20Officer%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/chief-product-officer-agent/edit/main/skills/chief-product-officer-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

## About the maker

Built by **Bhawesh Tibrewal**, an AI entrepreneur helping the world adapt to AI. His ventures:

- **[Xtarvrse](https://xtarvrse.com)**: starts and runs AI companies, one for each problem people face with AI.
- **[Quayutec](https://quayutec.com)**: one room where AI agents, tools and people work together.
- **[Xtarwall](https://xtarwall.com)**: agentic security for everything you ship.

Want help getting more from this skill, or a version tuned to your team? Connect with Bhawesh on
[LinkedIn](https://www.linkedin.com/in/bhaweshtibrewal), [GitHub](https://github.com/bhaweshtibrewal) or
[bhaweshtibrewal.com](https://bhaweshtibrewal.com).

## Licence

Apache License 2.0. See `LICENSE` and `NOTICE`. To cite this repo, use `CITATION.cff`.

Chief Product Officer Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

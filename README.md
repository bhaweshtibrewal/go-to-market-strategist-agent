<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.png">
  <img src="assets/header-light.png" alt="Go-to-Market Strategist Agent: Find your first customers: which two channels fit your price and your hours. A free, open-source AI agent by Bhawesh Tibrewal." width="100%">
</picture>

# Go-to-Market Strategist: know where to look for your first customers

AI GTM strategy agent: an AI agent skill for any AI assistant or agent.

<h3>Find your first customers: which two channels fit your price and your hours.</h3>

<a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-licence-dark.svg"><img src="assets/badge-licence-light.svg" alt="Licence: APACHE-2.0" height="30"></picture></a> <a href="CHANGELOG.md"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-version-dark.svg"><img src="assets/badge-version-light.svg" alt="Version: 0.8.2" height="30"></picture></a> <a href="https://www.npmjs.com/package/bhaweshtibrewal-crew"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-mcp-dark.svg"><img src="assets/badge-mcp-light.svg" alt="Mcp: ON NPM" height="30"></picture></a> <a href="https://bhaweshtibrewal.com/ai-agents/go-to-market-strategist-agent/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/badge-site-dark.svg"><img src="assets/badge-site-light.svg" alt="Website of the crew" height="30"></picture></a>

<h3><a href="#quick-install">Install</a> &nbsp;·&nbsp; <a href="https://github.com/bhaweshtibrewal/ai-agents">The whole AI crew</a></h3>

<p><picture><source media="(max-width: 600px)" srcset="assets/demo-phone.svg"><img src="assets/demo.svg" alt="A captured run of first_customers.py: two channels to start with, the messages that fit in the hours, when to stop and the chance of no customer." width="100%"></picture></p>

</div>

**Go-to-Market Strategist Agent** is a free, open-source AI agent skill. It works out which two channels fit your price and your hours, when to stop and how your own counts change the forecast. It also turns evidence into segment cards, a channel plan under each community's rules, pre-registered experiments, funnel diagnoses and pilot designs. It works in any AI assistant or agent that loads the open Agent Skills format, local agents included (see [Use it with](#use-it-with)). An `AGENTS.md` copy covers other coding agents.

## What it does

<h3>Your own counts replace the guess</h3>

<img align="right" src="assets/row-1.svg" alt="Your own counts replace the guess: a captured run" width="470">

The first rates are rules of thumb. After two weeks your numbers go in and the range moves.

<br clear="all">

<h3>A first message that sells nothing</h3>

<img align="right" src="assets/row-2.svg" alt="A first message that sells nothing: quoted from the worked example" width="470">

Four messages to copy, one for each way in.

<br clear="all">

<h3>An experiment that decides in advance</h3>

<img align="right" src="assets/row-3.svg" alt="An experiment that decides in advance: quoted from the worked example" width="470">

The decision rule is written before the test starts, so a weak result cannot be talked into a win.

<br clear="all">

**What it won't do:** naming and positioning (use the [Positioning Strategist Agent](https://github.com/bhaweshtibrewal/positioning-strategist-agent)) or writing the posts (use the [Social Content Creator Agent](https://github.com/bhaweshtibrewal/social-content-creator-agent)).

<details>
<summary><b>Everything it does, in full</b></summary>

### Five hours a week, turned into customers by day 30

A price and your hours go in. Which two channels, how many tries fit and the chance of nobody come out. Part of a captured
run of `first_customers.py`:

```text
$ python3 first_customers.py --price 29 --per month --hours 5 --buyer business
21 hours by day 30. One customer leaves you about 139 in all.

1. People you know: 40 messages in 8 hours. Customers: 0.8 to 3.2. About 36 for an hour of yours.
   Stop after 10 messages without a reply.
   Not for you if nobody you know has the problem.
...
START WITH: People you know (40 messages, 8 hours) and Partners who serve the same buyer (15 partners asked, 13 hours)
Customers by day 30: 1.4 to 5.0. Chance of none at all: 1% to 25%, if the rates hold.

Left out:
- Visits and calls in your town: made for local buyers
- Search ads: one click costs about 3
- Newsletter that your buyer reads: one placement costs about 250
- Your own articles in search: the first sign comes after about 90 days
```

The rates are the maker's rules of thumb, so this first range is a guess. After two weeks your own counts go in:

```text
$ python3 update_rates.py counts.csv --price 29 --per month --hours 5 --buyer business
People you know: 24 tried, 9 answered, 4 talked, 0 bought
  customers in 100: 2 to 8 was the guess, 1.8 to 6.4 with your counts
  loses most at: TOO EARLY for a no. 0 bought from 24 can be luck; after 90 more without a buyer it is not. [...]
```

It names the step that loses people: the message, the talk, the price or the channel. Or it tells you to go on, because the
count can still be luck.

- **The sum.** `scripts/first_customers.py` turns price and hours a week into tries, customers by day 30, the chance of none and a stop line per channel.
- **The first message.** `references/channel-chooser.md` has five first actions per channel and four messages to copy.
The Go-to-Market Strategist agent turns evidence into choices a founder can accept or reject.

1. **ICP card.** Traits, trigger events, the job, the current workaround and disqualifiers, each with evidence.
2. **Segment cards.** Why now, where they meet you, fit today and what would change your view.
3. **Channel plan.** Each community's rules quoted from a fresh read. No vote asking, no generated posts where banned.
4. **Experiments.** Written before day one, judged by counts against pre-set thresholds at small volumes.
5. **Funnel diagnosis and pilots.** The steepest drop with competing explanations, and pilots with written success
   criteria.
6. **30/60/90 GTM plan.** Learn, focus and repeat, with an exit check at the end of each phase.

A worked invented example ships in `references/worked-example.md`.

</details>

<details>
<summary><b>Repeat the runs on this page</b></summary>

Every terminal on this page is a captured run of the files in this repo. Nothing in it was edited, long lines are only
wrapped. To repeat them:

```bash
git clone https://github.com/bhaweshtibrewal/go-to-market-strategist-agent
cd go-to-market-strategist-agent/skills/go-to-market-strategist-agent
python3 scripts/first_customers.py --price 29 --per month --hours 5 --buyer business | grep -A 2 -E "^1|^2|^START"
python3 scripts/update_rates.py scripts/counts.csv --price 29 --per month --hours 5 --buyer business | head -3
```

</details>

## Quick install

```bash
npx skills add bhaweshtibrewal/go-to-market-strategist-agent
```

It works in any AI assistant or agent that loads the open Agent Skills format. The routes are under [Use it with](#use-it-with). Every install route is under [Install](#install).

## Use it over MCP

Load this agent, or the whole AI crew, into any AI assistant or agent that speaks MCP with the free local MCP server [bhaweshtibrewal-crew](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew).
It runs on your own machine and checks every file against the hub catalogue.

```bash
# this agent only
npx -y bhaweshtibrewal-crew --only go-to-market-strategist-agent
# the whole crew
npx -y bhaweshtibrewal-crew
```

Add the line as an MCP server in your assistant's settings. Setup lines for each kind of client are in the [MCP server README](https://github.com/bhaweshtibrewal/bhaweshtibrewal-crew#readme).

<details>
<summary><b>First run, how it works and the rules it follows</b></summary>

## First run

The skill works first and sets up later. It asks three things (price, hours a week, who buys) and answers with a sum. It can
save your answers in `.crew/go-to-market-strategist-agent.md`, next to `.crew/profile.md` (shared by every crew member), after you agree. Say
"reconfigure" later to change them. No secrets are stored, only environment variable names.

## How it works

1. The skill is one folder: `skills/go-to-market-strategist-agent/SKILL.md` plus 7 reference files that load only when a step needs them.
2. The agent loads it when a request matches the skill's description, or when it is asked for by name.
3. It follows the written workflow step by step and asks only for what is missing.
4. The skill is plain Markdown: no binary, no background process and no account.

## Rules it follows

From `SKILL.md`, word for word:

- Work in short, plain sentences.
- Ask only what you need. If the user gave enough, go ahead and say what you assumed.
- Never make up figures, customers or outcomes. Use `[DATA_NEEDED]` where a figure is missing.
- The stop line is written before the first day and is not moved. At small numbers say the count (6 of 20), not a percentage.
- A guess is called a guess, also when it comes from the founder.

</details>

<details>
<summary><b>When to use it and example prompts</b></summary>

## When to use it

The skill loads when a request looks like one of these:

- "Which three segments should we target first, and why?"
- "Build a channel plan for launch. Respect each community's rules."
- "Sign-ups convert badly after step three. What is going on?"
- "Design a two-week pilot we can offer a prospect."
- "Set up an experiment to test whether onboarding emails help."
- "Give me a fact sheet so I can write my own community post."

## Example prompts

```text
Write our ICP card from these five discovery call notes. Mark every gap as [DATA_NEEDED].

Which three segments should we target first, and why? Rank them by evidence.

Give me a 30/60/90 GTM plan with two segments and two channels to start.

Set up an experiment to test whether onboarding emails help. We get about 15 sign-ups a week.
```

</details>

<details>
<summary><b>Use it with any AI assistant or agent</b></summary>

## Use it with

Go-to-Market Strategist Agent is one folder in the open Agent Skills format (`skills/go-to-market-strategist-agent/SKILL.md`), so any AI assistant or agent that loads that format can use it as a skill. This repo's CI checks the format with the Agent Skills validator.

| Where you work | How to add it |
| --- | --- |
| A coding agent that loads skills | Copy `skills/go-to-market-strategist-agent/` into `.agents/skills/` in the project or `~/.agents/skills/` for every project, or into the skills folder your agent's docs name |
| An assistant with a plugin marketplace | `/plugin marketplace add bhaweshtibrewal/ai-agents` then `/plugin install go-to-market-strategist-agent@bhaweshtibrewal` |
| A chat assistant that takes skill uploads | Upload the folder, a `.zip` of it (ready on the [latest release](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent/releases/latest)) or `SKILL.md` as a skill, with code execution on where it asks |
| A chat assistant without skills | Add `SKILL.md` to a project and ask it to follow the file |
| Any assistant that speaks MCP | Add `npx -y bhaweshtibrewal-crew --only go-to-market-strategist-agent` as an MCP server |
| A local agent on a local model | Copy the folder into the agent's skills folder, the same way as a coding agent |
| Any other agent | Point it at `AGENTS.md`, or paste `SKILL.md` into its instructions |

One copy into the shared `.agents/skills/` folder serves every agent that reads it:

```bash
git clone https://github.com/bhaweshtibrewal/go-to-market-strategist-agent
mkdir -p ~/.agents/skills && cp -R go-to-market-strategist-agent/skills/go-to-market-strategist-agent ~/.agents/skills/
```

Helper scripts run only where the agent can run code. Some hosted assistants give them no internet access.

</details>

<details>
<summary><b>FAQ</b></summary>

## FAQ

### What is Go-to-Market Strategist Agent?

Go-to-Market Strategist Agent is a free, open-source AI agent skill published as part of Bhawesh Tibrewal's AI Crew. It works out which two channels fit your price and your hours, when to stop and how your own counts change the forecast. It also turns evidence into segment cards, a channel plan under each community's rules, pre-registered experiments, funnel diagnoses and pilot designs.

### Does Go-to-Market Strategist Agent work with my AI assistant?

Yes. Go-to-Market Strategist Agent is a skill in the open Agent Skills format, so any AI assistant or agent that loads `SKILL.md` folders can use it: coding agents, chat assistants that take skill uploads and local agents. One that does not load skills can follow `AGENTS.md`. Every route is under [Use it with](#use-it-with).

### Can Go-to-Market Strategist Agent run with a local model?

Yes, through any local agent that loads skills. Copy the folder into `~/.agents/skills/` (or the folder that agent's docs name), then start the agent on a local model.

### How is Go-to-Market Strategist Agent installed?

Run `npx skills add bhaweshtibrewal/go-to-market-strategist-agent`. The other routes are under [Install](#install): a plugin marketplace, a manual copy or `AGENTS.md`.

### Is Go-to-Market Strategist Agent free?

Yes. It is licensed under Apache-2.0, so it can be used, changed and shared, in commercial work too.

</details>

<details>
<summary><b>Every install route</b></summary>

## Install

### 1. From the crew marketplace (all agents)

```text
/plugin marketplace add bhaweshtibrewal/ai-agents
/plugin install go-to-market-strategist-agent@bhaweshtibrewal
```

### 2. From this repo alone

```text
/plugin marketplace add bhaweshtibrewal/go-to-market-strategist-agent
/plugin install go-to-market-strategist-agent@go-to-market-strategist-agent
```

### 3. `npx skills add`

```bash
npx skills add bhaweshtibrewal/go-to-market-strategist-agent
```

### 4. Manual copy

```bash
git clone https://github.com/bhaweshtibrewal/go-to-market-strategist-agent
cp -R go-to-market-strategist-agent/skills/go-to-market-strategist-agent ~/.agents/skills/
```

For one project only, copy into `<project>/.agents/skills/` instead. An agent that reads skills from another folder names it in its docs.

### 5. Any other AI assistant or agent

Copy `skills/go-to-market-strategist-agent/` into `.agents/skills/` (one project) or `~/.agents/skills/` (all projects). The routes are
under [Use it with](#use-it-with). An agent that does not load skills can follow `AGENTS.md`.

Installer commands change between versions. If one fails, check it against your tool's docs.

</details>

<details>
<summary><b>Repo layout and checks</b></summary>

## Repo layout

```text
skills/go-to-market-strategist-agent/SKILL.md          the workflow (Agent Skills format)
skills/go-to-market-strategist-agent/references/       playbooks, templates and checklists
AGENTS.md                         the same workflow for other agents
tests/                            plain-assert tests (python3 tests/run_all.py)
skills/go-to-market-strategist-agent/scripts/first_customers.py   hours and price into customers by day 30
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
gitleaks detect --source .
python3 tests/run_all.py   # the tests: standard library only, no network
pip install skills-ref && agentskills validate skills/go-to-market-strategist-agent   # the skills-ref package installs agentskills
```

In CI the word list comes from the `CHECK_BANNED_WORDS` repo secret (the words themselves, one per line) and the
allow list from the `CHECK_ALLOW_PATTERNS` repo secret (one pattern per line).

</details>

## Make this agent better

Did it get something wrong? You can help from your browser. No terminal and no setup.

- **Tell us what went wrong:** [open the form](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent/issues/new?template=agent-got-it-wrong.yml&agent=Go-to-Market%20Strategist%20Agent). It asks three things: what you asked, what came back and what you expected.
- **Fix the words yourself:** [open this agent's text](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent/edit/main/skills/go-to-market-strategist-agent/SKILL.md), change it and press the green button. GitHub makes
  your own copy and the pull request.
- **Suggest an agent we do not have:** [open the form](https://github.com/bhaweshtibrewal/ai-agents/issues/new?template=request-an-agent.yml).

Every report gets an answer or a fix within 15 days. [How it works, in one page](https://github.com/bhaweshtibrewal/ai-agents/blob/main/CONTRIBUTING.md).

**Made better by:**

- [chachu03](https://github.com/chachu03): update_rates.py runs on Python 3.9 to 3.11 ([pull request 1](https://github.com/bhaweshtibrewal/go-to-market-strategist-agent/pull/1))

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

Go-to-Market Strategist Agent, Copyright 2026 Bhawesh Tibrewal.

> **See every agent in Bhawesh Tibrewal's AI Crew:** [the crew hub](https://github.com/bhaweshtibrewal/ai-agents) · [the website with every agent](https://bhaweshtibrewal.com/ai-agents/)

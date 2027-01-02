# Changelog

All notable changes to Go-to-Market Strategist are listed here. Versions follow semantic versioning.

## v0.8.2

Script fixes only. Each has a test that failed before and passes now.

- Fixed: `first_customers.py` stopped with exit 1 on a broken channels table, the code that means "no channel fits". A missing, empty or wrong table now exits 2, as the usage line says.
- Fixed: `update_rates.py` took more answers than tries for a channel where one try gets at most one sign (a reply, a call, a second talk, a lead). It now stops and asks you to check the counts. Launch counts and community answers can still bring many signs from one try.
- New: when you leave out `--margin` or `--stay`, `first_customers.py` ends with one line that names the guess it used for what a customer leaves you.

## v0.8.1

- The public text no longer names specific AI tools: it says any AI assistant or agent.

## v0.8.0

- update_rates.py runs on Python 3.9 to 3.11. Thanks to chachu03, pull request 1.
- The README, `SKILL.md` and `AGENTS.md` point to the whole AI crew without a number, so they stay true when an agent joins.
- The checks on GitHub also run on Python 3.9, the Python that comes with a Mac.

## v0.7.0

- Fixed: `update_rates.py` stopped with a syntax error on Python 3.9 to 3.11, the Python that comes with a Mac included. Thank you to chachu03, who found the line and showed a repair.
- New test: every script of this agent has to be readable by Python 3.9.
- The page has a new title: "Go-to-Market Strategist: know where to look for your first customers". What it runs in stands in the first line under it.
- New part "Make this agent better": how to report a wrong answer or change the text in the browser, without a terminal.
- `tools/check_repo.py` is the crew's current copy.

## v0.6.1

Fixes to `update_rates.py`.

- Fixed: the counts of a real mailing, for example 5,000 tried and 200 answered, stopped the script with an error trace. The results for smaller counts stay the same.

## v0.6.0

- New: `scripts/update_rates.py` puts your own counts (tried, answered, talked, bought) into the rates. A few counts move the maker's guess a little, a hundred nearly all the way. It shows how the forecast moved and writes your own `channels.csv`.
- New: it names the step that loses the most people (the message, the talk, the price or the channel), or says that it is too early because so few can be luck.
- The first forecast now says plainly that its rates are the maker's guess.

## v0.5.0

- New `scripts/first_customers.py`: from the price and the hours a week it works out per channel how many tries fit, customers by day 30 as a range, the chance of none and when to stop. It says why the other channels are left out.
- New `references/channel-chooser.md`: channels by yearly price, five first actions for each and four messages to copy.
- New `references/channels.csv`: the rates behind the sum. They are rules of thumb and are made to be replaced by your own counts.
- The set-up default "100 visitors or 20 sign-ups" is gone. It clashed with the rule to judge by counts.
- `SKILL.md` is shorter. Review by another agent is no longer a step.
- The worked example starts with the sum. Tests run in CI.

## v0.4.0

- The worked example is corrected: what it says now follows from its own numbers and sources.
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
- The crew hub is now https://github.com/bhaweshtibrewal/ai-agents. Install from it with `go-to-market-strategist-agent@bhaweshtibrewal`.

## v0.1.0

- First draft, scaffolded from the Xtarvrse Skills template.

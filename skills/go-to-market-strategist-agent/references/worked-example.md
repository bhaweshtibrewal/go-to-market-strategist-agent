# Worked example: two segment cards and one channel plan row

Everything here is invented. Company B makes a small tool that turns support tickets into a weekly summary for
product teams. The community quoted below is invented too.

## ICP card

```
Ideal customer profile: product teams of 5 to 30 people at software firms that run their own support desk
Confidence: medium
Traits: support desk in use; a product manager reads tickets by hand (3 of 5 discovery calls, weeks 1 to 2)
Trigger events: a new product manager joins (2 of 5 calls); ticket volume doubles after a launch (1 of 5)
The job: "know what customers complain about without reading 300 tickets" (call 4)
Current workaround: a weekly spreadsheet built by hand, about half a day (calls 2 and 4)
Disqualifiers: teams with a dedicated research team (they already summarise); support outsourced to an agency
```

## Segment card 1

```
Segment: newly hired product managers at software firms        Confidence: medium
Why now (sourced): 2 of 5 calls named a new PM as the trigger (call notes, weeks 1 and 2)
Where they would meet us: product manager communities, AI answers for "summarise support tickets"
Fit today: works with two support desks, both with recorded tests
First measure: sign-up to first summary within 3 days
What would change this: fewer than 4 of the first 20 sign-ups reach a first summary
```

## Segment card 2

```
Segment: teams just after a launch                              Confidence: low
Why now (sourced): 1 of 5 calls; [DATA_NEEDED] on how often launches double ticket volume
Where they would meet us: launch boards, founder communities
Fit today: same two support desks
First measure: sign-ups in the two weeks after a public launch
What would change this: research shows volume rarely doubles after launches
```

Ranking: segment 1 first. It has more evidence and is cheaper to test.

## Channel plan row

| Channel | Rule (quoted, fetched today) | Allowed now? | Timing | Owner | Success signal | Never do |
|---|---|---|---|---|---|---|
| An invented product manager forum | "Self-promotion only in the monthly tools thread. No AI-written posts." | Yes, in the thread only | Next monthly thread | Founder writes from the fact sheet | 10 sign-ups from the forum's referral tag | Post outside the thread; paste generated text; ask for upvotes |

## Experiment

```
ID: EXP-01   Stop: 20 sign-ups from segment 1 or 30 days
Metric: sign-ups reaching a first summary within 3 days, as a count
Decision rule: keep if 6 or more of 20; stop if 3 or fewer; between, run one more month with the reason written first
```

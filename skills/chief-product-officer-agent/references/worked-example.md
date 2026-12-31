# Worked example: ten ideas and five days, then a week with a team

Invented companies, invented numbers.

## Part 1: a founder alone, eleven users

A founder builds an invoicing tool. Four accounts pay, seven are on trial. Ten ideas are on the list and five days are free. Run
inside `skills/chief-product-officer-agent/`:

```text
$ python3 scripts/next_build.py scripts/sample/ideas.csv --days 5
1. BUILD          Card payment fails for customers in Canada (1 d)  [this week]
    because someone who wants to pay cannot
 2. BUILD          Invoice in Spanish (2 d)  [this week]
    because a sale waits for it
 3. BUILD          Save who changed an invoice and when (1 d)  [this week]
    because the record cannot be made later. Build only the recording, not the screen
 4. BUILD          Reminder text can be edited (1 d)  [this week]
    because 3 account(s) asked and it is small
 5. BY HAND FIRST  Import from a spreadsheet (dates, tax) (6 d)
    because do it by hand for the next three people. Build when the third one uses it again
 6. BY HAND FIRST  Weekly summary by email (3 d)
    because do it by hand for the next three people. Build when the third one uses it again
 7. ASK FIRST      Link to accounting software (12 d)
    because 12 days for one account. Ask that person to pay or commit before you start
 8. DROP           Dark mode (2 d)
    because nobody asked and nothing is blocked. Comes back when one person outside asks
 9. DROP           Team roles (6 d)
    because nobody asked and nothing is blocked. Comes back when one person outside asks
10. DROP           Phone app (30 d)
    because nobody asked and nothing is blocked. Comes back when one person outside asks

Read: 10 ideas, ranked 10. 64 days of work in all, 38 of them for things nobody asked for.
This week: 5 of 5 days are filled.
```

**What she does.** Four small things this week. She imports the four spreadsheets by hand in the evening and writes down each
odd column: two of the four files have the tax in the wrong place, which would have broken the six-day version. She sends the
ASK FIRST words to the account that wants the accounting link. It answers "we export a file, that is fine for now". Twelve days
saved by one message.

**What she says no to.** Dark mode, team roles and a phone app: 38 of 64 days. Each is written down with the date.

## Part 2: one week at Company A, which has a team

Invented company, invented numbers. It shows one week from orientation to the brief.

## Orient

- Next release step: public sign-up, planned in 3 weeks.
- Waiting on a human: trial length; whether to show prices on the site.
- Team now: core PM on the reminder spec, growth PM on onboarding, analyst on the north star query.

## Rank

```
1. BUG-7 Paid invoices sometimes stay "sent", because it is a production defect (Q4). Owner: engineering. Accepts: core PM.
2. FEAT-12 Usage limits on free accounts, because the launch plan lists it (Q1).
3. FEAT-15 Payment audit trail, because it cannot be backfilled later (Q3).
4. FEAT-9 Custom invoice colours, because customers asked in 6 tickets (Q4) and it is cheap (Q5).
Dropped at a gate: FEAT-20 Built-in payroll (G3: never-build list; the product does invoices, not payroll).
```

## Decisions sent

```
1. Trial length? (a) 14 days (b) 30 days. ★ (a): 71 percent of trial conversions came by day 9 (analytics export,
   Monday, n = 140). Confidence medium. Changes: config/billing.ts TRIAL_DAYS.
2. Show prices on the site? (a) yes, at launch (b) after 50 paying accounts. ★ (a): 4 of 5 sales calls asked for the
   price first (call notes). Confidence low. Changes: site/pricing flag.
```

The founder replied "1a 2a". Both answers and the date went into the decisions list. The pricing page line in the
vision document was marked superseded.

## Say no

A large customer asked for payroll. The answer used the "Say no" template: fails G3, offer an export to their payroll
tool instead.

## Readiness

The usage-limit switch: runbook present, words approved, support briefed, analyst watch list missing. Verdict: not
ready. Missing: the 48-hour watch list. Sent to the product analyst.

## Weekly brief

```
Product, week ending 2026-03-13
KPIs: north star 412 paid invoices · activation 38 percent · decisions closed within a day 2/2
Shipped (proven live): BUG-7 fix (release 1.8.2, 0 stuck invoices in 4 days)
Slipped: FEAT-12, waiting on the watch list
Next: 1. FEAT-12 2. FEAT-15 3. reminder spec gate
Needs from the decider: none this week
Risks: FEAT-12 slips past launch if the watch list is late
```

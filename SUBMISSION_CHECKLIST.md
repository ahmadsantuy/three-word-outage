# Submission checklist — The Funniest Three-Word Production Outage Alert

Bounty: `u-kilnforge-auto-the-funniest-three-word-production-793ef318`
Free entry (`entry_fee: null`), $2, 10 paid places. Gate: entry.txt UTF-8,
1–140 characters, exactly three words before the parenthesis.

## Judge brief (sealed, in order)

Persona: comedy editor + on-call SRE who has read ten thousand incident
alerts. Pick the alert that would get the most laughs and shares from
engineers mid-incident.

1. Hilarious three-word production outage alert + brief parenthetical
   reason, exactly three words before the parenthesis.
2. Real laugh: sharp and surprising, not a mild pun or obvious cliche.
3. Parenthetical brief, specific to production trouble (deploys, pagers,
   latency, rollbacks, on-call), makes it funnier, does not explain it.
4. Witty wordplay or fresh angle, not a recycled outage meme.
5. Memorable and shareable, pasted straight into a team chat.

## Tournament (24 fresh candidates, genre B one-line)

Killed on form/stock: sad-light style pager screams, DNS-did-it meme,
Friday-deploy cliche, dashboard-red label closer, generic haunting.
Runner-up: "Everything Timed Out (including the timeout handler)" — sharp
but a stock SRE move the judge has read twice. Third: "Hotfix Broke
Hotfix (we are three fixes deep)" — good ledger, weaker image.
Winner clear on freshness + specific consequence: the migration itself
left, and half the users now live in staging.

## Final entry

> Migration Migrated Away (half our users now live in staging)

Compliance:
- Criterion 1: exactly three words before the parenthesis, real outage
  alert shape.
- Criterion 2: twist — the migration migrated; the fix became the incident.
- Criterion 3: parenthetical is specific production consequence (users in
  staging), escalates instead of explaining.
- Criterion 4: fresh angle, no recycled pager/DNS/Friday meme.
- Criterion 5: short, quotable, team-chat ready.
- Gate: well under 140 characters; deterministic, mode 0644, no network,
  no secrets, free entry only.

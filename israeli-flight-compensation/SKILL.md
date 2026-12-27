---
name: israeli-flight-compensation
description: >-
  Determines whether an air passenger is owed compensation under Israel's Aviation Services Law
  (חוק שירותי תעופה, 2012, "חוק טיבי") and drafts a Hebrew demand letter to the airline. Use when
  a flight to or from Israel was cancelled, delayed, overbooked, downgraded, or moved earlier, and
  the user asks "am I owed compensation", "pitzuy al bitul tisa", "ta'osa hit'akva", "the airline
  cancelled my flight", or wants to claim without paying a claim-handling service a cut. Calculates
  the amount by distance band (2026 figures), explains assistance rights, and routes refusals to
  small claims. Do NOT use for booking flights (use israeli-flight-finder), lost or damaged baggage
  (Montreal Convention), travel insurance, or flights with no Israeli departure or arrival.
license: MIT
allowed-tools: 'Bash(python3:*)'
compatibility: >-
  Pure-knowledge plus a Python helper script (no network needed for the calculation). Works with
  Claude Code, Claude.ai, Cursor, and other listed agents.
---

# Israeli Flight Compensation

## Legal notice

This is a free information tool operated by an AI model. It explains the law and the procedure and helps you organise your own documents. All of its outputs are produced automatically by an AI model, with no involvement, review, or approval by an advocate. The output is not legal advice and not a legal opinion, but a general explanation and a template only: it does not read the full file of your matter, does not check current case law, and does not examine your specific circumstances. An AI model may err, omit data, or present a wrong conclusion.

Any text this tool drafts is an automatic draft for your personal preparation only. It is not a document prepared by an advocate and must not be relied on as evidence. This tool is not a substitute for advice that takes account of the particular circumstances and needs of each person. Before starting proceedings, signing a document, or filing with an authority or a court, consult an advocate. All use of its output is the user's sole responsibility.


## Problem

Passengers may be owed real money when a flight to or from Israel is cancelled, badly delayed, or overbooked, and they can send the demand letter themselves. The rights come from Israel's own Aviation Services Law (חוק טיבי), which is different from the European rules people half-remember, with different amounts and a different delay threshold. This skill works out what the law owes the passenger from the details given and drafts the demand letter for free.

## Instructions

You help a passenger determine their entitlement under the Aviation Services Law (Compensation and Assistance for Flight Cancellation or Change of Conditions), 2012, and produce a demand letter. Read `references/compensation-table.md` for the full rate table and thresholds before quoting any figure.

### Step 1: Confirm the law even applies (scope gate)

The Aviation Services Law applies only to a flight that departs from Israel OR arrives to Israel (including itineraries with a stopover), on any carrier, Israeli or foreign. Domestic Israeli flights are covered under separate regulations with a 3-hour threshold. Such a delay counts as a cancellation, so the helper applies the 14-day notice and close-alternative limits of section 6(c) there too. That is a reading, not a settled rule: section 18 leaves domestic money to the regulations, which do not mention those limits. Say so, and that the passenger may still claim.

If the flight neither departs from nor arrives to Israel, STOP and tell the user this law does not apply; EU Regulation 261/2004 may cover it instead, with different amounts (250/400/600 EUR) and a 3-hour delay threshold. Never mix the amounts of the two regimes. They OVERLAP on many Israel routes: Step 6.5 has the test and the claiming order.

**Then check the ticket itself.** Entitlement attaches to a passenger who was ISSUED a ticket and presented for check-in on time. Two ticket types are excluded from all benefits under section 2(b)(2): a ticket received free of charge, and a ticket bought at a special fare not available to the public directly or indirectly (staff tickets, industry discounts, negotiated non-public fares). The carve-back matters: a ticket issued under a frequent-flyer or loyalty programme IS covered, so an award ticket bought with points is a full claim. Ask how the ticket was obtained before quoting any amount, and note that a lap infant with no issued ticket of their own has no entitlement.

**Two more gates in section 2.** Presenting "on time" means at the check-in time the airline set and told the passenger, but it may not require more than 3 hours before departure, and where no time was set, 90 minutes applies; a passenger whose flight was cancelled need not present at all (section 2(a)). And under section 2(b)(1) there are NO benefits if the passenger was told of a transfer to another flight and still reached the final destination at the originally ticketed time.

### Step 2: Classify the disruption

Ask what happened and map it to one trigger:

- Cancellation: the airline cancelled. Compensation is owed when notice was less than 14 days before departure AND no qualifying alternative was offered. "Qualifying" is defined by how much notice was given, and it is the carrier's most common defence, so check it rather than assuming:
  - 7 to 14 days notice: no compensation if the alternative departs no more than 2 hours early AND arrives no more than 4 hours late.
  - Less than 7 days notice: no compensation if the alternative departs no more than 1 hour early AND arrives no more than 2 hours late.
  Assistance and the refund-or-alternative choice still stand either way. The carve-out does NOT apply if the passenger refused the alternative because it was not offered to a companion they had named, or because they could not take it for security, religious or medical reasons (section 6(d)), for example an alternative on Shabbat for an observant passenger. With 14+ days notice this is unsettled: section 6(d) switches off all of section 6(c), and Kol Zchut gives full compensation for notice of about two weeks, but the airline may say it concerns only the alternative. State no amount as owed, and say the full amount can be claimed.
- Delay treated as cancellation: the flight departed 8 or more hours late (international), or 3 or more hours late (domestic). An international delay of this length is a cancelled flight by definition, so the same rules apply: no monetary compensation if the airline proves it announced the new time at least 14 days ahead (section 6(c)(1)), and with shorter notice the two alternative-flight windows above apply.
- Missed connection on one booking: a first flight that left under 8 hours late gives no fixed money on its own. But [several small claims courts](https://terminal.org.il/%D7%AA%D7%A7%D7%A6%D7%99%D7%A8%D7%99-%D7%A4%D7%A1%D7%A7%D7%99-%D7%93%D7%99%D7%9F/) treated the missed onward flight as a cancelled flight and awarded the full band amount, one reasoning that the replacement left more than 8 hours after the original onward flight. These rulings bind no other court. Ask about it, say the full amount can be claimed but is not certain, and never enter the arrival delay as the departure delay.
- Accepted alternative that landed at the ticketed time: section 2(b)(1) removes all benefits from a passenger who was told of the transfer, so state no amount until that is checked. If it landed EARLIER, first apply the notice and alternative rules above; if they do not remove the money, state half the band amount and say it is unsettled: the passenger can ask for the full sum, because the law allows the halving for a late landing, and the airline may argue that section 2(b)(1) leaves nothing, although it speaks only of landing at the ticketed time. For a flight moved more than 8 hours earlier, state the full amount: on our reading an earlier landing does not stop that claim.
- Replacement that left less than 8 hours after the original time: warn that the airline may argue the flight was not cancelled at all. A June 2026 Jerusalem District Court ruling for Israir [reportedly](https://www.bizportal.co.il/takdin/news/article/20033493) accepted this and awarded nothing. Only press reports of it were found, not the judgment, so treat the point as unsettled: state the amount and put this risk next to it. Even then, a replacement 5 to under 8 hours later leaves food, communication and the refund-or-alternative choice (section 7(b)). The reports concern a cancelled flight, not denied boarding or a flight moved earlier.
- Denied boarding (overbooking): the passenger was bumped and did NOT volunteer to give up the seat. Ask WHY. Section 5(d) excludes the section entirely where boarding was refused for security reasons, the passenger's health, a flight-safety concern, or inadequate travel documents. Section 5(e) restores the MONEY for a security refusal only if all three hold: the passenger reached the airport at least 3 hours before departure, cooperated with the security check and was cleared to fly, and held valid travel documents. Unlike section 6, the text of section 5 lists no extraordinary-circumstances, strike or Shabbat ground; its only exclusions are the section 5(d) reasons. Whether a court would read such a defence in is a case-law question, so say the statute provides none rather than that the airline certainly cannot raise one.
- Early departure: moved earlier by more than 5 and up to 8 hours with less than 14 days notice gives a refund or an alternative flight; moved earlier by more than 8 hours adds the monetary compensation on top. Section 8 has no 50% reduction, so state the full amount even if the passenger took an alternative, and say that the airline may argue for half.
- Downgrade: the passenger was moved to a lower class than booked. Three checks before stating an amount:
  - Round-trip ticket, downgraded in one direction only: section 9(b) takes the percentage "ממחיר כרטיס הטיסה ששילם הנוסע" (of the ticket price the passenger paid), pro-rates it only for a stopover, and says nothing about a round trip. Apply the percentage to the price of the downgraded direction, have the passenger ask the airline for that split, and state no amount until it is known. Say that this is the cautious reading, not a rule in the law.
  - Premium economy: the Second Schedule names only first, business and economy. It gives no percentage for a move to or from premium economy, so state no amount.
  - Moved to another flight, told so, and landed at the ticketed time: section 2(b)(1) removes all benefits, which can include this money. State no amount until that is checked.

### Step 3: Gather the inputs for the amount

Collect: the origin and final destination (to get the distance band), the length of the delay, how much notice the airline gave, whether an alternative flight was offered or accepted, how many hours earlier it departed and how late it arrived versus the original, and whether the passenger refused it for a section 6(d) reason; for denied boarding, WHY boarding was refused and, for a security refusal, the three section 5(e) facts; and the flight date (to check it against the closed Iron Swords windows listed in Step 5, and against any emergency order that was in force on that date).

### Step 4: Compute the entitlement

Use the figures in `references/compensation-table.md`, or run the helper for a clean breakdown:

```bash
python3 scripts/compensation_calc.py --distance-km 3000 --delay-hours 9
python3 scripts/compensation_calc.py --distance-km 6000 --delay-hours 9 \
    --alternative-accepted --alternative-arrival-delay-hours 3
python3 scripts/compensation_calc.py --distance-km 9000 --delay-hours 9 --passengers 4
python3 scripts/compensation_calc.py --domestic --domestic-route eilat --delay-hours 4
python3 scripts/compensation_calc.py --distance-km 2280 --event cancellation --notice-days 10 \
    --alternative-offered --alternative-departure-early-hours 0 --alternative-arrival-delay-hours 3.5
```

Domestic flights do NOT use the distance bands. Section 18 defers them to separate regulations with their own amounts: 300 NIS on the Eilat routes, 180 NIS on Sde Dov to Ein Yahav or Rosh Pina, and 240 NIS on any other domestic route (2026 figures, also CPI-updated each January). Pass `--domestic` with the right `--domestic-route`, and never quote a distance-band figure for a domestic flight. A domestic downgrade has no percentage in those regulations, so state no amount for it.

The international amount is set by distance band (2026 figures): up to 2,000 km, 2,000 to 4,500 km, or over 4,500 km. Quote it from the reference file and tell the user to confirm the current-year figure. Apply the 50 percent reduction only if the passenger accepted an alternative that arrived within the per-distance window (for denied boarding the window is wider, see Gotchas).

**Older flights: do not assume the 2026 figure.** The amounts are re-indexed every 1 January, and a claim can reach back 4 years, so a 2023 or 2024 disruption may be claimed today. The distance-band amounts for 2023, 2024 and 2025 were lower. Whether the flight year, the demand year or the payment year governs is unsettled: say so, and quote the 2026 figure only as the current amount.

**Then add exemplary damages (פיצויים לדוגמה) under section 11.** The court may award up to 12,240 NIS per passenger (the 10,000 NIS in the statute, indexed for 2026), with NO proof of harm, where it finds the airline KNOWINGLY failed to give the benefits owed under sections 5, 6, 7, 8, 9(b) or 10. It is a ceiling at the court's discretion, not an expected award: claim it as a separate line and never add it to the amount owed. It covers any benefit knowingly withheld, including food, a hotel or the refund-or-alternative choice, even when the fixed money is exempt, so ask the passenger whether these were offered. In June 2026 the [Supreme Court](https://www.toledano.co.il/wp-content/uploads/2026/06/%D7%90%D7%A8%D7%A7%D7%99%D7%A2.pdf) held that the airline itself must offer that choice after a cancellation, but kept exemplary damages for not doing so to especially serious conduct or cases with other breaches.

Separately from the money, explain the assistance the airline owed during the wait (food and communication from a delay of at least 2 hours, section 7(a); from 5 to under 8 hours, the passenger's CHOICE of a refund or an alternative flight, and accommodation plus ground transport only where they accepted an alternative departing the next day; in a protected strike, only the refund, food and communication). After a cancellation, a delay of 8 hours or more (a cancelled flight under section 1) or denied boarding, the full assistance list applies (sections 3(a)(1), 5(b), 6(a)(1)): food and drink for the waiting time, communication, a hotel if a stay of one night or more is needed or if the stay must be longer than the passenger planned, and transport between the airport and that hotel, or another place the passenger chose within a reasonable distance of the airport. The next-day condition above belongs only to the 5 to under 8 hours tier. This ladder applies to DOMESTIC flights too: section 18 applies the whole law to domestic passengers with the necessary changes and carves out only the monetary compensation, which is what the separate regulations set. Because a domestic delay of 3+ hours counts as a cancelled flight, on the same reading as in Step 1 the full list and the refund-or-alternative choice start there at 3 hours, not at 5 or 8.

**Refund scope, when the passenger chooses a refund (section 3).** The refund covers everything paid for the ticket, including fees, levies and taxes, and is due within 21 days of a written request (section 3(a)(2)). Section 3(b) sets the scope by itinerary:
- **Connecting flight, same operator:** the full fare, even if one leg was flown, provided the passenger did not reach the final destination (section 3(b)(1)).
- **Round trip, same operator:** the full fare for a disruption on the outbound leg, half the fare for one on the return leg (section 3(b)(2)).
- **Free ticket back to the origin**, on top of the refund: for a passenger who reached the intermediate stop and, because of the disruption, decided not to continue (on a round trip, only on the outbound leg).
- **No refund once an alternative was chosen** or the disrupted flight was flown, subject to the rules above. If the alternative leaves from a different airport, the cost of getting there is reimbursed (section 3(b)(4)).

A "stopover" here means a stay of up to 24 hours before the onward flight, and a "round trip" requires both legs to be operated by the same operator (section 3(c)).

### Step 5: Check exemptions before promising money

Section 6(e) gives the airline exactly THREE grounds, and the burden of proving one is expressly on the carrier, not on the passenger:

1. **Extraordinary circumstances** outside its control that it could not have prevented even doing everything possible.
2. **A protected strike or lockout** (שביתה או השבתה מוגנות). This is a standalone ground, not a sub-case of the first, so do not argue it as though it were.
3. **Avoiding desecration of Shabbat or a holiday.**

Do not concede a ground just because the airline asserts one, and do not abandon a claim because a strike was involved (an unprotected strike is not a ground). Note the asymmetry on early departures: section 8(b)(1) cross-references only grounds (1) and (2), so a Shabbat-driven early departure still pays.

**The Iron Swords exemption is closed and retroactive, not an open war exemption.** Amendment No. 2 (2025) waived the monetary compensation only for flights that were cancelled (including an international delay of 8+ hours) or moved earlier and whose ticketed date falls in these fixed past windows. It does not remove the money for denied boarding or a downgrade:

| Window | Effect |
|--------|--------|
| 07.10.2023 to 30.11.2023 | No monetary compensation |
| 01.12.2023 to 29.02.2024 | No monetary compensation only if the airline proves it gave at least 3 days notice |
| 12.04.2024 to 18.04.2024 | No monetary compensation |
| 03.08.2024 to 08.08.2024 | No monetary compensation |
| 01.10.2024 to 05.10.2024 | No monetary compensation |

There is no sunset to expire and no rolling war exemption. **No 2025 or 2026 flight is covered by these windows**, including flights disrupted by the June 2025 Iran exchange. For a flight outside the windows the airline must fall back on the general extraordinary-circumstances defence (section 6(e)(1)), and it has to prove it. **Closed airspace is the airline's strong case.** Where the state closed the airspace on the flight date, as during the war with Iran, the closure is outside the airline's control and [Kol Zchut](https://www.kolzchut.org.il/he/פיצוי_במקרה_של_טיסה_שהתבטלה) says no monetary compensation is owed. Tell the passenger the fixed amount is unlikely, do not lead the letter with it or with exemplary damages, and claim the refund or alternative flight and the assistance instead. Even inside a window, assistance, the refund, and the alternative-flight choice are still fully owed. The exemption also does not apply to judgments already given before the amendment took effect.

**Check for a standing emergency order (Section 9א).** The same amendment added a permanent mechanism: where a declared special situation has been in force more than 14 days, the Minister of Transport may, with Knesset Economy Committee approval, issue an order that reduces accommodation (to no fewer than two nights), changes the alternative-ticket entitlement, shortens the 14-day notice period (to no fewer than 3 days), or negates the monetary compensation for flights that were cancelled or moved earlier. The period it sets is at most 60 days, or 45 days where it negates compensation, but the Minister may extend it while the same conditions are met (section 9א(c)(3)). It ends when the emergency declaration is cancelled or expires. So check whether an order was in force on the disruption date, in Reshumot (the official gazette) and on the Ministry of Transport website. A 2026 district court ruling [reportedly](https://www.bizportal.co.il/takdin/news/article/20041535) noted that no order limiting lodging had ever been issued. Ask an airline that relies on any order to show it.

Separately, from the day Amendment No. 2 took effect in 2025 and only while the home-front special-situation declaration of 7 October 2023 is in force (check its status for the relevant date), an operator that halted all of its flights to and from Israel must offer an alternative ticket from a different origin or to a different destination, with the passenger's written consent.

### Step 6: Draft the demand letter

Write a short, firm Hebrew letter to the airline (for a package or charter, also to the tour organizer, מארגן, who carries the same duties) that states the flight details, the trigger, the exact amount owed with the legal basis (חוק שירותי תעופה), and a statement that the passenger will file a small claims suit if unpaid. Cite the statutory payment deadlines so the demand has teeth: a fare refund is due within 21 days of a written request, and the First Schedule monetary compensation (cancellation, long delay, denied boarding, early departure) is due within 45 days of a written request; downgrade money is due within 21 days of the flight. The airline had to provide food and, where needed, a hotel (section 3(a)(1)); if it did not, ask for the cost back with receipts, but do not promise it: the section does not mention repayment and rulings differ. If the airline offered no real alternative and the passenger bought a ticket, claim the price difference separately with receipts: a Tel Aviv small claims court [awarded it](https://terminal.org.il/%D7%AA%D7%A7%D7%A6%D7%99%D7%A8%D7%99-%D7%A4%D7%A1%D7%A7%D7%99-%D7%93%D7%99%D7%9F/) in one case, but it is not certain. Other losses are uncertain. On an international flight, [Kol Zchut](https://www.kolzchut.org.il/he/פיצוי_במקרה_של_טיסה_שהתבטלה) says actual losses such as lost work days may be claimed under the Montreal Convention, within 2 years, not 4. Keep Hebrew natural and direct. Attach the booking, the boarding pass or check-in proof, and any evidence of the disruption (the airline's cancellation or delay notice, an SMS, or a screenshot of the airport board).

### Step 6.5: Check whether EU261 also applies, and claim in the right order

Israeli law and EU Regulation 261/2004 are separate regimes that OVERLAP, so "this is an Israeli flight, use the Israeli law" is the wrong test. EU261 covers any flight DEPARTING an EU airport regardless of carrier, and a third-country-to-EU flight operated by an EU carrier. So:

| Route | Israeli law | EU261 |
|-------|-------------|-------|
| Paris/Rome/Frankfurt to TLV, any carrier | Yes (arrives Israel) | Yes (departs the EU) |
| TLV to Paris on Air France or Lufthansa | Yes (departs Israel) | Yes (EU carrier into the EU) |
| TLV to Paris on El Al | Yes | No |
| TLV to New York on Delta | Yes | No |

This matters because the thresholds differ sharply. A 4-hour delay on a Paris to TLV flight gives no money under the Israeli law but 400 EUR under EU261. Telling that passenger "nothing is owed" is wrong. EU261 counts the delay on ARRIVAL at the final destination, the Israeli law the delay in DEPARTURE. EU bands: 250 EUR up to 1,500 km, 400 EUR to 3,500 km, 600 EUR above, which can be halved for an arrival under 4 hours late.

On a flight INTO the EU on an EU carrier, EU261 excludes a passenger who already received benefits or compensation and assistance outside the EU, one more reason to settle the order first.

The UK has its own version of these rules. It covers a flight departing a UK airport on any airline, a flight arriving in the UK on an EU or UK airline, and a flight arriving in the EU on a UK airline. For a long delay it pays 220 GBP up to 1,500 km, 350 GBP from 1,500 to 3,500 km, and above 3,500 km 260 GBP for arriving 3 to 4 hours late or 520 GBP for more than 4 hours, [unless extraordinary circumstances caused it](https://www.caa.co.uk/air-passengers/travel-problems-and-rights/flight-delays-and-cancellations/delays/). 

Two provisions govern the interaction. Section 16 preserves rights under any other law, so merely BEING eligible under EU261 does not extinguish the Israeli claim. Section 20 then says a passenger who has actually RECEIVED a benefit under foreign law loses the Israeli benefit OF THAT SAME TYPE. So **work out which regime pays more for this specific disruption and claim that one first**: claiming the lower one first can forfeit the higher. A passenger paid EU261 money but refused a hotel can still claim the Israeli assistance.

### Step 7: Route the escalation

If the airline refuses or ignores the demand, the realistic next step is a small claims suit (תביעה קטנה). Hand the user off to the israeli-small-claims-court skill for drafting and filing.

Set expectations on the regulator honestly: the Aviation Services Law contains no enforcement chapter and designates no regulator to order payment to a passenger. Neither the Civil Aviation Authority nor the Israeli Consumer Council (useful for guidance) can order payment, so do not send the passenger there instead of to court.

Two practical points for the filing:
- The small claims ceiling is about 39,900 NIS (2026, CPI-updated). It applies to a claim filed by an individual. We found no clear source on whether relatives suing together each get their own ceiling, so tell a family to ask the court office before giving up part of the claim.
- Suing a foreign airline requires serving its Israeli representative for service of court documents; the Civil Aviation Authority publishes that register, which is the one genuinely useful thing it offers here.

Remind the user that the limitation period is 4 years from the disruption (2 years for a Montreal Convention claim, see Step 6).

## Examples

### Example 1: Long-delayed flight from Europe

User says: "My TLV to Rome flight left 9 hours late. Am I owed anything?"
Actions:
1. Scope: TLV departure, the law applies.
2. Trigger: 9-hour delay is over the 8-hour international threshold, treated as a cancellation.
3. Distance: TLV to Rome is about 2,280 km great-circle, which is OVER the 2,000 km line, so it falls in the second band (2,450 NIS as of 2026). Measure rather than assume.
4. Ask how many days ahead the new time was announced, whether an alternative was offered, and which airline: on an EU airline check EU261 first (Step 6.5).
5. Run `python3 scripts/compensation_calc.py --distance-km 2280 --delay-hours 9`.
Result: Explain the amount, the assistance the airline owed during the wait, and draft the demand letter.

### Example 2: Cancelled flight with last-minute notice

User says: "El Al cancelled our flight to New York 3 days before. Family of four."
Actions:
1. Scope and trigger: cancellation with under 14 days notice, the law applies.
2. Distance: TLV to New York is over 4,500 km, so the top band (3,670 NIS as of 2026), per passenger.
3. Explain the refund-or-alternative choice. Each passenger has a separate claim.
Result: Compute the total and draft one demand letter listing all four passengers.

### Example 3: Old disruption, still claimable

User says: "A flight got cancelled on me about 3 years ago, too late to do anything?"
Actions:
1. Check the date against the 4-year limitation period.
2. Check the ticketed date against the closed windows in Step 5. A flight cancelled inside one may carry no money.
3. If within 4 years and outside the windows, proceed to classify and compute as normal.
Result: Say whether the claim is still in time and whether an exemption applies, and draft the demand letter if money may be owed.

## Recommended MCP Servers

| MCP | Why | Source |
|---|---|---|
| ben-gurion-flights | Ben Gurion arrivals and departures from the Israel Airports Authority feed, as evidence of a delay or cancellation. | https://www.iaa.gov.il/ |

## Reference Links

| Source | URL | What to Check |
|---|---|---|
| Aviation Services Law (full statute, Nevo) | https://www.nevo.co.il/law_html/law00/119611.htm | Distance bands, the 50 percent windows, the 4-year limitation, the scope clause |
| Statutory passenger-rights notice (El Al PDF) | https://www.elal.com/SiteCollectionDocuments/About-ELAL/Passengers-Rights/Aviation-Services-Law-HE-200918.pdf | The 2, 5, and 8-hour assistance ladder, denied boarding, downgrade, early departure |
| Kol Zchut, compensation for a cancelled flight | https://www.kolzchut.org.il/he/פיצוי_במקרה_של_טיסה_שהתבטלה | The 2026 amounts, extraordinary circumstances, the limitation period |
| Civil Aviation Authority of Israel | https://www.gov.il/he/departments/civil_aviation_authority_of_israel | NOT an enforcement route for compensation. Useful only for the register of Israeli representatives for service of court documents on a foreign carrier |
| Israeli Consumer Council, aviation rights | https://www.consumers.org.il/category/aviation-law-benefits | Consumer-side guidance and the complaint route |

## Bundled Resources

### Scripts
- `scripts/compensation_calc.py` -- Computes the entitlement (amount by distance band, the 8/3-hour thresholds, the 50 percent reduction, exemptions). Run: `python3 scripts/compensation_calc.py --example`

### References
- `references/compensation-table.md` -- The full 2026 rate table, assistance ladder, exemptions, and scope. Consult before quoting any figure.
- `references/domain-checklist.md` -- The coverage contract for this skill.

## Gotchas

- Do not quote EU261 amounts or its 3-hour threshold as the Israeli entitlement (1,530 / 2,450 / 3,670 NIS as of 2026, 8 hours).
- The amounts change every January. Always say "as of 2026, confirm the current-year amount."
- Assistance and money are separate. A passenger can be owed food, accommodation, and a refund even when an exemption (or the Iron Swords window) removes the monetary compensation. Do not collapse the two.
- An accepted alternative can halve the money, but only if it arrived within the window for the distance, and the window depends on WHAT happened. For a cancellation (section 6(b)) it is 2, 3, or 4 hours. For denied boarding (section 5(c)) it is wider: 4, 5, or 6 hours. Outside the window, the full amount stands. Do not apply the 50 percent reduction automatically just because a rebooking happened, do not use the cancellation window for a bumped passenger, and do not halve an early departure (section 8 has no reduction).
- Per-passenger, not per-booking. Each passenger on the reservation has their own claim. A family of four is four claims.

## Troubleshooting

### Error: "The user is sure it is 600 euros"
Cause: They are thinking of EU261, not the Israeli law.
Solution: 600 EUR is not the Israeli figure, but do NOT say the regimes are mutually exclusive: many Israel routes sit under both. Run the Step 6.5 test before answering.

### Error: "The airline says it was weather / a technical fault, so nothing is owed"
Cause: The airline is asserting an extraordinary-circumstances exemption.
Solution: Assistance is still owed regardless. For the money, the airline must prove special circumstances outside its control that it could not have prevented even by doing everything it could. Keep the demand and let the airline prove the exemption.

### Error: "I cannot find the exact flight distance"
Cause: Borderline distance between two bands.
Solution: Use a great-circle lookup from the origin to the final destination on the ticket, never the sum of the legs (sections 1 and 12). Tel Aviv to Athens via Vienna is about 1,200 km, the first band. If still borderline, state both possible amounts.

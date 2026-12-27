#!/usr/bin/env python3
"""Compute flight compensation under Israel's Aviation Services Law, 2012 (Tibi Law).

All amounts are the in-force figures as of 2026. They are CPI-updated every
January 1 and rounded to the nearest 10 NIS, so confirm the current-year amount
before relying on the output. This is Israel's own law, NOT EU261. Do not use
EU261 amounts for an Israel-nexus flight.

Usage:
  python compensation_calc.py --distance-km 3000 --delay-hours 9
  python compensation_calc.py --distance-km 1500 --event cancellation --notice-days 5
  python compensation_calc.py --distance-km 6000 --delay-hours 9 \
      --alternative-accepted --alternative-arrival-delay-hours 3
  python compensation_calc.py --example
"""

import argparse
import json
import sys

# 2026 in-force monetary compensation by distance band (NIS).
# alt_window_hours is the section 6(b) CANCELLATION window for the 50% reduction.
# Denied boarding has its own wider windows under section 5(c): 4 / 5 / 6 hours.
BANDS = [
    {"max_km": 2000, "amount": 1530, "alt_window_hours": 2, "denied_boarding_window_hours": 4},
    {"max_km": 4500, "amount": 2450, "alt_window_hours": 3, "denied_boarding_window_hours": 5},
    {"max_km": None, "amount": 3670, "alt_window_hours": 4, "denied_boarding_window_hours": 6},  # over 4,500 km
]

# 2026 in-force DOMESTIC monetary compensation (NIS). Domestic flights are NOT
# paid on the First Schedule bands above: section 18 of the law defers them to
# separate regulations (טיסות פנים-ארציות, 2013) with their own amounts.
DOMESTIC_ROUTES = {
    "eilat": {"amount": 300,
              "desc": "Tel Aviv (Sde Dov), Ben Gurion or Haifa to/from Eilat"},
    "ein_yahav_rosh_pina": {"amount": 180,
                            "desc": "Tel Aviv (Sde Dov) to/from Ein Yahav or Rosh Pina (Mahanayim)"},
    "other": {"amount": 240, "desc": "any other domestic route"},
}

# Section 11 exemplary damages: up to 10,000 NIS as written, indexed to 12,240
# NIS for 2026. Awarded at the court's discretion for a KNOWING breach of
# sections 5, 6, 7, 8, 9(b) or 10. Separate from, and on top of, the band amount.
EXEMPLARY_DAMAGES_MAX_2026 = 12240

INTL_DELAY_CANCELLATION_HOURS = 8
DOMESTIC_DELAY_CANCELLATION_HOURS = 3
CANCELLATION_NOTICE_DAYS = 14
LIMITATION_YEARS = 4

EVENTS = ("cancellation", "delay", "denied_boarding", "early_departure", "downgrade")


def band_for_distance(distance_km):
    for b in BANDS:
        if b["max_km"] is None or distance_km <= b["max_km"]:
            return b
    return BANDS[-1]


def assess(distance_km, event, delay_hours, notice_days, domestic,
           alternative_accepted, alternative_arrival_delay_hours, exemption,
           domestic_route="other", passengers=1, ticket_type="unknown",
           alternative_offered=False, alternative_departure_early_hours=None,
           denied_boarding_reason=None, security_carveback=False,
           refused_alternative_protected_reason=False):
    notes = []
    if exemption:  # accept common spellings, so that a typing variant is not read as another ground
        exemption = exemption.strip().lower().replace("-", "_").replace(" ", "_")
        if "iron" in exemption and "sword" in exemption or "חרבות" in exemption:
            exemption = "iron_swords"
        elif "שבת" in exemption or "shabat" in exemption or "sabbath" in exemption:
            exemption = "shabbat"
    undetermined = False
    removed_by_6c = False  # money removed by notice or by a close enough alternative
    if ticket_type in ("free", "non_public"):
        notes.append(
            "Section 2(b)(2): a ticket received free of charge, or bought at a special fare "
            "not available to the public, carries NO entitlement to any benefit. The "
            "exception is a ticket issued under a frequent-flyer or benefits programme, "
            "which IS covered. No amount is computed."
        )
        return {
            "eligible_for_money": False,
            "amount_nis": 0,
            "passengers": passengers,
            "total_for_all_passengers_nis": 0,
            "exemplary_damages_max_nis_per_passenger": 0,
            "band_distance_km": None,
            "notes": notes,
            "limitation_years": LIMITATION_YEARS,
        }
    if ticket_type == "unknown":
        notes.append(
            "Ticket type not stated. Confirm it was not free and not a non-public special "
            "fare before relying on this amount (section 2(b)(2)); an award ticket bought "
            "with points IS covered.")
    if domestic:
        route = DOMESTIC_ROUTES.get(domestic_route, DOMESTIC_ROUTES["other"])
        band = {"amount": route["amount"], "alt_window_hours": None}
        base = route["amount"]
        notes.append(
            "Domestic flight: paid under the domestic regulations, NOT the "
            "international distance bands. Route category: %s = %d NIS (2026)."
            % (route["desc"], route["amount"])
        )
    else:
        band = band_for_distance(distance_km)
        base = band["amount"]

    # Decide whether a monetary trigger applies.
    eligible = False
    if event == "delay":
        threshold = DOMESTIC_DELAY_CANCELLATION_HOURS if domestic else INTL_DELAY_CANCELLATION_HOURS
        if delay_hours is not None and delay_hours >= threshold:
            eligible = True
            notes.append(
                f"Delay of {delay_hours}h meets the {threshold}h "
                f"{'domestic' if domestic else 'international'} threshold; treated as a cancellation."
            )
        else:
            if delay_hours is None or delay_hours < 2:
                owed = "section 7 starts at 2 hours, so nothing is owed for the delay itself"
            elif delay_hours < 5:
                owed = "food, drink and communication are owed (section 7(a)), but no monetary compensation"
            else:
                owed = ("food, drink and communication are owed, and the passenger's choice of a refund or an "
                        "alternative flight (section 7(b)), but no monetary compensation")
            notes.append(f"Delay under the {threshold}h threshold: {owed}.")
            if not domestic:
                notes.append(
                    "If this delay made the passenger miss an onward flight on the SAME booking: several small claims courts "
                    "treated the missed flight as a cancelled flight and awarded the full band amount. These rulings bind no "
                    "other court. No amount is stated as owed, but say that the full amount can be claimed and is not certain.")
    elif event == "cancellation":
        if notice_days is not None and notice_days < CANCELLATION_NOTICE_DAYS:
            eligible = True
            notes.append(f"Cancellation with {notice_days} days notice (under 14): monetary compensation applies if no qualifying alternative was offered.")
        else:
            removed_by_6c = True
            notes.append("Cancellation with 14+ days notice: no monetary compensation (section 6(c)(1)). Assistance and "
                         "the refund-or-alternative choice still stand.")
    elif event == "denied_boarding":
        # Section 5(d): section 5 does not apply where boarding was refused for security,
        # the passenger's health, flight safety, or inadequate travel documents. Section 5(e)
        # restores the MONEY for a security refusal if the passenger arrived 3h+ before
        # departure, cooperated and was cleared, and held valid documents.
        if denied_boarding_reason is None:
            denied_boarding_reason = "overbooking"
            notes.append("Reason for refusal not stated: assumed overbooking. Confirm it was not security, health, flight safety or travel documents (section 5(d)).")
        if denied_boarding_reason == "overbooking":
            eligible = True
            notes.append("Involuntary denied boarding (no voluntary give-up of seat): monetary compensation applies.")
        elif denied_boarding_reason == "security" and security_carveback:
            eligible = True
            notes.append(
                "Section 5(e): refused on security grounds, but the passenger arrived at least 3 hours "
                "before departure, cooperated with the security check and was cleared, and held valid "
                "documents, so the monetary compensation is owed.")
        else:
            notes.append(
                "Section 5(d): boarding refused for %s, so section 5 does not apply and no statutory "
                "denied-boarding benefit is owed. For a SECURITY refusal, section 5(e) restores the money "
                "only if the passenger arrived 3h+ early, cooperated and was cleared, and had valid "
                "documents (pass --security-carveback)." % denied_boarding_reason)
    elif event == "early_departure":
        # Section 8(b): more than 8 hours earlier AND notice under 14 days. The statute
        # sets no separate domestic early-departure threshold, so 8h applies to both.
        early_threshold = INTL_DELAY_CANCELLATION_HOURS
        short_notice = notice_days is None or notice_days < CANCELLATION_NOTICE_DAYS
        if notice_days is None:
            notes.append("Notice not stated: section 8 applies only where notice was under 14 days; confirm it.")
        if delay_hours is not None and delay_hours > early_threshold and not short_notice:
            notes.append("Early departure notified 14 or more days ahead: section 8 gives no benefit.")
        elif delay_hours is not None and delay_hours > early_threshold:
            eligible = True
            notes.append(
                "Early departure of more than %gh with short notice: monetary compensation applies."
                % early_threshold)
        elif delay_hours is not None and delay_hours > 5 and short_notice:
            notes.append("Early departure of more than 5 and up to 8 hours with under 14 days notice: a refund or an "
                         "alternative flight, at the passenger's choice, but no monetary compensation (section 8(a)).")
        else:
            notes.append("Section 8 gives nothing here: it needs a flight moved more than 5 hours earlier AND under 14 "
                         "days notice.")
    elif event == "downgrade":
        if domestic:
            notes.append(
                "Domestic downgrade: section 18 gives domestic money only under the domestic regulations, which set "
                "route amounts and no downgrade percentage. Do not apply the Second Schedule. State no amount.")
        if not domestic:
            notes.append(
                "Downgrade: compensation is a percentage of the ticket price the passenger PAID, per the law's Second "
                "Schedule, so it cannot be computed from distance alone. See references/compensation-table.md for the "
                "percentages by class transition, and for the Third Schedule deemed prices of a package-tour ticket.")
            notes.append(
                "Section 9(b) (downgrade) is one of the heads listed in section 11, so exemplary damages of "
                "up to %d NIS per passenger can be claimed on a downgrade too."
                % EXEMPLARY_DAMAGES_MAX_2026)
        return {
            "eligible_for_money": None,
            "amount_nis": None,
            "passengers": passengers,
            "total_for_all_passengers_nis": None,
            "exemplary_damages_max_nis_per_passenger": EXEMPLARY_DAMAGES_MAX_2026,
            "band_distance_km": distance_km,
            "notes": notes,
            "limitation_years": LIMITATION_YEARS,
        }

    # Section 6(c). Section 1 defines an international delay of 8h+ as a cancelled flight, so 6(c) governs it too.
    # Regulation 1 of the 2013 domestic regulations does the same for 3h+, and section 18 applies the law to it.
    # An OFFERED alternative close enough to the original removes the money whether or not it was taken; section 6(d)
    # excepts a refusal on companion, security, religious or medical grounds.
    if event in ("delay", "cancellation") and eligible:
        if notice_days is None:
            notice_days = 0
            notes.append("Notice of the new time not stated: treated as under 7 days, because the airline must prove "
                         "notice (section 6(g)). With 14 or more days notice no money is owed.")
        early, late = alternative_departure_early_hours, alternative_arrival_delay_hours
        # Either timing flag implies an alternative was offered.
        offered = alternative_offered or alternative_accepted or early is not None or late is not None
        max_early, max_late = (2, 4) if notice_days >= 7 else (1, 2)
        if notice_days >= CANCELLATION_NOTICE_DAYS:
            eligible = False
            removed_by_6c = True
            notes.append("New time announced 14 or more days ahead: no monetary compensation (section 6(c)(1)). "
                         "Assistance and the refund-or-alternative choice still stand.")
        elif offered and refused_alternative_protected_reason:
            notes.append(
                "Section 6(d): the passenger refused the alternative because it was not offered to a named companion, or "
                "on security, religious or medical grounds, so the section 6(c) limits do NOT remove the money.")
        elif offered:
            if (early is not None and early > max_early) or (late is not None and late > max_late):
                notes.append(
                    f"The alternative is outside the section 6(c) limits for this notice (leaves at most {max_early}h "
                    f"early AND lands at most {max_late}h late), so section 6(c) does not remove the money.")
            elif early is not None and late is not None:
                eligible = False
                removed_by_6c = True
                notes.append(
                    f"Section 6(c): with {notice_days} days notice, an alternative departing no more than {max_early}h "
                    f"early and landing no more than {max_late}h late removes the monetary compensation. Assistance and "
                    "the refund-or-alternative choice still stand. This does not apply if the passenger refused it on "
                    "companion, security, religious or medical grounds (section 6(d)).")
            else:
                undetermined = True
                notes.append(
                    "An alternative was offered but its departure AND arrival timing were not both given, so section "
                    "6(c) cannot be decided. No amount is stated: pass --alternative-departure-early-hours and "
                    "--alternative-arrival-delay-hours.")

    if domestic and (removed_by_6c or undetermined) and event in ("cancellation", "delay"):
        notes.append(
            "Domestic flight: applying the section 6(c) rules (14 days notice, close alternative) is a reading, not a "
            "settled rule. Section 18 leaves domestic money to the 2013 regulations, which do not mention these limits. "
            "Tell the passenger so, and that they may still claim the domestic amount.")
    if removed_by_6c and refused_alternative_protected_reason and notice_days is not None and (
            notice_days >= CANCELLATION_NOTICE_DAYS):
        notes.append(
            "Unsettled: the passenger refused the alternative for a section 6(d) reason. On its wording section 6(d) switches "
            "off all of section 6(c), including the 14-day rule, and Kol Zchut gives full compensation for notice of about two "
            "weeks. The airline may say it concerns only the alternative. 0 is shown, but say that the full amount can be "
            "claimed and is not certain.")
    if removed_by_6c and alternative_accepted and alternative_arrival_delay_hours == 0:
        notes.append("The alternative landed at the ticketed time: if the passenger was told of the transfer to it, section "
                     "2(b)(1) removes ALL benefits, including assistance and the refund choice.")
    if domestic and event == "delay" and (eligible or removed_by_6c):
        notes.append("Because a domestic delay of 3h+ counts as a cancelled flight, the refund-or-alternative choice and "
                     "the full assistance list start there at 3 hours (a reading, not a settled rule).")
    if event == "cancellation" and eligible and not (alternative_departure_early_hours or 0) > 0 and (
            alternative_offered or alternative_accepted or alternative_departure_early_hours is not None
            or alternative_arrival_delay_hours is not None):
        notes.append(
            "Risk to state next to the amount: if the replacement left less than 8 hours after the original time, the "
            "airline may argue the flight was not cancelled. A June 2026 district court ruling reportedly accepted this "
            "and awarded nothing. Unsettled. Even then, a replacement 5 to under 8 hours later leaves food, communication "
            "and the refund-or-alternative choice (section 7(b)).")

    if eligible and not undetermined and alternative_accepted:
        late = alternative_arrival_delay_hours
        if late is None:
            undetermined = True
            notes.append("The passenger accepted an alternative but its arrival time was not given. No amount is "
                         "stated: pass --alternative-arrival-delay-hours.")
        elif late == 0:
            undetermined = True
            if event == "early_departure":
                notes.append("The flight was moved earlier and the replacement landed at the ticketed time. Section "
                             "2(b)(1) may remove all benefits if the passenger was told of a transfer to another "
                             "flight. No amount is stated. Check what the airline announced and both flights' times.")
            else:
                notes.append("The alternative landed at the ticketed time. Section 2(b)(1) removes all benefits from a "
                             "passenger who was told of the transfer to it. No amount is stated: check that the "
                             "passenger was told, and the actual arrival time.")
        elif late < 0 and event == "early_departure":
            notes.append("Landed earlier than ticketed: section 2(b)(1) speaks of arrival at the ticketed time, so the "
                         "full amount is shown. This is a reading of the text, not a binding ruling.")
        elif late < 0:
            notes.append("Landed EARLIER than ticketed: unsettled. The passenger can ask for the full amount, because the "
                         "law allows the 50% reduction for a late landing. The airline may argue that section 2(b)(1) "
                         "leaves nothing, but that section speaks of arrival at the ticketed time. State this next to "
                         "the amount.")

    if eligible and exemption == "iron_swords" and event != "denied_boarding":
        undetermined = True
        notes.append(
            "Iron Swords (Amendment No. 2): no monetary compensation for a cancelled or brought-forward flight with a "
            "ticketed date in 07.10-30.11.2023, 12-18.04.2024, 03-08.08.2024 or 01-05.10.2024, nor in "
            "01.12.2023-29.02.2024 if the airline proves at least 3 days notice. No amount is stated: check the "
            "ticketed date. Outside these windows this exemption does not apply.")

    if eligible and event in ("cancellation", "delay", "early_departure"):
        notes.append("If the state had closed the airspace on the flight date, the airline will probably prove extraordinary "
                     "circumstances (section 6(e)(1)) and the monetary compensation is unlikely. Check the date first.")
    if not domestic and not eligible and event in ("delay", "cancellation"):
        notes.append("No Israeli money is not the end of the check: a flight from the EU or the UK, or to it on an EU or UK "
                     "airline, may be covered by EU261 or the UK rules (3-hour arrival delay), and so may a flight to the EU on a UK "
                     "airline. See SKILL.md Step 6.5.")
    other_benefit = (event == "cancellation"
                     or event == "delay" and delay_hours is not None and delay_hours >= 2
                     or event == "early_departure" and delay_hours is not None and delay_hours > 5
                     and (notice_days is None or notice_days < CANCELLATION_NOTICE_DAYS))
    if eligible or other_benefit:
        notes.append(
            "Separately, section 11 lets the court award exemplary damages of up to %d NIS (2026 indexed) per passenger, "
            "with no proof of harm, where the airline KNOWINGLY withheld a benefit it owed: the money, food or a hotel, or "
            "the refund-or-alternative choice (for that choice alone, the Supreme Court keeps it for especially serious "
            "conduct). This can apply even when the fixed amount is 0. It is a ceiling at the "
            "court's discretion, not an expected award: claim it as a separate line and never add it to the amount owed."
            % EXEMPLARY_DAMAGES_MAX_2026)
    amount = base if eligible else 0
    if undetermined:
        return {
            "eligible_for_money": None,
            "amount_nis": None,
            "passengers": passengers,
            "total_for_all_passengers_nis": None,
            "exemplary_damages_max_nis_per_passenger": EXEMPLARY_DAMAGES_MAX_2026,
            "band_distance_km": distance_km,
            "notes": notes,
            "limitation_years": LIMITATION_YEARS,
        }
    # 50% reduction for an accepted alternative arriving within the window.
    if eligible and alternative_accepted and event == "early_departure":
        notes.append("Early departure: section 8(b) has no 50% reduction, so the full amount is shown. The airline may "
                     "argue for half under section 6(b), which covers cancelled flights.")
    elif eligible and alternative_accepted and band.get("alt_window_hours") is None:
        notes.append(
            "You passed --alternative-accepted on a DOMESTIC flight. The 2/3/4-hour reduction "
            "windows are set by distance band and have no domestic equivalent in the "
            "regulations, so no reduction was applied here. Confirm against the domestic "
            "regulations before telling the passenger the full amount is safe.")
    if eligible and alternative_accepted and event != "early_departure" and band.get("alt_window_hours") is not None:
        # Section 5(c) gives denied boarding wider windows than section 6(b) cancellation.
        if event == "denied_boarding" and refused_alternative_protected_reason:
            window = None  # s.5(c): no reduction in the circumstances of s.6(d)
            notes.append("Section 5(c): no 50% reduction where the passenger refused an alternative for a section 6(d) reason.")
        elif event == "denied_boarding":
            window = band["denied_boarding_window_hours"]
        else:
            window = band["alt_window_hours"]
        if window is None:
            pass
        elif alternative_arrival_delay_hours is not None and alternative_arrival_delay_hours <= window:
            amount = round(base / 2)
            notes.append(
                f"Accepted alternative landed no more than {window}h late: airline may pay half ({amount} NIS)."
            )
        else:
            notes.append(
                f"Accepted alternative arrived beyond the {window}h window: full amount stands."
            )

    if eligible and exemption and event == "denied_boarding":
        notes.append(
            "Exemption ASSERTED by the airline (%s). Section 5 (denied boarding) lists no section 6(e) "
            "grounds in its text: no extraordinary-circumstances, strike or Shabbat ground. Its only "
            "exclusions are the section 5(d) reasons (security, health, flight safety, travel documents). "
            "Whether a court reads such a defence in is a case-law question." % exemption)
    elif eligible and exemption:
        notes.append(
            "Exemption ASSERTED by the airline (%s). This is NOT applied automatically: "
            "section 6(e) puts the burden of proof on the carrier, and there are exactly "
            "three grounds, (1) extraordinary circumstances outside its control that it "
            "could not have prevented, (2) a protected strike or lockout, (3) avoiding "
            "desecration of Shabbat or a holiday. Note "
            "ground (3) does not defeat an early-departure claim under section 8(b)(1), "
            "which cross-references only grounds (1) and (2). Treat the amount below as "
            "the claim to pursue unless the carrier actually proves its ground."
            % exemption
        )
        if event == "early_departure" and exemption == "shabbat":
            notes.append("Even if proven, the Shabbat ground does not remove the money for an early departure.")
        else:
            notes.append(
                "If the exemption is ultimately proven, the monetary compensation falls away "
                "but assistance, the refund, and the alternative-flight choice are still owed."
            )

    return {
        "eligible_for_money": eligible and amount > 0,
        "amount_nis": amount,
        "passengers": passengers,
        "total_for_all_passengers_nis": amount * passengers,
        "exemplary_damages_max_nis_per_passenger": EXEMPLARY_DAMAGES_MAX_2026,
        "band_distance_km": None if domestic else distance_km,
        "notes": notes,
        "limitation_years": LIMITATION_YEARS,
    }


def main():
    p = argparse.ArgumentParser(description="Israel Aviation Services Law compensation calculator (2026 figures)")
    p.add_argument("--distance-km", type=float)
    p.add_argument("--event", choices=EVENTS, default="delay")
    p.add_argument("--delay-hours", type=float, default=None,
                   help="Hours of delay at DEPARTURE, not at arrival (for delay/early_departure events)")
    p.add_argument("--notice-days", type=int, default=None,
                   help="Days of advance notice (for cancellation, long delay and early departure)")
    p.add_argument("--domestic", action="store_true",
                   help="Domestic Israeli flight (3h threshold AND the separate domestic amounts)")
    p.add_argument("--domestic-route", choices=tuple(DOMESTIC_ROUTES),
                   default=None,
                   help="Which domestic route category (sets the amount; implies --domestic): "
                        "eilat=300, ein_yahav_rosh_pina=180, other=240 NIS (2026)")
    p.add_argument("--passengers", type=int, default=1,
                   help="Number of ticketed passengers; each has a separate claim")
    p.add_argument("--alternative-accepted", action="store_true")
    p.add_argument("--alternative-offered", action="store_true",
                   help="An alternative flight was offered (for the section 6(c) carve-out), even if refused")
    p.add_argument("--alternative-departure-early-hours", type=float, default=None,
                   help="How many hours BEFORE the original departure the alternative left (0 if not earlier)")
    p.add_argument("--alternative-arrival-delay-hours", type=float, default=None)
    p.add_argument("--refused-alternative-protected-reason", action="store_true",
                   help="Passenger refused the alternative because it was not offered to a named companion, "
                        "or on security, religious or medical grounds (section 6(d))")
    p.add_argument("--denied-boarding-reason",
                   choices=("overbooking", "security", "health", "safety", "documents"),
                   default=None,
                   help="Why boarding was refused (omitted = assumed overbooking, with a note); section 5(d) excludes security, health, safety, documents")
    p.add_argument("--security-carveback", action="store_true",
                   help="Section 5(e): arrived 3h+ early, cooperated and was cleared, valid documents")
    p.add_argument("--exemption", default=None,
                   help="Exemption reason if the airline claims one (extraordinary, strike, shabbat, iron_swords)")
    p.add_argument("--ticket-type",
                   choices=("paid", "award", "free", "non_public", "unknown"),
                   default="unknown",
                   help="How the ticket was obtained. free/non_public are excluded from all "
                        "benefits under s.2(b)(2); award (frequent-flyer) IS covered")
    p.add_argument("--example", action="store_true")
    args = p.parse_args()

    if args.example:
        demo = assess(3000, "delay", 9, None, False, False, None, None)
        print(json.dumps(demo, ensure_ascii=False, indent=2))
        return 0

    if args.domestic_route is not None:
        args.domestic = True  # a domestic route is a domestic flight: never pay it on the distance bands

    if args.distance_km is None and not args.domestic:
        p.error("--distance-km is required for an international flight (or use --example)")
    if args.distance_km is not None and not (0 < args.distance_km <= 20038):
        p.error("--distance-km must be above 0 and no more than half the Earth's circumference")
    if args.notice_days is not None and args.notice_days < 0:
        p.error("--notice-days cannot be negative")
    if args.delay_hours is not None and not (0 <= args.delay_hours < float("inf")):
        p.error("--delay-hours must be 0 or more")
    if args.passengers < 1:
        p.error("--passengers must be at least 1")
    if args.event in ("delay", "early_departure") and args.delay_hours is None:
        p.error("--delay-hours is required for a %s event; without it the result would "
                "wrongly read as 'no compensation owed'" % args.event)
    if args.event == "cancellation" and args.notice_days is None:
        p.error("--notice-days is required for a cancellation event")

    result = assess(
        args.distance_km, args.event, args.delay_hours, args.notice_days,
        args.domestic, args.alternative_accepted, args.alternative_arrival_delay_hours,
        args.exemption, args.domestic_route or "other", args.passengers, args.ticket_type,
        args.alternative_offered, args.alternative_departure_early_hours,
        args.denied_boarding_reason, args.security_carveback,
        args.refused_alternative_protected_reason,
    )
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())

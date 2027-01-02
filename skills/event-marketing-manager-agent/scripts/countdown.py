#!/usr/bin/env python3
"""The dated plan for one event, the sign-ups it needs and what the sign-ups so far say. Standard library, no network.

  countdown.py --date 2027-05-20 --guests 60 [--today 2027-03-25] [--ics tasks.ics]
  countdown.py --date 2027-05-20 --guests 60 --today 2027-05-06 --signups signups.csv

--guests       people you want in the room
--show 0.6     share of sign-ups who turn up. 0.6 is a rule of thumb for a free event: use your own last event
--yes 0.35     share of the people you invite by hand who sign up (rule of thumb)
--per-day 15   invitations you can write by hand on a working day
--minimum 30   fewest people that still make it worth holding (default: half of --guests)
--print-days 7 days your printer needs from the final file to delivery. Ask, then change it
--signups      CSV with a date column (2027-04-30), one row per sign-up. Columns email and status are used if they exist:
               the same email counts once, a status that starts with cancel does not count
--curve 0.45,0.65,0.95   share of all sign-ups that are in 14, 7 and 1 days before (rule of thumb)
--ics FILE     also write the tasks as a calendar file. It never writes over a file that exists
Exit 0, 1 when the sign-ups say shrink, move or cancel, 2 when the input cannot be used.
"""
import argparse
import csv
import datetime as dt
import math
import pathlib
import sys

DAY = dt.timedelta(days=1)
COMING = {"", "yes", "y", "going", "coming", "confirmed", "registered", "approved", "accepted", "attending", "ok", "paid", "active"}
BACK = chr(92)


class BadInput(Exception):
    pass


def first_send_day(guests, invitations, per_day):
    """Days before the event to send the first invitation: by size, earlier if the hand work needs it."""
    by_size = 21 if guests <= 40 else 28 if guests <= 100 else 42
    return max(by_size, math.ceil(math.ceil(invitations / per_day) * 7 / 5) + 7)


def tasks(guests, print_days, first_send=28, per_day=15):
    """(days before the event, task, why that day). Negative days are after the event."""
    book = max(42 if guests <= 40 else 56 if guests <= 100 else 84, first_send + 14)
    file_out = print_days + 5
    out = [
        (book, "Book the place. Get the cancel terms in writing: last free day and what it costs after", "everything hangs on it"),
        (book - 3, "Write the one reason to come, in one sentence. Say yes or no to each speaker in writing", "goes on every piece"),
        (first_send + 9, "RSVP page live, tested on a phone: form, photo question, calendar file", "no link goes out before it works"),
        (first_send + 7, "Send the WhatsApp templates for review, if you use them", "review can take 24 hours and a no needs a rewrite"),
        (first_send + 1, "Ask five people who will surely come. Then you can say who is coming", "nobody signs up first"),
        (first_send, f"Invite by hand, {per_day} a day, best fit first", "leaves a week for the slow answers"),
        (file_out + 3, "Final print list. One short link for each printed piece", "a printed link cannot be changed"),
        (file_out, "Print file to the printer", f"{print_days} days to print, 5 spare for a mistake"),
        (14, "DECIDE: run the sign-up check. Go, push, shrink or move", "last day most costs can still move"),
        (10, "Second round: people who opened and did not answer. A new reason, not a reminder", "most late sign-ups come from here"),
        (7, "DECIDE: go or cancel. Say it to the place and the speakers today", "after this people have booked travel"),
        (5, "Food and chairs for the expected number, not for the sign-ups", "sign-ups are not guests"),
        (3, "Run of show, printed. Deck on two devices. Every printed code scanned from paper", "time left to fix one thing"),
        (1, "Reminder: time, door, parking, your phone number and one line to say no", "a no today frees a chair"),
        (0, "At the door: tick names. Count who came", "next time you use your own rate"),
        (-1, "Thank-you with the slides. A different note to those who did not come", "still warm"),
        (-3, "Call or write to the five people you most wanted to meet", "the reason you did it"),
        (-7, "Write down: invited, signed up, came, cost for each guest. Delete the list on the day you promised", "one page for next time"),
    ]
    if guests > 100:
        out += [(35, "Second person for the door and one for sound. Name them", "you cannot greet 100 people and run the room"),
                (21, "Ask the place about permits, insurance and the fire limit for the room", "depends on city and size")]
    return sorted(out, key=lambda t: -t[0])


def dated(event, plan, today):
    rows = []
    for before, task, why in plan:
        day = event - before * DAY
        moved = ""
        if before not in (0, 1) and day.weekday() >= 5:      # office work: Friday before, or Monday after the event
            day += (4 - day.weekday()) * DAY if before > 0 else (7 - day.weekday()) * DAY
            moved = " (moved from the weekend)"
        rows.append((day, before, task, why + moved, before > 0 and day < today))
    return sorted(rows, key=lambda r: r[0])


def read_signups(path, today):
    try:
        with open(path, encoding="utf-8-sig", newline="") as fh:
            reader = csv.DictReader(fh)
            names = {(n or "").strip().lower(): n for n in reader.fieldnames or []}
            if "date" not in names:
                raise BadInput("the sign-up file needs a column named date")
            people, cancelled, twice, later, said = {}, set(), 0, 0, {}
            for i, row in enumerate(reader, 2):
                raw = (row[names["date"]] or "").strip()
                if not any((v or "").strip() for v in row.values() if isinstance(v, str)):
                    continue
                try:
                    day = dt.date.fromisoformat(raw[:10])
                except ValueError:
                    raise BadInput(f"line {i}: write the date as 2027-04-30") from None
                if day > today:
                    later += 1
                    continue
                key = (row[names["email"]] or "").strip().lower() if "email" in names else ""
                key = key or f"row {i}"
                twice += key in people
                people[key] = day
                said[key] = (row[names["status"]] or "").strip().lower() if "status" in names else ""
                if said[key].startswith("cancel"):
                    cancelled.add(key)
                else:
                    cancelled.discard(key)
    except (OSError, UnicodeDecodeError, csv.Error) as e:
        raise BadInput(f"cannot read the sign-up file: {getattr(e, 'strerror', None) or 'not a plain UTF-8 CSV'}") from None
    unsure = [s for k, s in said.items() if k not in cancelled and s not in COMING]
    return len(people) - len(cancelled), len(cancelled), twice, later, {s: unsure.count(s) for s in sorted(set(unsure))}


def share_in(days_left, curve, first_send=28):
    """Share of all sign-ups expected by now, straight lines between the points given."""
    points = [(max(first_send, 15), 0.0), (14, curve[0]), (7, curve[1]), (1, curve[2]), (0, 1.0)]
    if days_left >= points[0][0]:
        return 0.0
    for (d1, s1), (d0, s0) in zip(points, points[1:]):
        if days_left >= d0:
            return s1 + (s0 - s1) * (d1 - days_left) / (d1 - d0)
    return 1.0


def verdict(count, days_left, guests, minimum, show, curve, first_send=28):
    share = share_in(days_left, curve, first_send)
    if days_left > 21 or share <= 0:
        return 0, f"{count} sign-ups. Too early to say: the check means something from 21 days before."
    final = count / share
    come = final * show
    line = f"{count} sign-ups now. At this pace about {round(final)} by the day and about {round(come)} in the room."
    if come >= 0.9 * guests:
        return 0, line + "\nGO. Keep inviting until the day before."
    if come >= minimum:
        need = math.ceil(round(guests / show * share, 6)) - count
        return 0, line + f"\nPUSH. You are {need} sign-ups behind for {guests} guests. Or order for {round(come)} and close half the room."
    step = "Move the date or shrink to a table for ten today." if days_left > 7 else "Cancel or shrink today, before people travel."
    return 1, line + f"\nUNDER YOUR MINIMUM of {minimum}. {step}"


def ics(rows, event):
    def esc(s):
        for mark in (BACK, ";", ","):
            s = s.replace(mark, BACK + mark)
        return s
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//event countdown//EN"]
    for n, (day, _, task, why, _) in enumerate(rows, 1):
        out += ["BEGIN:VEVENT", f"UID:{event:%Y%m%d}-{n}@event-countdown", f"DTSTAMP:{rows[0][0]:%Y%m%d}T000000Z",
                f"DTSTART;VALUE=DATE:{day:%Y%m%d}", f"DTEND;VALUE=DATE:{day + DAY:%Y%m%d}", "SUMMARY:" + esc(task),
                "DESCRIPTION:" + esc(why), "END:VEVENT"]
    folded = []
    for line in out + ["END:VCALENDAR"]:
        while len(line) > 73:                    # calendar files want lines under 75 bytes. The text here is plain ASCII
            folded.append(line[:73])
            line = " " + line[73:]
        folded.append(line)
    return "\r\n".join(folded) + "\r\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--date", required=True)
    ap.add_argument("--guests", type=int, required=True)
    ap.add_argument("--today")
    ap.add_argument("--show", type=float, default=0.6)
    ap.add_argument("--yes", type=float, default=0.35)
    ap.add_argument("--per-day", type=int, default=15)
    ap.add_argument("--minimum", type=int)
    ap.add_argument("--print-days", type=int, default=7)
    ap.add_argument("--signups")
    ap.add_argument("--curve", default="0.45,0.65,0.95")
    ap.add_argument("--ics")
    a = ap.parse_args(argv)
    try:
        try:
            event = dt.date.fromisoformat(a.date)
            today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
        except ValueError:
            raise BadInput("write dates as 2027-05-20") from None
        try:
            curve = [float(x) for x in a.curve.split(",")]
        except ValueError:
            curve = []
        if len(curve) != 3 or not 0 < curve[0] <= curve[1] <= curve[2] <= 1:
            raise BadInput("--curve needs three rising shares, for example 0.45,0.65,0.95")
        if a.guests < 1 or not 0 < a.show <= 1 or not 0 < a.yes <= 1 or a.print_days < 0 or a.per_day < 1:
            raise BadInput("--guests must be 1 or more, --show and --yes between 0 and 1 (60% is 0.6)")
        minimum = a.minimum if a.minimum is not None else math.ceil(a.guests / 2)
        if not 1 <= minimum <= a.guests:
            raise BadInput("--minimum must be between 1 and --guests")
        left = (event - today).days
        signups = math.ceil(round(a.guests / a.show, 6))
        invitations = math.ceil(round(signups / a.yes, 6))
        first = first_send_day(a.guests, invitations, a.per_day)
        print(f"{a.guests} in the room needs {signups} sign-ups (show rate {a.show:.0%}) and "
              f"{invitations} invitations by hand (yes rate {a.yes:.0%}).")
        if a.signups:
            if left < 0:
                raise BadInput("the event is over on --today, count who came instead")
            if a.ics:
                raise BadInput("--ics writes the plan. Run it without --signups")
            count, cancelled, twice, later, unsure = read_signups(a.signups, today)
            note = [f"{n} {what}" for n, what in ((cancelled, "cancelled"), (twice, "signed up twice, counted once"),
                                                  (later, "dated after today, left out")) if n]
            print(f"{left} days to go." + (" Left out: " + "; ".join(note) + "." if note else ""))
            if unsure:
                print("Counted as coming: " + ", ".join(f"{s} {n}" for s, n in unsure.items())
                      + ". If one of these means no, take those rows out of the file and run it again.")
            code, text = verdict(count, left, a.guests, minimum, a.show, curve, first)
            print(text)
            return code
        rows = dated(event, tasks(a.guests, a.print_days, first, a.per_day), today)
        late = [r for r in rows if r[4]]
        for d, name in ((14, "14 days before"), (7, "7 days before")):
            print(f"{name}: {math.ceil(round(signups * share_in(d, curve, first), 6))} sign-ups is on course, "
                  f"under {math.ceil(round(minimum / a.show * share_in(d, curve, first), 6))} is below your minimum of {minimum}.")
        working = math.ceil(invitations / a.per_day)
        have = sum((today + n * DAY).weekday() < 5 for n in range(max(0, left - 7)))
        start = next(day for day, before, task, *_ in rows if before == first and task.startswith("Invite"))
        print(f"At {a.per_day} a day the invitations take {working} working days. "
              + (("Start today." if start <= today else f"Start by {start:%d %b}.") if have >= working else
                 f"You have {have} before the last week. Ask three people to bring ten each, or plan for fewer guests."))
        print()
        for day, _, task, why, is_late in rows:
            print(f"{'LATE ' if is_late else '     '}{day:%a %d %b}  {task}. [{why}]")
        if late:
            print(f"\n{len(late)} task(s) should be done by now. Do those first. If the place or the RSVP page is one of them, "
                  "move the date or cut the guests by half.")
        if a.ics:
            target = pathlib.Path(a.ics)
            if target.exists():
                raise BadInput(f"{a.ics} exists already. Give a new name")
            try:
                target.write_bytes(ics(rows, event).encode("ascii", "replace"))
            except OSError as e:
                raise BadInput(f"cannot write {a.ics}: {e.strerror}") from None
            print(f"\nWrote {len(rows)} tasks to {a.ics}. Open it to add them to your calendar.")
    except BadInput as e:
        print(f"countdown: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

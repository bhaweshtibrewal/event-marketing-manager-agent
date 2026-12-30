# Countdown: from "we should do an event" to the day after

For a founder who runs it alone. The days, rates and amounts are rules of thumb. We found no source we would trust for a
general show-up rate, so use the count from your own last event as soon as you have one.

## Run it

`python3 S/countdown.py --date 2027-05-20 --guests 60 --today 2027-04-02`

It prints the sign-ups and invitations you need, the start day your invitations force, every task with its date (moved off
weekends), what is late already and the numbers for the two decision days. Add `--ics tasks.ics` for a calendar file. When
sign-ups come in:

`python3 S/countdown.py --date 2027-05-20 --guests 60 --today 2027-05-06 --signups signups.csv`

It leaves out cancelled and double sign-ups and says go, push, shrink or cancel.

## How the size changes the plan

| | 30 guests | 60 guests | 150 guests |
|---|---|---|---|
| Sign-ups at a 60% show rate | 50 | 100 | 250 |
| Invitations by hand at a 35% yes rate | 143 | 286 | 715 |
| Working days at 15 a day | 10 | 20 | 48: too many for one person |
| So | you alone | you, start five weeks before | five hosts who each bring 30, or an open sign-up page |
| Book the place, days before | 42 | 56 | 84 |
| People on the day besides you | 1 at the door | 1 at the door | door, sound, food |
| What usually breaks | nobody dares to talk first | food ordered for sign-ups | you are stuck at the door |

## The two decision days

Take the sign-ups you have, divide by the share that is normally in by then, multiply by the show rate.

| Day | Share in by then | 60 guests: on course | 60 guests: under the minimum of 30 | What you do under it |
|---|---|---|---|---|
| 14 before | 45% | 45 | 23 | move the date, or turn it into a table for ten |
| 7 before | 65% | 65 | 33 | cancel or shrink today: people have not left home yet |

Cancel early is cheap. The place's last free day beats both dates: put it in the plan the day you sign.

## Money on one page

| Line | How to count it |
|---|---|
| Place, sound, print | fixed: the same with 10 or 60 guests |
| Food and drink | expected guests (sign-ups x show rate) plus 10%, never sign-ups |
| Badges, chairs | sign-ups |
| Your days | days x what a day of yours is worth |
| **Cost for each guest who comes** | all of it / people who came |

Invented example: place $400, print $150, food $12 x 66 = $792. Total $1,342. With 60 in the room $22.37 each. With 25 in the
room and the same order $53.68 each. Would you pay that for one good talk with each of them? If not, make it smaller.

## Late already? Cut in this order

1. Print. A phone in the hand of a host does the same job.
2. The stage deck. One slide with the question of the evening.
3. The open sign-up page. A reply to your message is a sign-up: keep the list in the CSV.
4. Guests. Half the number, best fit only.

Never cut: the written terms of the place, the photo question, the reminder the day before.

## Ready wording

**Invitation, by hand**

> Hi Dana, on Thursday 20 May I am having 60 people who run small grooming shops at Linden Hall, 18:30 to 20:30. One topic:
> how to stop no-shows. Theo shows the rule that took his from nine a week to two. Two hours, food, no sales talk. Shall I keep
> you a chair?

**Second round, ten days before.** A new reason, not "just checking".

> Hi Dana, eleven shops have sent me their no-show text and we will put them side by side on the 20th. Bring yours. Still room for you.

**The day before**

> Tomorrow, 18:30, Linden Hall, side door on Mill Street. Parking behind the bakery. My number is in this message if you are lost.
> Not coming after all? Write "no", then I give your chair to somebody on the list.

**We make it smaller** (14 days before)

> We are 12, not 60, so I changed the plan: one long table, dinner, everybody brings one problem. Same day, 18:30, Cafe Orlo
> in place of Linden Hall. Reply "in" and I will order for you.

**We cancel** (7 days before)

> I am cancelling the evening on 20 May. Too few of us could make it and you would have sat in an empty hall. If you booked a
> ticket or a room for this, tell me today and I will sort it out with you. I still want to hear about your no-show rule: a 15-minute
> call next week?

**To those who came, the next day**

> Thank you for last night. Here are the three no-show rules on one page. You said you would try the deposit. May I ask you in two
> weeks how it went?

**To those who did not come**

> We missed you last night. No harm done. Here is the page with the three rules, it is the best ten minutes of the evening.

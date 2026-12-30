# Worked example: sixty groomers on a Thursday

Invented founder, place and numbers. Mira sells a booking tool to dog groomers. On 2 April she wants 60 of them in one room on
20 May.

## The first reply

`countdown.py --date 2027-05-20 --guests 60 --today 2027-04-02`

```text
60 in the room needs 100 sign-ups (show rate 60%) and 286 invitations by hand (yes rate 35%).
14 days before: 45 sign-ups is on course, under 23 is below your minimum of 30.
7 days before: 65 sign-ups is on course, under 33 is below your minimum of 30.
At 15 a day the invitations take 20 working days. Start by 15 Apr.

LATE Thu 25 Mar  Book the place. Get the cancel terms in writing: last free day and what it costs after. [everything hangs on it]
LATE Fri 26 Mar  Write the one reason to come, in one sentence. Say yes or no to each speaker in writing. [goes on every piece (moved from the weekend)]
     Tue 06 Apr  RSVP page live, tested on a phone: form, photo question, calendar file. [no link goes out before it works]
     Thu 08 Apr  Send the WhatsApp templates for review, if you use them. [review can take 24 hours and a no needs a rewrite]
     Wed 14 Apr  Ask five people who will surely come. Then you can say who is coming. [nobody signs up first]
     Thu 15 Apr  Invite by hand, 15 a day, best fit first. [leaves a week for the slow answers]
     Wed 05 May  Final print list. One short link for each printed piece. [a printed link cannot be changed]
     Thu 06 May  DECIDE: run the sign-up check. Go, push, shrink or move. [last day most costs can still move]
     Fri 07 May  Print file to the printer. [7 days to print, 5 spare for a mistake (moved from the weekend)]
     Mon 10 May  Second round: people who opened and did not answer. A new reason, not a reminder. [most late sign-ups come from here]
     Thu 13 May  DECIDE: go or cancel. Say it to the place and the speakers today. [after this people have booked travel]
     Fri 14 May  Food and chairs for the expected number, not for the sign-ups. [sign-ups are not guests (moved from the weekend)]
     Mon 17 May  Run of show, printed. Deck on two devices. Every printed code scanned from paper. [time left to fix one thing]
     Wed 19 May  Reminder: time, door, parking, your phone number and one line to say no. [a no today frees a chair]
     Thu 20 May  At the door: tick names. Count who came. [next time you use your own rate]
     Fri 21 May  Thank-you with the slides. A different note to those who did not come. [still warm]
     Mon 24 May  Call or write to the five people you most wanted to meet. [the reason you did it (moved from the weekend)]
     Thu 27 May  Write down: invited, signed up, came, cost for each guest. Delete the list on the day you promised. [one page for next time]

2 task(s) should be done by now. Do those first. If the place or the RSVP page is one of them, move the date or cut the guests by half.
```

What she would have missed: 286 invitations at 15 a day are 20 working days, so they start on 15 April and not "two weeks
before". And the place is the late task. She calls Linden Hall the same day: free to cancel until 7 May, then $400.

## 14 days before

She has written 110 invitations, not 286. `signups.csv` has 27 rows.

```text
60 in the room needs 100 sign-ups (show rate 60%) and 286 invitations by hand (yes rate 35%).
14 days to go. Left out: 2 cancelled; 1 signed up twice, counted once.
24 sign-ups now. At this pace about 53 by the day and about 32 in the room.
PUSH. You are 21 sign-ups behind for 60 guests. Or order for 32 and close half the room.
```

The last free day of the place is tomorrow. "Push" would need 22 more sign-ups in a day. She takes the other way: 32 people, half the
room closed off, food for 35.

## 7 days before

```text
60 in the room needs 100 sign-ups (show rate 60%) and 286 invitations by hand (yes rate 35%).
7 days to go. Left out: 2 cancelled; 1 signed up twice, counted once.
24 sign-ups now. At this pace about 37 by the day and about 22 in the room.
UNDER YOUR MINIMUM of 30. Cancel or shrink today, before people travel.
```

Nobody new came in. The free day has passed, so cancelling costs $400 and going on costs $400 plus food. She shrinks: one long
table, 24 sign-ups, food for 16 (24 x 0.6 = 14.4, plus 10% = 15.8). She sends the "we make it smaller" note the same evening.

## The line she keeps

Invited 110, signed up 24, came 17. Yes rate 22%, show rate 71%. Cost $400 + 16 x $12 = $592, so $34.82 for each guest. Next time:
`--show 0.71 --yes 0.22 --guests 25`.

# New copy: Plumbers and Pest Control

Modelled on the Electrical Contractors "Do You" campaign, with one framing fix
the reply data argues for. Drafted 30 Nov 2026, for Izzy's review.

## What the numbers say

Reply rate is unique human replies over new leads contacted.

| Campaign | Format | Contacted | Replies | Reply rate | Opportunities |
|---|---|---|---|---|---|
| Electrical Contractors - Do You | short | 1,843 | 58 | **3.1%** | 39 ($39k) |
| Plumbers - Do You | short | 210 | 8 | **3.8%** | 2 ($2k) |
| Electrical Contractors (old) | long | 447 | 8 | 1.8% | 0 |
| Plumbers (old) | long | 1,184 | 15 | 1.3% | 1 ($1k) |
| Pest Control | long | 360 | 4 | **1.1%** | 0 |

Two things follow.

**The short "Do You" opener roughly doubles to triples reply rate.** Electrical
went 1.8% to 3.1% on the same audience. Plumbers went 1.3% to 3.8%. That is the
single clearest result in the account and it should carry over to pest control.

**Pest Control is the worst performer and is worse than the number looks.** All
4 of its replies are logged by Instantly as automatic, meaning out-of-office and
auto-responders. Zero human beings have replied to 444 emails. It is the only
campaign still running the long reactivation copy.

## The framing problem

The short opener works because it is easy to answer. But the replies show people
are answering a different question than the one we mean.

From the Electrical campaign:

- "To help us provide an accurate estimate, could you please share a few
  details? What is the installation address? What is the square footage of your
  home? How many people reside there? What type of electric vehicle do you
  drive?"
- "Yes, please call our main line to schedule a free estimate."
- "I have copied our Service Team on this reply... they will be happy to discuss
  what you have in mind for your EV Charger and Generator."

From the Plumbers campaign, Brandon Walker, COO at Zebrix Group:

- "Before we talk, could you clarify what you mean by 'sewer and water main'?
  Are you talking about commercial, residential, municipality, etc."

And Ashley's reply to him begins: "I apologize if this email came across
confusing."

A meaningful share of our replies are contractors who think a homeowner is
asking them for a quote. They answer as a vendor, we then reveal at step 3 that
we are an agency, and the exchange starts from a false footing. That is reply
volume we are not converting, and it reads as bait and switch.

**The fix already exists in Ashley's own manual replies.** This is the line she
has to type out by hand every time:

> "We are looking for a reputable plumbing contractor in your area who can take
> sewer line and water main replacement leads. We work exclusively with one
> company per service area and are not an aggregator."

That is the strongest copy in the whole account and it appears nowhere in the
sequence. The change below is to put the direction of the offer into the first
line, keep the brevity that makes it work, and move "one company per area, not
an aggregator" from manual reply into step 3.

## Plumbers - Do You v2

Settings unchanged: 4 steps, delays 2 / 3 / 4 / 1 days, first email text only,
stop on reply, link and open tracking off.

**Step 1** - subject: `sewer line & water main leads in {{location}}`

```
Do you take on sewer line & water main replacement leads in {{location}}?

{{sendingAccountFirstName}}
```

**Step 2** (no subject, threads)

```
Hi {{firstName}},

Not sure I am contacting the right person. We have homeowner requests for sewer
and water main work in {{location}} and are looking for one plumbing company to
send them to.

Let me know. Thank you!

{{sendingAccountFirstName}}
```

**Step 3** (no subject, threads)

```
{{firstName}},

To be clear about what this is: we generate sewer line and water main
replacement jobs for plumbers on a performance basis. You only pay when you
close the job.

We work with one company per service area and we are not an aggregator. The same
lead does not go to three of your competitors.

If you could take an additional 7-15 jobs a month, would you be against a 10
minute call?

{{sendingAccountFirstName}} from Black Swan Media
```

**Step 4** (no subject, threads) - unchanged from the current sequence

```
{{firstName}},

Please let me know your thoughts on my previous message or if I should reach
back next quarter?

Thanks,

{{sendingAccountFirstName}} from Black Swan Media
```

## Pest Control - Do You v1

This replaces the "old pest control customers" reactivation copy entirely.

Two reasons for the change of angle. First, the long format has produced no
human replies in 444 sends. Second, the reactivation offer asks the owner to
hand over their customer list before they know who we are, which is a much
bigger first ask than "do you take this kind of job."

High-ticket pest work is termite and bed bug, so that is the hook rather than
general pest control.

**Step 1** - subject: `termite & bed bug jobs in {{location}}`

```
Do you take on termite treatment & bed bug heat treatment leads in {{location}}?

{{sendingAccountFirstName}}
```

**Step 2** (no subject, threads)

```
Hi {{firstName}},

Not sure I am contacting the right person. We have homeowner requests for
termite and bed bug work in {{location}} and are looking for one pest control
company to send them to.

Let me know. Thank you!

{{sendingAccountFirstName}}
```

**Step 3** (no subject, threads)

```
{{firstName}},

To be clear about what this is: we generate termite and bed bug treatment jobs
for pest control companies on a performance basis. You only pay when the job
closes.

We work with one company per service area and we are not an aggregator. The same
lead does not go to three of your competitors.

If you could take an additional 10-15 jobs a month, would you be against a 10
minute call?

{{sendingAccountFirstName}} from Black Swan Media
```

**Step 4** (no subject, threads)

```
{{firstName}},

Please let me know your thoughts on my previous message or if I should reach
back next quarter?

Thanks,

{{sendingAccountFirstName}} from Black Swan Media
```

## If we want to keep the reactivation angle for pest

It is a genuinely different offer and worth its own test rather than being mixed
into this one. Suggest running it as a step 1 B variant once the new sequence
has a baseline, so the two are measured against the same list:

```
Subject: past customers who have not rebooked

{{firstName}}, do you have a list of past pest control customers who have not
booked again this year?

{{sendingAccountFirstName}}
```

Same short shape, same low ask, but it keeps the reactivation idea on the table.

## Before either goes live

- **`stop_for_company` is off on both campaigns.** 509 of the 1,129 pest leads
  are second or third contacts at the same company, so two people at one firm
  can get the same sequence. Turn it on.
- **360 pest leads have already had the old copy.** Decide whether they get the
  new sequence as well or are excluded; re-sending a different pitch to the same
  person is worth a deliberate choice.
- **4 pest leads are bouncing**: two at topturf.net, plus mantispm.com and
  bowmantermite.com. Remove before resuming.
- **The 8 pest leads that already replied** are the warmest contacts in the
  account and should be worked by hand, not by sequence.
- `{{location}}` is populated on all 1,129 pest leads, so the merge tag is safe.

## A note on provenance

I could not find Izzy's comment about the framing in the 25 Nov transcript. What
that call does contain is the commitment to send pest control and plumbers copy
over for review. The framing argument above comes from the Instantly reply data
rather than from the recording, and it happens to point the same way.

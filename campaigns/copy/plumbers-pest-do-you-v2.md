# Plumbers and Pest Control - "Do You" copy

Direct clones of the Electrical Contractors - Do You campaign. Same four steps,
same delays (2 / 3 / 4 / 1 days), same sentences. Only the trade words change.

## Side by side, step 1

| | Subject | Body |
|---|---|---|
| **Electrical** (live) | do you do EV chargers & generators? | Do you install residential EV chargers & whole-house generators in {{location}}? |
| **Plumbers** (already matches) | do you do sewer line & water main replacements? | Do you do sewer line & water main replacements in {{location}}? |
| **Pest Control** (new) | do you do termite & bed bug treatments? | Do you do residential termite treatments & bed bug heat treatments in {{location}}? |

---

# PEST CONTROL - Do You

Replaces the current "old pest control customers" copy.

### Step 1 - delay 2 days - subject: `do you do termite & bed bug treatments?`

```
Do you do residential termite treatments & bed bug heat treatments in {{location}}?

{{sendingAccountFirstName}}
```

### Step 2 - delay 3 days - no subject

```
Hi {{firstName}},

Not sure if I am contacting the right person. Let me know. Thank you!

{{sendingAccountFirstName}}
```

### Step 3 - delay 4 days - no subject

```
{{firstName}},

We specialize in generating high-ticket appointments for pest control companies on a performance basis (we only get paid when you close the job).

If you are able to take on an additional 10-15 jobs per month, would you be against a 10 minute conversation to see if we would be a good fit?

{{sendingAccountFirstName}} from Black Swan Media
```

### Step 4 - delay 1 day - no subject

```
{{firstName}},

Please let me know your thoughts on my previous message or if I should reach back next quarter?

Thanks,

{{sendingAccountFirstName}} from Black Swan Media
```

---

# PLUMBERS - Do You

The existing Plumbers - Do You campaign is already a clone of electrical. Only
two words differ from the electrical wording in step 3, shown below. Leave it as
it is, or make these two edits so the two campaigns read identically.

### Step 1 - delay 2 days - subject: `do you do sewer line & water main replacements?`

```
Do you do sewer line & water main replacements in {{location}}?

{{sendingAccountFirstName}}
```

### Step 2 - delay 3 days - no subject

```
Hi {{firstName}},

Not sure if I am contacting the right person. Let me know. Thank you!

{{sendingAccountFirstName}}
```

### Step 3 - delay 4 days - no subject

```
{{firstName}},

We specialize in generating high-ticket appointments for plumbers and MEP contractors on a performance basis (we only get paid when you close the job).

If you are able to take on an additional 7-15 jobs per month, would you be against a 10 minute conversation to see if we would be a good fit?

{{sendingAccountFirstName}} from Black Swan Media
```

Two changes from what is in Instantly now:
- "we only make money if you do" becomes "we only get paid when you close the job"
- "a 10 minute conversation" was already correct

### Step 4 - delay 1 day - no subject

```
{{firstName}},

Please let me know your thoughts on my previous message or if I should reach back next quarter?

Thanks,

{{sendingAccountFirstName}} from Black Swan Media
```

---

## Campaign settings to match electrical

| Setting | Value |
|---|---|
| Steps / delays | 4 steps, 2 / 3 / 4 / 1 days |
| First email text only | on |
| Stop on reply | on |
| Open tracking | off |
| Link tracking | off |
| Email gap | 9 |
| Random wait max | 5 |
| Match lead ESP | on |
| Auto variant select | reply rate |
| Daily limit | mailbox count x 15 |

Pest Control already matches all of these. The one difference worth changing is
`stop_for_company`, which is off on both plumbers and pest - 509 of the 1,129
pest leads are second or third contacts at the same company, so two people at
one firm can receive the same sequence.

## Why this is the right model

Unique human reply rate, over new leads contacted:

| Campaign | Format | Contacted | Reply rate | Opportunities |
|---|---|---|---|---|
| Electrical - Do You | short | 1,843 | 3.1% | 39 ($39k) |
| Plumbers - Do You | short | 210 | 3.8% | 2 ($2k) |
| Electrical (old) | long | 447 | 1.8% | 0 |
| Plumbers (old) | long | 1,184 | 1.3% | 1 ($1k) |
| Pest Control (current) | long | 360 | 1.1% | 0 |

Pest Control's four replies are all logged by Instantly as automatic, so no
human has replied in 444 sends. It is the only campaign still on long copy.

## Separate note, not built into the copy above

Reading the replies, a share of responders think a homeowner is asking them for
a quote - one asked for the installation address and home square footage,
another said to call the main line for a free estimate, and a plumbing COO asked
whether we meant commercial, residential or municipality. Ashley's reply to him
opens "I apologize if this email came across confusing."

Her manual replies contain the line that answers it: "we are looking for a
reputable contractor in your area who can take these leads. We work exclusively
with one company per service area and are not an aggregator."

That is a change to the proven copy, so it belongs in an A/B test rather than in
the clone. Suggest running it as a step 1 B variant once the clones have a
baseline:

```
Do you take on sewer line & water main replacement leads in {{location}}?

{{sendingAccountFirstName}}
```

One word different - "leads" - and Instantly's auto variant select will decide
on reply rate.

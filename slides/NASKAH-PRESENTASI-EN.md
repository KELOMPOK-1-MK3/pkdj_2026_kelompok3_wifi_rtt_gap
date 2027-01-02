# Presenter Script — PKDJ Final Project, Kelompok 3 (English)

Short sentences. Speak slowly; pause at each period. About 7 minutes for 11 slides.
Numbers are the 1 January 2027 measurement set — do not read the old 69/80/110 values.

---

## Slide 1 — Title
**Say:**
Good morning. Our project asks one question.
A queueing formula says the delay across eight hops is one point one three milliseconds.
Ping says twenty-six milliseconds.
That is twenty-two point eight times more than the model predicts.
In seven minutes we will show the model, the simulation, the measurement,
and where the other ninety-six percent of the time actually goes.

**Point at:** the title, then the two numbers: predicted one point one three, measured twenty-five point six to twenty-five point nine.

---

## Slide 2 — The team

Four members, roles as the lecturer's slide describes.
Abdi coordinates, and also takes the analyst and writer role: twenty-five percent.
Rahmad is the modeler: twenty percent.
Zain is the programmer: twenty-five percent.
I am Yogi, network and measurement: thirty percent.
Every member understands the whole project, because questions can go to anyone.

---
## Slide 3 — What we had to do
**Say:**
The lecturer gave us four steps.
First, model: use a formula to predict delay.
Second, simulate: reproduce the same path in a simulator.
Third, measure: ping and traceroute from our own devices.
Fourth, compare: put the numbers side by side, and explain every gap.
One sentence from the brief matters most:
a mismatch is not a failure. We are graded on how well we explain why the numbers differ.

**Point at:** cards 01 to 04, then the italic line at the bottom.

---

## Slide 4 — The model
**Say:**
This is the model. One queue per hop, M/M/1.
Delay per hop equals one over mu minus lambda.
Mu is the bandwidth divided by the packet size in bits: one hundred megabits over twelve thousand bits,
that is eight thousand three hundred thirty-three packets per second.
With eight hops, fifteen hundred byte packets, and utilisation at fifteen percent,
the total is one point one three milliseconds.
Four assumptions: every hop is identical, the packet is fifteen hundred bytes,
utilisation stays at fifteen percent, and each hop has one server.
Please note two things that are missing on purpose:
the model has no distance term, and no Wi-Fi term.

**Point at:** the three cards, then the last italic bullet.

---

## Slide 5 — How we measured
**Say:**
We measured on one laptop, in one sitting, on a 5 gigahertz Wi-Fi link.
Seventy-nine probes in three load states.
Idle: thirty probes, no other traffic. Mean twenty-five point nine one milliseconds.
Load: twenty-nine probes while sixteen downloads were running. Mean twenty-five point six one.
Heavy: twenty probes while sixty-four downloads were running. Mean twenty-five point seven one.
For every state we also sent traceroute, ten probes per hop, to see each hop separately.
And we pinged our own gateway in the same three states,
because a gateway one hop away shows what our local queue is doing.

**Point at:** the three cards, then the four bullets.

---

## Slide 6 — Results
**Say:**
Here is the result. The blue bar is the model, one point one three milliseconds.
The green bar is our own simulation, the same value.
The three orange bars are the measurements: twenty-five point nine one, twenty-five point six one,
and twenty-five point seven one milliseconds.
That is twenty-two point nine times, twenty-two point seven times, and twenty-two point eight times.
Look at the numbers: quadrupling the load changed the mean by less than one percent.
On the right: the gateway, one hop away, does react.
Its average barely moves, but its maximum rises from four point two to eleven point three milliseconds.

**Point at:** left chart bars, then the right chart.

---

## Slide 7 — Where the gap comes from
**Say:**
Where does the gap come from? Three numbers.
The model explains four point four percent of the measured RTT.
To explain the rest with the same formula, utilisation would have to be zero point nine six three —
a practically saturated link. But our loss was zero percent, and throughput was only about nineteen megabits.
And seventy-four percent of the whole RTT is added at one single hop outside our network,
a term the model does not contain.
Queueing is real here, but it is real only on our own segment, and it is far too small to move the total.

**Point at:** the three cards: 4.4 percent, 0.963, 74 percent.

---

## Slide 8 — Where the delay actually sits
**Say:**
This is the decomposition, hop by hop.
Hop one, our Wi-Fi gateway: two point four milliseconds.
Hop two, the ISP access router: four point three milliseconds.
Hop three, the backbone: twenty-three point four milliseconds.
That single hop adds nineteen point one milliseconds, which is seventy-four percent of the total.
And it does not change when we load our link.
Hops five and eight show negative increments. That is not negative delay:
traceroute times each hop in a separate probe, and the return path can be different.
It is a method limit, and we state it in the report.

**Point at:** the line chart, then the two bullets at the bottom.

---

## Slide 9 — Simulation
**Say:**
We simulated the same eight queues as a discrete event model:
two hundred thousand packets, plain Python, fixed seed.
The table compares it with the formula:
one point one two nine, one point nine two zero, four point eight zero milliseconds.
It agrees to within one point six percent. So the arithmetic is validated.
It also gives us a bound: at fifteen percent utilisation the ninety-fifth percentile is one point eight five milliseconds,
still an order of magnitude below what we measured.
The Packet Tracer topology is the classroom part: six devices, VLAN ten, static routes, two WAN states.
Packet Tracer models queueing and serialisation, not propagation, so it is a demonstration of the pattern.

**Point at:** the table rows, then the three bullets.

---

## Slide 10 — Limitations
**Say:**
We want to be honest about the limits.
The data is from a private Wi-Fi network at four in the morning, not the campus network —
the absolute numbers will differ there.
Our samples are thirty, twenty-nine and twenty probes. Enough for a mean, not for a ninety-ninth percentile.
The planned distance condition was not part of this set.
Traceroute can return on a different path, which explains the negative increments.
And we have no packet capture: tshark is not installed, so we report the spread as standard deviation and range.

**Point at:** the five bullets, one by one.

---

## Slide 11 — Conclusion
**Say:**
To close. The model is not wrong. It is incomplete: it only counts queueing.
It explains four point four percent of the measured RTT.
Matching the data would need utilisation zero point nine six three, a saturated link.
Seventy-four percent of the delay is added at one transit hop — a term the model does not have.
Our own queue is visible in the gateway tail, and it is too small to move the end-to-end number.
Next step: measure on campus, restore the distance condition, and record a packet capture.
Thank you. We are happy to take questions.

**Point at:** the last bold line.

---

## Short answers for Q&A

**"Why M/M/1 and not M/G/1?"**
M/M/1 is the simplest queueing model. Real packet sizes are not always exponential,
so M/G/1 can be more accurate in the tail. We list that as a limitation, not hide it.

**"Is your data final — is it campus data?"**
Not campus yet. It is a private Wi-Fi network, 79 probes, one sitting.
What we claim is the decomposition, not the absolute number.

**"Why does the minimum RTT not move when you load the link?"**
Because load adds to the local queue, not to the base path.
The gateway's maximum rose from four to eleven milliseconds, which is the queue filling.
The bulk, twenty-five milliseconds, is set by distance and transit.

**"Can the model explain jitter?"**
No. M/M/1 gives an average, not a variance. That is a structural limit.

**"Why does the model need 0.963 to match?"**
Because the residual is roughly twenty-five times the prediction. The only lever in the
formula is one over one minus rho, so rho must go very close to one.
We reject that: loss was zero and throughput was about nineteen megabits, not a saturated link.

**"What is your strongest result?"**
The gap is structural, not a congestion event. The ratio was 22.7 to 22.9 in all three
load states, and 74 percent of the delay sits at one hop.

**"Why is hop 8 negative?"**
Traceroute sends separate probes per hop, and the return path can be asymmetric.
It is a known limit of the method, reported in the report, not a measurement error.

**"What is Packet Tracer doing then?"**
It demonstrates the pattern of a congested link. Its delay values are configured,
not a physical model of propagation, so we do not use it as evidence for the gap.

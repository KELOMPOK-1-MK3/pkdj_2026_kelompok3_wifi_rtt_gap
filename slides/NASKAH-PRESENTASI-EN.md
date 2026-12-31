# Presenter Script — PKDJ Final Project (English)

Short sentences. Simple words. Speak slowly; pause at each period.
Time: about 6–7 minutes for 10 slides.

---

## Slide 1 — Title
**Say:**
Good morning, everyone. Our project asks one simple question.
Our formula says the network delay is about one millisecond.
But our ping says sixty-nine milliseconds.
Where did the rest go?
Today we will show the model, the measurement, and the gap between them.

**Point at:** the big title, then the two numbers: predicted one point one, measured sixty-nine to one hundred ten.

---

## Slide 2 — What we had to do
**Say:**
The lecturer gave us four steps.
First, model: use a formula to predict delay.
Second, simulate: rebuild the same path in Packet Tracer.
Third, measure: ping and traceroute from our own devices.
Fourth, compare: put the numbers side by side, and explain every gap.
And one important sentence from the lecturer:
a mismatch is not a failure.
We are graded on how well we explain why the numbers differ.

**Point at:** cards 01 to 04, then the italic line at the bottom.

---

## Slide 3 — The model
**Say:**
This is our model. One queue per hop, using the M/M/1 formula.
Delay per hop equals one over mu minus lambda.
Mu is the bandwidth divided by the packet size in bits.
With one hundred megabits, fifteen hundred byte packets, eight hops,
and utilization at fifteen percent, the result is one point one three milliseconds.
There are four assumptions: every hop is the same, the packet is fifteen hundred bytes,
utilization stays at fifteen percent, and each hop has one server.
Please note: the model has no distance term, and no WiFi term.
That was on purpose.

**Point at:** the three cards, then the last italic bullet.

---

## Slide 4 — Measurement
**Say:**
We measured in three conditions, on the same laptop, in one sitting.
Condition A, idle: next to the access point, no other traffic.
Condition B, distance: two to three rooms away from the access point.
Condition C, load: three devices downloading at the same time.
For each condition, we sent thirty pings with a fifty-six byte payload,
and traceroute with ten probes per hop.
All raw logs are saved, so anyone can check our numbers.

**Point at:** the three cards, then the bullet list.

---

## Slide 5 — Results
**Say:**
Here is the result.
The blue bar is the model: one point one milliseconds.
The orange bars are our measurements: sixty-nine point five, seventy-nine point nine,
and one hundred nine point nine milliseconds.
That is sixty-two times, seventy-one times, and ninety-seven times the prediction.
On the right, look at the jitter.
The minimum RTT almost does not change: fifty-eight, sixty, fifty-eight.
But the jitter grows eight times: from twenty-seven to two hundred ten milliseconds.
So load does not add base delay. Load adds variability.

**Point at:** left chart bars, then the right chart.

---

## Slide 6 — Where the gap comes from
**Say:**
So where does the gap come from? Three reasons.
First, propagation delay. The model has no distance in it.
So it cannot explain the travel time.
Second, WiFi. It is a shared medium, with retransmission and variable airtime.
That is where the jitter comes from.
Third, queueing. Queueing only dominates when utilization is close to one.
The model needs utilization zero point nine eight six to match our data.
That means a saturated link. Our link was not saturated; we had zero percent loss.
So at fifteen percent utilization, the model explains only one point six percent of the RTT.

**Point at:** the three cards: 1.6 percent, 0.986, 8 times.

---

## Slide 7 — Simulation
**Say:**
This is our Packet Tracer topology.
Six devices: one client PC, two switches, two routers, and one server.
Five copper straight-through links, VLAN ten on the client LAN, and static routes.
We designed two states.
State one is idle: bandwidth fifteen forty-four, delay two hundred. Expected RTT is about four milliseconds.
State two is throttled: bandwidth sixty-four, delay two thousand. Expected RTT is about forty milliseconds.
The topology and the configuration are ready.
Recording both states is our next step.

**Point at:** the device chain left to right, then the two state boxes.

---

## Slide 8 — Interactive demo
**Say:**
We also built a small interactive page to show the idea.
The left panel is the model: bandwidth, packet size, number of hops, and utilization.
The right side shows the result: the model in blue, the real measurement in orange.
If I move utilization up, the blue line climbs.
It only meets the orange line near zero point nine six.
Before that, the gap stays.
We can also switch the source to real data, and the numbers match our chart.

**Point at:** the screenshot. If live demo is allowed, open the HTML file.

---

## Slide 9 — Limitations
**Say:**
We want to be honest about the limits.
Our data comes from home WiFi, with six probes per condition. It is not campus data yet.
The distance condition was measured in the same room, so B and A are close.
Traceroute can return on a different route, so some per-hop deltas are negative.
Packet Tracer models queueing and serialization, not real propagation.
And Wireshark is not installed yet, so we use jitter as a proxy for variability.

**Point at:** the five bullets, one by one.

---

## Slide 10 — Conclusion
**Say:**
To close.
The model is not wrong. It is incomplete: it only counts queueing.
At low utilization, queueing explains less than two percent of the measured RTT.
What dominates is travel time and WiFi variability, not congestion.
Next, we will measure on campus with thirty probes,
record both Packet Tracer states, and add Wireshark.
Thank you. We are happy to take questions.

**Point at:** the last bold line.

---

## Short answers for Q&A

**"Why M/M/1 and not M/G/1?"**
M/M/1 is the simplest queueing model. Real packet sizes are not always exponential,
so M/G/1 can be more accurate. We list this as a limitation, not hide it.

**"Is your data final?"**
Not yet. It is home WiFi, six probes. Campus data is the next step.

**"Why is your minimum RTT flat?"**
Because load does not change the base path. It only adds variation in the queue and in WiFi.

**"Can the model explain jitter?"**
No. M/M/1 gives an average delay, not a variance. That is a structural limit.

**"What is your strongest result?"**
At fifteen percent utilization, queueing explains only one point six percent of the RTT.

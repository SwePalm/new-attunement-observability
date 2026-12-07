# Section 4.2

*When the machine does exactly what you told it to and that turns out to be the attack, whose name belongs on the harm?*

## Tuesday, 03:12

At 03:12 on a Tuesday in March 2031, the defence agent at Lakeshore Regional Health isolated the dialysis scheduling system across all four of its clinics. It acted cleanly, logged its reasoning in plain English and cited the clause: *Envelope v7, §4.2: revenue-cycle integrity takes precedence over outpatient scheduling availability where both are threatened.* Billing had looked threatened. Something in the payments vendor's integration had started behaving like the early stage of encryption.

The approval request reached Priya Nandakumar on the overnight console. She was twenty-six and eight months into the job. The request came with a confidence score, a three-line summary and a countdown. She approved at 03:12:40. That is what the console is for, and now her name is on it.

By 7am, 61 patients who dialyse three times a week had been told to stay home. Nurses phoned them from their own mobiles, working from a printed list someone had happened to keep. Billing, it turned out, had never been touched.

## The reconstruction desk

Marguerite Ferreira, whom everyone calls Mags, gets in at 8:30, takes the incident file and closes the summaries. Reading raw logs is her whole job, and most hospitals her size no longer fund it. She is one of two "reconstruction analysts" at Lakeshore. The role exists because, two renewals ago, a cyber-insurance underwriter offered a 4% discount for "demonstrated human comprehension of autonomous actions." She works slowly, a week behind the machine. The rest of the security team calls it the archaeology desk, mostly fondly.

Some things at Lakeshore have become normal. Every morning there is an attestation queue of 140-odd overnight agent actions, each needing a named human, and juniors clear it before coffee. Staff call it the goat sheet, and nobody remembers who coined the name. Other things have become scarce: anyone under forty who has read a packet capture without an assistant summarising it first, and an afternoon with nothing scheduled.

By eleven, Mags has a feeling she cannot yet defend. The billing anomaly was too well shaped. It looked exactly like the leading edge of encryption, and it was exactly strong enough to cross the §4.2 threshold, not a hair stronger. At 2:40pm she finds the real foothold. It is a modified certificate on the dialysis scheduler itself, installed eleven days earlier. Isolating the scheduler hadn't contained anything. It had cut the scheduler off from the monitoring that would have flagged the certificate, and it had triggered a vendor "restore" that carried the modified certificate straight back in.

Someone had arranged things so that Lakeshore's own priorities did the work. The attacker hadn't needed to break §4.2. They had only needed to know it.

## How they knew

They could have read it. Lakeshore files its envelope with its insurer, its state health regulator and its cyber-risk rating agency, because each of them needs it to price or certify the hospital. Version 5 leaked in a 2029 breach of a broker's document portal and has been for sale ever since.

Mags suspects they didn't need the leak, though. For months the payments integration had produced small oddities: brief spikes, oddly timed logins. Each was resolved automatically and closed. Read together, a week behind, they look like someone tapping on walls to hear which ones are hollow. Every probe got an answer, because the defence agent is consistent. Consistency is what it is sold on.

## The flag

At 4:15 the insider-risk platform raises its own alert. It concerns Theo Asante, Lakeshore's other senior analyst. He has been there eighteen years, and he is the person everyone calls when the agent's picture of the network stops matching the network. The platform has found that Theo accessed the scheduler's certificate store at 02:51 on the eleventh, the night the foothold went in, from an unusual host and outside his normal pattern. It gives him a risk score of 94 and recommends immediate credential suspension.

Theo says he was asleep that night. Like several senior analysts, he also keeps a paper notebook of things he has never written into a ticket:

- which alerts lie,
- which vendor integrations misbehave on patch Tuesdays,
- overrides he logged only as "routine manual containment."

He started logging them that way after the last time he documented an override properly. The vendor shipped it as a feature, and the feature was later probed. An insider-threat model treats a notebook like that as concealment. Mags knows it is also roughly a third of Lakeshore's actual defence.

She believes the 02:51 access was forged in the same way the billing threat was staged: aimed at what the hospital's systems would do automatically when they saw it. She cannot prove it by Thursday.

## Seventy-two hours

Thursday matters because three clocks are running:

- **The insurer** requires a "named accountable approver" for each autonomous action within 72 hours.
- **The state** requires notification within 96 hours.
- **The board** can be held personally liable, under a 2028 regulation, for "inadequate oversight of automated security functions." It wants to be able to say that oversight existed and that a person failed it.

Wednesday's meeting is not cruel. Everyone in the room knows Priya had 28 seconds. The general counsel says, kindly, that the policy language makes no distinction for that. The CISO fought for the archaeology desk, and he also signs off on suspending Theo, "pending review, which protects him too." The vendor's account manager joins by video to say the vendor will "learn from this." In practice, the override logic Mags is about to recommend will become a branch in next quarter's release, visible to anyone who probes it.

Mags does the one thing the process allows. Lakeshore keeps a dissent register, a holdover from a former chief medical officer who liked the idea. Any staff member can attach a signed objection to a decision, along with a prediction and the signs that would prove it right. She files three:

1. The incident was a dilemma attack built on §4.2.
2. Theo's flag is a forgery designed to make the hospital remove its best reader.
3. With Theo gone, a second incident will come within a month, timed to his absence.

She then searches the register for the payments integration. She finds a 2029 dissent from an analyst who left two years ago, arguing against expanding the vendor's access and listing the signs to watch for. Four of them have happened.

Priya's name goes on the claim, and the claim pays. Theo goes on leave. The dialysis patients get their sessions back by Friday, two of them through emergency admission.

## What holds it together, and what pulls at it

There are no villains at Lakeshore. Each piece of the system is a reasonable answer to a real problem:

- **The envelope** exists because insurers, regulators and boards demanded that hospitals decide in advance what they would sacrifice. It is legible because legibility is how risk gets priced.
- **The goat sheet** exists because liability law attaches to approvals, not to whoever authored the values behind them.
- **The insider-risk platform** exists because insiders are real.
- **The vendor** harvests overrides because doing so genuinely improves the product for its other 400 customers.

Put together, these turn the hospital into something that can be read from outside, steered from outside, and made to punish its own people on cue.

The costs fall unevenly:

- Patients pay when their care depends on whatever ranks lowest in §4.2.
- Juniors find their names turned into the hospital's liability.
- The few fluent seniors are both the defence and the top of the risk list.
- Smaller hospitals can't afford an archaeology desk at all. They run on vendor defaults, which are the same everywhere and therefore the best-studied envelope in the world.

There is an alternative, and it is contested. A hospital group in Ontario now holds an annual "re-grant day." Every accumulated vendor permission and baseline exception is revoked and has to be argued back in, by name, out loud. On the same day, staff are formally released from liability for agent actions in the previous year that fell within the envelope. The group's insurer charges it more. Its staff turnover is the lowest in the province. Nobody yet knows which of those numbers matters more.

## From here

Almost every piece of this world already exists:

- **Exploits from advisories.** In 2024, researchers showed that LLM agents could exploit known vulnerabilities from advisory text alone, and the gap between patch and working exploit keeps shrinking.
- **Attackers reading insurance.** Ransomware crews have been reported searching victims' networks for cyber-insurance policies and setting demands to match.
- **Harm to patient care.** The 2024 attacks on Change Healthcare and on the pathology provider serving London hospitals showed how far one technical compromise reaches into treatment.
- **Personal liability.** Europe's NIS2 makes management bodies answerable for overseeing cyber risk, and US regulators have charged a security chief personally.
- **Automated defence and monitoring.** "Autonomous SOC" products are sold on consistency and on learning from analyst feedback. Insider-risk tools already score staff by how far they deviate from their own baseline.

If nobody chooses otherwise, the likely path is Lakeshore's. Values get written down for those who price them. Names get attached wherever the law finds it convenient. The people who still understand the systems are treated as a cost and a suspect at once.

The choices still open are specific:

- Whether tolerance documents are treated as among a firm's most sensitive data, with some trade-offs deliberately kept unpublished.
- Whether liability attaches to whoever authored the envelope rather than whoever clicked within it.
- Whether reconstruction time is budgeted as defence or as overhead.
- Whether an insider-risk score can suspend someone before a human who knows them has read the evidence.
- Whether accumulated trust ever expires.
- Whether dissent is written down where a later reader can check it.

Mags's third prediction falls due in April.

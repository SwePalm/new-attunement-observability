# The Dark Week

*If the person who catches the machine's mistake looks, by every number we keep, like the weakest person on the shift, who will still agree to be that person?*

---

## Tuesday, Ward 14

Calderbrook General, West Yorkshire, March 2033.

Theo Marsh's name came up in the Rota Draw on Sunday night. The notification arrived between a takeaway receipt and a council tax reminder: *You have been selected for Unassisted Practice: Paediatric Renal Dosing, 7 days. Thank you for your service.* The wording was borrowed from the jury summons, on purpose. Nobody in pharmacy says "Unassisted Practice." They call it the dark week.

By Tuesday at eleven, Theo is standing at the ward terminal with the dosing panel greyed out behind a small padlock icon. Everything else works: notes, labs, the scribe that writes up ward rounds. Only the one domain is dark. Taped to the monitor is a laminated card listing the formulas he learned at university and has not used since. In his breast pocket is the reach log, a paper notebook. Under the union agreement it never touches a scanner.

The patient is four, two days out from abdominal surgery, with kidneys that are not clearing properly and an infection that needs an antibiotic whose safe dose depends on exactly how badly they are clearing. Ordinarily this takes four minutes. Theo is twenty-six. He trained in 2027, and he has never not known how to start.

He fetches the paper children's formulary from the cupboard. It has dust on the top edge. He writes:

*11:02, wanted to ask how to begin.*
*11:09, wanted to ask if this is the right formula for under-fives.*
*11:31, wanted it to word the note so the registrar won't argue.*

That is the whole log. Dana Okafor, the lead pharmacist, reads it at lunch and says nothing. Last autumn her own dark week filled four pages, nearly every entry the same shape: *reached for it to sound sure.* She trained in 2004, so she had something to miss. Theo's log is short for the opposite reason. When he reaches, there is no remembered handle to close on. There is just nothing, and the feeling of being slow.

His number comes out a third lower than the one in the system. Priya, on the other side of the ward and not drawn this week, ran the same child through Meridian Clinical half an hour earlier under the Ask Rule. She stated a proposition, queried it, queried its inversion, and checked the voiding conditions. Protocol Assist drafted all three steps in under two seconds. Both queries agreed. Green tick.

Theo assumes he is wrong, and he partly is: he used a creatinine value from before the operation. But the rule is blunt. Any unassisted dissent in a dark domain marks the consultation "spoiled" and sends it to a consultant. Dr Haldane comes down irritated, recalculates by hand, and finds Theo's error in ninety seconds. Then he finds a second one that isn't Theo's. January's model update had started applying an adult dosing interval to children above fifteen kilos. Both answers were wrong, in different directions. The child gets the right third dose.

By Friday, a query across three trusts turns up eleven more children with the same interval.

On Theo's weekly dashboard, his Assisted Decision Rate is the lowest in the department, flagged yellow, beside a note that his progression review is in May. The incident report credits "the Unassisted Practice process." It does not name him. That is also deliberate: the draw is honoured, not the result. "That's the point," Dana tells him. "Easy for you," Theo says. "Your fluency score doesn't decide whether you make band seven."

---

## What holds this world together

**The score.** In 2028, under a productivity drive, Calderbrook adopted Meridian's adoption dashboard, the way most of the NHS adopted something like it. Digital maturity targets fed into trust ratings. Progression frameworks started to mention "effective use of clinical AI." Nobody wrote "use it more," but usage was the only part of "effective use" that could be counted, so it was what got counted. People who query more, accept faster and finish sooner score well. This is not a conspiracy. It is a cheap number in a stretched system.

**The Week of the Same Mistake.** In 2030 a single update to a widely licensed model produced the same anticoagulation-reversal error in hospitals in three countries. The inquiry's most-quoted finding was that every "independent" check had been run on the same model by people who had learned their judgment alongside it. The Ask Rule followed: state your proposition before querying, ask it both ways, and list in advance what would void the answer. Eighteen months later the vendor shipped Protocol Assist, which writes the proposition, the inversion and the voiding conditions for you. Compliance now stands at 99.6 percent. The ritual survives as a checkbox, filled in by the thing it was meant to interrogate.

**The lottery.** Recommendation 14 called for "sequestered unexposed capacity." Trusts tried volunteers first, and got the same few people every time, mostly near retirement and mostly the slow scorers, which made it a stigma. Managers then tried choosing, and chose the low scorers. The union held out for random draws, a fixed rotation and no performance consequences. Most trusts accepted, grudgingly. The fluency score and the dark week contradict each other, and everyone knows it. The trust keeps both because the finance committee wants one and the inquiry demands the other.

**The strains.**

- **Cost.** Calderbrook estimates that each department loses close to one full-time post per quarter to dark weeks. Patients wait longer on those days. Private providers don't run a lottery at all. Two neighbouring trusts dropped theirs when it became optional in 2032.
- **The vendor's renewal offer.** Meridian's contract proposal includes a twelve percent discount in exchange for "Unassisted Practice telemetry," meaning the reach logs. A map of where clinicians stall is the most valuable training signal the company could buy. Management wants the discount. The union wants the logs kept on paper, read by a public evaluation lab, and shredded. Every override Priya makes already flows upstream, and the next release learns from it.
- **The memory cohort.** Trainers privately concede that for staff who learned inside the model, the dark week mostly measures distress. Dana's generation feels the missing tool. Theo's generation feels only absence. Within a decade, most of the people whose reach logs show the grooves will have retired.

The person who caught the error is still the one the system scores lowest.

---

## How we get there from here

None of this requires a technology we lack. The pieces are already in place.

**What already points here:**

- Employers have begun putting AI use into performance expectations. Shopify's 2025 memo made it explicit, and others have followed with usage expectations in reviews.
- Enterprise AI products already ship per-user adoption dashboards, and vendors already log regenerations, edits and thumbs-down as training signal.
- The Bastani et al. tutoring trial found that unrestricted AI help lifted practice scores and lowered unaided performance. A version designed to withhold answers largely avoided the drop.
- Shumailov and colleagues showed that models trained recursively on generated data lose the tails of their distribution. Human divergence is an input the industry needs.
- Clinical documentation and decision support are concentrating among a handful of vendors.
- The EU AI Act's human-oversight article names automation bias as a risk that deployers must guard against.
- Aviation has already done this once. Bainbridge's "ironies of automation" in 1983 and the FAA's 2013 call to build manual flying into routine operations treated skill decay as a property of the system, not a personal failing.

**The default path.** If no one chooses otherwise, usage metrics win because they are cheap and visible. Rules about how to consult arrive only after a correlated failure. When they do arrive, they take the form of checklists the tool can complete itself. Hesitation data flows to the vendor because that is the default setting in the contract.

**Where a different choice still changes the outcome:**

1. **Where the asking happens.** Rules can require that the stated proposition is written by a person, outside the tool, before the session opens, and forbid the vendor from drafting the inversion. This adds friction, which is the intended effect.
2. **What gets scored.** Progression can reward how well people consult: did they own the question, did they invert it, did they name what would void the answer. It can stop rewarding how often they consult. The first is harder to measure. The second is already being measured, and is spreading.
3. **Before or after.** Random, rotating, unexposed capacity can be built small and early, while there is still a cohort that remembers working without the model. The alternative is to build it after the first shared collapse, when that cohort is thinner.
4. **Who owns the stammer.** Procurement contracts signed in the next few years will decide whether telemetry about clinicians' overrides and hesitations goes to the model-maker by default, gets pooled, or is not recorded at all. This is a contract clause, not a philosophical question, and most organisations will sign it without reading it.
5. **What juniors learn first.** One open question is whether people who learn inside the tool can be given a "before" to feel against: deliberate early breakdowns, or domains the model handles poorly. If they can't, the dark week may outlive its usefulness, and no one will be able to tell.

In 2033, Theo makes band seven in the end, a review cycle late. The children's formulary goes back in the cupboard, with a little less dust on it.

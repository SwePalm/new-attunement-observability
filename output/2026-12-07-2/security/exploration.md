# Exploration: Security

**Question:** Now that AI agents can turn a fresh security patch into a working attack before a person can read the alert, is a human sign-off on defence still judgment worth slowing down for, or a reassuring ritual that leaves people answerable for decisions they never really made?

## Opening

# Where the Human Belongs When Defence Outruns Reading

The question assumes the sign-off sits where it always has, at the moment of action, between alert and response. That is the one place it has stopped making sense. A person asked to approve a containment step thirty seconds after an agent proposed it, on evidence the agent assembled, in a format the agent chose, is not judging. They are being consulted the way a passenger is consulted about the landing. If the attack moves at machine speed, the approval click is a ritual. It is a harmful one, because it produces exactly what the question fears: a name attached to a decision its owner could not have made differently.

So I'll commit to this. **Human judgment in defence still matters a great deal, but it has moved.** It no longer lives in the response. It lives in two places that are slower, quieter and easier to neglect.

## Upstream: deciding what you are willing to lose

The first place is before any incident. When an autonomous defender acts fast, it is always trading one harm against another:

- Isolate the hospital's imaging server, or leave it exposed.
- Roll back a patch that broke payroll, or keep the hole closed.
- Cut off a partner's API access on a suspicious pattern, or tolerate the risk.

These are not technical questions. They are questions about whose outage counts, what availability is worth against integrity, and which relationships an organisation will damage to protect itself.

A machine can execute such a trade-off at speed. It cannot be the author of one. The real human sign-off is the slow, argued, written statement of what the system may break without asking. Almost no organisation writes that document honestly. It is easier to keep a person "in the loop" at the end than to sit in a room and admit in advance that you would rather take down the clinic portal than risk the billing database.

The ritual click exists partly to avoid that conversation. It lets the values stay implicit, and the implicit values end up being whatever the vendor's defaults were.

This is where outsourcing hides. Nobody hands the agent their judgment in one step. They hand it the moment of decision. The judgment then drains away by itself, because it was never exercised where it could still operate.

## Afterward: keeping the people fluent

The second place is less obvious, and it surprised me. **The pause may matter less for the decision than for the person.**

A defender who only ever approves gradually loses the ability to tell when something is wrong. Nothing dramatic happens. They just stop meeting the raw material: logs, odd timings, the attacker's small mistakes. Aviation learned this. Pilots who only monitor automation lose the hand-flying skill they need on the day automation fails, and that day is always the strange one. In security the strange day is the one that matters, because a capable adversary will eventually aim at the seams of the automated defence itself.

The answer is not to slow every response for a human. That just loses the race with good intentions. Instead, people should deliberately take back a small, chosen share of the work and do it slowly, by hand, after the fact or in parallel. They reconstruct what the agent did, disagree with it, and find where its picture of the network diverged from reality.

This is not oversight in the compliance sense. It is practice, done so that real understanding still exists somewhere in the building. It is the security version of remembering how to read a map when the navigation app works perfectly ninety-nine days out of a hundred.

## Answerability without authorship

The two moves together clarify the question of being answerable. Holding people responsible for decisions they never made is corrosive. It teaches them that responsibility means exposure rather than agency, and the sensible response is defensive box-ticking.

Responsibility can be honest again if it attaches where the human contribution is real:

- **You answer for the envelope you defined.** If the agent took down the clinic portal and that was within the tolerance you signed, the decision was yours, made months earlier, in daylight, with time to argue.
- **You answer for whether your people could still see.** If nobody in the organisation could explain afterward what the agent did and why, that is the failure. It is a failure of attention cultivated over years, not of a thirty-second approval.

## The skill being asked for

That is what the opening line points at when it calls the future a skill and not a place. The skill here is not keeping up with the machine, which is a race already lost. It is choosing where to be slow:

- deliberate about values before the fact,
- patient about understanding after it,
- honest about the stretch in between, where the person's job is to step back and let the machine act.

The ritual sign-off fails on all three counts. It is fast where speed belongs to the machine, absent where judgment belongs to people, and it makes the whole arrangement look safer than it is.

## Loop 1: Adversarial anthropology (the attacker's culture)

**Question:** If the attackers' own operations are run by agents too, and their human operators have also retreated to writing envelopes and reviewing afterward, does the real contest become two organisations' written statements of what they are willing to lose, probing each other through machines? And would a defender's carefully argued tolerance document then be the most valuable thing an adversary could steal or infer, making that slow human judgment the new attack surface rather than its safeguard?

# The Envelope Is Already Public

The opening answer was too comfortable. It treated the tolerance document as a private act of conscience, written in daylight and kept indoors. The adversarial lens shows why that is wrong. In a contest between machines, every autonomous action a defender takes is a sentence read aloud from that document. You don't need to steal the envelope. You can watch it.

Attackers already work this way, with no AI involved. Ransomware crews have gone looking for victims' cyber-insurance policies inside compromised networks and set their ransom demands to match the coverage. An insurance policy is exactly the thing the previous answer praised: a slow, argued, written statement of what an organisation is willing to lose, priced in advance. The adversary's first move was to read it and charge exactly that. Honest values, written down, became the price list.

## Probing the envelope through machines

Now give both sides agents. The attacker's agent no longer needs to break in quietly. It can probe the defender's agent the way an ethnographer probes a village, through small provocations that reveal the rules.

- Touch the imaging server lightly and see whether it gets isolated.
- Make the partner API traffic look slightly odd and see whether it gets cut.
- Note the thresholds, the hesitations, the places where the defence escalates to a human and the places where it doesn't.

Within weeks the attacker holds an inferred copy of the tolerance document. It may be more accurate than the original, because it records what the system actually does rather than what the committee hoped it would do.

So yes, the contest becomes envelopes probing envelopes. But the lens adds something sharper.

## Attacks designed as dilemmas

Once you know a defender's values, you stop attacking its systems and start attacking its values. The mature move is to build a situation in which the defender's own envelope forces it to hurt itself.

Hide the foothold inside the clinic portal, because you've learned the defender would rather take down the clinic than risk billing. Then make billing look threatened. The defence agent does exactly what the humans authorised: it sacrifices the clinic. The attacker never needed to break anything. They arranged the board so the defender's carefully argued priorities did the breaking. In this world, the tolerance document isn't just a stolen asset. It is a weapon that has already been aimed and loaded, waiting for the right scenario.

## The asymmetry between the two cultures

The anthropology also reveals an asymmetry that the "two organisations" picture hides.

Defenders write their values down. They have to. Regulators, auditors, boards and insurers demand legibility, and answerability depends on it. That was the whole point of the previous answer.

Attacker cultures mostly don't write theirs down. A ransomware affiliate's limits are held in forum reputation, in which crew vouched for whom, in a loose and often broken taboo against hitting hospitals, and in an unspoken sense of which governments not to anger. Those limits are tacit, enforced socially, and revised mid-operation by someone who simply decides. You cannot exfiltrate a culture. You can only learn it slowly, by living near it.

So the contest is not symmetric. It is a legible organisation against an illegible one. The defender's virtue, honesty about trade-offs in writing, is precisely its exposure. The attacker's vice, values that are unaccountable and improvised, is its armour.

## What survives

This doesn't send us back to the ritual click. It reconnects the two places the opening answer separated, in a way it failed to see.

The envelope cannot be the whole of human judgment, because whatever is written becomes, in time, the adversary's map. What has to remain alongside it is something tacit: people fluent enough in their own systems to notice when the defence is being steered, when an incident is too perfectly shaped to trigger a sacrifice, and when the envelope is being played rather than tested. In that moment the human job is neither to approve nor to stay out of the way. It is to break the document on purpose, to say "not this time," and to own that departure afterward.

That makes fluency more than a backup skill for the day the automation fails. It is the part of defensive judgment that cannot be inferred, because it isn't written anywhere and it changes as the people change. The defender has to borrow something from the attacker's culture: keep part of its values alive in people rather than on paper.

This has an uncomfortable consequence for answerability. The most important human decision in this world is the one the envelope didn't authorise. You can only be answerable for it if the institution trusts you to make it, which means it has to tolerate a judgment it cannot fully audit in advance. Defence becomes a question of who still knows the organisation well enough to notice when its own rules are being used against it.

## Loop 2: Labour history (deskilling, sabotage and the shop floor)

**Question:** If the defender's last unforgeable judgment lives in tacit, fluent people who are trusted to break the envelope, what stops management, insurers and vendors from doing to them what Taylorism did to craftsmen, harvesting their deviations into the next version of the rules until "not this time" is just another automated branch, and would defenders then rationally start hoarding their knowledge, the way skilled workers once did, in a quiet work-to-rule that makes them both the organisation's best protection and its least legible insider threat?

# The Kitty in the Drawer

The previous answer made it sound as if the institution would simply choose to trust its fluent defenders. Labour history doesn't allow that. Trust between those who own the work and those who know it has never been a gift. It has been a truce, renegotiated every time a new machine arrived. The question isn't whether management will harvest the defenders' deviations. It will. The question is what the defenders learn to do once they notice.

## How harvesting works

Taylor didn't invent the stopwatch to make work faster. He invented it to move knowledge. The craftsman's rules of thumb lived in his hands and his gang, and that was why he could set his own pace. Taylor called the result "soldiering": deliberate, collective slowness that management couldn't see through because it didn't know how the work was really done.

Scientific management was a project to make the shop floor legible. You watch the best man, write down what he does, turn it into instruction cards, and hire cheaper men to follow the cards.

David Noble found the sharper version in postwar machine tools. Engineers built two ways of automating a lathe:

- **Record-playback** captured a skilled machinist's motions and replayed them. The machinist stayed the author.
- **Numerical control** let programmers upstairs specify the work abstractly. The machinist became a minder.

Industry chose numerical control. It wasn't clearly better. It moved authorship off the floor.

## Applied to the security operations centre

Now look at the analyst's "not this time." The moment someone overrides the envelope and turns out to be right, the vendor's telemetry has it. It appears in the post-incident review and becomes a feature request. Next quarter it ships as a new branch: *if the incident pattern matches a sacrifice-shaped dilemma, escalate.*

The deviation has been recorded and played back without its author. The analyst who saw the attack gets promoted to tuning the system that replaces her seeing.

## The banked knowledge

Defenders will do what machinists did. Donald Roy's 1950s study of a machine shop describes men who found faster methods and hid them from the rate-setters. They finished jobs early and banked the spare pieces in a "kitty" to turn in on bad days. Their best knowledge was kept deliberately off the books, because putting it on the books only raised the quota.

Expect security kitties: hunches nobody writes up, overrides logged as "manual containment, routine," quiet folk-knowledge about which alerts lie. Elizabeth Gurley Flynn called sabotage "the conscious withdrawal of efficiency." Here it would be the conscious withdrawal of legibility.

## Hoarding is the defence

This is where the lens changes the answer rather than just decorating it. Loop 1 established that whatever the defender writes down becomes the attacker's map, because every codified rule can be probed and inferred. So harvesting is not neutral. Each deviation management turns into a branch becomes one more probeable behaviour, one more page the adversary can reconstruct.

The analyst who keeps her kitty is guarding her job, and she is also protecting the firm from its own legibility. Management's instinct to capture knowledge and the attacker's instinct to infer it are the same instinct. They pull in the same direction.

So the struggle between management and defenders stops being friction around security. It becomes the security property itself. The organisation stays unpredictable to outsiders only as long as it stays partly unpredictable to itself. Soldiering has become structural.

## What a work-to-rule would reveal

Imagine defenders who feel squeezed declaring a work-to-rule. They do exactly what the envelope says, override nothing, and escalate only what the playbook escalates.

Nothing visible happens for a day. Then the attacker's agent, which has been probing for months, notices the human texture has gone and the defence has become perfectly consistent. It walks through.

The breach is the strike's real demand, written in the only language the board reads. It proves what every work-to-rule in history has proved: the rules never described the work. The work was the unwritten deviations, and the people who carried them were holding the firm up without the firm's consent.

## The insider-threat problem

The same kitty that confuses the attacker is invisible to the employer. A drawer of withheld judgment can be sold as easily as it can be spent. From the outside, the analyst who saves the firm and the analyst who betrays it look identical, because both act on knowledge the firm was never allowed to see. Insider-threat programmes will flag precisely the people the defence depends on. And they will be partly right.

## The craft-union answer

Historically, craft unions sometimes settled this. They didn't do it by surrendering the knowledge or by hoarding it privately. They took collective control of how it was passed on: apprenticeship, rules about who could learn what and from whom.

The analogue would be a defenders' guild. It would hold the kitty in common and teach it person to person. It would bargain explicitly over what may become telemetry, and it would treat certain judgments as deliberately unharvestable. This kind of illegibility is organised and accountable to peers, not to the logs.

That arrangement is not comfortable. It means admitting that the deepest layer of a firm's defence belongs to its workers' culture rather than to the firm. Answerability then has to be shared with a body the firm doesn't own. That may be the honest price of keeping human judgment alive inside a machine contest: the judgment has to belong to someone the machine's owners cannot fully read.

## Loop 3: Ecology of immune systems (autoimmunity, tolerance and self/non-self)

**Question:** The exploration has assumed the danger is outside and the question is who judges against it. But if the human texture is now the security property, and insider-threat tooling flags exactly the people the defence depends on, does an organisation that runs on deliberately illegible judgment risk the immunologist's nightmare: a defence that can no longer tell self from non-self, so that it attacks its own guild, or learns tolerance so broad that a patient adversary can be adopted as "self"? Would the real human judgment worth slowing down for then be neither the envelope nor the override, but the slow, contested, never-finished work of deciding who counts as "us"?

# The Self Is a Rate, Not a Roster

The question offers a tempting answer: the deepest human judgment is deciding who counts as "us." Immunology spent the second half of the twentieth century learning that this is the wrong question, and the way it learned that should change this exploration.

Burnet's self/non-self theory, in which the body learns early what it is and attacks everything else, kept failing on its own evidence. The fetus is half foreign and is carried for nine months. The gut holds more foreign cells than human ones, and the body depends on them. Meanwhile the immune system routinely reacts to its own tissues, and that is usually healthy. Polly Matzinger proposed that the system responds to danger signals, not foreignness. Thomas Pradeu went further: it responds to discontinuity. A sudden change in the molecular pattern it is used to triggers a response. A slow change does not, whatever its origin. The organism has no stable roster of "self," only a running history the immune system keeps renegotiating.

Take that seriously and the last loop looks too comfortable. The defenders' guild, with its membership and apprenticeship and kitty held in common, is a thymus. It is a place where an identity is educated and a boundary drawn. Every boundary that is drawn can be learned, and every education can be gamed.

## Attacks that induce autoimmunity

Some autoimmune diseases follow an infection. In molecular mimicry, a pathogen carries proteins resembling the body's own, the immune system learns to attack the pattern, and then it keeps attacking the body.

Translate that. An adversary that has read Loop 2 knows the firm's real defence lives in a few illegible analysts whose kitties the firm cannot audit. So the adversary doesn't attack the network. It mimics the analysts. It produces off-book overrides, anomalous access that looks like hunches, and a forged trail suggesting that one guild member's drawer of withheld judgment has been sold. The insider-threat system, built to find exactly this, does its job. The fluent people are suspended, then removed, and the guild is purged as a precaution. What remains is perfectly consistent and perfectly legible: the work-to-rule from Loop 2, imposed by the firm's own immune response instead of declared by the workers. Then the attacker walks in.

That is the sharpest attack this exploration has found. It persuades the defence to destroy its own capacity to judge, and it needs no breach to do it.

## Adoption by patience

The opposite failure is quieter. Tumours and chronic infections succeed because they change slowly. They stay below the discontinuity threshold and become tolerated, then structural. A patient adversary does the same thing to an organisation. It plays a contractor whose access grows a little each quarter, or a vendor agent whose behaviour drifts a fraction each month. It becomes "a known pattern" in the baseline. Machine-speed defence is tuned to the acute, so it is structurally blind to this. Every comparison is with yesterday, and yesterday already contains the adversary.

## What the slow human is for

This gives back the original question about sign-off, with a different answer from either earlier loop. The judgment worth slowing down for is not the envelope, the override, or the roster of who belongs. It is attending to rates of change over spans that the machine's baseline has already absorbed. The useful question is how the firm differs from what it was two years ago, and who wanted it this way. "Is this foreign?" is the wrong question.

Agents cannot do this kind of judgment, because they inherit the drifted baseline as ground truth. Compliance cannot do it, because a roster is the map an attacker wants. It needs people with long memories who are slightly out of step: the organisational equivalent of regulatory T cells. Their job runs in two directions at once. They suppress the firm's urge to attack its own odd people, and they refuse the firm's comfort with things that have quietly become familiar.

This role is strange and politically exposed. It defends the illegible insiders against security, and it also accuses the trusted, ordinary-looking parts of the firm of being a slow invasion. It will look paranoid in one direction and permissive in the other. It cannot be answerable to a definition of "us," because any fixed definition is the vulnerability.

So the honest form of answerability may be this. Nobody answers for having correctly identified the self. They answer for noticing when the self changed and for asking aloud whether anyone chose that change. In a world where defence outruns reading, the human sign-off that still means something is a signature on a story: the record of who the organisation is becoming, written slowly enough to notice the parts it did not author.

## Loop 4: Historiography and the politics of the archive

**Question:** If the last meaningful sign-off is a slow story of who the organisation is becoming, who gets to write that history when the agents' logs are the only complete record, the attacker has been editing the baseline, and the guild's memory is deliberately off the books? And is there a point where the people with "long memories" are just the losing faction's historians, so that noticing drift becomes indistinguishable from refusing change they didn't win?

# The Minority Report Is the Defence

The last answer cheated. It cast the people with long memories as perceivers, organisational T cells who notice drift the way a thermometer notices heat. Historiography doesn't allow that. Nobody notices drift from nowhere. To say "we have changed" you need a picture of what "we" were, and that picture always belongs to someone. The question's suspicion is right. The drift-noticer is a partisan. What remains to work out is whether partisanship can be made useful.

## Where the silence enters

Start with the logs, which look like the complete record. Michel-Rolph Trouillot argued that silences enter history at four moments: when facts are made, when they are gathered into archives, when they are retrieved into narratives, and when they are given significance after the fact. We usually worry about the later moments, the biased historian and the forgotten file. Trouillot's harder point concerned the first. The Haitian Revolution was nearly erased because contemporaries lacked the categories to register it as an event at all, not because its records were destroyed. It was, in his word, unthinkable as it happened.

An agent's log is silent at that first moment. It records what the system was built to treat as an event. A patient adversary does not forge entries, because it doesn't need to. It shapes what counts as an entry. Each slow increment of access is logged faithfully as normal. The record is complete and true, and it is the attacker's history, written in the defender's hand. Ann Stoler told historians of empire to read colonial archives "along the grain," to study what the archive's categories made it able and unable to see. The defender's first historical skill is the same. Read the logs for what they treat as unremarkable.

## The losers' advantage

So who writes the counter-history? The question fears it will be the losing faction, the people who argued against the vendor consolidation or the contractor's expanding role and lost. That is exactly who should write it. Reinhart Koselleck observed that history may be made by the victors in the short run, but historical insight in the long run comes from the vanquished. Winners experience events as confirmation and have no need to explain them. Losers have to account for why the world did not go as they expected, and that forces them to look at mechanisms the winners never examine.

The drift-noticer and the refuser of change are indistinguishable, then, and that is not a flaw to fix. It is the source of their value. An adversary adopted by patience succeeds only when no one is left who remembers what the organisation would have become otherwise. The attacker can edit the baseline. It cannot edit the futures the firm argued for and rejected, because those exist only in the grievances of the people who lost.

## Keep the dissent

The strangest and most practical conclusion follows. An organisation should deliberately preserve its defeated positions, not merely tolerate them. The Mishnah offers a precedent. It asks why the rabbis recorded minority opinions that the law had rejected, and answers: so that a later court might rely on them. The rejected view is kept on file as a live alternative, dated and attributed, waiting for a time when it fits.

Applied to defence, the meaningful human sign-off becomes a signed dissent rather than an approval. Each significant decision carries its minority report: who argued against it, what they predicted would happen, and which signs would show they had been right. Drift detection then stops relying on personal memory, which can be smeared through the mimicry attack from the last loop. It becomes a structured comparison between the present and the branches the firm chose not to take. An attacker that has spent two years becoming "self" will eventually show up as a lost argument coming true.

This has a cost. It reverses the sanity check. The guild's off-book memory from Loop 2 must partly come back onto the books, but as dissent rather than as knowledge. A prediction can't be harvested the way a technique can. It can only be proven right or wrong. And answerability takes an uncomfortable form. You answer for the arguments you lost and whether you wrote them down well enough to be checked later, as much as for the decisions you made.

That is the final turn on the ritual click. The click records consent. What a defence needs is a record of refusal, kept by people whose authority comes from having lost.

## Loop 5: Theology of grace and the unearned gift (forgiveness, providence, the unanswerable)

**Question:** The whole exploration has assumed that answerability must be rescued, relocated each loop to the envelope, the override, the noticing and the signed dissent, but what if machine-speed defence has made a fully earned responsibility impossible, so that the honest institution needs a practice of absolution for the harms no one could have authored, and would a culture able to forgive its defenders for what the agents did be more secure or less than one that keeps inventing new places to pin a name?

# New Every Morning

Every loop so far has been Pelagian. Pelagius held that a person can and must earn their standing through their own acts, so every fault has an author and every author can be found. This exploration has rescued answerability four times: in the envelope, the override, the noticing, the signed dissent. Each move hunted for a new place where a human act could still carry the weight. Even the minority report from the last loop is a ledger of merit. It records who was right, so that someone can be credited later. The question is whether the ledger itself is the problem.

Augustine's answer to Pelagius was that some conditions are inherited, not authored. You are born into a fallenness you did not choose and cannot work your way out of. Machine-speed defence is that condition made literal. The harm happened, it was real, and no one in the building made it. Two agents met in a network at a speed no one could read, and a clinic went dark. The Pelagian institution cannot tolerate this. So it does what Leviticus describes on the Day of Atonement: it lays the sins on a goat and drives it into the wilderness. The ritual click from the opening was never really about consent. It was the goat. It exists so that when the unauthored harm arrives, there is a head to put hands on.

Now look at what the earlier loops found about attackers. The most dangerous one, the mimicry attack from Loop 3, works entirely through the firm's appetite for a culprit. It forges the trail of a betraying analyst and lets the insider-threat system do the rest. Its fuel is the institution's need to find the one who did it. An organisation that has stopped needing a goat cannot be steered into sacrificing its own. Grace turns out to be a defensive property: it removes the lever. Job's friends were wrong to insist his suffering must trace back to a fault, and the firm's incident review is Job's friends in a meeting room.

Grace also does something the labour-history loop could not. Defenders hoarded their kitties because disclosure meant exposure. The confessional seal exists because people only speak the truth about themselves where speaking will not be used against them. Absolution comes before confession in the economy that actually works. An institution that forgives in advance gets the drawer opened.

Bonhoeffer named the danger: cheap grace, forgiveness without cost. An adversary will learn to manufacture "harms no one could have authored" if that phrase becomes a shelter. So the absolution has to fall on the person, never on the event. The harm stays named, dissected, and remembered. The defender is released from carrying it.

Then the lens goes further than forgiveness, and this is the idea I would normally hedge. Grace is the refusal of earned standing in both directions. You cannot earn damnation by a click you could not have made otherwise. But you also cannot earn trust by accumulation. Lamentations says the mercies are "new every morning." They are given fresh, not banked.

Every patient adversary in this exploration exploited earned trust:

- the contractor whose access grew each quarter,
- the vendor agent that became baseline,
- the attacker who spent two years becoming "self."

Blame and trust are the same ledger. Attackers live in ledgers.

Leviticus 25 supplies the institution. Every fiftieth year is the jubilee: debts are cancelled, land returns to its original holders, and accrued claims dissolve. A security jubilee would be one act with two faces. On the appointed day, every defender is absolved of the harms the agents did. On the same day, every accumulated permission, every tolerance the baseline has absorbed, and every privilege earned by long familiarity returns to zero. Then trust is granted again, freshly and deliberately, by people who must say aloud why each thing is let back in. Forgiveness and revocation are the same release. The adversary who earned its way into "self" loses everything it earned, because in this economy nothing earned survives.

So a culture able to forgive its defenders is more secure, but only if it is also willing to un-trust itself on schedule. A culture that keeps pinning names secures a scapegoat. It does not secure the network.

The human judgment worth slowing down for, then, is the morning re-grant: deciding again, without credit for the past, what is let back in. The sign-off becomes a liturgy rather than a ledger. Nobody answers for authoring what the machines did. They answer for the gift they choose to give again, today.

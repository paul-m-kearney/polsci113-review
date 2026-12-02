# -*- coding: utf-8 -*-
# Draft IDs items for the POLSCI 113 review game. One item per term on the final-exam ID list.
# Fields: slot (value, board+letter), week, reading, slide, term, clue, answer, choices (first = correct), explain.
import json, sys

STD = "Final exam ID list, standard definition"
NODECK = "Not in a discussion deck"
def std(see=None): return STD + (f" (see {see})" if see else "")

I = []
def add(slot, term, clue, answer, choices, explain, week=None, reading=None, slide=None):
    v, b = slot.split("-")
    I.append(dict(id=f"IDS-{v}-{b}", cat="IDS", value=int(v), week=week,
                  reading=reading if week else (reading or STD), slide=slide if week else NODECK,
                  term=term, clue=clue, answer=answer, choices=choices, explain=explain))

# ======================= 100 =======================
add("100-1a", "Anarchy",
    "What is the ordering principle of international politics, which Waltz insists is not chaos but simply the absence of any government above sovereign states?",
    "Anarchy", ["Anarchy", "Hierarchy", "Unipolarity", "Sovereignty"],
    "Anarchy means no overarching authority, not disorder. Waltz contrasts it with hierarchy, where someone is in charge, as inside a state. Under anarchy each state must look after itself: a self-help system.",
    1, "Waltz", "The System Has Three Big Features")
add("100-1b", "Mutually Assured Destruction (MAD)",
    "What condition holds when each superpower can absorb a nuclear attack and still destroy the other, so that starting a nuclear war would be suicidal?",
    "Mutually Assured Destruction (MAD)", ["Mutually Assured Destruction (MAD)", "Extended deterrence", "Preemptive strike", "Collective security"],
    "MAD rests on secure second-strike forces on both sides. The course calls the superpower standoff the balance of terror, which coincided with bipolarity; nuclear optimists credit it with making great-power war too dangerous to fight.",
    11, "Nye, UGCC ch. 5", "The Balance of Terror")
add("100-1c", "Positive sanctions vs. negative sanctions",
    "In economic statecraft, what are rewards such as aid, trade deals, or sanctions relief called, as opposed to penalties such as embargoes and asset freezes?",
    "Positive sanctions (carrots)", ["Positive sanctions", "Negative sanctions", "Smart sanctions", "Soft power"],
    "Positive sanctions reward a target for changing its behavior (carrots); negative sanctions punish or threaten it (sticks). In everyday use, and in most of the course, “sanctions” means only the penalties. Feaver and Lorber note that every stick implies a carrot.",
    10, "Haass & O'Sullivan; Feaver & Lorber", "Economic Statecraft: Carrots, Sticks, and Chokepoints")
add("100-1d", "Treaty of Westphalia",
    "Which 1648 peace settlement, ending the Thirty Years' War, is conventionally seen as the birth of the modern system of sovereign states that do not interfere in one another's internal affairs?",
    "The Treaty (Peace) of Westphalia", ["Treaty of Westphalia", "Congress of Vienna", "Treaty of Versailles", "Treaty of Utrecht"],
    "The Peace of Westphalia (the treaties of Münster and Osnabrück) is the symbolic origin of Westphalian sovereignty: territorial states, no authority above them, and non-interference. Krasner (Week 2) stresses that practice never fully matched the ideal.")
add("100-2a", "Bipolarity vs. unipolarity vs. multipolarity",
    "What term describes an international system with three or more dominant powers, the kind Mearsheimer warned Europe would return to after the Cold War?",
    "Multipolarity", ["Multipolarity", "Bipolarity", "Unipolarity", "Hegemony"],
    "Unipolar: one dominant power. Bipolar: two, as in the Cold War. Multipolar: three or more. Waltz argued bipolarity is stable because it simplifies calculations; Mearsheimer predicted a return to multipolarity would make crises and war in Europe more likely.",
    2, "Nye & Welch (and Week 12)", "IR System Power Configurations")
add("100-2b", "Hard power vs. Soft power",
    "What kind of power gets another actor to do what it otherwise would not, through coercion such as military threats or sanctions?",
    "Hard power", ["Hard power", "Soft power", "Relative power", "Interdependence"],
    "Hard power (coercion) makes others do what they would not otherwise do. Soft power (persuasion) gets others to want what you want, through culture, values, and diplomacy. Nye argues power is shifting away from its emphasis on military force.",
    2, "Nye & Welch", "Power")
add("100-2c", "Self-determination",
    "Woodrow Wilson championed it after World War I and the UN Charter endorses it. What is the principle that a people has the right to choose its own political status and government?",
    "Self-determination", ["Self-determination", "Sovereignty", "Nationalism", "Collective security"],
    "Self-determination is the right of peoples to decide their political future, from autonomy to independence. It drove decolonization, but pushed too far it can splinter states along ethnic lines, the danger Etzioni (Week 3) warns about.",
    3, "Etzioni", "Etzioni: Self-Determination")
add("100-2d", "Zero-sum games",
    "What do we call a situation in which one side's gain is exactly the other side's loss, so the total never changes?",
    "A zero-sum game", ["Zero-sum game", "Positive-sum game", "Prisoner's Dilemma", "Relative gains"],
    "In a zero-sum game what one side wins the other loses; in a positive-sum game both can gain. Mearsheimer's relative-power thinking treats politics as zero-sum. But a deal can be positive-sum, leaving both richer, and still fail on relative gains if a rival gains more.",
    2, "Mearsheimer", "Hegemons & Relative Power")
add("100-3a", "Detente",
    "What name was given to Nixon's policy of easing tensions with the Soviet Union, which brought the SALT I arms control agreement in 1972?",
    "Détente", ["Détente", "Containment", "Rollback", "Collective security"],
    "Détente means a relaxation of tensions between rivals. Under Nixon it became a way to pursue containment through arms control and diplomacy. It was strained from 1973 and ended with the Soviet invasion of Afghanistan in 1979.",
    11, "Nye, UGCC ch. 5", "Détente and Its Limits")
add("100-3b", "Groupthink",
    "What is Irving Janis's term for the way a close-knit decision group, such as Kennedy's advisers planning the Bay of Pigs invasion, suppresses doubts in pursuit of consensus?",
    "Groupthink", ["Groupthink", "Motivated bias", "Fundamental attribution error", "Bureaucratic politics"],
    "Janis (1972): pressure for unanimity leads members to censor their doubts, ignore alternatives, and feel invulnerable, producing a flawed decision. The Bay of Pigs (1961) is his classic case; Kennedy's more open process in the Cuban Missile Crisis is the usual contrast.")
add("100-3c", "Prisoner's Dilemma",
    "In which two-player game does each side do better by defecting whatever the other does, so both end up worse off than if both had cooperated?",
    "The Prisoner's Dilemma", ["Prisoner's Dilemma", "Stag Hunt", "Zero-sum game", "Tit-for-tat"],
    "Defecting is each player's best move whatever the other does, yet both would be better off cooperating: individually rational choices produce a collectively bad result, as in arms races. Unlike Walt's Stag Hunt (Week 15), cooperating does not pay even if you trust the other side.")
add("100-3d", "UN Security Council",
    "Which UN body has fifteen members, five of them permanent with a veto, and can make decisions binding on all members, including sanctions and the use of force?",
    "The UN Security Council", ["UN Security Council", "UN General Assembly", "International Court of Justice", "UN Secretariat"],
    "The permanent five are the U.S., UK, France, Russia, and China; the other ten are elected for two-year terms. Decisions need 9 of 15 votes, and any permanent member can veto a substantive (not procedural) question. Its Chapter VII power to bind sets it apart from the General Assembly.",
    9, "UN system", "The Security Council")
add("100-4a", "Free-rider problem",
    "What problem arises when an actor enjoys a shared benefit, such as an alliance's protection, while letting others pay for it?",
    "The free-rider problem", ["Free-rider problem", "Moral hazard", "Bandwagoning", "Collective security"],
    "Public goods such as security or a stable climate cannot be withheld from those who do not pay, so each actor is tempted to let others carry the cost, and the good is underprovided. Walt notes that a weak state that balances does best to free ride, which links to NATO burden-sharing debates.",
    5, "Walt", "When Do States Balance vs. Bandwagon?")
add("100-4b", "Nationalism",
    "What political ideology holds that a people bound by shared culture, history, or language forms a nation that deserves its own state and its members' first loyalty?",
    "Nationalism", ["Nationalism", "Cosmopolitanism", "Imperialism", "Liberalism"],
    "In the course, nationalism is a nonmilitary force reshaping power (Nye), a cause of World War I (French revenge over Alsace-Lorraine), and, for Lind, a necessary but not sufficient condition for democracy. Cosmopolitans, by contrast, put loyalty to humanity first.",
    3, "Lind; Lieven & McDougall", "Nationalism")
add("100-4c", "Non-proliferation treaty (NPT)",
    "Which 1968 treaty lets five recognized nuclear-weapon states keep their arsenals while other members promise not to acquire the bomb, in exchange for help with peaceful nuclear energy and a pledge of disarmament talks?",
    "The Non-Proliferation Treaty (NPT)", ["Non-Proliferation Treaty (NPT)", "Comprehensive Test Ban Treaty", "SALT I", "Rome Statute"],
    "The NPT (signed 1968, in force 1970) anchors the nonproliferation regime; non-nuclear members accept IAEA inspections. The literature Sagan reviews holds that it has no significant effect on proliferation. Sagan disagrees: no non-nuclear democracy has cheated on its NPT commitments.",
    12, "Sagan", "Two Points of Agreement")
add("100-4d", "Security dilemma",
    "Neither state wants war, but each arms for its own defense, the other sees a threat and arms in turn, and both end up less safe. What concept names this trap?",
    "The security dilemma", ["Security dilemma", "Offense-defense balance", "Balance of threat", "Bandwagoning"],
    "Jervis: an increase in one state's security decreases the security of others, so nobody has to want war for the spiral to run. It is worst when offense has the advantage and offensive weapons cannot be told apart from defensive ones.",
    5, "Jervis", "The Security Dilemma, and When It Bites")

# ======================= 200 =======================
add("200-1a", "Balancing vs. Bandwagoning",
    "Walt says a state facing a threatening power can join others to oppose it or side with it. Which pair of terms names these two choices?",
    "Balancing vs. bandwagoning", ["Balancing vs. bandwagoning", "Balance of power vs. balance of threat", "Buck-passing vs. chain-ganging", "Collective security vs. collective defense"],
    "Balancing: aligning against the threatening power, which Walt says is more common. Bandwagoning: aligning with it, likelier for weak states with few possible allies. In a balancing world threatening behavior is punished; in a bandwagoning world it is rewarded.",
    5, "Walt", "What Does Each World Look Like?")
add("200-1b", "Democratic Peace Theory",
    "Which theory, rooted in Kant and developed by Doyle and Russett, holds that democracies almost never go to war with one another, though they do fight non-democracies?",
    "Democratic peace theory", ["Democratic peace theory", "Hegemonic stability theory", "Power transition theory", "Balance of threat"],
    "The strongest finding is about pairs: democracies fight wars about as often as other states, but rarely against each other. Explanations stress shared norms of compromise and institutional limits on leaders. Not the “domestic democratic peace” of Week 14 (Davenport), which is about repression at home.")
add("200-1c", "Interdependence",
    "What do Keohane and Nye call the condition in which ties of trade, finance, and travel bind countries so closely that events in one impose costs on the others?",
    "Interdependence", ["Interdependence", "Autarky", "Fungibility", "Hegemonic stability"],
    "Liberals argue interdependence raises the cost of conflict. Farrell and Newman show it can be weaponized: control of hubs such as dollar clearing or SWIFT becomes a tool of coercion. Mearsheimer notes interdependence peaked from 1890 to 1914, yet war came.",
    10, "Farrell & Newman; Frankel", "Weaponized Interdependence")
add("200-1d", "Tit-for-tat",
    "Which strategy won Axelrod's computer tournaments of the repeated Prisoner's Dilemma by cooperating on the first move and then copying whatever the other player did last?",
    "Tit-for-tat", ["Tit-for-tat", "Always defect", "Grim trigger", "Bandwagoning"],
    "Tit-for-tat is nice (it never defects first), retaliatory (it punishes defection at once), forgiving (it returns to cooperation), and clear. Axelrod's lesson: when players expect to meet again, reciprocity can sustain cooperation even under anarchy.")
add("200-2a", "Collective action problem",
    "Every state would gain if all cut carbon emissions, but each is tempted to let the others bear the cost, so too little gets done. What general problem is this?",
    "A collective action problem", ["Collective action problem", "Relative gains", "Security dilemma", "Zero-sum game"],
    "A collective action problem arises when a group shares an interest but individual incentives work against it, usually through free riding. Walt (Week 15) applies it to climate change through the Stag Hunt, where cooperating pays only if you trust the others to do the same, and argues small forums like the G-7 or G-20 beat all-inclusive summits.",
    15, "Walt", "Walt: Why Cooperation Is Hard")
add("200-2b", "Deterrence vs. compellence",
    "Schelling distinguished threats meant to stop an adversary from starting something from threats meant to make it do something, or undo what it has done. What is the second kind called?",
    "Compellence", ["Compellence", "Deterrence", "Brute force", "Containment"],
    "Deterrence protects the status quo: don't act, or else. Compellence demands a change and is usually harder, because the target must visibly back down, often by a deadline. Feaver and Lorber's coercive diplomacy (Week 10) is a form of compellence.",
    reading=std("Weeks 10 and 11"))
add("200-2c", "Liberalism (Neo-Liberalism)",
    "Which paradigm says genuine cooperation is possible under anarchy and, in its institutionalist form associated with Keohane, that institutions help by lowering transaction costs and uncertainty?",
    "Liberalism (neoliberal institutionalism)", ["Liberalism (neo-liberalism)", "Neo-realism", "Constructivism", "Offensive realism"],
    "Liberals stress non-state actors, welfare as well as power, and tools besides force. Neoliberal institutionalism accepts anarchy and self-interested states but argues institutions make commitments credible and share information. Not to be confused with economic “neoliberalism,” the free-market policy agenda.",
    9, "Keohane", "How Institutions Work, and the Objections")
add("200-2d", "Pacta sunt servanda",
    "What Latin principle, codified in Article 26 of the 1969 Vienna Convention on the Law of Treaties, holds that treaties in force must be kept in good faith?",
    "Pacta sunt servanda", ["Pacta sunt servanda", "Jus ad bellum", "Jus in bello", "Rebus sic stantibus"],
    "“Agreements must be kept” is the foundation of treaty law. With no world government to enforce it, compliance rests on reciprocity, reputation, and the costs of breaking commitments (Simmons, Week 9).",
    reading=std("Week 9"))
add("200-3a", "Collective security",
    "What arrangement, attempted by the League of Nations and the UN, commits all states to act together against any aggressor, whoever it is, rather than forming an alliance against one specific enemy?",
    "Collective security", ["Collective security", "Collective defense", "Balance of power", "Détente"],
    "Collective security is universal: all against any aggressor, even a member. Collective defense, as in NATO, is an alliance against an outside threat. The League failed in Manchuria and Ethiopia; traditionalists note the U.S. proposed collective security through the UN, and Stalin chose expansion.",
    11, "Nye, UGCC ch. 5", "Three Schools of Thought")
add("200-3b", "Extended deterrence",
    "When a state threatens retaliation to protect an ally rather than its own territory, as with the U.S. nuclear umbrella over Western Europe, what is this called?",
    "Extended deterrence", ["Extended deterrence", "Collective security", "Deterrence by denial", "Offshore balancing"],
    "Its weak point is credibility: would the U.S. really risk New York to defend Bonn? Doubts like these pushed France to build its own bomb, and fear that an ally will not retaliate is one of the reasons states go nuclear (Week 12).",
    11, "Nye, UGCC ch. 5", "Assessing Nuclear Deterrence")
add("200-3c", "National Interest",
    "What do realists call the goals a state pursues for the nation as a whole, which Morgenthau defined in terms of power and Gilpin says are set partly by elites and partly by cultural values?",
    "The national interest", ["National interest", "Balance of power", "Soft power", "Self-determination"],
    "Classical realists treat the national interest, defined as power, as the guide to policy. Gilpin (Week 6) takes nation-states pursuing what they define as their national interest as the main actors, and mercantilism makes maximizing it the goal of economic activity.",
    6, "Gilpin", "Adding Gilpin's Own Column")
add("200-3d", "Tragedy of the Commons",
    "What is Garrett Hardin's term for the way users of a shared resource that no one owns, such as ocean fisheries, each take more than is sustainable until the resource is ruined for all?",
    "The tragedy of the commons", ["Tragedy of the commons", "Moral hazard", "Coordination problem", "Security dilemma"],
    "Hardin (1968): each user gets the full benefit of taking more but bears only a share of the cost, so rational individual choices exhaust the commons. Remedies include property rights, regulation, and international regimes; climate change is often framed this way.")
add("200-4a", "Constructivism",
    "Which approach, summed up in Wendt's line that “anarchy is what states make of it,” holds that identities, norms, and interests are socially constructed rather than fixed?",
    "Constructivism", ["Constructivism", "Neo-realism", "Offensive realism", "Regime theory"],
    "Constructivists argue that ideas and shared norms shape what states want and how they see each other, so the same anarchy can be friendly or hostile. The course preview places constructivism on the liberal side of the tree; Simmons's socialization mechanism (Week 9) is the constructivist path.",
    3, "Preview of constructivism", "Preview: Constructivism")
add("200-4b", "First strike vs. second strike capability",
    "What is the ability to absorb a surprise nuclear attack and still retaliate with devastating force, the capability that makes mutual deterrence stable?",
    "Second-strike capability", ["Second-strike capability", "First-strike capability", "Preemptive strike", "Extended deterrence"],
    "A first-strike capability could destroy an enemy's nuclear forces before they launch; a second-strike capability survives such an attack (hidden submarines, hardened silos). Secure second strikes on both sides produce MAD. Waltz's convincing deterrent needs a force that can survive a first strike (Week 12).",
    reading=std("Week 12"))
add("200-4c", "Horizontal vs. vertical proliferation",
    "What is the spread of nuclear weapons to states that did not have them before called, as opposed to the growth of existing arsenals?",
    "Horizontal proliferation", ["Horizontal proliferation", "Vertical proliferation", "Extended deterrence", "Nuclear optimism"],
    "Horizontal proliferation means more states with the bomb, the Week 12 question that divides Waltz from the worriers. Vertical proliferation means existing nuclear states building bigger or better arsenals, as in the superpower arms race or China's buildup today.",
    reading=std("Week 12"))
add("200-4d", "Unitary rational",
    "Which assumption, common in realism, treats the state as a single decision-maker that weighs its options and picks the one that best serves its interests?",
    "The unitary rational actor", ["Unitary rational actor", "Groupthink", "Bureaucratic politics", "Motivated bias"],
    "Unitary: the state acts as one. Rational: it weighs costs and benefits to reach its goals. Johns's sociological perspective (Week 9) drops the first part, treating states as collectives of individuals with diverse preferences; bureaucratic politics and groupthink challenge both parts.",
    reading=std("Week 9"))

# ======================= 300 =======================
add("300-1a", "Asymmetric information",
    "When one side in a crisis knows its own resolve and strength better than its rival does, and has reason to bluff about them, what condition can lead to a war both would rather avoid?",
    "Asymmetric (private) information", ["Asymmetric information", "Commitment problem", "Security dilemma", "Moral hazard"],
    "Asymmetric information: one party knows something the other does not. Fearon's first mechanism for war is private information about resolve and capabilities plus an incentive to misrepresent it, so the sides cannot find the deal both prefer to fighting. His second is commitment problems.",
    5, "Fearon", "Fearon's Two Mechanisms")
add("300-1b", "Jus in bello vs. Jus ad bellum",
    "Classical just war theory has two parts: rules for when going to war is justified, and rules for how a war may be fought, such as sparing civilians and using proportionate force. What is the second part called?",
    "Jus in bello", ["Jus in bello", "Jus ad bellum", "Pacta sunt servanda", "Lawfare"],
    "Jus ad bellum (justice of war): just cause, legitimate authority, right intention, last resort. Jus in bello (justice in war): discriminate between combatants and civilians, and use proportionate means. Nuclear deterrence threatens what jus in bello forbids, the mass killing of civilians (Week 11).",
    11, "Nye, UGCC ch. 5", "Deterrence and Just War")
add("300-1c", "Realism vs. Neo-Realism",
    "Classical realists such as Morgenthau trace power politics to human nature. Which version of realism, founded by Waltz, traces it instead to the anarchic structure of the international system?",
    "Neo-realism (structural realism)", ["Neo-realism", "Classical realism", "Neo-liberalism", "Constructivism"],
    "Both see states competing for power and security. Classical realism roots the drive for power in human nature, the first image. Neo-realism says anarchy and the distribution of capabilities push states into self-help whoever leads them, the third image. Mearsheimer's offensive realism is a branch of neo-realism.",
    3, "Waltz (Week 1); realism tree", "Where We've Been: Realism & Liberalism")
add("300-1d", "Suicide terrorism",
    "Pape argues that this tactic follows a strategic logic: campaigns mostly aim to coerce democracies into withdrawing their forces from territory the attackers see as their homeland. What tactic is it?",
    "Suicide terrorism", ["Suicide terrorism", "Insurgency", "Lawfare", "Nonviolent resistance"],
    "Pape (Dying to Win, 2005) finds that suicide campaigns are mostly nationalist, aimed at democracies seen as vulnerable to coercion, over foreign occupation. Abrahms counters that terrorism rarely achieves its political goals (Week 14).",
    14, "Crenshaw (Pape, Abrahms)", "Purposes and Effectiveness")
add("300-2a", "Balance of power vs. Balance of threat",
    "Walt argues states ally against the power that seems most dangerous, judged by its aggregate power, nearness, offensive capability, and aggressive intentions, not simply against the strongest. What is his theory called?",
    "Balance of threat", ["Balance of threat", "Balance of power", "Bandwagoning", "Offense-defense balance"],
    "Balance of power: states balance against concentrations of capability. Balance of threat (Walt): they balance against threats, which is why Western Europe and Japan sided with the stronger United States against the nearer, more menacing Soviet Union. Critics call the theory circular.",
    5, "Walt (reading; in the deck only as a note)", "Walt: Alliances, Balancing and Bandwagoning")
add("300-2b", "Honey vs. vinegar in economic statecraft",
    "In Haass and O'Sullivan's title metaphor for economic statecraft, what does the “honey” stand for?",
    "Incentives and engagement (carrots)", ["Incentives offered to engage a target (carrots)", "Penalties such as sanctions (sticks)", "Cultural attraction (soft power)", "Threats of military force"],
    "Honey means incentives and conditional engagement; vinegar means sanctions and penalties. Haass and O'Sullivan ask when engagement makes sense, for example when the target's decision-making is concentrated, and advise backing incentives with credible penalties.",
    10, "Haass & O'Sullivan", "Haass and O'Sullivan: Honey and Vinegar")
add("300-2c", "Regime theory",
    "Which theory studies the sets of principles, norms, rules, and decision-making procedures around which states' expectations converge in an issue area, such as trade or nonproliferation, and how they make cooperation easier?",
    "Regime theory", ["Regime theory", "Hegemonic stability theory", "Constructivism", "Collective security"],
    "The definition is Krasner's. In Keohane's version, regimes such as the GATT/WTO or the nonproliferation regime reduce transaction costs, share information, and make commitments credible, so cooperation can outlast the hegemon that built it. Martin and Simmons (Week 7) shift the question from whether institutions matter to how.",
    reading=std("Weeks 7 and 9"))
add("300-2d", "Terrorism vs. insurgency vs. organized crime",
    "An armed movement fights a government's soldiers and police, often with guerrilla tactics, to take control of territory or of the state itself. What is this form of violence called?",
    "Insurgency", ["Insurgency", "Terrorism", "Organized crime", "Nonviolent resistance"],
    "Terrorism (Nye, Week 14): premeditated, politically motivated violence against noncombatant targets by subnational groups. Insurgency: armed rebellion for political control, mostly against state forces. Organized crime: violence for profit, not politics. Real groups often mix all three.",
    reading=std("Week 14"))
add("300-3a", "Bargaining model of war",
    "Because war is costly, there should always be a deal both sides prefer to fighting. Which model of war asks why states fail to reach that deal?",
    "The bargaining model of war", ["Bargaining model of war", "Power transition theory", "Security dilemma", "Democratic peace theory"],
    "Fearon's rationalist explanation treats war as a bargaining failure. The course's two mechanisms: private information with an incentive to misrepresent it, and commitment problems (states cannot credibly promise to keep a deal, for example as power shifts). Fearon also discusses issue indivisibility.",
    5, "Fearon", "Fearon: Rationalist Explanations for War")
add("300-3b", "Nonviolent Resistance",
    "Chenoweth studies coordinated mass movements that use tactics such as strikes, boycotts, and protests, chosen with an instrumental logic because they work. What is this form of contention called?",
    "Nonviolent resistance", ["Nonviolent resistance", "Insurgency", "Terrorism", "Lawfare"],
    "Nonviolent resistance both responds to repression and provokes it. Chenoweth: repression is less effective against highly organized nonviolent dissent, and security forces' cooperation is critical to it. Her work with Stephan found nonviolent campaigns succeeded about twice as often as violent ones.",
    14, "Chenoweth", "Repression and Nonviolent Resistance")
add("300-3c", "Relative vs. absolute gains",
    "A trade deal would make both countries richer but would make a rival richer faster. Which concern leads a state to reject it anyway?",
    "Relative gains", ["Relative gains", "Absolute gains", "Comparative advantage", "Free riding"],
    "Absolute gains ask “am I better off than before?” Relative gains ask “am I better off than you?” Gilpin: economics is about absolute gains, politics about relative gains. Realists such as Mearsheimer argue relative-gains worries make cooperation hard under anarchy.",
    6, "Gilpin", "The Major Difference, in One Line")
add("300-3d", "Smart sanctions vs. “traditional” sanctions",
    "Which kind of sanctions put more direct pressure on elites, with less collateral damage, and are easier to sustain, but lose bite over time as targets learn to evade them?",
    "Smart (targeted, elite) sanctions", ["Smart (targeted) sanctions", "Comprehensive (traditional) sanctions", "Positive sanctions", "Export controls"],
    "Smart or targeted sanctions hit the leadership and the supporters who keep it in power (travel bans, asset freezes). Traditional or comprehensive sanctions cut trade with the whole country, so they are hard to sustain and raise ethical concerns. Emerging consensus: targeted work better against autocracies, comprehensive against democracies.",
    10, "Feaver & Lorber", "Figure 1: Pros and Cons of Sanctions")
add("300-4a", "Fungibility of power/force",
    "Like money, which can buy almost anything, Art says military power can be turned to many purposes beyond war, through spillover effects and issue linkage. What property of force is this?",
    "Fungibility", ["Fungibility", "Soft power", "Interdependence", "Credibility"],
    "Fungibility is the ability to use force for a wide variety of tasks, military and nonmilitary. Art says military power still matters because it is fungible; Nye counters that power is diffusing and shifting away from its emphasis on military force.",
    3, "Art", "How Does Force Achieve Fungibility?")
add("300-4b", "Offensive Realism",
    "Which theory holds that anarchy and uncertainty about intentions drive great powers to maximize their relative power, so that no state is satisfied until it is the hegemon?",
    "Offensive realism", ["Offensive realism", "Defensive realism", "Neo-liberalism", "Hegemonic stability theory"],
    "Mearsheimer: great powers have some offensive capability and can never be sure of others' intentions, so the surest route to survival is to be the strongest; states are not status quo powers until they dominate the system. Defensive realists reply that grabbing too much power provokes balancing.",
    2, "Mearsheimer", "Mearsheimer: Offensive Realism")
add("300-4c", "Preemptive vs. Preventive strike",
    "Striking a rival now, before it grows strong enough to threaten you later, rather than because it is about to attack: what kind of strike is this?",
    "A preventive strike", ["Preventive strike", "Preemptive strike", "Compellence", "Second strike"],
    "Preemptive: strike first because an enemy attack is imminent, which international law tolerates as self-defense. Preventive: strike to stop a future threat, such as a nuclear program, which it does not. By the course's definitions Iraq 2003 was preventive, though the 2002 National Security Strategy called it pre-emption.",
    12, "Waltz", "Preventive vs. Pre-emptive War")
add("300-4d", "Shadow of the future",
    "What is Axelrod's term for the way the expectation of future dealings encourages cooperation now, because a player who cheats today can be punished tomorrow?",
    "The shadow of the future", ["Shadow of the future", "Tit-for-tat", "Relative gains", "Security dilemma"],
    "The longer and more valued the future relationship, the more cooperation pays in a repeated Prisoner's Dilemma; institutions lengthen the shadow by repeating and linking interactions. Not the same as Waltz's “shadow of violence” under anarchy (Week 1).")

# ======================= 400 =======================
add("400-1a", "Autarky",
    "What is the term for a policy of economic self-sufficiency, cutting trade so a state need not depend on others, as Nazi Germany and imperial Japan sought in the 1930s?",
    "Autarky", ["Autarky", "Interdependence", "Mercantilism", "Free trade"],
    "Autarky avoids the vulnerability that comes with interdependence but gives up the gains from trade; North Korea comes close today. The drive for self-sufficiency in raw materials helped push Germany and Japan toward conquest.")
add("400-1b", "Boomerang pattern (transnational activist networks)",
    "Human rights groups under Argentina's military junta, shut out at home, took their case to foreign NGOs and governments, which then pressured the junta. Which pattern does this illustrate?",
    "The boomerang pattern", ["Boomerang pattern", "Bandwagoning", "Nonviolent resistance", "Democratic deficit"],
    "Keck and Sikkink: when domestic channels are blocked, activists go around their own government, reaching international allies who push back on the home state (domestic, then international, then domestic again). Transnational advocacy networks work through information, symbolic, leverage, and accountability politics.",
    2, "Keck & Sikkink", "The Boomerang Pattern")
add("400-1c", "Hegemonic Stability Theory",
    "Kindleberger blamed the depth of the Great Depression on the lack of a leader willing to stabilize the world economy. Which theory holds that an open, stable world economy needs a single dominant power to set and enforce its rules?",
    "Hegemonic stability theory", ["Hegemonic stability theory", "Power transition theory", "Regime theory", "Offensive realism"],
    "A hegemon such as Britain in the 19th century or the U.S. after 1945 supplies public goods: open markets, a stable currency, a lender of last resort. Gilpin (Week 6) holds that integration is sustained more by a dominant political power than by cooperation. Regime theory asks whether cooperation can survive the hegemon's decline.",
    6, "Gilpin", "Adding Gilpin's Own Column")
add("400-1d", "Sensitivity vs. vulnerability",
    "Keohane and Nye distinguish how quickly and how badly a country is hurt by a change abroad, before it can adjust its policies, from the costs it still bears after adjusting. What is the first called?",
    "Sensitivity", ["Sensitivity", "Vulnerability", "Fungibility", "Moral hazard"],
    "Sensitivity: how fast and how hard the pain lands under existing policies. Vulnerability: the costs that remain after a country changes its policies, so it depends on its alternatives. Careful: the Week 10 note ties vulnerability to the target's options; in Keohane and Nye, more options mean less vulnerability.",
    10, "Feaver & Lorber (note); Keohane & Nye", "Three Determinants of Successful Coercion")
add("400-2a", "Coordination problems",
    "Johns lists four challenges to cooperation. Which one arises when states all gain from agreeing on a common rule, such as shared aviation standards, but must settle on one of several acceptable options?",
    "A coordination problem", ["Coordination problem", "Collaboration problem", "Commitment problem", "Screening problem"],
    "In a coordination problem no one wants to cheat once a rule is chosen; the hard part is picking one, especially when states prefer different options. In a collaboration problem (a Prisoner's Dilemma) each side is tempted to defect. Johns's four: coordination, collaboration, commitment, and screening.",
    9, "Johns", "Four Challenges to Cooperation")
add("400-2b", "Credibility, capability, communication",
    "Deterrence is often said to rest on three Cs. A state may have the means to retaliate and a believable will to do so. What third C must it get right so the adversary understands the threat?",
    "Communication", ["Communication", "Compellence", "Containment", "Collective security"],
    "Capability: the means to carry out the threat. Credibility: the adversary believes you will. Communication: the threat is clearly conveyed and understood. Fail on any one and deterrence can fail. Credibility is hardest when protecting allies (extended deterrence).",
    11, "Nye, UGCC ch. 5; Waltz (Week 12)", "Assessing Nuclear Deterrence; Waltz's Bottom Line")
add("400-2c", "Moral hazard",
    "When protection against a risk encourages the protected party to take more risks, as when a small ally provokes its rival because it counts on a great power to rescue it, what problem is this?",
    "Moral hazard", ["Moral hazard", "Free-rider problem", "Bandwagoning", "Security dilemma"],
    "The term comes from insurance: the insured grow careless because someone else bears the cost. In IR it shows up in alliances (emboldened allies), IMF bailouts (reckless lending), and humanitarian intervention, which Kuperman argues can encourage rebels to provoke atrocities.")
add("400-2d", "Traditionalist vs. revisionist interpretations of the origins of the Cold War",
    "Which school of Cold War history blames American, not Soviet, expansionism, noting that the USSR was much weaker than the U.S. after World War II?",
    "The revisionists", ["Revisionists", "Traditionalists", "Post-revisionists", "Neo-realists"],
    "Traditionalists blame Stalin and Soviet expansion; the U.S. had offered collective security through the UN. Revisionists blame the U.S. and Truman's harder line. Post-revisionists blame no one: the bipolar structure made conflict all but inevitable. Soviet archives opened after 1991 revived the traditionalist case (Gaddis).",
    11, "Nye, UGCC ch. 5", "Three Schools of Thought")
add("400-3a", "De jure vs. De facto sovereignty",
    "A rebel government controls a region, collects taxes, and runs courts there, but no other state recognizes it. What kind of sovereignty does it have?",
    "De facto sovereignty (not de jure)", ["De facto sovereignty", "De jure sovereignty", "External sovereignty", "Popular sovereignty"],
    "De jure sovereignty is authority in law, recognized by other states; de facto sovereignty is control in fact. They can split either way: recognized governments that control little of their territory, and unrecognized ones that control a lot. Krasner (Week 2) notes recognition is often granted to governments that lack real control.",
    reading=std("Week 2"))
add("400-3b", "Democratic Deficit",
    "Keohane suggests answering it by invigorating transnational society, bringing networks of individuals and NGOs into institutional decision-making. What problem is this meant to fix?",
    "The democratic deficit", ["Democratic deficit", "Boomerang pattern", "Screening problem", "Collective action problem"],
    "The democratic deficit: international organizations are run by technocrats, not elected officials, so citizens have little say over rules that bind them. The reply: IOs answer to governments, which answer to their people. The term is also widely applied to the European Union.",
    9, "Keohane", "The Democratic Deficit")
add("400-3c", "Offense-Defense Balance",
    "What variable, shaped mainly by technology and geography, captures whether it is easier to take territory or to hold it, and so how dangerous the security dilemma is?",
    "The offense-defense balance", ["Offense-defense balance", "Balance of threat", "Balance of power", "Fungibility"],
    "When offense has the advantage, striking first pays, arms races spiral, and the security dilemma is severe; when defense has it, states can be secure without threatening others. Jervis stresses that the perceived balance drives behavior: before World War I leaders believed in the offense, but the defense had the advantage.",
    5, "Jervis", "What Does “Advantage” Actually Mean?")
add("400-3d", "Nuclear pessimism vs. optimism",
    "Waltz argues that the spread of nuclear weapons may be better than feared, because they induce caution, especially in weak states. Which side of the proliferation debate does this represent?",
    "Nuclear optimism", ["Nuclear optimism", "Nuclear pessimism", "Horizontal proliferation", "Extended deterrence"],
    "Optimists (Waltz): nuclear weapons made great-power war too dangerous to fight, and new nuclear states will be deterred too. Pessimists (Sagan, in his debate with Waltz): military organizations, accidents, preventive strikes on new programs, and weak command and control make more nuclear states more dangerous.",
    12, "Waltz", "Waltz's Replies")
add("400-4a", "Deterrence by punishment vs. deterrence by denial",
    "Rather than threatening to retaliate, a state fortifies its border and deploys strong air defenses so that any attack would simply fail. What kind of deterrence is this?",
    "Deterrence by denial", ["Deterrence by denial", "Deterrence by punishment", "Compellence", "Extended deterrence"],
    "Deterrence by punishment threatens unacceptable costs after an attack, as with nuclear retaliation. Deterrence by denial convinces the attacker it cannot reach its goal. A related course distinction (Week 11): deterrence prevents an attack by threatening punishment, while defense limits the damage if an attack comes.",
    reading=std("Week 11"))
add("400-4b", "Power Transition Theory",
    "Organski argued that war is most likely when a rising, dissatisfied challenger approaches parity with the dominant state. Which theory is this?",
    "Power transition theory", ["Power transition theory", "Hegemonic stability theory", "Balance of threat", "Offensive realism"],
    "Power transition theory (Organski, 1958) sees a hierarchical order in which danger peaks as a dissatisfied rising power nears the leader's strength; it frames much of the worry about China and the U.S. Compare Fearon's prevention logic (Week 5): states cannot trust a bargain as power shifts.",
    reading=std("Weeks 5 and 6"))
add("400-4c", "Selection bias/effects for sanctions",
    "If a target expects a sanctions threat to hurt enough, it gives in before sanctions are ever imposed, so the sanctions we observe are mostly the hard cases. What is this problem called?",
    "A selection effect (selection bias)", ["Selection effect", "Moral hazard", "Free-rider problem", "Motivated bias"],
    "Feaver and Lorber: the only sanctions we see applied are cases where the threat did not work, so studies that count only applied sanctions may understate how well sanctions work. The same logic: the only wars we see are those where deterrence failed, and states join the treaties they already intend to keep.",
    10, "Feaver & Lorber", "The Selection Effect")
add("400-4d", "Sovereignty (Internal vs. External)",
    "A government's supreme authority over the people and territory inside its borders is one face of sovereignty. What is the other face: independence from outside control and recognition as an equal by other states?",
    "External sovereignty", ["External sovereignty", "Internal sovereignty", "De facto sovereignty", "Self-determination"],
    "Internal sovereignty: supreme authority at home. External sovereignty: freedom from outside authority and recognition by other states, the basis of non-interference. The course asks where the right to govern comes from: coercive authority, democratic legitimacy, or external recognition (Week 2).",
    2, "Nye & Welch", "States Have Two Core Characteristics")

# ======================= 500 =======================
add("500-1a", "Customary law vs. positive law",
    "Diplomatic immunity bound states for centuries before any treaty wrote it down, because states consistently practiced it and accepted it as legally required. What kind of international law is this?",
    "Customary law", ["Customary law", "Treaty law", "Natural law", "Soft law"],
    "Customary law: unwritten rules from general state practice accepted as law (opinio juris), which can bind states that never signed anything. Positive law here means law deliberately enacted and written down, chiefly treaties; legal theorists also count custom as positive law, since both rest on state consent. Diplomatic immunity was codified globally only in 1961.")
add("500-1b", "Fundamental Attribution Error",
    "Leaders tend to explain a rival's hostile actions by its aggressive nature but their own similar actions by the pressures of the situation. What psychological bias is this?",
    "The fundamental attribution error", ["Fundamental attribution error", "Motivated bias", "Groupthink", "Bandwagoning"],
    "Lee Ross's term: we overrate character and underrate circumstances when explaining other people's behavior, while the related actor-observer bias lets us excuse our own by circumstances. In IR it feeds the security dilemma: each side reads the other's defensive moves as proof of hostile intent while seeing its own as forced.")
add("500-1c", "Offshore balancing vs. ‘On-shore’ balancing",
    "Mearsheimer and Walt want most U.S. forces brought home from Europe and the Persian Gulf, to return only if a rival threatens to dominate Europe, Northeast Asia, or the Gulf and local states cannot stop it. What grand strategy is this?",
    "Offshore balancing", ["Offshore balancing", "On-shore balancing (deep engagement)", "Bandwagoning", "Containment"],
    "Offshore balancing: stay over the horizon, let local powers check rising rivals, and step in only if they fail, saving costs and avoiding entanglement. On-shore balancing (deep engagement, forward presence): keep troops and bases in key regions to deter rivals and reassure allies, as the U.S. has since 1945.")
add("500-1d", "Structure vs. process",
    "Nye and Welch describe an international system by two features: how power is distributed among its units, and the regular patterns of interaction among them. What are these two features called?",
    "Structure and process", ["Structure and process", "Anarchy and hierarchy", "Sensitivity and vulnerability", "Capability and credibility"],
    "Structure: the distribution of power (unipolar, bipolar, multipolar). Process: how the units interact, which can change while the structure stays the same, as when shared norms moderated the 19th-century balance of power. Gilpin (Week 6) reports Keohane and Nye's shorthand: politics is structure, economics is process.",
    reading=std("Week 6"))
add("500-2a", "Natural vs. positive law",
    "Grotius and earlier theorists held that some rules bind all states because they follow from reason, morality, or divine will, whether or not states have agreed to them. What is this tradition called?",
    "Natural law", ["Natural law", "Positive law", "Customary law", "Treaty law"],
    "Natural law: universal principles found by reason, binding regardless of consent. Positive law: law made by human authority, which in international law means what states have consented to through treaties and custom; positivism dominates today. Not the Athenians' “law of nature” in the Melian Dialogue (Week 8), a might-makes-right claim.")
add("500-2b", "Motivated Bias",
    "Jervis, Lebow, and Stein distinguish errors that come from mental shortcuts from distortions driven by a leader's emotional needs and political interests, such as wishful thinking about a failing policy. What are the second kind called?",
    "Motivated biases", ["Motivated bias", "Fundamental attribution error", "Groupthink", "Selection bias"],
    "Unmotivated (cognitive) biases come from how the mind simplifies information; motivated biases come from what we need or want to believe. A leader committed to a risky policy may discount every warning that it will fail, as Lebow argues happened in several crises that ended in war.")
add("500-2c", "Paradox of Power",
    "What name is given to the puzzle that great material strength often fails to deliver the outcomes a state wants, as when the strongest state since Rome finds it cannot get its way by acting alone?",
    "The paradox of (American) power", ["Paradox of power", "Fungibility of force", "Hegemonic stability", "Security dilemma"],
    "Power resources do not automatically turn into influence. Nye's The Paradox of American Power (2002) applies this to the U.S.: unmatched, yet unable to solve terrorism, financial crises, or climate change alone. In Cuba 1962 a 17-to-1 nuclear edge did not decide the crisis (Week 11). The phrase has other uses too, so check your lecture notes.",
    reading="Final exam ID list; one common reading (Nye), not confirmed in the course decks")
add("500-2d", "Core vs. periphery",
    "In Wallerstein's world-systems theory, what is the zone of poor states that export raw materials and cheap labor to the wealthy industrial core?",
    "The periphery", ["The periphery", "The semi-periphery", "The hegemon", "The Global North"],
    "Core: industrialized, capital-rich states that capture most of the gains. Periphery: poorer states locked into supplying raw materials and cheap labor. The semi-periphery sits in between. Dependency and world-systems theorists, in the Marxist tradition Gilpin describes (Week 6), argue the world economy itself reproduces this inequality.")
add("500-3a", "Treaty law vs. customary law",
    "Which source of international law consists of written agreements that bind only the states that consent to them, usually through ratification?",
    "Treaty law", ["Treaty law", "Customary law", "Natural law", "Soft law"],
    "Treaty (conventional) law is explicit, written, and binds only the parties. Customary law is unwritten, grows from state practice accepted as law, and binds broadly. A rule can be both: much of the law of the sea and of diplomacy began as custom and was later written into treaties. Johns (Week 9): states make law by consenting to rules.",
    reading=std("Week 9"))
add("500-3b", "Harmony of interests vs. cooperation",
    "Keohane contrasts cooperation, in which states adjust their policies to one another, with a situation in which each state's self-interested policies automatically help the others reach their goals. What is that situation called?",
    "Harmony (of interests)", ["Harmony of interests", "Cooperation", "Discord", "Interdependence"],
    "Harmony needs no politics. Cooperation is needed precisely because interests partly conflict, and discord is what happens when no one adjusts. E.H. Carr (The Twenty Years' Crisis, ch. 4) attacked the liberal belief in a natural harmony of interests as a cover for the interests of the satisfied powers.",
    reading=std("Week 6"))
add("500-3c", "Society-Law Conundrum",
    "Rules work best where a close community accepts them and a government enforces them. Between states the community is thin and no one enforces, yet those same rules are supposed to help build the community. What puzzle is this?",
    "The society-law conundrum", ["Society-law conundrum", "Organized hypocrisy", "Democratic deficit", "Paradox of power"],
    "“Where there is society, there is law” (ubi societas, ibi ius): law grows out of a community that accepts it. Internationally the community is thin, so skeptics doubt international law is real law, while others argue that law and international society grow together (compare Week 8). This is the game's best reading; check your lecture notes.",
    reading="Final exam ID list; best reading, not confirmed in the course decks")
add("500-3d", "Push vs. pull theories of imperialism",
    "Theories that explain empire by pressures inside the imperial country, such as Hobson's and Lenin's claim that surplus capital needed outlets abroad, are what kind of theory of imperialism?",
    "Push theories", ["Push theories", "Pull theories", "Power transition theories", "Hegemonic stability theories"],
    "Push (metropolitan) theories: forces at home drive expansion, such as the search for markets and investment, nationalism, or prestige. Pull (peripheral) theories: conditions in the colonized regions draw empires in, such as local crises, collaborators, and power vacuums, as Robinson and Gallagher argued for Africa.")
add("500-4a", "Lawfare",
    "What term, popularized by retired U.S. Air Force general Charles Dunlap, means using or misusing law as a substitute for military means to reach an operational goal?",
    "Lawfare", ["Lawfare", "Jus ad bellum", "Pacta sunt servanda", "Soft power"],
    "Lawfare can be used by the weak, for example by placing fighters among civilians so that any strike looks like a war crime, or by states, as in China's doctrine of “legal warfare.” Critics say the label is also used to dismiss legitimate legal challenges.")
add("500-4b", "Nation-state as billiard ball",
    "Which realist image pictures states as hard, closed, alike units that interact only by colliding, so that what happens inside them does not matter?",
    "The nation-state as billiard ball", ["Billiard ball model", "Boomerang pattern", "Domino theory", "Three images"],
    "The billiard ball model (often credited to Arnold Wolfers) treats states as unitary actors whose internal politics are irrelevant; only power and position matter. Liberals and constructivists open the ball up: Johns's sociological perspective (Week 9) sees states as collectives of individuals with diverse preferences.",
    reading=std("Week 9"))
add("500-4c", "Skeptics vs. state moralists vs. cosmopolitans",
    "In Nye's three views of morality in international relations, which camp sees a society of states with imperfect rules, whose core rule is sovereignty?",
    "State moralists", ["State moralists", "Skeptics", "Cosmopolitans", "Constructivists"],
    "Skeptics (realism): moral categories have no meaning in IR because there is no community or order. State moralists (realism and liberalism): a society of states governed by rules, chiefly sovereignty. Cosmopolitans (liberalism): a society of individuals with universal human rights and concern for distributive justice.",
    8, "Nye", "State Moralists")

if __name__ == "__main__":
    json.dump(I, open(sys.argv[1], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(len(I), "items")

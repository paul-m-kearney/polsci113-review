# POLSCI 113 Final-Exam ID Terms: Map to Course Materials (Fall 2026)

Prepared 2026-12-02. Purpose: show where each ID term appears in the discussion-section materials and quote the course's own wording. This is a locator, not an answer key: no definitions below come from memory except where a caution is explicitly labeled "outside the course materials."

## Conventions

- **Build scripts** are in `/Volumes/MicroSD/Duke/TA Folder/`. Citations look like `build_week5_deck.py:255-266` (1-based line numbers, as read). Slide text = `title`, `kicker`, `items`, `headline`, `sub`, and table cells. Speaker notes = `"note"` strings.
- **Outlines** are the plain-text extractions in `/private/tmp/claude-501/-Volumes-MicroSD-FeaverBot/d6190fc3-f349-41a1-9e3a-711f694fd6e6/scratchpad/outlines/`. Citations look like `Week 5 Outline Draft.txt:120`.
- **Image slides.** Four slides display PNG tables/diagrams from `assets/` instead of text. I read those images and transcribe their text as "[slide image]": `week3_realism_liberalism_tree.png` (Week 3 slide at `build_week3_deck.py:160-167`), `week5_jervis_four_worlds.png` (`build_week5_deck.py:114-122`), `week6_gilpin_three_conceptions.png` (`build_week6_deck.py:84-91`), `week6_gilpin_own_column.png` (`build_week6_deck.py:119-127`).
- **Quote fidelity.** Quotes are verbatim except: markdown bold/italic markers (`**`, `*`) and `>` sub-bullet markers are removed; Python string pieces split across lines are joined; `\n` in a title is rendered as a space; HTML entities in the outlines (`&amp;`, `&gt;`) are rendered as `&`, `>`. Source em dashes, curly quotes, and typos are kept. Slash `/` separates consecutive slide bullets.
- **Labels.** [slide] = on-screen text; [note] = speaker note; [outline] = weekly outline; [outline, superseded draft] = `Week 6 Discussion Outline CLH eds.txt`, which the Week 6 build script says was replaced: "Source: 'Week 6 Discussion Outline.docx' (1 Oct revision, supersedes the 'CLH eds' draft)" (`build_week6_deck.py:3-4`). Content found only there never reached a slide.
- **Gaps in the source set.** There is no Week 4 (constructivism: Wendt, Sjoberg) or Week 13 build script or outline in the folder, so anything covered only in those weeks or only in lecture cannot be checked here.
- **Term count.** The instructor's list as supplied contains **79** terms, not 80 (checked by splitting on semicolons). Numbering below runs 1-79.
- **Overall coverage rule for multi-part terms ("X vs. Y").** STRONG only if every named side is explained on a slide; PARTIAL if at least one side has some coverage; NONE if nothing. Split levels are reported inside each entry and in the final table.

---

### 1. Anarchy
Coverage: STRONG
Where:
- Week 1, Waltz, "The System Has Three Big Features" (`build_week1_deck.py:170-180`)
- Week 1, Waltz, "So What Does Anarchy Imply?" (`build_week1_deck.py:183-190`); exit ticket (`:236`); closing big idea (`:242`)
- Week 3, Art, "Two Reasons Military Power Still Matters" (`build_week3_deck.py:59-60`)
- Week 11, Nye ch. 5, "What Changed, and What Didn't" (`build_week11_deck.py:231-235`)
- Week 9, Keohane, objections to institutions (`build_week9_deck.py:182`); Week 2, Mearsheimer cooperation note (`build_week2_deck.py:176-177`); Week 8, skeptics' problems (`build_week8_deck.py:101`); Week 5, Fearon strategic territory (`build_week5_deck.py:263`)
- Outline: `Week 1 Discussion Outline.txt:22-23, 29`
Course framing:
- [slide] "Anarchy. Not total chaos! Just: no global police force." / "Contrast with hierarchy — where someone is in charge (like inside a state)." (W1:172-173)
- [slide] "States exist under a permanent shadow of violence." ... "This is what Waltz calls a self-help system." (W1:184, 187)
- [note] "Push on 'anarchy = chaos?' — it doesn't; it just means no overarching authority. Hierarchy vs. anarchy is the key contrast." (W1:178-180)
- [slide] "World politics stayed anarchic: sovereign states, with no world government above them." (W11:233)
Corrections/cautions: The course insists anarchy does not mean chaos. "Anarchy makes politics zero-sum" (W9:182) is presented as a realist objection, not as the course's definition. W1's "shadow of violence" is not the "shadow of the future" (#64).

### 2. Asymmetric information
Coverage: STRONG (under the course's wording "private information"; the phrase "asymmetric information" never appears)
Where:
- Week 5, Fearon, "Fearon's Two Mechanisms" (`build_week5_deck.py:255-266`)
- Week 2, Mearsheimer, "Sources of Uncertainty & Miscalculation" (`build_week2_deck.py:154-160`)
- Week 9, Johns, "Four Challenges to Cooperation" note on screening (`build_week9_deck.py:82-85`)
- Outline: `Week 5 Outline Draft.txt:120-123`
Course framing:
- [slide] "1. Private information plus the incentive to misrepresent it." / "States hold private information about resolve and capabilities, and have every incentive to bluff about both." (W5:257-259)
- [slide] "Imperfect information — you don't know what others actually intend or possess" (W2:156)
- [note] "screening, telling reliable partners from unreliable ones when information is hidden." (W9:84-85)
Corrections/cautions: The anchor is Fearon's private information plus the incentive to misrepresent. Week 2's "imperfect information" is listed as one of three sources of miscalculation (with "Fog of war" and "Resolve of others") and carries no misrepresentation incentive; do not treat the two labels as interchangeable.

### 3. Autarky
Coverage: NONE
NONE: not found under any wording (searched autarky, self-sufficiency, closed economy, protectionism).
Nearest material: protectionism appears only in passing (`build_week6_deck.py:148`, `build_week9_deck.py:128`); Frankel's case for trade (`build_week7_deck.py:73-104`).

### 4. Balance of power vs. Balance of threat
Coverage: PARTIAL (balance of power: PARTIAL, used on slides but never defined; balance of threat: PARTIAL, speaker note only)
Where:
- Balance of power: Week 1, Nye, "Realism" (`build_week1_deck.py:207`); Week 2, Mearsheimer, "Calculated Aggression" (`build_week2_deck.py:150`) and "When Do States Pursue Non-Security Goals?" (`:164-165`); Week 6, Gilpin, mercantilist theory of change (`build_week6_deck.py:100-101`, and Table 1 image cell "Shifts in the distribution of power"); Week 8, skeptics' problems (`build_week8_deck.py:102-103`); Week 11, post-revisionists row (`build_week11_deck.py:84`)
- Balance of threat: Week 5, Walt intro note (`build_week5_deck.py:168-171`); threat language on Walt slides (`:186`, `:193`, `:209`)
- Outlines: `Week 5 Outline Draft.txt:70-71`; `Week 1 Discussion Outline.txt:39`; `Week 2 Session Outline.txt:51, 57`
Course framing:
- [slide] "Even cooperation still reflects the underlying balance of power." (W1:207)
- [slide] "what's the current balance of power, and how will other states react to this move?" (W2:150)
- [note] "the critique that 'balance of threat' is tautological or circular reasoning relative to balance of power. Both are fair, let them surface." (W5:169-171)
- [slide] "What is the rationale? States balance to protect themselves from stronger states or alliances." (W5:175)
- [slide] "If balancing dominates: “threatening states will provoke others to align against them.”" (W5:193)
Corrections/cautions: Neither theory is defined, and the components of "threat" are never listed. "Balance of threat" appears only in a note anticipating a student critique; the outline line is a fragment: "Balance of threat, tautology logic is circular; balance of power bandwagoning" (`Week 5 Outline Draft.txt:71`). The Walt balancing slide uses power language ("stronger states"), while the bandwagoning and implications slides use threat language; a question that turns on Walt's threat-versus-power distinction goes beyond the slides.

### 5. Balancing vs. Bandwagoning
Coverage: STRONG (both sides)
Where:
- Week 5, Walt: key terms (`build_week5_deck.py:52-53`); "Walt: Alliances, Balancing and Bandwagoning" (`:164-171`); "Balancing" (`:173-181`); "Bandwagoning" (`:183-189`); "What Does Each World Look Like?" (`:191-201`); "When Do States Balance vs. Bandwagon?" (`:203-214`)
- Outline: `Week 5 Outline Draft.txt:67-91`
Course framing:
- [slide] "States tend to align with the most threatening power." / "Note the contrast: balancing runs against strength, bandwagoning runs toward it." (W5:186-187)
- [slide] "Overall, balancing should be more common." (W5:205)
- [slide] "Weak states are more likely to bandwagon: they “add little to the strength of a defensive coalition but incur the wrath of the more threatening states nonetheless.”" (W5:207-208)
- [note] "The same behavior (looking strong and threatening) is punished in one world and rewarded in the other, which is why getting the diagnosis right matters so much for policy." (W5:199-201)
Corrections/cautions: The note flags the second balancing rationale as "the one students usually miss": "balancing is not only about survival, it is also about your bargaining position inside the coalition you join" (W5:180-181). Slide also says "the optimal policy for a weak state that does balance is to free ride" (W5:212). Strong states "are more likely to be pivotal to the balance, so more likely to balance" (W5:210).

### 6. Bargaining model of war
Coverage: STRONG (as Fearon's "Rationalist Explanations for War"; the phrase "bargaining model" is not used)
Where:
- Week 5, Fearon: "Fearon: Rationalist Explanations for War" (`build_week5_deck.py:247-253`); "Fearon's Two Mechanisms" (`:255-266`); big idea (`:313-315`)
- Week 9, Keohane objections (`build_week9_deck.py:183`, note `:184-185`); Week 14, commitment-problem note on Afghanistan (`build_week14_deck.py:218-220`) and Walter note (`:287-288`)
- Outline: `Week 5 Outline Draft.txt:117-127`
Course framing:
- [slide] "The puzzle: war is costly. Both sides know it." / "So why can't states negotiate a deal before the war and split the difference, avoiding the costs?" (W5:249-250)
- [note] "War being terrible is not an explanation for war, it is what makes war puzzling. There should always be a bargain both sides prefer to fighting." (W5:251-253)
- [slide] "2. Commitment problems. States cannot credibly commit to uphold a deal." (W5:260)
- [note] "offensive advantage IS a commitment problem." (W5:266)
Corrections/cautions: The course teaches exactly two mechanisms (private information with incentive to misrepresent; commitment problems), with three commitment sub-types (preemption, prevention, strategic territory) marked optional: "Only go into the three sub-types of commitment problem if students ask or time allows" (W5:264). Outside the course materials: Fearon's article also discusses issue indivisibility, which no slide mentions.

### 7. Bipolarity vs. unipolarity vs. multipolarity
Coverage: STRONG (all three defined on one slide)
Where:
- Week 2, Nye & Welch, "IR System Power Configurations" (`build_week2_deck.py:67-73`); hegemon (`:140`)
- Week 11, "Three Schools of Thought" (`build_week11_deck.py:84`); "The Balance of Terror" (`:256-266`)
- Week 12, Mearsheimer, "Mearsheimer: Back to the Future" (`build_week12_deck.py:246-249`)
- Week 15, Economy, "The Pitch" (`build_week15_deck.py:162-164`)
- Outline: `Week 2 Session Outline.txt:15-18`; `Week 11 Reading Notes.txt:61-62`; `Week 12 Outline.txt:74`
Course framing:
- [slide] "Unipolar — one dominant power" / "Bipolar — two dominant powers" / "Multipolar — three or more dominant powers" (W2:69-71)
- [slide] "Waltz: bipolarity can be stable because it simplifies communications and calculations." (W11:259)
- [slide] "The Long Peace rested on bipolarity, rough military equality between the two superpowers, and nuclear weapons." / "If the Cold War ends, Europe returns to multipolarity, and major crises and war become more likely." (W12:246-249)
- [slide] "Multipolarity and absolute sovereignty: China casts the U.S. as interfering in other countries' internal affairs." (W15:162-163)
Corrections/cautions: Unipolarity appears only in the W2 definition and the note's prompt "what polarity are we in today?" (W2:72). Mearsheimer's "Hegemon — the only great power in the system" (W2:140) overlaps with unipolarity. The W11 note says the bomb and bipolarity arrived together, "so the Cold War offers no case of one without the other" (W11:262-263).

### 8. Boomerang pattern (transnational activist networks)
Coverage: STRONG
Where:
- Week 2, Keck & Sikkink: "Keck & Sikkink — Transnational Advocacy Networks" (`build_week2_deck.py:93-98`); "The Boomerang Pattern" (`:112-119`); exit ticket (`:201-204`)
- Outline: `Week 2 Session Outline.txt:26-37`
Course framing:
- [slide] "Targets of change are domestic — but domestic channels are blocked." / "So activists go broader: engage external allies…" / "…who then create pressure back at home." / "Domestic → international → back to domestic." (W2:114-117)
- [note] "Draw the boomerang shape on the board if useful: domestic actors -> international allies -> pressure back on the home state." (W2:118-119)
- [slide] "Forms of organization characterized by voluntary, reciprocal, and horizontal patterns of communication and exchange." (W2:96-97)
Corrections/cautions: The four kinds of network politics (information, symbolic, leverage, accountability; W2:121-128) are a separate list, not stages of the boomerang. "Horizontal" here is unrelated to horizontal proliferation (#32).

### 9. Collective action problem
Coverage: PARTIAL (named only in a question; illustrated through Walt's Stag Hunt)
Where:
- Week 15, Walt: "A Realist Guide to Climate Change" (`build_week15_deck.py:343-347`); "Walt: Why Cooperation Is Hard" (`:349-359`); "Reasons for Hope" (`:366-372`)
- Week 15, Busby solution (`:336-341`); Week 5 free riding (`build_week5_deck.py:212`); Week 9 collaboration-problem note (`build_week9_deck.py:83-84`)
- Outline: `Week 15 Outline.txt:66-69`
Course framing:
- [slide] "How does Walt apply realism to climate change and its collective action problems?" (W15:345)
- [slide] "Two hurdles: overcoming future discounting, and finding consensus among the major emitters." / "The Stag Hunt: Walt uses Rousseau's parable, by way of Kenneth Waltz, to explain the problem." (W15:354-355)
- [note] "Every state gains most if all cut emissions, but each is tempted to defect." (W15:357-358)
- [slide] "forums like the G-7 or G-20 matter more than all-inclusive summits, because consensus is easier among a few states." (W15:369-370)
Corrections/cautions: Never defined. Outside the course materials: the Stag Hunt is usually classed as an assurance/coordination game (mutual cooperation is stable if players trust each other), distinct from the Prisoner's Dilemma; the note's "each is tempted to defect" wording can blur the two. Stephen Walt (W15 reading) and Kenneth Waltz (source of the parable) are different people.

### 10. Collective security
Coverage: PARTIAL (mentioned once on a slide, never defined)
Where:
- Week 11, "Three Schools of Thought" table, Traditionalists row (`build_week11_deck.py:79-80`)
- Related: Week 5, "Three Images: World War II" (`build_week5_deck.py:242-243`); Week 9, Security Council (`build_week9_deck.py:212-213`)
- Outline: `Week 11 Reading Notes.txt:8`
Course framing:
- [slide] "The U.S. proposed collective security through the UN; Stalin chose expansion instead." (W11:80)
- [outline] "Traditionalists – argue that Stalin ad Soviet Union caused the Cold War, citing that the US proposed collective security through the UN" (`Week 11 Reading Notes.txt:8`)
- [slide] "Image 3: the breakdown of the League of Nations, evidenced by failures in Manchuria and Ethiopia." (W5:242-243)
- [slide] "Can also make binding decisions, including sanctions and the use of force (Chapter VII)." (W9:213)
Corrections/cautions: The League and UN material is never labeled "collective security" except in the W11 traditionalist row. Do not confuse with China's "common security" (`build_week15_deck.py:164`) or with collective action (#9).

### 11. Constructivism
Coverage: STRONG (one-line definition on a preview slide; the Week 4 session itself is not in the folder)
Where:
- Week 3, "Preview: Constructivism" (`build_week3_deck.py:169-176`); tree diagram "Where We've Been: Realism & Liberalism" (`:160-167`, `week3_realism_liberalism_tree.png`)
- Week 9, Simmons, "How Treaties Can Change State Behavior" (`build_week9_deck.py:110`, note `:111-112`); Johns, "The Sociological Perspective" (`:87-98`)
- Outline: `Week 3 Session Outline.txt:35-41`
Course framing:
- [slide] "From Liberalism, we branch to Constructivism — Wendt, Sjoberg." (W3:171)
- [slide] "The big takeaway, in advance: identities and interests in the international system are constructed and subjective — not fixed, not given." (W3:173-174)
- [slide image] Under "Liberals": "(Neoliberal) Institutionalism", "(Domestic) Liberalism", "Constructivism" (week3 tree)
- [slide] "Socialization (the constructivist argument)" (W9:110)
- [slide] "Assumption: state preferences are malleable. International law can change state preferences over time." (W9:89-90)
Corrections/cautions: No Week 4 deck or outline exists here, so the Wendt/Sjoberg discussion is not documented. The course places constructivism on the "Liberals" branch (W3 tree; note: "Constructivism, on the Liberal side of the tree, is next week's topic," W3:167). Outside the course materials, many texts treat it as a separate third paradigm; avoid keying a question to either placement without checking lecture.

### 12. Coordination problems
Coverage: PARTIAL (named on a slide; defined only in a speaker note that flags itself as unverified)
Where:
- Week 9, Johns, "The Contractual Perspective" (`build_week9_deck.py:65-74`); "Four Challenges to Cooperation" (`:76-85`)
- Related usage: Week 15, Busby's solution (`build_week15_deck.py:338`); Week 10, "Coordinate intensely with allies" (`build_week10_deck.py:95`)
- Outline: `Week 9 Outline.txt:18-22`
Course framing:
- [slide] "Coordination problems" / "Collaboration problems" / "Commitment problems" / "Screening problems" (W9:78-81)
- [note] "Quick definitions in the usual sense (check them against Johns's wording): coordination, agreeing on one of several acceptable outcomes; collaboration, each side is tempted to defect even though both gain from cooperating; commitment, a state cannot credibly promise how it will behave later; screening, telling reliable partners from unreliable ones when information is hidden." (W9:82-85)
Corrections/cautions: The note itself says the definitions were not checked against Johns. Per the note, students need only name the four and explain one (W9:73-74). Coordination (choosing among acceptable outcomes) is distinct from collaboration (temptation to defect). Busby's "Coordination, with power diffused across issue areas" (W15:338) is a policy recommendation, not the technical term.

### 13. Core vs. periphery
Coverage: NONE
NONE: not found under any wording (searched core, periphery, dependency, semi-periphery, Global South).
Nearest material: Gilpin's Marxist column (actors "Economic classes," Table 1 image at `build_week6_deck.py:84-91`); Fukuyama "largely skips the Global South" (`build_week12_deck.py:271`); China's pitch to countries "frustrated and sidelined by the present order" (`build_week15_deck.py:160-161`).

### 14. Credibility, capability, communication
Coverage: PARTIAL (capability and credibility: STRONG, paired on one slide; communication: PARTIAL, appears separately as "convincing deterrent messages" and "clarity ... of the signal")
Where:
- Week 11, "Assessing Nuclear Deterrence" (`build_week11_deck.py:273-284`)
- Week 12, "Waltz's Bottom Line" (`build_week12_deck.py:85-92`)
- Week 10, Feaver & Lorber, "Three Determinants of Successful Coercion" (`build_week10_deck.py:166-177`)
- Week 15, "Neuberger's Recommendations" (`build_week15_deck.py:223-231`); Week 14, Leffler (`build_week14_deck.py:85`); Week 10, Haass & O'Sullivan (`build_week10_deck.py:94`)
- Outline: `Week 11 Reading Notes.txt:67`
Course framing:
- [slide] "Capability and credibility: deterrence needs both the means to retaliate and a threat that the other side finds believable." (W11:280-281)
- [note] "Credibility is hardest when protecting allies (extended deterrence): would the U.S. really risk New York to defend Bonn?" (W11:282-283)
- [slide] "A nuclear world is tolerable if nuclear states can send convincing deterrent messages." (W12:88)
- [slide] "2. The clarity and perception of the signal the coercion sends" (W10:169)
- [slide] "Clear, credible messaging that targeting civilian infrastructure is unacceptable" (W15:228)
Corrections/cautions: The three Cs are never presented together as a triad; no single slide anchors "communication" alongside the other two. The outline has "Capability and credible threat" (`Week 11 Reading Notes.txt:67`). Week 14 uses "credibility" in a reputational sense: "Bush believed not using the forces the U.S. had mobilized would undermine U.S. credibility." (W14:85)

### 15. Customary law vs. positive law
Coverage: NONE
NONE: not found under any wording (searched customary, custom, positive law, opinio juris).
Nearest material: Johns's contractual perspective, "states make law by consenting to the rules" (`build_week9_deck.py:70-71`); Nye's liberalism slide, "Norms and soft law shape behavior." (`build_week1_deck.py:217`).

### 16. De jure vs. De facto sovereignty
Coverage: PARTIAL (the legal-versus-actual gap is implicit in a question and a speaker note; neither term appears)
Where:
- Week 2, Nye & Welch, "States Have Two Core Characteristics" (`build_week2_deck.py:49-56`)
- Week 2, Krasner, "Krasner — Is Sovereignty Even Real?" (`:76-80`); "Does Globalization Undermine Sovereignty?" (`:83-91`)
- Outline: `Week 2 Session Outline.txt:4-10, 19-25`
Course framing:
- [slide] "Sovereignty — the absolute right to govern that territory" (W2:51)
- [slide] "Question: who or what gives you that right?" / "Coercive authority? Democratic legitimacy? External recognition by other states?" (W2:52-53)
- [note] "This sets up Krasner perfectly — he argues recognition is often more fiction than fact." (W2:55-56)
- [slide] "Is sovereignty binary — you have it or you don't?" / "Or is it a spectrum?" (W2:77-78)
Corrections/cautions: "De jure" and "de facto" never appear, and Krasner's own typology of sovereignty is not on any slide; Krasner's view is left as a discussion question.

### 17. Democratic Deficit
Coverage: STRONG
Where:
- Week 9, Keohane, "Keohane: Can Interdependence Work?" (`build_week9_deck.py:152-156`); "The Democratic Deficit" (`:158-165`)
- Outline: `Week 9 Outline.txt:51-53`
Course framing:
- [slide] "For: international organizations are run by technocrats, not elected officials." / "Against: they are responsive to governments, which are responsive to their people." / "One response: invigorate transnational society, networks of individuals and NGOs that can be incorporated into institutional decision-making." (W9:160-163)
- [note] "The outline's own take: IOs are run by technocrats, more or less, but they answer to governments that answer to voters." (W9:164-165)
Corrections/cautions: No one-sentence definition; the deficit is defined by the "For" bullet. The course frames it as contested (arguments for and against its existence).

### 18. Democratic Peace Theory
Coverage: PARTIAL (only the "domestic democratic peace," a different claim)
Where:
- Week 14, Chenoweth, "Six Consensus Findings" (`build_week14_deck.py:264`, note `:269`)
- Outline: `Week 14 Outline.txt:77`
- Related regime-type material: Week 10 targeted sanctions (`build_week10_deck.py:222-223`); Week 12 Sagan (`build_week12_deck.py:223-225`)
Course framing:
- [slide] "Regime type conditions the scope and intensity of repression (the “domestic democratic peace”)." (W14:264)
- [note] "Both phrases in quotation marks are Christian Davenport's." (W14:269)
Corrections/cautions: The interstate democratic peace (democracies and war with each other) is never stated in any deck or outline. The only "democratic peace" phrase is Davenport's domestic version about repression; a key should not treat it as DPT. "Economic liberalism? Interdependence peaked in 1890–1914, yet war came." (`build_week12_deck.py:254`) is about commercial peace, not DPT.

### 19. Deterrence vs. compellence
Coverage: PARTIAL (deterrence: STRONG; compellence: PARTIAL, taught as "coercive diplomacy," word never used)
Where:
- Deterrence: Week 11, "Two Key Terms" (`build_week11_deck.py:60-67`), "Political Effects of the Hydrogen Bomb" (`:241`), "Assessing Nuclear Deterrence" (`:273-284`); Week 12, "Waltz's Bottom Line" (`build_week12_deck.py:85-92`); Week 15, nuclear optimism (`build_week15_deck.py:67`)
- Compellence concept: Week 10, Feaver & Lorber, "What Is Coercive Diplomacy?" / "Coercive Diplomacy" (`build_week10_deck.py:141-159`); Week 2 hard power (`build_week2_deck.py:61`); Week 14 Leffler (`build_week14_deck.py:81`)
- Outline: `Week 11 Reading Notes.txt:4-5, 63-67`; `Week 10 Outline.txt:26-29`
Course framing:
- [slide] "Deter: to dissuade through fear." (W11:62)
- [note] "deterrence was one tool of containment, keeping Soviet expansion from coming by force." (W11:66-67)
- [slide] "Any effort by one international actor to get another to act in a way it would not otherwise choose, such as surrendering territory or making a concession." (W10:149-150)
- [slide] "It is meant to change the target's behavior." / "It does so by threatening pain in limited amounts, in increments." (W10:152-153)
- [note] "Schelling's contrast is with brute force: coercion aims to make the adversary adjust, not to destroy him." (W10:157-158)
Corrections/cautions: "Compellence" never appears. The course's contrasts are "deterrence vs. defense" (W11:275-276) and Schelling's coercion vs. brute force (W10 note), not deterrence vs. compellence. Feaver & Lorber's coercive diplomacy is the closest match to compellence.

### 20. Deterrence by punishment vs. deterrence by denial
Coverage: PARTIAL (punishment side on a slide; "denial" never appears)
Where:
- Week 11, "Assessing Nuclear Deterrence" (`build_week11_deck.py:275-276`)
- Week 12, "Waltz's Bottom Line" (`build_week12_deck.py:87`); Week 15, Neuberger note (`build_week15_deck.py:230-231`); Week 10, Schelling (`build_week10_deck.py:154-155`)
- Outline: `Week 11 Reading Notes.txt:64`
Course framing:
- [slide] "Deterrence vs. defense: deterrence prevents an attack by threatening punishment; defense limits the damage if an attack comes." (W11:275-276)
- [slide] "The likelihood of war decreases as deterrent and defensive capabilities increase." (W12:87)
- [note] "The last recommendation is deterrence by threat, applied to cyber." (W15:230-231)
Corrections/cautions: The course pairs deterrence (punishment) with "defense" (limiting damage once attacked). Outside the course materials, deterrence by denial means deterring by convincing an attacker it cannot succeed, which is not what the W11 "defense" bullet says. Jervis's defense-advantage slide (`build_week5_deck.py:89-93`) is the nearest denial-type logic but is not labeled that way.

### 21. Detente
Coverage: STRONG (explained by content and as a form of containment; no generic definition)
Where:
- Week 11, chronology table rows (`build_week11_deck.py:51-53`); "Détente and Its Limits" (`:204-216`); "Why Containment Lasted" (`:221-223`)
- Week 15, "Why Containment Worked" (`build_week15_deck.py:143-144`, note `:148`)
- Outline: `Week 11 Reading Notes.txt:49-50`
Course framing:
- [slide] "1969–1974: under Nixon, détente became a way to pursue containment: arms control (SALT I) and the opening to China, both in 1972." (W11:206-207)
- [slide] "From 1973: détente was strained by the Middle East war and Soviet support for anti-Western movements in Africa." / "1979: the Soviet invasion of Afghanistan ended it." (W11:208-210)
- [note] "Ask whether détente was a retreat from containment or containment by other means." (W11:216)
Corrections/cautions: No slide gives a generic definition (e.g., easing of tensions); the course defines détente through SALT I, the China opening, and "a way to pursue containment."

### 22. Extended deterrence
Coverage: PARTIAL (term appears only in a speaker note; related reasons on a Week 12 table)
Where:
- Week 11, note on "Assessing Nuclear Deterrence" (`build_week11_deck.py:282-284`)
- Week 12, "Seven Reasons to Go Nuclear" rows 2-3 (`build_week12_deck.py:105-106`, note `:111-112`)
- Outline: `Week 12 Outline.txt:15-18`
Course framing:
- [note] "Credibility is hardest when protecting allies (extended deterrence): would the U.S. really risk New York to defend Bonn? Doubts like these pushed France to build its own bomb." (W11:282-284)
- [slide] "Fear that an ally will not retaliate if another great power attacks" (W12:105)
- [slide] "A state without nuclear allies wants them if some adversaries have them" (W12:106)
- [note] "Allies: Iran has no nuclear-armed ally pledged to defend it." (W12:111)
Corrections/cautions: None.

### 23. First strike vs. second strike capability
Coverage: PARTIAL (first strike appears; "second strike" never named; survivability only in a note)
Where:
- Week 12, "Waltz's Bottom Line" note (`build_week12_deck.py:90-92`); "Preventive vs. Pre-emptive War" (`:68`)
- Week 5, Jervis, "What Does “Advantage” Actually Mean?" (`build_week5_deck.py:84`, note `:85-87`)
- Week 11, "Assessing Nuclear Deterrence" (`build_week11_deck.py:280`)
Course framing:
- [note] "Ask what makes a deterrent message convincing: a force that can survive a first strike, and a clear threat to use it." (W12:91-92)
- [slide] "Pre-emptive war: strike first, before the enemy attacks, and destroy its ability to retaliate." (W12:68)
- [slide] "With a given inventory, is it better to attack or to defend? Is there an incentive to strike first?" (W5:84)
- [note] "The strike-first question is what links the balance to crisis instability" (W5:85-87)
Corrections/cautions: The nearest the course comes to "second-strike capability" is the W12 note's "a force that can survive a first strike."

### 24. Free-rider problem
Coverage: PARTIAL (one slide mention, not defined)
Where:
- Week 5, Walt, "When Do States Balance vs. Bandwagon?" (`build_week5_deck.py:212`, note `:213-214`)
- Outline: `Week 5 Outline Draft.txt:91`
Course framing:
- [slide] "Note: the optimal policy for a weak state that does balance is to free ride." (W5:212)
- [note] "The free-riding note is a nice bridge to alliance burden-sharing debates, which are live in current NATO politics if a student wants a contemporary hook." (W5:213-214)
Corrections/cautions: Framed as the optimal policy for a weak state, not as a "problem." The W15 Stag Hunt note ("each is tempted to defect," `build_week15_deck.py:357-358`) is the only other collective-good language.

### 25. Fundamental Attribution Error
Coverage: NONE
NONE: not found under any wording (searched attribution, disposition, situational).
Nearest material (misperception, not FAE): "Who was Stalin? Washington came to see him as another Hitler, but his ambitions were cautiously opportunistic, not warlike." (`build_week11_deck.py:171-172`); Roosevelt "Misread Stalin: assumed he had the same tendencies as any American politician" (`build_week11_deck.py:96`).

### 26. Fungibility of power/force
Coverage: STRONG
Where:
- Week 3, Art: recap (`build_week3_deck.py:44-47`); "Art — The Fungibility of Force" (`:51-56`); "Two Reasons Military Power Still Matters" (`:58-65`); "How Does Force Achieve Fungibility?" (`:67-75`); exit ticket (`:180`); big idea (`:187`)
- Related: Week 10 linkage note (`build_week10_deck.py:98-100`)
- Outline: `Week 3 Session Outline.txt:4-13`
Course framing:
- [slide] "1. The system is anarchic — foreign policy and military power work together." / "2. Force is fungible." / "What is fungibility?" / "The ability to use force for a wide variety of tasks — military and nonmilitary purposes." (W3:60-63)
- [slide] "Spillover effects — military capability shapes outcomes in nonmilitary arenas too." / "Issue linkages — power in one domain gets traded or leveraged in another." (W3:69-70)
- [slide] "Military power still matters because it's fungible — but soft power, nationalism, and identity are reshaping what power even means." (W3:187)
Corrections/cautions: The outline's definition is garbled ("The ability to use a wide variety of tasks (military and nonmilitary purposes)," `Week 3 Session Outline.txt:9`); the slide supplies "use force for." Fungibility is taught as Art's claim about military force, set against Nye's diffusion of power.

### 27. Groupthink
Coverage: NONE
NONE: not found under any wording (searched groupthink, group-think, consensus pressure).
Nearest material: Saddam's sycophants, "Surrounded by Yes-Men" (`build_week14_deck.py:177-189`), and Leffler's "Bureaucratic politics" bullet (`build_week14_deck.py:93-94`). Neither is labeled groupthink.

### 28. Hard power vs. Soft power
Coverage: STRONG (both sides)
Where:
- Week 2, Nye & Welch, "Power" (`build_week2_deck.py:58-65`)
- Week 3, Nye: "Nye — Soft Power" (`build_week3_deck.py:77-81`); "Why Is Power Shifting Away From the Military?" (`:83-90`); "Five Trends Driving the Diffusion of Power" (`:92-101`); class exercise (`:140-158`); big idea (`:187`)
- Outline: `Week 2 Session Outline.txt:11-14`; `Week 3 Session Outline.txt:14-20, 29-34`
Course framing:
- [slide] "Power — the ability to get what you want / achieve your purposes or goals." / "Hard power (coercion) — getting another actor to do what you want, when they wouldn't otherwise." / "Soft power (persuasion) — getting others to want what you want." (W2:60-62)
- [note] "Push for concrete student examples — military threat / sanctions for hard power; culture, diplomacy, ideology for soft power." (W2:64-65)
- [slide] "Nye argues the definition of power is losing its emphasis on military force." (W3:79)
Corrections/cautions: The note classes sanctions as hard power (W2:64), relevant to economic-statecraft items. Nye's five trends (W3:94-98) explain the diffusion of power, not the definition of soft power. The W3 outline's Team 2 prompt has a typo ("more effective than soft power tools," `Week 3 Session Outline.txt:33`); the slide corrects it to "hard power tools" (W3:156).

### 29. Harmony of interests vs. cooperation
Coverage: PARTIAL (both words used; the distinction itself is never drawn)
Where:
- Week 6, Gilpin, Table 1 image (`build_week6_deck.py:84-91`); Gilpin's own column image (`:119-127`); Rodrik, "“A Victim of Its Own Success”" (`:175-182`); big idea (`:203`)
- Cooperation: Week 1, "Liberalism / Idealism" (`build_week1_deck.py:215`); Week 2, "What Inhibits Cooperation Among States?" (`build_week2_deck.py:172-177`); Week 9, Johns contractual (`build_week9_deck.py:67-69`), Keohane objections (`:183`)
- Outline: `Week 6 Discussion Outline.txt:17-20, 48, 73`
Course framing:
- [slide image] Liberalism, "Nature of economic relations": "Harmonious"; Marxism and Mercantilism: "Conflictual" (Table 1)
- [slide image] "Not inherently conflictual or harmonious. Integration sustained partly by cooperation (the liberal argument), but more importantly by a dominant political power." (Gilpin column)
- [slide] "The free trade regime became a “source of international discord instead of harmony.”" (W6:178)
- [slide] "Competition happens — but genuine cooperation is still possible." (W1:215)
Corrections/cautions: "Harmony of interests" never appears. Outside the course materials: the phrase is classically Carr's target in The Twenty Years' Crisis, and the harmony-versus-cooperation distinction is Keohane's; the course's Carr slides (Week 8) instead frame the dilemma as "Good of the Whole vs. Good of the Part" (slide title, `build_week8_deck.py:172`; argument at `:132-134`).

### 30. Hegemonic Stability Theory
Coverage: PARTIAL (explicit definition only in the superseded draft outline; final deck conveys the idea through Gilpin's column)
Where:
- Week 6, Gilpin, "Adding Gilpin's Own Column" (`build_week6_deck.py:119-127`, `week6_gilpin_own_column.png`)
- `Week 6 Discussion Outline CLH eds.txt:22-23` (superseded draft); final outline `Week 6 Discussion Outline.txt:48, 54, 56`
- Related: Week 2, "Hegemon — the only great power in the system." (`build_week2_deck.py:140`)
Course framing:
- [slide image] "Not inherently conflictual or harmonious. Integration sustained partly by cooperation (the liberal argument), but more importantly by a dominant political power." (Gilpin column)
- [slide image] "Diffusion of industry and technology changes the dominant power, and the new dominant power changes the system." (Gilpin column, theory of change)
- [outline, superseded draft] "Hegemonic Stability – what does this mean?" / "No liberal international economy without a leader to use its resource and influence to establish and manage an international economy based on free trade, monetary stability and freedom of capital movement" (`CLH eds.txt:22-23`)
Corrections/cautions: The final Week 6 deck never uses the phrase; the build script says the CLH draft was superseded (`build_week6_deck.py:3-4`). Students saw only Gilpin's "dominant political power" column.

### 31. Honey vs. vinegar in economic statecraft
Coverage: STRONG (both sides taught; mapping comes from the book subtitle on a slide)
Where:
- Week 10: deck title (`build_week10_deck.py:25`); opening note (`:45-49`); "Haass and O'Sullivan: Honey and Vinegar" (`:51-54`); "Two Practitioners" (`:56-66`); "Question 1: When Does Engagement Make Sense?" (`:75-88`); "Question 2: How Should Engagement Be Carried Out?" (`:90-102`); "Contemporary Application: North Korea" (`:104-119`)
- Outline: `Week 10 Outline.txt:2-22`
Course framing:
- [slide] "Their book: Honey and Vinegar: Incentives, Sanctions, and Foreign Policy (Brookings, 2000)." (W10:62)
- [note] "sort them: carrots (aid, trade deals, investment, sanctions relief) and sticks (tariffs, embargoes, asset freezes, financial sanctions, export controls)." (W10:45-47)
- [note] "Conditional engagement means offering incentives in exchange for specific changes in behavior." (W10:84-85)
- [slide] "Back incentives with credible penalties." (W10:94)
- [note] "Feaver and Lorber, who make the mirror-image argument: every stick implies a carrot (p. 13)." (W10:101-102)
Corrections/cautions: No slide states outright that honey means incentives and vinegar means sanctions. The Haass & O'Sullivan slides are about engagement (incentives); the sanctions side is taught via Feaver & Lorber. The testable lists are the two sets of recommendations (W10:77-97). Overlaps with #52.

### 32. Horizontal vs. vertical proliferation
Coverage: PARTIAL (neither term appears; spread to new states is the whole Week 12 topic, arsenal growth appears only incidentally)
Where:
- Week 12, warm-up "More or Less Secure?" (`build_week12_deck.py:50-56`); Waltz and Sagan blocks (`:58-237`)
- Week 15, "Applying the Lessons to China" (`build_week15_deck.py:84-89`); Week 11, "Two Readings of the Record" (`build_week11_deck.py:338-339`)
- Outline: `Week 12 Outline.txt:3`
Course framing:
- [slide] "This week: does the spread of nuclear weapons to more states make the world more or less secure?" (W12:52)
- [note] "Last week's question was about two superpowers. This one is about states beyond the U.S. and the Soviet Union" (W12:54-56)
- [slide] "In 2021, China's arsenal was under 10% the size of the U.S. or Russian arsenal, and those arsenals were about 15% of their Cold War peaks" (W15:84-85)
- [note] "China is building fast: the Pentagon's 2024 China report estimated more than 600 operational warheads, and more than 1,000 by 2030." (W15:87-88)
Corrections/cautions: "Horizontal" appears only in Keck & Sikkink's network definition (`build_week2_deck.py:96`), unrelated. Vertical growth appears only as China's buildup and the Cold War "costly arms race" (W11:338).

### 33. Interdependence
Coverage: STRONG
Where:
- Week 10, Farrell & Newman: "Weaponized Interdependence" (`build_week10_deck.py:286-293`); origins (`:301-307`); "Interdependence Turned Against the U.S." (`:315-321`); policy choices (`:328-338`); lesson (`:346-352`); sensitivity/vulnerability note (`:175-177`)
- Week 7, Frankel, "Some Effects of Trade" (`build_week7_deck.py:113-127`)
- Week 3, Nye's five trends (`build_week3_deck.py:94`); Week 9, Keohane title (`build_week9_deck.py:153`); Week 12, Mearsheimer (`build_week12_deck.py:254`, note `:258-260`)
- Outline: `Week 10 Outline.txt:42-52`; `Week 7 Discussion Outline.txt:22-24`
Course framing:
- [slide] "Turning the economic ties between states into tools of coercion." / "The tools: sanctions, supply-chain attacks, and export controls." (W10:288-289)
- [slide] "Weaponized interdependence is a byproduct of globalization." (W10:303)
- [slide] "Macroeconomic interdependence" / "Positive: the trade balance acts as a stabilizer for output and employment, improving in recessions and worsening in booms." / "Negative: contagion of financial crises." (W7:114-117)
- [slide] "Economic liberalism? Interdependence peaked in 1890–1914, yet war came." (W12:254)
Corrections/cautions: No single generic definition; the term appears as Nye's trend, Frankel's macro interdependence, Keohane's institutions, and Farrell & Newman's weaponized version. The W12 note: Mearsheimer "credits cooperation within the European Community to the Soviet threat and U.S. protection, not to interdependence" (W12:257-259). See #63 for sensitivity vs. vulnerability.

### 34. Jus in bello vs. Jus ad bellum
Coverage: PARTIAL (the elements of just war are listed in one slide bullet; neither Latin term appears and the two categories are not separated)
Where:
- Week 11, "Deterrence and Just War" (`build_week11_deck.py:313-327`)
- Week 12, preventive vs. pre-emptive note (`build_week12_deck.py:70-73`); Week 9, Simmons (`build_week9_deck.py:125`)
- Outline: `Week 11 Reading Notes.txt:69-71`
Course framing:
- [slide] "Just war tradition: a war needs a just cause, and its means must be proportionate and must discriminate, sparing civilians." (W11:315-316)
- [slide] "The paradox: deterrence threatens what just war forbids, the mass killing of civilians, in order to prevent war." (W11:317-318)
- [note] "international law tolerates self-defense against an imminent attack but not preventive war (link to Week 9: the UN Charter, Article 51)." (W12:71-73)
- [slide] "How effective are international treaties at constraining state behavior in the conduct of war?" (W9:125)
Corrections/cautions: Mapping for a quiz writer (not stated in the course): "just cause" is the ad bellum element; "proportionate" and "discriminate, sparing civilians" are in bello elements (proportionality also has an ad bellum sense). The W11 note lists Nye's maxims, including "self-defense is a just but limited cause" (W11:324).

### 35. Lawfare
Coverage: NONE
NONE: not found under any wording (searched lawfare, legal warfare, law as a weapon).
Nearest material: "Governments often call such strikes pre-emptive because international law tolerates self-defense against an imminent attack but not preventive war" (`build_week12_deck.py:71-73`, note).

### 36. Liberalism (Neo-Liberalism)
Coverage: PARTIAL overall (Liberalism: STRONG; Neo-liberalism: PARTIAL, a label on the Week 3 tree image, with Keohane's institutional logic on a Week 9 slide)
Where:
- Week 1, Nye, "Liberalism / Idealism" (`build_week1_deck.py:211-220`); exit ticket (`:237`)
- Week 3, tree diagram (`build_week3_deck.py:160-167`, `week3_realism_liberalism_tree.png`)
- Week 9, Keohane, "How Institutions Work, and the Objections" (`build_week9_deck.py:173-185`); Week 7, Martin & Simmons (`build_week7_deck.py:197-207`)
- Week 8, state moralists and cosmopolitans (`build_week8_deck.py:108, 118`); Week 6, Gilpin's economic liberalism (`build_week6_deck.py:95-96`, Table 1 image); Week 12, Fukuyama (`build_week12_deck.py:262-274`)
- Outline: `Week 1 Discussion Outline.txt:40-46`; `Week 3 Session Outline.txt:35-38`
Course framing:
- [slide] "Non-state actors matter too — not just states." / "States seek welfare, not only power." / "Competition happens — but genuine cooperation is still possible." / "There are tools besides military force." / "Norms and soft law shape behavior." (W1:213-217)
- [slide image] Under "Liberals": "(Neoliberal) Institutionalism", "(Domestic) Liberalism", "Constructivism" (week3 tree)
- [slide] "They reduce transaction costs and uncertainty and increase credibility." / "Procedures and rules create “informational structures.”" (W9:176-177)
Corrections/cautions: "Neoliberal" appears only as a tree label; Keohane's institutions slide carries the content without the label. The W3 note places "Sikkink (advocacy networks), Nye (soft power)" as "closer to the Domestic Liberalism / Institutionalism branches" (W3:165-166). Three different "liberalisms" appear: IR liberalism (W1), Gilpin's economic liberalism ("Economics SHOULD determine politics," Table 1 image), and Fukuyama's liberal democracy (W12). Economic "neoliberalism" (market policy) is not the IR theory.

### 37. Mutually Assured Destruction (MAD)
Coverage: PARTIAL (taught as "balance of terror," which is named but not defined)
Where:
- Week 11: agenda (`build_week11_deck.py:37`); "Political Effects of the Hydrogen Bomb" (`:237-246`); "The Balance of Terror" (`:256-266`); "Why Did Khrushchev Back Down?" (`:300`)
- Week 15, nuclear optimism (`build_week15_deck.py:67`); Week 12 survivable-force note (`build_week12_deck.py:91-92`)
- Outline: `Week 11 Reading Notes.txt:54-62`
Course framing:
- [slide] "The balance of terror coincided with bipolarity." (W11:258)
- [slide] "A common interest: the U.S. and the Soviet Union both needed to avoid nuclear war." / "Seen as unusable: nuclear weapons came to be viewed as unusable in war." (W11:242-243)
- [slide] "Fear: even a few nuclear weapons could cause unbearable devastation, and both sides knew it." (W11:300)
- [slide] "Nuclear optimism: nuclear weapons made great-power war too dangerous to fight." (W15:67)
Corrections/cautions: "Mutually assured destruction" never appears. Second-strike survivability is only in the W12 note (see #23).

### 38. Moral hazard
Coverage: NONE
NONE: not found under any wording (searched moral hazard, hazard, emboldened, perverse incentive in the insurance sense).
Nearest material: "engaging an adversary is easy to attack at home as rewarding bad behavior" (`build_week10_deck.py:87-88`, note); reputational-sanctions con "Create perverse incentives for private-sector cheating" (`build_week10_deck.py:271`). Neither is framed as moral hazard.

### 39. Motivated Bias
Coverage: NONE
NONE: not found under any wording (only the broader idea of misperception appears; searched motivated, bias, wishful).
Nearest material: perceived vs. actual offense-defense balance, "what matters for behavior is the PERCEIVED balance, not the actual one" (`build_week5_deck.py:143-144`, note); Saddam's beliefs, "What Saddam Believed" (`build_week14_deck.py:155-162`); Leffler's fear after 9/11 (`build_week14_deck.py:64-76`); the only "bias" is a note prompt, "Ask how to tell a lesson from a bias." (`build_week14_deck.py:146`).

### 40. National Interest
Coverage: STRONG (as Gilpin's usage, on an image slide)
Where:
- Week 6, Gilpin, Table 1 image (`build_week6_deck.py:84-91`); "Adding Gilpin's Own Column" (`:119-127`)
- Week 8, Carr (`build_week8_deck.py:130-136`); Hafner-Burton (`:208-210`); Week 2, Mearsheimer non-security goals (`build_week2_deck.py:162-168`)
- Outline: `Week 6 Discussion Outline.txt:28, 50, 52`
Course framing:
- [slide image] "Nation-states in pursuit of what they define as their “national interest.” That interest is partly set by elites, partly by cultural values." (Gilpin column)
- [slide image] Mercantilism, "Goal of economic activity": "Maximization of national interest" (Table 1)
- [note] "he takes the mercantilist answer on actors and goals (nation-states, national interest) but refuses the simple one-way causal story." (W6:124-126)
- [slide] "The key dilemma: it is hard to reconcile the good of the whole (the international community) with the good of the part (one's own state)." (W8:133-134)
Corrections/cautions: The only explicit definition is Gilpin's (elite- and culture-shaped). A realist "interest defined as power" formula is never stated.

### 41. Nation-state as billiard ball
Coverage: PARTIAL (the metaphor never appears; the unitary-state idea appears and is challenged; see #78)
Where:
- Week 1, Waltz, "The System Has Three Big Features" (`build_week1_deck.py:174-177`); Nye, "Realism" (`:202-203`)
- Week 9, Johns, "The Sociological Perspective" (`build_week9_deck.py:93-96`)
- Week 5, "Three Images and the Causes of War" (`build_week5_deck.py:217-221`)
Course framing:
- [slide] "2. The key units — who are the main actors?" / "States." / "3. Distribution of capabilities — how are the units different?" / "How power varies from state to state." (W1:174-177)
- [slide] "The key difference between states is power — little else matters as much." (W1:203)
- [slide] "Variation 2: states are not unitary actors but collectives of individuals with diverse preferences." / "So international law can change political behavior by influencing the individuals who shape state behavior." (W9:93-96)
Corrections/cautions: "Billiard ball" and "black box" never appear; any question using the metaphor rests on lecture or the textbook, not these materials.

### 42. Nationalism
Coverage: STRONG (liberal nationalism defined; nationalism as a cause of war explained; no generic definition)
Where:
- Week 3: "Five Trends Driving the Diffusion of Power" (`build_week3_deck.py:96`, note `:100-101`); "Nationalism" (`:110-114`); "Etzioni — Self-Determination" (`:116-121`); "Lind — Multi-Ethnic Nationalism" (`:123-129`); "Lieven & McDougall" (`:131-138`)
- Week 5, "Three Images: World War I" (`build_week5_deck.py:229-230`); Week 15, Xi note (`build_week15_deck.py:131-133`); Week 11, Vietnam note (`build_week11_deck.py:200-201`)
- Outline: `Week 3 Session Outline.txt:21-28`
Course framing:
- [slide] "Liberal nationalism vs. illiberal nationalism — what's the difference?" / "Liberal nationalism: nationalism is a necessary but not sufficient condition for democracy." (W3:125-126)
- [note] "The 'necessary but not sufficient' phrasing is the load-bearing idea — make sure it's precise." (W3:128)
- [slide] "Image 2: nationalism (the French wanted revenge for the Franco-Prussian war and to reclaim Alsace-Lorraine); imperialism; weakness inside the Ottoman and Austro-Hungarian empires." (W5:229-230)
- [slide] "From soft power's diffusion of power… to one specific nonmilitary force: nationalism." (W3:112)
Corrections/cautions: "Illiberal nationalism" is posed but never defined. The Etzioni slide has no canned answer (see #62). Aggregate reading data: the nationalism trio had the lowest open rates of the Weeks 1-3 readings (Etzioni 24/42, Lind 23/42, McDougall 21/42; `reading_coverage_summary.tex:44-46`).

### 43. Natural vs. positive law
Coverage: NONE
NONE: not found under any wording (searched natural law, positive law, positivism).
Caution: the Athenians' "law of nature" (`build_week8_deck.py:55-58`: "It is a general and necessary law of nature to rule whatever one can.") is the skeptic, might-makes-right claim, not natural-law theory; a quiz should not cite it as the course's treatment of natural law.

### 44. Nuclear pessimism vs. optimism
Coverage: PARTIAL overall (optimism: STRONG, named on a Week 15 slide and argued through Waltz in Week 12; pessimism: PARTIAL, the worries are on slides but the label never appears)
Where:
- Optimism: Week 15, "Lessons from the Cold War" (`build_week15_deck.py:67`, note `:69-70`) and table (`:84-85`); Week 12, Waltz: "Do Nuclear Weapons Make War More Likely?" (`build_week12_deck.py:77-83`), "Waltz's Bottom Line" (`:85-92`), "Waltz's Replies" (`:135-144`); Week 11 (`build_week11_deck.py:337, 340`)
- Pessimism: Week 12, "What Could Go Wrong?" and "Worries About New Nuclear States" (`build_week12_deck.py:116-133`); Week 11, "Less secure" (`build_week11_deck.py:338-339`) and McNamara note (`:304`)
- Outline: `Week 15 Outline.txt:9-10`; `Week 12 Outline.txt:3, 10-11, 26-37`
Course framing:
- [slide] "Nuclear optimism: nuclear weapons made great-power war too dangerous to fight." (W15:67)
- [slide] "The likelihood of war decreases as deterrent and defensive capabilities increase." / "A nuclear world is tolerable if nuclear states can send convincing deterrent messages." (W12:87-88)
- [slide] "nuclear weapons induce caution, especially in weak states" (W12:142)
- [slide] "Less secure: close calls like Cuba, a costly arms race, and the risk that a crisis or an accident could escalate." (W11:338-339)
Corrections/cautions: Correction in the build script: the outline's Waltz takeaway says war likelihood "decreases as deterrent and defensive capabilities decrease" (`Week 12 Outline.txt:11`); the note says "Waltz's argument runs the other way" (W12:89-91). Correction: the outline's "15%" figure describes U.S. and Russian arsenals, not China's (W15:86-87). The course's Sagan reading is the 2011 "Causes of Nuclear Weapons Proliferation" review (supply/demand), not Sagan's pessimist side of the Waltz-Sagan debate (`build_week12_deck.py:44-45`).

### 45. Non-proliferation treaty (NPT)
Coverage: PARTIAL (named with research findings; the treaty itself is never described)
Where:
- Week 12, Sagan: "Two Sides of the Literature" (`build_week12_deck.py:151-158`); "The Demand Side" (`:191`); "The NPT and Regime Type" (`:214-218`); "Two Points of Agreement" (`:220-230`); research note (`:236-237`); "How Did They Do?" (`:287-294`)
- Outline: `Week 12 Outline.txt:54-56, 63-64, 90`
Course framing:
- [slide] "Sagan's critique: the supply side has relied on inaccurate measures of capability, and the demand side has paid too little attention to the NPT." (W12:155-156)
- [slide] "The NPT: consensus that it has no significant effect on proliferation. Sagan disagrees." (W12:222)
- [note] "Sagan also notes that no non-nuclear democracy has cheated on its NPT commitments. Iran is a non-democratic NPT member, and the IAEA's board has found it in breach of its safeguards obligations (2005, and again in 2025)." (W12:227-230)
- [slide] "Nonproliferation spread instead:" / "South Africa gave up its program and joined the NPT (1991)" / "China and France joined the NPT (1992)" (W12:291-293)
Corrections/cautions: The treaty's date, structure, and bargain are never stated. The outline states the same finding as "The NPT does not matter (Sagan argues against this)" (`Week 12 Outline.txt:55`).

### 46. Nonviolent Resistance
Coverage: STRONG
Where:
- Week 14, Chenoweth: "Repression and Resistance" (`build_week14_deck.py:239-244`); "Repression and Nonviolent Resistance" (`:246-254`); "What Do We Know?" (`:256-259`); "Six Consensus Findings" (`:261-270`)
- Outline: `Week 14 Outline.txt:68-81`
Course framing:
- [slide] "Nonviolent resistance: coordinated mass movements that use nonviolent tactics to achieve their goals, generally with an instrumental logic." (W14:250-251)
- [slide] "The relationship: nonviolent resistance responds to repression, and it also provokes it." (W14:252)
- [note] "'Instrumental logic' means people choose nonviolence because it works, not only on moral grounds." (W14:253)
- [slide] "Repression is less effective against highly organized nonviolent dissent." / "Nonviolent dissent tends to provoke less intense repression." / "Security forces' cooperation is critical to effective repression, both at its onset and its success." (W14:266-268)
Corrections/cautions: The "domestic democratic peace" finding here is not DPT (#18). The "law of coercive responsiveness" and "domestic democratic peace" phrases are Davenport's (W14:263-264, 269).

### 47. Offense-Defense Balance
Coverage: STRONG
Where:
- Week 5, Jervis: key terms (`build_week5_deck.py:51`); "The Security Dilemma, and When It Bites" (`:66-73`); "What Does “Advantage” Actually Mean?" (`:75-87`); "What If the Defense Has the Advantage?" (`:89-95`); "What If the Offense Has the Advantage?" (`:97-103`); "What Determines These Advantages?" (`:105-112`); "Jervis's Four Worlds" (`:114-122`, `week5_jervis_four_worlds.png`); "Why Does Differentiation Matter?" (`:124-132`); IF TIME slides (`:134-162`); Fearon note (`:265-266`)
- Outline: `Week 5 Outline Draft.txt:20-66`
Course framing:
- [slide] "Offense has the advantage: it is easier to destroy the other's army and take its territory than to defend one's own." / "Defense has the advantage: it is easier to protect and to hold than to move forward, destroy, and take." (W5:77-80)
- [slide] "Does a state have to spend more or less than one dollar on defensive forces to offset each dollar the other side spends on forces that could attack?" (W5:82-83)
- [slide] "Technology" / "Geography" (W5:107-108)
- [note] "what matters for behavior is the PERCEIVED balance, not the actual one, and in both wars the perception was wrong in opposite directions." (W5:143-144)
Corrections/cautions: Jervis's two variables are independent: "these are independent axes, not two ways of saying the same thing" (W5:72-73). Four-worlds image cells: offense advantage + not distinguishable = "Doubly dangerous"; defense advantage + not distinguishable = "Security dilemma, but security requirements may be compatible"; offense advantage + distinguishable = "No security dilemma, but aggression possible; status quo can follow different policy than aggressors; warning given"; defense advantage + distinguishable = "Doubly stable". History: before WWI leaders "believed the offense had the advantage. In reality, the defense did." (W5:137); before WWII "Everyone except Hitler believed the defense had the advantage, and they were wrong." (W5:141).

### 48. Offensive Realism
Coverage: STRONG
Where:
- Week 2, Mearsheimer: agenda (`build_week2_deck.py:37`); "Mearsheimer — Offensive Realism" (`:130-136`); "Hegemons & Relative Power" (`:138-145`); "“Calculated Aggression”" (`:147-152`); "Sources of Uncertainty & Miscalculation" (`:154-160`); "When Do States Pursue Non-Security Goals?" (`:162-170`); "What Inhibits Cooperation Among States?" (`:172-177`); debate (`:179-196`)
- Week 3 tree note (`build_week3_deck.py:164-166`); Week 12, Mearsheimer (`build_week12_deck.py:245-260`)
- Outline: `Week 2 Session Outline.txt:42-62`
Course framing:
- [slide] "Great powers inherently possess some offensive military capability." / "States are not status quo powers until they dominate the system." (W2:133-134)
- [slide] "Hegemon — the only great power in the system." (W2:140)
- [slide] "Offensive realism: states pursue non-security goals only when it doesn't conflict with balance-of-power logic." (W2:164-165)
- [slide] "1. Relative gains — even mutually beneficial deals raise the question: who gains more?" / "2. Cheating — in anarchy, there's no enforcer to guarantee the other side keeps its word." (W2:174-175)
Corrections/cautions: The W3 tree puts "Offensive" and "Defensive" under "Structural/Neo Realism"; defensive realism is never explained. Week 12 correction (Mearsheimer, "Why We Will Soon Miss the Cold War"): the outline listed removing British, French, and Soviet nuclear weapons under his preferred order; the note says "Mearsheimer calls that nuclear-free Europe 'the most dangerous' option and wants proliferation to 'stop with Germany'" (W12:255-258).

### 49. Offshore balancing vs. 'On-shore' balancing
Coverage: NONE
NONE: not found under any wording (searched offshore, off-shore, onshore, buck-passing, retrenchment).
Nearest material: Brands's "common lessons" of Iraq: "avoid wars of regime change and occupation, limit military involvement in the Middle East, and manage hard problems rather than solve them." (`build_week14_deck.py:141-142`), which Brands warns against over-applying.

### 50. Pacta sunt servanda
Coverage: NONE
NONE: not found under any wording (searched pacta, treaties must be kept, good faith).
Nearest material: Simmons, "How Treaties Can Change State Behavior" (`build_week9_deck.py:106-112`); Mearsheimer, "Cheating — in anarchy, there's no enforcer to guarantee the other side keeps its word." (`build_week2_deck.py:175`).

### 51. Paradox of Power
Coverage: NONE
NONE: not found under any wording (the phrase never appears; the instructor's intended sense cannot be confirmed from these materials).
Caution: the only "paradox" in the decks is the deterrence paradox, "The paradox: deterrence threatens what just war forbids, the mass killing of civilians, in order to prevent war." (`build_week11_deck.py:317-318`), which is a different idea. Possibly adjacent: the Cuban Missile Crisis slides ("In 1962 the U.S. had roughly a 17-to-1 advantage in nuclear weapons." / "Is that why the Soviets backed down?", `build_week11_deck.py:288-289`; answer slide `:293-305`).

### 52. Positive sanctions vs. negative sanctions
Coverage: STRONG (as carrots/incentives vs. sticks/sanctions; "positive sanctions" and "negative sanctions" never appear)
Where:
- Week 10: deck title (`build_week10_deck.py:25`); opening note (`:45-49`); Haass & O'Sullivan (`:62`, `:84-85`, `:94`, `:101-102`); Feaver & Lorber sanctions slides (`:121-279`); closing note (`:365-366`)
- Week 14, Crenshaw, "How Do States Respond?" (`build_week14_deck.py:334-335`)
- Outline: `Week 10 Outline.txt:3, 18`
Course framing:
- [slide] "Economic Statecraft: Carrots, Sticks, and Chokepoints" (W10:25, title)
- [note] "carrots (aid, trade deals, investment, sanctions relief) and sticks (tariffs, embargoes, asset freezes, financial sanctions, export controls)." (W10:45-47)
- [note] "every stick implies a carrot (p. 13)." (W10:101-102)
- [slide] "Effectiveness: military force alone is usually unproductive; a combination of carrots and sticks works better." (W14:334-335)
Corrections/cautions: In every deck "sanctions" means penalties only, and "sanctions relief" is listed as a carrot; a question using "positive sanctions" should gloss the term. The explicit carrot/stick sort is in a speaker note. Overlaps with #31.

### 53. Power Transition Theory
Coverage: PARTIAL (pieces of the logic appear; the theory is never named)
Where:
- Week 6, Gilpin's own column image (`build_week6_deck.py:119-127`); mercantilist theory of change (`:100-101`)
- Week 5, Fearon prevention (`build_week5_deck.py:262`); Week 12, preventive war (`build_week12_deck.py:66-67`)
- Outline: `Week 6 Discussion Outline.txt:54-56`
Course framing:
- [slide image] "Reciprocal and dynamic: in the short term the distribution of power determines the structure of economic interactions; in the long term economic forces can usher in a new dominant power." (Gilpin column)
- [slide image] "Diffusion of industry and technology changes the dominant power, and the new dominant power changes the system." (Gilpin column)
- [slide] "Prevention: states cannot trust each other to keep a bargain as power shifts." (W5:262)
- [slide] "Preventive war: attack a country before it becomes strong, and defeat the adversary before it reaches its full potential." (W12:66-67)
Corrections/cautions: "Power transition," "rising power," and "Organski" never appear. The Week 15 U.S.-China material (Brands & Gaddis, Economy) is framed as a "new Cold War," not as a power transition.

### 54. Preemptive vs. Preventive strike
Coverage: STRONG (both sides defined)
Where:
- Week 12, Waltz: "Preventive or Pre-emptive?" (`build_week12_deck.py:58-62`); "Preventive vs. Pre-emptive War" (`:64-75`)
- Week 5, Fearon (`build_week5_deck.py:261-262`); Jervis (`:92`)
- Week 14, Leffler, "Leffler: From Sanctions to War" (`build_week14_deck.py:78-89`)
- Outline: `Week 12 Outline.txt:6-9`; `Week 5 Outline Draft.txt:125-126`; `Week 14 Outline.txt:13`
Course framing:
- [slide] "Preventive war: attack a country before it becomes strong, and defeat the adversary before it reaches its full potential." / "Pre-emptive war: strike first, before the enemy attacks, and destroy its ability to retaliate." (W12:66-68)
- [note] "By these definitions, strikes aimed at a weapon Iran did not yet have, rather than an attack about to come, are preventive. Governments often call such strikes pre-emptive because international law tolerates self-defense against an imminent attack but not preventive war" (W12:70-72)
- [note] "By Week 12's definitions it was preventive: the aim was to stop a future threat, not an imminent attack." (W14:87-88)
Corrections/cautions: The outline says "preventative"; the note: "'preventive' is the usual term in the field" (W12:61-62). The W14 slide says Leffler stresses "a willingness to act pre-emptively" (W14:83), but the note classes Iraq 2003 as preventive and adds "The 2002 National Security Strategy used the word pre-emption for this" (W14:88). Course answers: U.S./Israeli strikes on Iran = preventive; Iraq 2003 = preventive; Osirak 1981 cited as an earlier case (W12:73-75).

### 55. Prisoner's Dilemma
Coverage: PARTIAL (named only in the superseded draft outline; the structure is described without the name in one note)
Where:
- `Week 6 Discussion Outline CLH eds.txt:20-21` (superseded draft)
- Week 9, Johns, "Four Challenges to Cooperation" note (`build_week9_deck.py:83-84`)
- Week 2, "What Inhibits Cooperation Among States?" (`build_week2_deck.py:172-177`)
Course framing:
- [outline, superseded draft] "Compliance with the system: how does the Prisoner’s Dilemma factor into Gilpin’s argument?" / "Mixed motives, tit for tat, credible cooperation?" (`CLH eds.txt:20-21`)
- [note] "collaboration, each side is tempted to defect even though both gain from cooperating" (W9:83-84)
- [slide] "2. Cheating — in anarchy, there's no enforcer to guarantee the other side keeps its word." (W2:175)
Corrections/cautions: The final Week 6 deck dropped this (draft superseded, `build_week6_deck.py:3-4`). No payoff matrix appears anywhere. The Week 15 Stag Hunt is a different game (see #9).

### 56. Push vs. pull theories of imperialism
Coverage: NONE
NONE: not found under any wording (searched push, pull, Hobson, Lenin, surplus capital, imperialism theory).
Nearest material: "imperialism" as a WWI Image 2 cause (`build_week5_deck.py:230`); Rodrik on 19th-century free trade and imperialism (`build_week6_deck.py:147-149`) and the Opium Wars (`:162`). No Week 4 or Week 13 materials exist to check.

### 57. Realism vs. Neo-Realism
Coverage: PARTIAL overall (Realism: STRONG; Neo-realism: PARTIAL, a label on the Week 3 tree image and in a note, never explained)
Where:
- Week 1, Waltz (`build_week1_deck.py:160-190`); Nye, "Realism" (`:200-209`)
- Week 3, tree diagram (`build_week3_deck.py:160-167`, `week3_realism_liberalism_tree.png`)
- Week 5, Walt intro (`build_week5_deck.py:166`); Lake note (`:278-280`); Week 8, skeptics (`build_week8_deck.py:97`); Week 15, Walt (`build_week15_deck.py:343-372`)
- Outline: `Week 1 Discussion Outline.txt:33-39`; `Week 3 Session Outline.txt:35-38`
Course framing:
- [slide] "States are the dominant actors — others matter far less." / "The key difference between states is power — little else matters as much." / "States seek power in the service of security." (W1:202-204)
- [note] "Notice how directly this follows from Waltz: self-help + anarchy -> power and competition. Realism is Waltz's world, filled in." (W1:208-209)
- [slide image] "Realism" branches: "Classical", "Structural/Neo Realism" (with "Defensive" and "Offensive" beneath), "Neoclassical" (week3 tree)
- [note] "we've read the Structural/Neo-Realist branch — note Offensive vs. Defensive, which is where Mearsheimer sits" (W3:164-165)
Corrections/cautions: The classical-versus-neo distinction is never explained on a slide; it exists only as tree labels. The W1 note's "Realism is Waltz's world" folds the general paradigm into Waltz, whom the W3 tree places on the Structural/Neo branch. Lake's point: treating "realism" as a testable theory is a category error (W5:278-280).

### 58. Regime theory
Coverage: PARTIAL (never defined in a deck; the standard definition is only in the superseded draft outline)
Where:
- Week 7, Martin & Simmons (`build_week7_deck.py:197-207`); Rodrik (`:171-172`)
- Week 9, Keohane, "How Institutions Work, and the Objections" (`build_week9_deck.py:173-185`); Simmons trade regimes (`:127, 129`)
- Week 6, Rodrik (`build_week6_deck.py:178`)
- `Week 6 Discussion Outline CLH eds.txt:12-19` (superseded draft)
Course framing:
- [note] "The point to land is the shift in the question: not whether institutions matter, but how. This is the reading for the lecture on regimes and international relations." (W7:205-207)
- [slide] "Institutions are the object of strategic choice, and they constrain actors' behavior." (W7:202)
- [outline, superseded draft] "“sets of implicit or explicit principles, norms, rules, and decision-making procedures around which actors’ expectations converge in a given area of international relations”" (`CLH eds.txt:13`)
- [outline, superseded draft] "International regimes can take on a life of their own, so even in the face of American economic decline the cooperation between major players could form the basis of the liberal international order" (`CLH eds.txt:16`)
Corrections/cautions: The final decks never define "regime." Martin & Simmons's typology is given only as labels: "Convergent versus divergent." (W7:204).

### 59. Relative vs. absolute gains
Coverage: STRONG (both sides)
Where:
- Week 6, Gilpin, "The Major Difference, in One Line" (`build_week6_deck.py:107-117`)
- Week 2, Mearsheimer, "Hegemons & Relative Power" (`build_week2_deck.py:138-145`); cooperation (`:174`); exit ticket (`:200`)
- Week 9, Keohane objections (`build_week9_deck.py:182`)
- Outline: `Week 6 Discussion Outline.txt:41-42`; `Week 2 Session Outline.txt:47-49, 58`
Course framing:
- [slide] "Economics is about absolute gains. Politics is about relative gains." / "Economics asks: am I better off than before?" / "Politics asks: am I better off than you?" (W6:109-111)
- [slide] "Relative power: zero-sum mentality; what matters is the distribution of capabilities." / "Absolute power: you only care about the size of your own gains — not what others get." (W2:142-143)
- [note] "this is the same logic that makes cooperation hard under anarchy, now applied to trade. If a deal makes both states richer but a rival richer faster, the politics and the economics give opposite answers." (W6:115-117)
Corrections/cautions: Week 2 frames it as relative vs. absolute "power" (Mearsheimer); Week 6 as "gains" (Gilpin). Same distinction.

### 60. Security dilemma
Coverage: STRONG
Where:
- Week 5, Jervis: key terms (`build_week5_deck.py:50`); "Jervis: Offense, Defense, and the Security Dilemma" (`:58-64`); "The Security Dilemma, and When It Bites" (`:66-73`); "What If the Offense Has the Advantage?" (`:97-103`); four-worlds image (`:114-122`); big idea (`:313-315`)
- Week 11, onset note (`build_week11_deck.py:119-120`); "What Changed" note (`:234-235`)
- Week 15, subversion note (`build_week15_deck.py:268-269`)
- Outline: `Week 5 Outline Draft.txt:14, 22-24`
Course framing:
- [slide] "Security dilemma: an increase in one state's security decreases the security of others." (W5:68)
- [note] "The interesting move in Jervis is not stating the dilemma, it is specifying the conditions under which it actually bites." (W5:63-64)
- [slide] "Note what makes this tragic: nobody has to want war for the spiral to run." (W5:101)
- [slide] "States can end up at war without anyone wanting it: the security dilemma, misperception, and the inability to commit do the work." (W5:314)
- [note] "Link to Week 5's security dilemma: subversion makes it harder to signal benign intentions." (W15:268-269)
Corrections/cautions: When it bites depends on Jervis's two variables (#47).

### 61. Selection bias/effects for sanctions
Coverage: STRONG
Where:
- Week 10, Feaver & Lorber, "The Selection Effect" question (`build_week10_deck.py:179-182`) and answer (`:184-191`)
- Week 9, "The Critical Perspective" note (`build_week9_deck.py:61-63`); "Defining Causality" note (`:148-150`)
- Week 12, research-questions note (`build_week12_deck.py:236-237`)
- Outline: `Week 10 Outline.txt:34-35`
Course framing:
- [slide] "The only sanctions we see applied are cases where the threat of sanctions did not work." (W10:186)
- [slide] "If a threat was likely to succeed, the target would have conceded already. So coercion involves the hard cases, and studies that count only applied sanctions may understate how well sanctions work." (W10:187-188)
- [note] "The same logic runs up the ladder: the only wars we see are ones where deterrent threats failed. Link to Week 9: states tend to join the treaties they already intend to keep" (W10:189-191)
Corrections/cautions: Direction of the bias per the slide: counting only applied sanctions "may understate" sanctions' effectiveness. The same logic is applied to treaty compliance in Week 9.

### 62. Self-determination
Coverage: PARTIAL (slide title only; the course deliberately gives no answer)
Where:
- Week 3, "Etzioni — Self-Determination" (`build_week3_deck.py:116-121`)
- Outline: `Week 3 Session Outline.txt:22`
Course framing:
- [slide] "What is Etzioni's self-determination argument?" / "Draw this out of the class — there's no single line answer in the notes; build it together on the board." (W3:118-119)
- [note] "This is an open discussion item in the outline — no canned answer provided. Guide students to articulate the self-determination argument in their own words from the reading." (W3:120-121)
Corrections/cautions: No definition and no statement of Etzioni's conclusion anywhere in these materials; a key would have to rest on the reading or lecture. Etzioni (1992) was opened by 24 of 42 students as of Sept. 9 (`reading_coverage_summary.tex:44`).

### 63. Sensitivity vs. vulnerability
Coverage: PARTIAL (speaker note only)
Where:
- Week 10, Feaver & Lorber, "Three Determinants of Successful Coercion" note (`build_week10_deck.py:175-177`)
- `Week 6 Discussion Outline CLH eds.txt:11` (superseded draft)
Course framing:
- [note] "Borrowing Keohane and Nye: sensitivity is how fast and hard the pain lands, and vulnerability is the target's options for reducing or shifting it, as Saddam Hussein shifted the pain of 1990s sanctions onto ordinary Iraqis." (W10:175-177)
- [slide] "3. The pain tolerance and mitigation strategies available to the participants" (W10:170)
- [outline, superseded draft] "Keohane & Nye—politics is structure & economics is process – sensitivity interdependence vs vulnerability interdependence" (`CLH eds.txt:11`)
Corrections/cautions: Wording risk. The note ties "vulnerability" to the target's options for reducing or shifting pain. Outside the course materials, Keohane and Nye define vulnerability as the costs an actor still bears after it has adjusted its policies, so more options mean less vulnerability; a key should not equate "vulnerable" with "has options." Other "vulnerab-" uses (Haass & O'Sullivan "acute economic and strategic vulnerabilities," W10:81; Neuberger's "U.S. vulnerabilities," `build_week15_deck.py:205-214`; Farrell & Newman, W10:328-333) are ordinary-language uses.

### 64. Shadow of the future
Coverage: NONE
NONE: not found under any wording (searched shadow of the future, repeated game, iterated, discount factor).
Caution: Week 1's "shadow of violence" (`build_week1_deck.py:184`) and "shadow of potential conflict" (`:205`) are different ideas. Nearest material: Walt's "future discounting" hurdle (`build_week15_deck.py:354`, note `:358-359`: "the costs come now and the benefits decades later"); Simmons's "Reciprocity and reputation" (`build_week9_deck.py:108`); Kastner & Wohlforth, "the more intense the rivalry, the less a subverter worries about its reputation for trustworthiness, since cooperation is already unlikely" (`build_week15_deck.py:278-279`).

### 65. Skeptics vs. state moralists vs. cosmopolitans
Coverage: STRONG (all three)
Where:
- Week 8: agenda (`build_week8_deck.py:35`); Melian Dialogue (`:42-86`); "Three Views of Morality in IR" (`:88-93`); "Skeptics" (`:95-104`); "State Moralists" (`:106-114`); "Cosmopolitans" (`:116-123`); team exercise (`:246-255`); exit ticket (`:259`)
- Week 11, "Is Nuclear Deterrence Moral?" and "Deterrence and Just War" (`build_week11_deck.py:307-327`)
- Outline: `Week 8 Session Outline.txt:3-31, 59-61`
Course framing:
- [slide] "Associated with realism." / "Moral categories have no meaning in IR: there are no institutions that provide order, no community, and no moral rights or duties." (W8:97-99)
- [slide] "Associated with realism and liberalism." / "A society of states with certain (if imperfect) rules that govern morality." / "The core rule: state sovereignty." (W8:108-110)
- [slide] "Associated with liberalism." / "A society of individuals with universal human rights." / "We need to focus on distributive justice, as well as war and peace." / "Problem: cultural relativism." (W8:118-121)
Corrections/cautions: Course answers: Athenians = skeptics ("Might ignores right," W8:51); Melians = state moralist or cosmopolitan, "Two defensible answers" (W8:74). Problems: skeptics, "states have choices, even in anarchy" (W8:101); state moralists give "no tools" to judge sovereignty violations (W8:111-112). Week 11 application note: "a skeptic says morality does not apply; a state moralist applies just war rules and may accept deterrence for self-defense, within limits; a cosmopolitan objects to holding millions of civilians hostage" (W11:321-323). Translation note: the slide quotes Rex Warner, with Crawley's "the strong do what they can and the weak suffer what they must" as a sub-point (W8:53-54, 59-60).

### 66. Smart sanctions vs. "traditional" sanctions (instructor: "elite vs traditional sanctions")
Coverage: STRONG (as "targeted vs. comprehensive")
Where:
- Week 10, Feaver & Lorber: "Targeted Sanctions" (`build_week10_deck.py:210-214`); "Targeted vs. Comprehensive Sanctions" (`:216-228`); "Figure 1: Pros and Cons of Sanctions" (`:230-256`); "Sanctions Cut Both Ways" (`:198-208`); reputational sanctions (`:121-139`, `:258-279`)
- Outline: `Week 10 Outline.txt:36-41`
Course framing:
- [slide] "Comprehensive sanctions hit broad swaths of the population, usually by limiting trade." / "Targeted sanctions focus coercive leverage on elites: the political leadership and the supporters who keep it in power." / "Examples: travel bans and asset freezes." (W10:218-221)
- [slide] "An emerging consensus: targeted sanctions work better against autocracies, comprehensive sanctions against democracies." (W10:222-223)
- [slide table] Targeted, pros: "More direct pressure on elites", "Less collateral damage", "More sustainable"; cons: "Decreasing utility over time (enemy learning)", "Limited leverage" (W10:249-253)
Corrections/cautions: The course says "targeted vs. comprehensive," never "smart vs. traditional"; the instructor's "elite" matches the "elites" bullet. Comprehensive cons: "Difficult to impose", "Difficult to sustain (civilians)", "Ethical concerns", "Easy to circumvent" (W10:244-247). Correction in the build script: the outline's double-edged-sword answer reads "the sender capitulates"; "the reading has the target capitulating or the sender backing off" (W10:204-205). Reputational financial sanctions (Banco Delta Asia) are a third category (W10:126-139).

### 67. Society-Law Conundrum
Coverage: NONE
NONE: not found under any wording (searched conundrum, society and law, ubi societas).
Nearest material: skeptics, "there are no institutions that provide order, no community" (`build_week8_deck.py:98-99`); state moralists' "society of states" (`:109`); Carr quote 2, "there is no means of compelling them to do so" (`:158-159`); Johns's three perspectives on international law (`build_week9_deck.py:49-98`).

### 68. Sovereignty (Internal vs. External)
Coverage: PARTIAL overall (Sovereignty: STRONG; internal vs. external: PARTIAL, implicit in a question, never named)
Where:
- Week 2, "States Have Two Core Characteristics" (`build_week2_deck.py:48-56`); Krasner (`:75-91`)
- Week 8, state moralists (`build_week8_deck.py:108-113`); Hafner-Burton (`:206-218`)
- Week 15, Economy (`build_week15_deck.py:158-166, 175`); subversion (`:240-248, 267`)
- Week 11 (`build_week11_deck.py:233`)
- Outline: `Week 2 Session Outline.txt:4-10, 19-25`
Course framing:
- [slide] "Territoriality — a state governs a specific, identifiable portion of the planet" / "Sovereignty — the absolute right to govern that territory" (W2:50-51)
- [slide] "Coercive authority? Democratic legitimacy? External recognition by other states?" (W2:53)
- [slide] "Sovereignty will always trump human rights, so how do you make human rights in the interest of the state?" (W8:209-210)
- [slide] "Subversion: trying to gain an advantage by directly influencing a rival's domestic politics against its wishes, to undermine or manipulate it." (W15:242-243)
- [slide] "It undermines the norm of sovereignty" (W15:267)
Corrections/cautions: "Internal" and "external" sovereignty are never named; the nearest split is the W2 question's "Coercive authority" (inside) vs. "External recognition" (outside), left for students to answer. China's "absolute sovereignty" (W15) means non-interference in internal affairs.

### 69. Structure vs. process
Coverage: PARTIAL (one line on a slide, unexplained)
Where:
- Week 6, Gilpin, "How Do Economics and Politics Differ?" (`build_week6_deck.py:66`)
- Outline: `Week 6 Discussion Outline.txt:11`; `Week 6 Discussion Outline CLH eds.txt:11`; reading list `Week 5 Outline Draft.txt:4`
- Related: Week 1 big idea (`build_week1_deck.py:243`)
Course framing:
- [slide] "Keohane and Nye: politics is structure, economics is process." (W6:66)
- [outline] "Nye, UGCC, Chapter 3, start – “Process” subsection" (`Week 5 Outline Draft.txt:4`)
- [slide] "Waltz gives us the structure; Nye gives us the lenses." (W1:243)
Corrections/cautions: The only explicit use maps structure/process onto politics/economics (Keohane & Nye, as reported by Gilpin). The Week 5 outline shows Nye's chapter 3 "Process" subsection was assigned, but no deck discusses Nye's system-level structure vs. process distinction.

### 70. Suicide terrorism
Coverage: PARTIAL (speaker note only)
Where:
- Week 14, Crenshaw, "Purposes and Effectiveness" (`build_week14_deck.py:322-329`)
- Outline: `Week 14 Outline.txt:98-100`
- Week 14 timeline handout rows (`make_week14_timeline.py:45, 51, 65`)
Course framing:
- [note] "Pape argues suicide terrorism often coerces democracies; Abrahms argues terrorism rarely achieves its political goals. Peter Krause's point: a group can succeed as an organization while its cause fails." (W14:328-329)
- [slide] "Two purposes: to gain supporters and to coerce opponents." / "Is it effective? Scholars (Pape, Abrahms, Crenshaw) dispute it." (W14:324-325)
- [outline] "Terrorism has two purposes, to gain supporters and to coerce opponents (Pape)" (`Week 14 Outline.txt:98`)
Corrections/cautions: The only course claim about suicide terrorism is the one-line Pape summary in a note. The timeline handout mentions suicide bombings as events only.

### 71. Terrorism vs. insurgency vs. organized crime
Coverage: PARTIAL overall (terrorism: STRONG; insurgency: PARTIAL, via civil war and rebels, word never used; organized crime: NONE)
Where:
- Terrorism: Week 14, "What Is Terrorism?" (`build_week14_deck.py:301-305`); "Defining Terrorism" (`:307-314`); Crenshaw and Cronin (`:316-359`)
- Insurgency-adjacent: Week 14, Walter, "What Is New, and Why It Matters" (`:278-288`), "Three Waves of Civil War" (`:290-299`); Week 11, Vietnam (`build_week11_deck.py:195-196`)
- Outline: `Week 14 Outline.txt:82-111`
Course framing:
- [slide] "Terrorism: premeditated, politically motivated violence against noncombatant targets by subnational groups." (W14:311-312)
- [note] "Nye's definition matches the U.S. State Department's. Ask what it leaves out: violence by states against civilians, and attacks on soldiers." (W14:313-314)
- [slide] "What separates it from other political violence?" (W14:304)
- [slide] "the rebels pursue radical Islamist goals; and they seek transnational aims rather than national ones (control of a government or a territory)." (W14:280-281)
- [slide table] "Changing form" / "The group turns to other forms of political violence" (W14:356)
Corrections/cautions: No slide distinguishes terrorism from insurgency or organized crime; "insurgency," "guerrilla," "organized crime," and "cartel" never appear. The terrorism/insurgency boundary is only implicit in the note's exclusion of "attacks on soldiers." Cederman & Vogt (civil war) got no slide (`build_week14_deck.py:30-31`).

### 72. Tit-for-tat
Coverage: PARTIAL (only in the superseded draft outline)
Where:
- `Week 6 Discussion Outline CLH eds.txt:21` (superseded draft)
- Related: Week 9, Simmons (`build_week9_deck.py:108`)
Course framing:
- [outline, superseded draft] "Mixed motives, tit for tat, credible cooperation?" (`CLH eds.txt:21`)
- [slide] "Reciprocity and reputation" (W9:108)
Corrections/cautions: Not in any deck; the draft was superseded (`build_week6_deck.py:3-4`).

### 73. Traditionalist vs. revisionist interpretations of the origins of the Cold War
Coverage: STRONG (plus a third school)
Where:
- Week 11: "Who Caused the Cold War?" (`build_week11_deck.py:69-73`); "Three Schools of Thought" (`:75-89`); Roosevelt/Stalin note (`:102-105`); closing note (`:355-356`)
- Outline: `Week 11 Reading Notes.txt:7-10`
Course framing:
- [slide table] "Traditionalists" / "Stalin and the Soviet Union" / "The U.S. proposed collective security through the UN; Stalin chose expansion instead." (W11:79-80)
- [slide table] "Revisionists" / "The United States" / "American, not Soviet, expansionism: the USSR was much weaker than the U.S. after WWII, and Truman's rise hardened U.S. attitudes toward Moscow." (W11:81-83)
- [slide table] "Post-revisionists" / "No one" / "The bipolar structure of the postwar balance of power made the conflict all but inevitable." (W11:84-85)
- [note] "The partial opening of Soviet-bloc archives after 1991 revived the traditionalist case, as in Gaddis, We Now Know (1997)." (W11:88-89)
Corrections/cautions: The course adds post-revisionists. The note maps schools to Waltz's images: traditionalists and revisionists "blame leaders and states," post-revisionists "blame the structure of the system" (W11:86-88). Whether Roosevelt's misreading of Stalin or Truman's harder line mattered more is called "the revisionist question" (W11:104-105).

### 74. Tragedy of the Commons
Coverage: NONE
NONE: not found under any wording (searched commons, common-pool, overuse).
Caution: "tragedy" in Week 14 is Leffler's sense ("A tragedy, not a conspiracy," `build_week14_deck.py:66`), unrelated. Nearest material: Walt on climate and collective action (`build_week15_deck.py:343-359`).

### 75. Treaty law vs. customary law
Coverage: PARTIAL (treaties covered; customary law absent; the distinction is never drawn)
Where:
- Week 9, Johns, contractual perspective (`build_week9_deck.py:65-74`); Simmons (`:100-142`); ICC context (`:303-316`)
- Week 12, NPT (`build_week12_deck.py:214-230`); Article 51 note (`:71-73`)
- Outline: `Week 9 Outline.txt:15-46`
Course framing:
- [slide] "Assumptions: states have preferences over international cooperation, and states make law by consenting to the rules." (W9:70-71)
- [slide] "Reciprocity and reputation" / "Credible commitments, by raising the costs of breaking them, both ex ante and ex post" / "Socialization (the constructivist argument)" (W9:108-110)
- [slide] "Established in 2002 under the Rome Statute; 125 states are parties." (W9:306)
Corrections/cautions: "Customary" never appears; treaty law is treated only as "treaties" (Simmons), not as a category of law set against custom.

### 76. Treaty of Westphalia
Coverage: NONE
NONE: not found under any wording (searched Westphalia, Westphalian, 1648).
Nearest material: sovereignty definition (`build_week2_deck.py:51`) and Krasner (`:75-91`); "It undermines the norm of sovereignty" (`build_week15_deck.py:267`).

### 77. UN Security Council
Coverage: STRONG
Where:
- Week 9: "The Security Council" (`build_week9_deck.py:207-216`); General Assembly contrast (`:194-205`); ICJ judges (`:227`); Raustiala & Jeronimo (`:249-291`)
- Week 12, Article 51 note (`build_week12_deck.py:71-73`); Week 11, collective security (`build_week11_deck.py:80`); timeline handout, 1990 UN embargo (`make_week14_timeline.py:30-31`)
- Outline: `Week 9 Outline.txt:71-76, 96-104`
Course framing:
- [slide] "Fifteen members, five of them permanent: the U.S., UK, France, Russia, and China." / "The presidency rotates every month, in alphabetical order. Meets often, frequently every day." / "Decisions need 9 of 15 votes, and on substantive questions any permanent member can veto." / "Can investigate and make recommendations on anything related to peace and security." / "Can also make binding decisions, including sanctions and the use of force (Chapter VII)." (W9:209-213)
Corrections/cautions: Corrections in the build notes: the outline says "for all questions the permanent members get a veto" (`Week 9 Outline.txt:74`); the note says "the veto applies to substantive decisions, not procedural ones, and the Council can make binding decisions under Chapter VII, which is what sets it apart from the General Assembly" (W9:214-216). GA correction: "important questions need a two-thirds majority, not a simple majority" (W9:203-204). Raustiala & Jeronimo: "A Security Council that could not act placed itself on the sidelines of world politics." (W9:266); the "first 50 vetoes were Soviet" figure is flagged to check (W9:271-272); "The Council reflects the power dynamics of the mid-twentieth century." (W9:286).

### 78. Unitary rational (actor)
Coverage: PARTIAL (the assumption is never stated as such; shown mainly by contrast)
Where:
- Week 9, Johns, "The Sociological Perspective" (`build_week9_deck.py:93-96`)
- Week 2, "“Calculated Aggression”" (`build_week2_deck.py:147-152`); Week 5, "Fearon: Rationalist Explanations for War" (`build_week5_deck.py:248`)
- Week 12, "Waltz's Replies" (`build_week12_deck.py:141`); Week 14, Leffler process (`build_week14_deck.py:93-94`) and yes-men (`:177-189`); Week 8, Carr quote 1 note (`build_week8_deck.py:155-156`)
- Outline: `Week 9 Outline.txt:26`
Course framing:
- [slide] "Variation 2: states are not unitary actors but collectives of individuals with diverse preferences." (W9:93-94)
- [slide] "Before great powers take offensive action, they think carefully:" / "what's the current balance of power, and how will other states react to this move?" (W2:149-150)
- [slide table] "Even leaders who seem irrational can be cautious when punishment would threaten their ability to rule" (W12:141)
- [slide] "Bureaucratic politics: tension between the Defense and State Departments is one reason reconstruction planning failed, along with the NSC process under Rice." (W14:93-94)
- [note] "state morality is a working assumption that people act on, so it is real in its effects even though a state is not a person." (W8:155-156)
Corrections/cautions: "Rational actor" never appears; "rationalist" appears only in Fearon's title. See #41.

### 79. Zero-sum games
Coverage: PARTIAL (used as a label for a mindset; never defined as a game type)
Where:
- Week 2, "Hegemons & Relative Power" (`build_week2_deck.py:142`)
- Week 9, Keohane objections (`build_week9_deck.py:182`); "Great Power Rivalry at the UN" (`:282-283`)
- Outline: `Week 2 Session Outline.txt:48`; `Week 9 Outline.txt:60, 100`
Course framing:
- [slide] "Relative power: zero-sum mentality; what matters is the distribution of capabilities." (W2:142)
- [slide] "Anarchy makes politics zero-sum." (W9:182)
- [slide] "Shared stake: both the U.S. and China want to preserve, and perhaps extend, the powers of the Security Council, where both hold permanent seats. They need to rein in zero-sum thinking." (W9:282-283)
Corrections/cautions: The course ties zero-sum thinking to relative gains, but its own W6 note shows a deal can be positive-sum in absolute terms and still lose on relative terms ("If a deal makes both states richer but a rival richer faster, the politics and the economics give opposite answers," `build_week6_deck.py:116-117`). A key should not equate relative-gains concerns with a literally zero-sum game.

---

## Summary table

Overall level follows the rule in Conventions (a multi-part term is STRONG only if every side is STRONG). "Split" shows side-by-side levels where they differ.

| # | Term | Overall | Split | Primary week |
|---|------|---------|-------|--------------|
| 1 | Anarchy | STRONG | | W1 |
| 2 | Asymmetric information | STRONG | (as "private information") | W5 |
| 3 | Autarky | NONE | | n/a |
| 4 | Balance of power vs. threat | PARTIAL | BoP PARTIAL / BoT PARTIAL (note) | W5 |
| 5 | Balancing vs. bandwagoning | STRONG | | W5 |
| 6 | Bargaining model of war | STRONG | (as Fearon) | W5 |
| 7 | Uni/bi/multipolarity | STRONG | | W2 |
| 8 | Boomerang pattern | STRONG | | W2 |
| 9 | Collective action problem | PARTIAL | | W15 |
| 10 | Collective security | PARTIAL | | W11 |
| 11 | Constructivism | STRONG | (Week 4 deck absent) | W3 |
| 12 | Coordination problems | PARTIAL | | W9 |
| 13 | Core vs. periphery | NONE | | n/a |
| 14 | Credibility, capability, communication | PARTIAL | cap./cred. STRONG / comm. PARTIAL | W11 |
| 15 | Customary vs. positive law | NONE | | n/a |
| 16 | De jure vs. de facto sovereignty | PARTIAL | | W2 |
| 17 | Democratic deficit | STRONG | | W9 |
| 18 | Democratic peace theory | PARTIAL | (only "domestic democratic peace") | W14 |
| 19 | Deterrence vs. compellence | PARTIAL | deterrence STRONG / compellence PARTIAL | W11, W10 |
| 20 | Deterrence by punishment vs. denial | PARTIAL | punishment PARTIAL / denial NONE | W11 |
| 21 | Detente | STRONG | | W11 |
| 22 | Extended deterrence | PARTIAL | | W11, W12 |
| 23 | First vs. second strike | PARTIAL | | W12 |
| 24 | Free-rider problem | PARTIAL | | W5 |
| 25 | Fundamental attribution error | NONE | | n/a |
| 26 | Fungibility of power/force | STRONG | | W3 |
| 27 | Groupthink | NONE | | n/a |
| 28 | Hard vs. soft power | STRONG | | W2, W3 |
| 29 | Harmony of interests vs. cooperation | PARTIAL | | W6 |
| 30 | Hegemonic stability theory | PARTIAL | (definition only in superseded draft) | W6 |
| 31 | Honey vs. vinegar | STRONG | | W10 |
| 32 | Horizontal vs. vertical proliferation | PARTIAL | | W12 |
| 33 | Interdependence | STRONG | | W10 |
| 34 | Jus in bello vs. jus ad bellum | PARTIAL | | W11 |
| 35 | Lawfare | NONE | | n/a |
| 36 | Liberalism (Neo-liberalism) | PARTIAL | liberalism STRONG / neo PARTIAL | W1 |
| 37 | MAD | PARTIAL | (as "balance of terror") | W11 |
| 38 | Moral hazard | NONE | | n/a |
| 39 | Motivated bias | NONE | | n/a |
| 40 | National interest | STRONG | (Gilpin, image slide) | W6 |
| 41 | Nation-state as billiard ball | PARTIAL | (metaphor absent) | W9, W1 |
| 42 | Nationalism | STRONG | | W3 |
| 43 | Natural vs. positive law | NONE | | n/a |
| 44 | Nuclear pessimism vs. optimism | PARTIAL | optimism STRONG / pessimism PARTIAL | W12, W15 |
| 45 | NPT | PARTIAL | | W12 |
| 46 | Nonviolent resistance | STRONG | | W14 |
| 47 | Offense-defense balance | STRONG | | W5 |
| 48 | Offensive realism | STRONG | | W2 |
| 49 | Offshore vs. on-shore balancing | NONE | | n/a |
| 50 | Pacta sunt servanda | NONE | | n/a |
| 51 | Paradox of power | NONE | | n/a |
| 52 | Positive vs. negative sanctions | STRONG | (as carrots vs. sticks) | W10 |
| 53 | Power transition theory | PARTIAL | | W6 |
| 54 | Preemptive vs. preventive | STRONG | | W12 |
| 55 | Prisoner's Dilemma | PARTIAL | (superseded draft + unnamed note) | W6 draft, W9 |
| 56 | Push vs. pull imperialism | NONE | | n/a |
| 57 | Realism vs. neo-realism | PARTIAL | realism STRONG / neo PARTIAL | W1, W3 |
| 58 | Regime theory | PARTIAL | | W7 |
| 59 | Relative vs. absolute gains | STRONG | | W6, W2 |
| 60 | Security dilemma | STRONG | | W5 |
| 61 | Selection effects (sanctions) | STRONG | | W10 |
| 62 | Self-determination | PARTIAL | | W3 |
| 63 | Sensitivity vs. vulnerability | PARTIAL | (note only; wording caution) | W10 |
| 64 | Shadow of the future | NONE | | n/a |
| 65 | Skeptics / state moralists / cosmopolitans | STRONG | | W8 |
| 66 | Smart (targeted/elite) vs. traditional sanctions | STRONG | (as targeted vs. comprehensive) | W10 |
| 67 | Society-law conundrum | NONE | | n/a |
| 68 | Sovereignty (internal vs. external) | PARTIAL | sovereignty STRONG / int.-ext. PARTIAL | W2 |
| 69 | Structure vs. process | PARTIAL | | W6 |
| 70 | Suicide terrorism | PARTIAL | | W14 |
| 71 | Terrorism vs. insurgency vs. organized crime | PARTIAL | terrorism STRONG / insurgency PARTIAL / org. crime NONE | W14 |
| 72 | Tit-for-tat | PARTIAL | (superseded draft only) | W6 draft |
| 73 | Traditionalist vs. revisionist | STRONG | | W11 |
| 74 | Tragedy of the commons | NONE | | n/a |
| 75 | Treaty vs. customary law | PARTIAL | treaty PARTIAL / customary NONE | W9 |
| 76 | Treaty of Westphalia | NONE | | n/a |
| 77 | UN Security Council | STRONG | | W9 |
| 78 | Unitary rational actor | PARTIAL | | W9 |
| 79 | Zero-sum games | PARTIAL | | W2, W9 |

Totals (79 terms): STRONG 27; PARTIAL 35 (7 of them split terms with one side STRONG: #14, 19, 36, 44, 57, 68, 71); NONE 17.

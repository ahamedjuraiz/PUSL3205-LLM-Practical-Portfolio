# Lab 02 — AI in Everyday Challenges: EcoReward

**Group 6 — The Plastic Problem** | PUSL3205 — Large Language Models and Generative AI (2026/2027)

**Status:** Group concept and presentation completed (student-confirmed); portfolio documentation prepared from the supplied six-slide presentation and three-presenter script. Group membership confirmed. Individual contributions are omitted at the author's request; original development prompts are not available.

## 1. Laboratory Session
Lab 02: AI in Everyday Challenges — LLM-assisted product development.

## 2. Objective
Apply LLM-assisted creative problem-solving to an everyday student challenge: make reducing disposable plastic easier and more attractive for university students. Develop a product concept, name, features, target user and visual mock-up, and explain the concept and LLM use through a group presentation.

## 3. Tasks and Implementation

### 3.1 Problem and target users
Group 6 addressed the Plastic Problem. Students frequently use disposable cups, bottles, food containers and other packaging. The presentation identifies convenience, the extra effort of reusable alternatives and lack of immediate incentives as barriers. The primary intended users are university students making purchases or using refill services on campus.

### 3.2 Product concept
**EcoReward** is a student-ID-based incentive system. Students scan their ID, complete a verified low-plastic action, receive EcoPoints and redeem rewards. Its core principle is that points reward real plastic-saving actions, never plastic purchases or inactivity.

| Action | EcoPoints |
|---|---:|
| Use a reusable coffee cup | +5 |
| Refill a reusable water bottle | +3 |
| Choose plastic-free packaging | +4 |
| Return a reusable food container | +5 |
| Buy a single-use plastic bottle | 0 |
| Do not attend campus | 0 |

### 3.3 Visual prototype
The submitted slide 5 depicts a student-ID scan at checkout, selection of a reusable cup, instant +5 EcoPoints, and an EcoReward dashboard showing an illustrative balance of 145 points, 31 plastic items avoided and $5 campus credit. These are mock-up values, not measurements or a demonstrated conversion rate. See the [documented mock-up](prototype/ecoreward-mockup.svg) (redrawn from slide 5 for the portfolio).

![EcoReward visual prototype](prototype/ecoreward-mockup.svg)

*Portfolio redraw of the original presentation mock-up; illustrative, not a working application.*

### 3.4 LLM role
The presentation proposes an Eco Assistant that provides personalised sustainability tips, explains why actions earn points or zero points, and turns activity records into readable weekly summaries. The LLM does not calculate or award points: fixed rules perform that task. This separates flexible natural-language support from deterministic reward logic. The source materials do not identify the LLM used in product development, actual prompts, responses or iterations; the [prompt record](prompts/README.md) distinguishes these missing records from the proposed in-app LLM role.

### 3.5 Presentation
The six-slide deck covers the problem, solution, reward rules, visual prototype and LLM role. The supplied script allocates slides 1–2 to Speaker 1, slides 3–4 to Speaker 2, and slides 5–6 and closing to Speaker 3. The student confirms that the activity was presented. The script estimates 4–5 minutes, while the lab sheet requests 2–3 minutes; actual delivery duration is unconfirmed.

## 4. Results and Evidence
The group produced a named concept, feature set, target audience, reward rules, visual mock-up and presentation materials. This is a concept-stage activity, not a deployed or experimentally evaluated application.

- [Presentation slide record](group-activity/presentation-slides.md)
- [Presentation script record](group-activity/presentation-script.md)
- [Visual prototype redraw](prototype/ecoreward-mockup.svg)
- [Activity outcomes](group-activity/activity-outcomes.md)
- [Group members](group-activity/group-members.md)
- [Design discussion summary](group-activity/discussion-summary.md)
- [Assessment checklist](assessment-checklist.md)
- [Evidence index](screenshots/README.md)

The [original presentation](screenshots/EcoReward_Presentation.pptx) is available in the repository. The original DOCX script was reviewed, and its content is documented in the script record; the original binary DOCX remains outside the repository. The [full extracted original script](group-activity/original-script-transcription.txt) is now preserved separately from the summary. The original PPTX matches the supplied file's Git blob hash.

### Supplemental design review

A [dated LLM-assisted design review](prompts/retrospective-design-review.md) compares verification approaches and proposes a low-cost pilot. It was generated during the portfolio audit and does not establish the group's historical prompt usage or a deployed implementation.

## 5. Observations
The distinction between verified actions and inactivity avoids awarding points simply because a student did not buy something. The points system is understandable and can be audited independently of LLM-generated advice. The presentation script suggests checkout staff confirmation or camera/scan verification as possible approaches, but does not establish an implemented verification method. Actual feasibility would depend on reliable verification, fraud prevention, integration with campus systems, reward funding and protection of student-ID/activity data. No real waste reduction, user testing, deployment or model accuracy results were provided.

## 6. Learning Outcomes
Evidence-based reflection draft: This activity illustrates how a student problem can be translated into a structured product concept, how incentives and feedback can support sustainable habits, and how a visual prototype communicates a user journey. It also illustrates the distinction between rule-based decisions and LLM-generated explanations or recommendations. Review and personalize this reflection against the actual group experience before submission.

## Sources
- PUSL3205 Lab Sheet 2, Group 6: The Plastic Problem.
- EcoReward_Presentation.pptx, slides 1–6 (group presentation).
- EcoReward_Presentation_Script.docx (three-presenter script).

# Victim as a service


## Problem

pig butchering ois a high-interaction online scam that relies on trust building between the attacker and the victim. It caused an estimated $75B  in losses between 2020 and 2024, more than other forms of online fraud. Collecting data is difficult because the deception develops through long conversations and sustaind interaction.


## Gap

There is clear lack of public or private data, and the existing data limited by selection bias, reporting bias and the inability to engage with the content of real attacks in the wild. None of the existing efforts engage with the long-term interaction portion of the design space that is this paper's focus.


## Method

Using CHATTERBOX, a LLM system to simulate victims and generate conversation to convince attackers as available prey. It maintains conversation during time and across different platforms, using multipe message formats, having flexiblity to alter unsupported requestes, ability of sovial conversaion to let the atacker believe them. This model then able to collect tactics using by attackers, identify the technical and behavioral gaps, and ultimately very first-hand data.


## Evidence

- The estimated $75B loss
- The long-term, high-interaction nature of pig butchering.
- The lack of public or private data.
- The bias in existing data.

## Limitation
 [ abstract, introduction and backgroubd have not given limitation yet]

## My three questions
- How does the attacker realize the victim is not human? if he does.
- How does the simulated victim remain versimiluted during the time?
- How a simulated conversation can lead to real intevene for the real victim?
## Connection to my CFPB work
My project collects data through real victim narratives, not simulated LLM victims. Their lure study the attacker behavior, and my narrative consider the victim's experience and decisions from their weakness.

## Day 6 Addendum: System Requirements

### Five Requirements
- victim verisimilutude : believable persona with sharing messages, photos and videos. Answering question, talking about different topics.
- Inbound attraction: somewhere that scammer can find them as an atractive victim, like through activity (repost, likes) in social media.
- High interaction capability: able to ask questions, sometimes simple things. Maintain the conversation in a natural way.
- cross-platform functionality: migration through different social media or messaging platforms to make it more believable and maintain the connection.
- Human-in-the-loop oversight: a human oversight as an interface to reassure appropriateness, safety and IRB compliance.

### Three Phases in the Example
- inbound to cross-platform request
- the bait and grooming
- cash-out escalation

### Variables I can Measure
| Variable | What It Means | How I Could Measure It |
|---|---|---|
| Persona age | Age presented by the simulated victim | compare contact, grooming time, and cash-out timing across age groups |
| Persona gender | Gender presented by the simulated victim | compare response rate, tactics, and investment timing |
| Persona occupation | Job presented by the simulated victim | compare scammer effort and requested payment amount |
| Persona status | Single, married, or widowed | compare romantic grooming and trust-building time |
| Persona nationality | Nationality presented by the simulated victim | compare language, cultural references, and tactic choice |

### Claims vs. Evidence
| Claim | Evidence | What is still missing |
|---|---|---|
| stable identity, plausible life constraints, and exploitable motivations make a persona believable | Static identity/background fields are combined with dynamic behavioral rules | No comparison showing these personas engage scammers longer than simpler personas |
| Static facts plus dynamic behavior preserve continuity while allowing flexible conversaion | Fixed biography is separated from conditional policies for emotions, style, interests, and disclosure | No error rate for contradictions or persona drift is reported here |
| The system uses diverse synthetic victims | 37 personas were serialized into structured system prompts | This section does not show how representative those 37 personas are of real victims |

What this section does not show: It describes the persona design but does not yet prove that richer personas cause longer or more successful scammer engagement.
Question for my January data: Which victim characteristics and life constraints appear in real fruad narratives before trust_building escalates toward payment?


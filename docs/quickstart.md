# Causality Quickstart

This guide gives you enough structure to run a first playtest of **Causality**.

**Causality is a cooperative causal-investigation tabletop role-playing game for 2 to 5 players and one Game Master.** In this setting, time does not exist: characters perceive coherent chains of causality, which the **System** can unwind and replay.

The System combines a quantum computer with the mass and energy properties of a micro black hole. Its creation follows from the fictional application of the **general causality theorem**, replacing the temporal component in the unification of quantum mechanics and spacetime.

The System opens the **Causality Gate**, centered on the **Main Timeline**, providing access to the **Time Flow**. Players explore **Branches**, short for **Branched Timelines**, then attempt a **Merge** to return to the shared **Now**. Their Rewind Dice represent **dark-energy capsules**. Unintegrated Branches weigh on their cognitive load, represented by **Mental Load**.

Use the image of reversible flow in a viscous fluid to explain causal replay. The [setting foundation](./universe-and-system.md) includes the video reference and full vocabulary.

Causality is inspired by [Continuum: Roleplaying in the Yet](http://www.aetherco.com/continuum/), with a different premise: players investigate causal chains and replay Branched Timelines rather than physically traveling through time.

## First Scenario

Use [Glass Fever Protocol](./scenarios/glass-fever-protocol-gm-prep.md) as the recommended starter scenario. It contains a simple starter playthrough without a Time Offender, then a complete playthrough that demonstrates the full rule set.

## You Need

- 1 Game Master.
- 2 to 5 players.
- A whiteboard, large sheet of paper, or shared digital board.
- Index cards or sticky notes for facts, evidence, Branched Timelines, and conflicts.
- One classic D&D dice set for each Investigator: d4, d6, d8, d10, percentile d10, d12, and d20.
- Rewind Dice use the d4, d6, d8, d10, d12, and d20: each represents a dark-energy capsule spent to attempt to open a Branch.
- Percentage action rolls use the percentile d10. The `00` face is worth `0`, not `100`.
- Damage rolls use the d4, d6, d8, and d10.

## Table Setup

Draw a Main Timeline with exactly 20 Atomic Time Units, then mark the Now as Time Unit 0. The Time Flow always has 20 prepared Time Units before the present.

In the fiction, the System opens the Causality Gate on this Main Timeline. This opening makes the map accessible; attempts to open Branches then use capsules and the usual Rewind rules.

```text
TU20 -- TU19 -- TU18 -- ... -- TU02 -- TU01 -- TU00 / Now
oldest                                      latest   present
```

Time Unit 20 is the oldest prepared causal state. Time Unit 1 is the latest prepared causal state before the present. The Now is Time Unit 0 at the start of the game. Every Time Unit is Atomic: players cannot rewind into a sub-period inside a Time Unit or choose a point between two Time Units. The scenario only defines what each full Time Unit represents: hours, days, years, or centuries.

## Two Timelines

- **GM's hidden timeline**: the GM has the complete reference chronology, including prepared events, facts, their conditions and dependencies, clues, and the scenario's truth. Players do not see it.
- **Players' visible Main Timeline**: at the start it contains only facts that have already been revealed and confirmed. Players reconstruct it gradually as the GM describes what they perceive or a Merge establishes a new fact. Discovered clues are shared; hypotheses are kept separate from confirmed facts. Players' open Branched Timelines are drawn alongside it.

```mermaid
flowchart TD
  H01["GM's hidden timeline<br/>Complete chronology, prepared facts and clues"] --> H02["GM reveals perceptible elements"]
  H02 --> H03["Players' visible Main Timeline<br/>Only revealed and confirmed facts"]
```

## One Shared Timeline, Two Sides

Draw one line for the Main Timeline that everyone can see. The GM sits on one side of the line and the players on the other.

- **GM's side:** the GM personally writes the facts, clues, and elements they reveal on their side of the line, at the relevant Time Unit.
- **Players' side:** players write their own elements (facts they establish, clues they discover, and consequences of their interventions) on their side of the line. They also draw and annotate their Branched Timelines there.
- **A different pen color for each participant:** we recommend that the GM and each player have their own color. This makes it immediately clear who wrote or changed what, where, and when. Initials may also be added to make black-and-white copies easier to read.

**Table setup (based on the first playtest).** Use writable paper, ideally two landscape A4 sheets joined at TU10, or one large sheet. Label every Time Unit on both sides of the line in opposite orientations so everyone can read the same Time Unit from their seat. Leave writing and drawing space on both sides.

- The GM uses an ordinary graphite pencil for the facts and clues they reveal at the appropriate TU. The hidden timeline stays on a separate sheet out of the players’ sight.
- Each player chooses a base color and writes their initials at the origin of a Branch. Secondary colors are fine (for example blue and yellow for one player) as long as each Branch has an ID and a clear legend. Red, blue, yellow and graphite have no mechanical meaning.
- Draw a Branch from the chosen TU toward the Now; record its events, clues and interventions on that Branch. If it stays open or fails, retain the trace. Transfer Branch facts to the Main Timeline only after the GM confirms the Merge.
- On the shared board, distinguish hypotheses from confirmed facts. Players may freely keep their own investigative notes or clue lists if useful; no formal evidence register is required by the system. The personal sheet tracks character resources, inventory and injuries.

The Quickstart PDF includes blank printable boards (shared Main Timeline and hidden GM timeline, two sheets each) and a personal inventory and free-notes area. Tracking marks and symbols are play aids, not new rules.

```mermaid
flowchart TD
  B01["GM's side<br/>Elements revealed by the GM"] --> B02["Main Timeline visible to everyone<br/>TU20 → TU00 / Now"]
  B02 --> B03["Players' side<br/>Their elements and Branches"]
  B03 --> B04["One pen color per participant<br/>GM and each player"]
```

## Game Master Prep

Prepare the GM’s hidden timeline and a hidden causal table:

| ID | Conditions | Fact | Evidence |
|---|---|---|---|
| F01 | A condition that must be true | A fact that happens | Trace produced by the fact |
| F02 | F01 is true | A later fact | A file, object, witness, memory, or recording |

Keep the full table hidden. Reveal only facts that the players can prove.

Prepare an initial case file with a few clues. Use those clues to place the first confirmed facts on the Main Timeline.

If the scenario uses a **Time Offender**, define them as a Game Master-controlled NPC adversary with one or more objectives opposed to the players. A Time Offender uses a System that works like the Investigators' System; this adversary System is usually called a **Counter-System**. Decide which Facts they protect or attack, what Evidence can reveal them, what Counter-System resources they can spend, and whether they act alone, collaborate with other Time Offenders, or compete against them.

## Character Setup

Give each investigator:

- a name and role;
- Mental Load equal to 0;
- 10 Health;
- one classic D&D dice set, with the Rewind Dice representing personal System energy.

For a first test, all investigators are baseline humans. Adjust only if the scenario needs exceptional characters.

## How a Turn Works

```mermaid
flowchart TD
  T01["1. GM describes the situation<br/>Reveals perceptible facts and clues"] --> T02["2. Player chooses an action"]
  T02 --> T03["A. Jump into the past<br/>From the Now, spend a Rewind Die"]
  T02 --> T04["B. Merge a Branch<br/>Toward the Now"]
  T02 --> T05["C. Human action<br/>Here, in the character's place and time"]
  T03 --> T06["3. GM resolves and describes<br/>Consequences, facts and clues"]
  T04 --> T06
  T05 --> T06
  T06 --> T07["4. Recalculate Mental Load"]
  T07 --> T08["Next player"]
  T08 --> T01
```

On every turn, the Game Master (GM) and the player follow the same loop.

1. **The GM describes the situation.** They state what the character perceives, reveal accessible clues, and add the facts they choose to reveal to the relevant timeline. The hidden chronology and undiscovered facts remain GM-only.
2. **The player chooses what their character does.** There are three types of action:
   - **Jump into the past from the Now**: choose a Time Unit and spend a Rewind Die to attempt to open a Branched Timeline.
   - **Attempt a Merge toward the Now**: integrate the consequences of a Branched Timeline into the Main Timeline.
   - **Act normally**: any action a human could perform in the place and time where their character is located (observe, move, question someone, search for a clue, attempt to resolve a conflict, etc.).
3. **The GM resolves the situation.** They apply the rules when needed, describe the consequences and anything the character can now perceive, and update the relevant timeline and clues.
4. **End the turn.** Recalculate the active character's Mental Load, then move on to the next player.

### Example Turn

> Alice has 0 Mental Load, 10 Health, and still holds her d8 and d12. The GM describes the case file: the Main Timeline shows a blank at TU14 and clues reveal a timestamp anomaly. Alice decides to jump from the Now to TU14.
>
> She spends her **d12** and rolls a **9**. The rewind distance is 14, so the Rewind Percentage is `(9 / 14) x 100 ≈ 64.29%`: **partial success with a consequence**.
>
> The Game Master rolls a **d10** on the negative consequence table and gets **4**: Alice arrives at the right Time Unit, but in the wrong place. She is outside the building instead of inside.
>
> Alice describes what her character does: she finds a side entrance and recovers a cargo manifest. The Game Master records the Branched Timeline (owner: Alice, start: TU14, Rewind Die: d12, evidence: cargo manifest, status: open).
>
> At the end of her turn, Alice has 1 non-Merged Branched Timeline, 0 major conflicts, and 0 minor conflicts. Her Mental Load is `30 x 1 = 30`. The GM describes the result, then the next player takes their turn.

When a player opens a Branched Timeline, they spend and roll a Rewind Die, draw the Branched Timeline from the chosen Time Unit, and describe what their character does in that replayed state.

## Rewind Dice

The Time Flow always has 20 Atomic Time Units. Any Rewind Die can be used for any rewind distance from `1` to `20` Time Units. Larger dice are safer on long rewinds, but they are not required.

| Rewind Die | Possible die values |
|---|---|
| d4 | 1-4 |
| d6 | 1-6 |
| d8 | 1-8 |
| d10 | 1-10 |
| d12 | 1-12 |
| d20 | 1-20 |

To open a Branched Timeline, choose a target Time Unit, count the rewind distance from the Now, and spend any available Rewind Die.

After spending the die, roll it and calculate the Rewind Percentage:

```text
Rewind Percentage = (Rewind Die result / rewind distance) x 100
```

High results are better because the die must cover the distance back from the Now. The result can exceed `100%`; any value of `80%` or more is still a critical success.

| Rewind Percentage | Outcome |
|---:|---|
| 80% or more | Critical success |
| 50% ≤ Rewind Percentage < 80% | Partial success with a consequence |
| 20% < Rewind Percentage < 50% | Partial failure |
| 20% or less | Critical failure |

On a partial success, the Branched Timeline opens, but roll a d10 for a negative consequence.

| d10 | Negative consequence |
|---|---|
| 1 | Nearby people are frightened. |
| 2 | Local authorities or security notice something is wrong. |
| 3 | The investigator is pursued. |
| 4 | The Investigator arrives in the right Time Unit, but in the wrong place. |
| 5 | The investigator arrives separated from allies or without an expected tool. |
| 6 | The Branched Timeline opens closer to the Now than planned; lower the target Time Unit by the Rewind Die result, without passing Time Unit 0. |
| 7 | The first action leaves visible evidence of the intervention. |
| 8 | The first action creates a minor conflict with the known Main Timeline. |
| 9 | An important witness changes behavior after seeing the investigator. |
| 10 | The first action creates a major conflict with the known Main Timeline. |

On a partial failure, the action fails and no stable Branched Timeline opens. The Rewind Die is still spent, but the player rolls a d10 for a small gain.

| d10 | Small gain |
|---|---|
| 1 | Reveal one sensory detail from a relevant Evidence entry, without naming the Evidence. |
| 2 | Confirm that one named person, place, object, or group appears in a relevant Fact. |
| 3 | Mark one Evidence entry as false, misleading, planted, or incomplete. |
| 4 | Reveal the Time Unit that hosts one relevant Fact, without revealing the Fact. |
| 5 | Reveal one Condition required by the target Fact, without saying whether it is already satisfied. |
| 6 | Reveal one missing Evidence type needed to prove or merge the target Fact. |
| 7 | If a Time Offender is involved, reveal one trace of their method, tool, route change, or awareness state. |
| 8 | Reveal the required earlier event in fictional terms: who must act, what must happen, or what object/place must exist before the target Fact can become true. Do not reveal internal Fact IDs. |
| 9 | Reveal one conflict that would be created if the Investigator forced this failed branch open. |
| 10 | Reveal one concrete person, place, object, or record the Investigator can investigate next, tied to a known Condition, Fact, Evidence, or Time Offender trace. |

On a critical failure, no stable Branched Timeline opens, no small gain is rolled, and the Rewind Die is spent.

## Branched Timelines

A Branched Timeline is an alternate causal execution. Facts inside it are real to the character who experiences them, but they are not true on the shared Main Timeline until the Branched Timeline merges.

Record each Branched Timeline with:

- owner;
- starting Time Unit;
- new or changed facts;
- evidence produced;
- conflicts;
- status.

Do not erase Branched Timelines. They matter for memory, stress, and final divergence.

## Merges

When a player attempts a merge, the Game Master checks what the Branched Timeline changes:

- created facts;
- removed facts;
- modified facts;
- changed conditions;
- broken dependencies;
- evidence that appears or disappears.

If the Branched Timeline still allows the Now to make sense, compatible changes can be added to the Main Timeline.

## Conflicts

### Minor Conflict

A minor conflict changes a local or non-essential detail.

The player chooses which version they want to impose, then makes a percentage action roll:

```text
final result = raw percentile d10 result - Mental Load
final result >= threshold = success
final result < threshold = failure
```

On success, their chosen version is applied. On failure, the opposite version is applied.

### Major Conflict

A major conflict breaks an essential fact or makes the mystery impossible.

Major conflicts cannot be solved by a roll. Players must create another cause, open an earlier corrective Branched Timeline, or change the situation so the core fact becomes possible again.

## Mental Load

At the end of each player's turn, recalculate Mental Load for that player:

```text
Mental Load
= turn modifier
```

The turn modifier is:

```text
turn modifier
= 30 x non-Merged Branched Timelines
+ 40 x unresolved major conflicts
+ 20 x unresolved minor conflicts
+ other active Mental Load penalties
```

The player must always keep Mental Load below `100` at the end of their turn. If the calculation reaches `100` or more, the character falls into madness and can no longer maintain coherence with the observable Now.

For a percentage action roll without its own threshold, use these thresholds:

| Difficulty | Threshold |
|---|---:|
| Very easy | 0 |
| Easy | 20 |
| Average | 50 |
| Difficult | 70 |
| Very difficult | 90 |
| Impossible | 100 |

Mental Load is always subtracted from the raw percentile result before comparing the final result to the threshold.

Non-Merged realities still exist in the character's memory. Too many non-Merged Branched Timelines make it harder to impose coherence.

## Fast Combat

All combat is resolved at human scale. Every attack that is declared and accepted by the fiction hits automatically. Do not roll to hit; roll only the damage die.

Each investigator starts with 10 Health.

| Attack category | Damage |
|---|---|
| Bare hands | d4 |
| Improvised object | d6 |
| Blade or non-lethal weapon | d8 |
| Lethal weapon | d10 |

When Health reaches 0, the target is out of the scene. The exact consequence depends on the weapon and the fiction: knocked out, badly wounded, dying, or dead.

## Ending the Game

The game ends when:

- the mystery is solved;
- all System energy represented by Rewind Dice is spent;
- unresolved major conflicts make the Now collapse;
- the Game Master calls final resolution.

Possible endings:

- **Complete convergence:** the mystery is solved and the Now is coherent.
- **Incomplete convergence:** the Now is coherent, but some truths remain unknown.
- **Psychological divergence:** reality is stable, but investigators remember too many impossible Branched Timelines.
- **Causal rupture:** the final Main Timeline is no longer coherent with the original Now, so reality diverges from the origin and the Investigators' reality is lost.

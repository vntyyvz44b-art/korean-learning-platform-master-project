# Learner model, mastery and placement

Status: design, not implemented. Numbers marked † are starting guesses to tune with real data.

## 1. What is tracked

One record for each **item × skill channel**.

- **Items:** word senses, grammar patterns, sound contrasts, sound-change rules, chunks, can-do tasks.
- **Channels:** `read` (see → meaning), `hear` (sound → meaning), `write` (meaning → typed), `speak` (meaning → said).

`먹다` can therefore be strong in `read` and unknown in `hear`. Evidence in one channel never raises another. It may only change which exercise is tried next.

## 2. Evidence

Every attempt is stored as an unchangeable event:

`time, item, channel, exercise type, context id, seen before?, result, error cause, response time, hints used, confidence (optional), evaluator, evaluator certainty`

All states are calculated from events, so the rules can be improved later without losing history.

## 3. States

| State | Requirement (per channel) |
|---|---|
| New | No evidence |
| Introduced | Presented |
| Recognised | Correct among options |
| Understood | Meaning shown without options |
| Recalled with help | Correct with a hint |
| Recalled | Correct, no hint |
| Controlled use | Correct in 3+† different sentence contexts |
| Spontaneous use | Used correctly in an open task that did not ask for it |
| Retained | Unaided success after 21+† days |
| Automatic | Retained, and fast for this learner in unfamiliar sentences, on 3+† separate days |

- `Retained` is a separate flag, since something can be retained without being used spontaneously.
- States can fall, quietly.
- Multiple choice can never take an item above *Recognised*.
- Hinted answers cannot count as independent. Uncertain machine judgements cannot raise a state.
- Speed is compared with the learner's own baseline for that input method, since typing Hangul slowly is not weak Korean.

## 4. Review scheduling

- FSRS sets intervals per item-channel. Target recall about 88%†.
- **Daily cap** from the time available. Reviews never exceed about 40%† of a session.
- When over the cap, keep: prerequisites of upcoming content, then frequent words, then items close to being forgotten. The rest is rescheduled without showing a debt.
- An item met in reading or conversation counts as evidence, so real use replaces reviews.

## 5. Error causes

`particle`, `conjugation`, `spelling`, `spacing`, `word choice`, `word order`, `missing word`, `register`, `honorific`, `tense/aspect`, `sound contrast`, `sound change`, `English transfer`, `slip`, `valid alternative`, `unknown`.

Spacing is reported but does not fail an answer. An error becomes a **pattern** after 3+† occurrences in different contexts. It then triggers a short lesson and contrast practice, and later a retest with unseen sentences at about 3 and 14 days†.

## 6. Placement

Short sittings covering words, patterns, sentences, reading, listening and speaking. Full design in `PLACEMENT_PLAN.md`; questions in `content/placement/blueprint.csv`.

- Simple rules over the concept graph, not a statistical test model, which would need data from many learners.
- Each skill gets its own result and confidence label. No overall score.
- **Testing out:** any concept can be challenged later with about five† unseen production items.

## 7. Daily planning

Inputs: minutes, sound allowed, speaking allowed, energy (optional), due reviews, weakest channels, listening debt.

| Session | Shape |
|---|---|
| 4 min | Capped reviews in sentences, plus one thing to produce |
| 10 min | Reviews, then one focused practice |
| 20–30 min | Reviews, new concept or listening cycle, output task |
| 60–90 min | Adds extended reading or listening, and a longer task |
| Custom / holiday | As above with breaks; more reading, listening and tasks, not more flashcards |

- **Silent mode:** never plays sound or asks for speech. It notes missed listening and speaking so sound sessions can rebalance.
- **Missed days:** the next session is normal length and opens with something easy.
- Free exploration is always allowed and counts as evidence.

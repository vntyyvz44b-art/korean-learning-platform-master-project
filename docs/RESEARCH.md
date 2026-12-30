# Research overview

Status: first pass complete, 2026-12-30. **Not finished:** see "Limits".

## Questions

1. Which methods best turn knowledge into usable Korean?
2. What specifically blocks English-speaking learners of Korean?
3. How should the curriculum be sequenced, and against which standard?
4. What do existing products do well and badly?
5. Can answers, speech and writing be judged reliably by software?
6. Which data, audio and tools may we legally use?
7. What must work with no AI service, no sound and no connection?

## Method

- Searches in English and Korean; meta-analyses preferred over single studies; active search for criticism of each finding.
- Every source graded for quality and for how far it was read (`SOURCES.md`).
- Technical claims tested where possible instead of quoted.

## Ten conclusions

1. **Skills must be trained and measured separately.** The most consequential finding for the data model.
2. **Explicit grammar teaching is efficient, but knowing a rule is not using it.** Timed, meaningful use is the bar.
3. **Listening needs its own spine.** Korean spelling and sound diverge, so reading ability hides listening gaps. This matches the user's described profile.
4. **Korean three-way consonants need direct ear training,** including the pitch cue. A few hours is enough before gains level off, and speaking needs separate practice.
5. **There is no agreed textbook sequence to copy.** The national standard gives coverage, with openly licensed graded lists; we design the order.
6. **Review overload is a leading complaint about spaced repetition.** Capping it is a core feature.
7. **FSRS is sensible, not special.** Its advantage over a trivial baseline is small in its own benchmark.
8. **Software cannot fully judge open Korean yet.** Our test: a leading analyser reads `덥어요` and `더워요` identically. A regenerate-and-compare step caught 11 of 17 errors and flagged 3 of 29 valid sentences.
9. **Generic AI correction of Korean is not authoritative.** It must be labelled as a suggestion.
10. **No app has been independently shown to teach Korean speaking.** The product must measure itself honestly.

## Things the brief did not mention

- **Use the study already done.** Import Anki history and mark textbook chapters covered, so placement starts from evidence. **Update:** dropped at the learner's request; the test adapts instead.
- **Listening debt.** Silent sessions build reading and writing only. The app should record that and rebalance when sound is possible.
- **Repeating heard sentences** as a speaking test. Validated for Korean (L17), short, and possible without AI. The learner compares the recording against a checklist.
- **Your own voice over time.** Repeat the same speaking task every few months. More convincing than any score.
- **Texting Korean as its own genre.** Dropped spacing, ㅋㅋ, ㅠㅠ, 넘, -당, 반말. Needed for idol messages.
- **Real people.** An app cannot supply unpredictable human conversation. Prepare for it, with tutor-ready summaries of recurring errors.
- **Graduation.** Success means a shrinking share of time inside the app.
- **Review by a native speaker.** The largest risk to accuracy. AI-written Korean checked only by AI is not "reviewed". **Update:** no reviewer is available, so lessons are built from attested dictionary sentences instead.

## Where the brief is changed

| Request | Change | Reason |
|---|---|---|
| Ten learning environments | One exercise engine and learner model, with environments as views onto it | Avoids ten shallow products |
| Korean Thinking Mode | A property of exercises across the app | No evidence for a separate effect |
| Korean World with coins and an avatar | Kept, and taken more seriously as a *game*. Starts as small illustrated scenes; places open by demonstrated ability; coins come from completing tasks and buy cosmetics | Entertainment games outperformed educational ones (L14), and goal-oriented dialogue works best (L11) |
| Pronunciation, rhythm and intonation scores | Record-and-compare plus narrow checks first | No reliable evidence for scoring this learner's speech |
| 18-part placement | Same coverage, spread over several short sittings | One sitting would measure fatigue |
| Advanced curriculum | Built only after the beginner band proves itself | Quality over volume |

## Limits

- Key sources were read directly after access was opened. About half the papers are still known only from summaries. TOPIK's site loaded but was not mined.
- No competitor app was used hands-on. "Plumi world" could not be identified; the learner confirmed they mean a pixel video-game style.
- Learner forums and Korean teacher communities were barely covered.
- The Kiwi test used 46 sentences written by the AI developer.
- Interleaving, motivation, fossilisation and mastery learning need their own searches.

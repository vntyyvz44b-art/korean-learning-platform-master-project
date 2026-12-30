# Technical architecture (proposal)

Status: proposed. Nothing is built.

## Shape

An installable, local-first web app, in TypeScript. It works on phone, tablet and computer from one codebase, without an app store.

```
apps/web         Screens only. React + Vite, installable, offline
packages/engine  Learning logic: evidence, mastery, planner, placement, scheduling
packages/korean  Hangul tools, conjugator, sound-change rules, answer checking
packages/content Lessons as data files, with schemas and review status
tools/           Content checks and audio build (Python, Kiwi). Never shipped
services/ai      Optional small server holding AI keys. Added in Phase 6
```

`engine` and `korean` contain no screen code and do no network access, so they can be tested alone and reused.

## Main choices

| Need | Choice | Reason |
|---|---|---|
| Storage | IndexedDB via Dexie, event log | Offline; history can be recalculated |
| Data safety | Install to home screen, request persistent storage, regular export file | Safari may clear a normal website's storage after 7 days (T8) |
| Several devices | File export first; sync later | Sync requires accounts and a server |
| Review timing | ts-fsrs behind our own interface | Replaceable |
| Korean analysis | Own rule-based conjugator in the app; Kiwi in build tools | See below |
| Speech output | Pre-generated or recorded files; device voice as marked fallback | Device voices vary |
| Speech input | Record and play back locally. Recognition optional, with consent | Browser recognition may send audio away (T7) |
| AI | Optional, server-side only | Cost, privacy, reliability |

## Answer checking

Tests in `spikes/kiwi-answer-checking` show an analyser cannot be the judge. Checking runs in this order:

1. **Normalise** spacing, punctuation and Unicode.
2. **Answer pattern.** Each exercise defines slots with allowed variants (optional subject, 은/는 or 이/가 where both work, contracted or not). A match is *correct*.
3. **Known errors.** Conjugator-generated and hand-listed mistakes give specific feedback.
4. **Near miss.** Small differences are located, and the learner is asked to retry.
5. **Otherwise: "I can't tell".** Show model answers, let the learner compare and self-mark. This does not change mastery upwards. The answer is saved for review.
6. **AI opinion,** if enabled, is labelled as a suggestion and recorded as uncertain.

Open writing uses steps 3 and 5, plus 6 if available. The five labels (incorrect, understandable but unnatural, natural, alternative, wrong register) need a person or AI; rules alone cannot judge naturalness.

**Kiwi in the browser:** the WebAssembly file is 5.7 MB, but the Python model package is 121 MB on disk. A download that size is unsuitable by default on a phone. Lessons are analysed at build time. Free-text import may offer it as an optional download, after measurement.

## Privacy and security

- No account for the first versions. Everything stays on the device.
- Recordings stay local, with delete-one and delete-all controls. Default retention 30 days unless saved to the portfolio.
- No analytics. No keys in the client.
- AI chat, when added: off by default, explains what is sent, no real names needed, age-appropriate limits.

## Open questions

- Audio, free sources only. Lesson lines: Supertonic 3 (T13), made in advance, checked clip by clip and labelled as computer voices (`spikes/free-voices`). Ear training still needs 2–4 real voices; FLEURS (T14) covers plain and aspirated openings; tense sounds have no confirmed source.
- A spoken-Korean frequency source with a clear licence.
- 한국어기초사전 text is CC BY-SA 2.0 KR, so derived content must carry the same licence. Kept in a separate package. Its audio is not used (T11).
- ts-fsrs major version, 5.x or 6.x, chosen at Phase 3.

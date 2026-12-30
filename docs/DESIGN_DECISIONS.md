# Design decisions

Add new entries. Do not rewrite old ones; mark them superseded.

| # | Date | Decision | Why | Would change if |
|---|---|---|---|---|
| 1 | 2026-12-30 | Track each item separately for read, hear, write, speak | Practice is skill-specific (L6) | Data show strong transfer for this learner |
| 2 | 2026-12-30 | Store events; calculate states | Rules will change | – |
| 3 | 2026-12-30 | One engine with environments as views | Avoid ten shallow products | – |
| 4 | 2026-12-30 | FSRS behind an interface | Good enough, open; edge over baseline small (T1) | Better simple option |
| 5 | 2026-12-30 | Cap reviews; hide debt | Main spaced-repetition complaint | Retention falls too far |
| 6 | 2026-12-30 | Answers are sets of variants; "I can't tell" is allowed | Kiwi test; flexible Korean | Reliable open evaluator appears |
| 7 | 2026-12-30 | No overall pronunciation score | No sound basis found | Validated tool for learner Korean |
| 8 | 2026-12-30 | National standard for coverage, own sequence | Textbooks disagree (K10) | – |
| 9 | 2026-12-30 | 해요체 first; 반말 recognition in band 1 | Useful and polite; learner's goals | Reviewer objects |
| 10 | 2026-12-30 | Local-first web app, no accounts at first | Privacy, offline, cost | Learner needs sync early |
| 11 | 2026-12-30 | AI optional | Cost and unreliability | – |
| 12 | 2026-12-30 | "Thinking in Korean" is an exercise property | No separate evidence | Evidence found |
| 13 | 2026-12-30 | Korean World starts as small scenes; coins from tasks, cosmetics only | Education first | Learner testing |
| 14 | 2026-12-30 | Only a qualified human can mark Korean `reviewed` | AI checking AI is not validation | – |
| 15 | 2026-12-30 | First build is one narrow slice across all skills | Tests the riskiest assumptions early | – |
| 16 | 2026-12-30 | Ear training is short and finite (about 400 min), 2–4 voices first | L2: plateau; extra voices gave beginners no benefit | Learner's own data differ |
| 17 | 2026-12-30 | Conversation practice is goal-oriented | L11 | – |
| 18 | 2026-12-30 | Bands 1–2 must cover official levels 1–2; enforced by script. First draft placed several items too late and was corrected | K1b | Reviewer advises otherwise |
| 19 | 2026-12-30 | Supersedes the reviewer requirement behind 14: lessons are built from attested dictionary sentences, with status per line. 14's ban on AI setting `reviewed` stands | The learner has no reviewer | A Korean speaker becomes available |
| 20 | 2026-12-30 | No spending. No paid voices, AI or hosting | Learner's decision | Learner changes it |
| 21 | 2026-12-30 | Phone and tablet first, touch-sized controls | Learner's devices | – |
| 22 | 2026-12-30 | Korean World is original pixel art with an openly licensed pixel Hangul font. Lesson text keeps a normal, readable font | Learner's preference; small pixel Hangul is hard to read | Learner testing |
| 23 | 2026-12-30 | Dictionary data and units built from it are CC BY-SA 2.0 KR, kept apart from app code. Dictionary audio is not used | Licence; institute's reported reply (T11) | Written permission |
| 24 | 2026-12-30 | Verify conjugation and sound rules against the dictionary's inflected forms | Authoritative and large | – |
| 25 | 2026-12-30 | Lesson lines use Supertonic 3 voices, generated in advance, each clip checked by two recognisers, labelled as computer voices. Never used for 개/깨 or 달/탈/딸 type ear training | Free; most lines recognised; confusable sounds not proven (T13) | Learner finds them unclear; real recordings become available |
| 26 | 2026-12-30 | Placement marks inferred patterns *likely*, never known, and checks them in early practice | Simulation: inference hid about 18% of an uneven learner's gaps | Real results show inference is safe |
| 27 | 2026-12-30 | Hallym syllable set not used; its creator will not be contacted | Learner's decision; licence asks for notice before use | Learner changes it |
| 28 | 2026-12-30 | No history questions in placement; it finds its own starting unit | Learner's decision. Simulation: shorter for beginners, no less accurate | – |
| 29 | 2026-12-30 | "I don't know" ends a pattern at once, with no second question. A pattern whose answers could not be judged is shown as *unclear*, not as a gap | Halves the test for a new learner in simulation; an unjudged answer is not evidence of a gap | Trial results show people say it too readily |
| 30 | 2026-12-30 | Practice gives a hint for the exact mistake before the answer, and repeats a miss once at the end | Prompted self-correction beats being handed the answer (L9) | Learner finds it tiring |
| 31 | 2026-12-30 | Good Korean that avoids the target pattern is never a miss; the page asks for the pattern again | Marking natural Korean wrong would teach something false | – |
| 32 | 2026-12-30 | Practice records are events that are only added. Two devices are merged by keeping both | Nothing is lost when phone and tablet are both used | – |
| 33 | 2026-12-30 | Which patterns a learner lacks is personal. File names, page text and notes here stay neutral about it | The repository is public | – |

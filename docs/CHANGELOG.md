# Changelog

## 2026-12-30: Phase 0, first pass
- Research documents, educational design drafts, architecture proposal, roadmap.
- Kiwi experiment: 11/17 errors flagged, 3/29 valid sentences flagged (`spikes/kiwi-answer-checking`).
- Official graded word and grammar lists added (`data/reference`).
- Curriculum graph, second draft: 77 concepts covering all 90 official level 1–2 items. `python3 tools/check_curriculum.py` reports 0 problems.
- Key sources first seen as summaries were read directly and corrected.
- No application code.

## 2026-12-30: evidence-based content
- New content statuses, since no Korean reviewer is available. Roadmap criteria changed to match.
- `tools/build_corpus.py`: extracts examples from the national learner's dictionary.
- `docs/UNIT_PLAN.md`: 12 units covering every band 1 concept once.
- Units 1 and 4: 18 attested, 5 adapted, 4 composed and 1 withheld line; 9 answer patterns tested on 47 answers.
- `python tools/check_units.py`: 0 problems. Injected faults (changed quotation, wrong conjugation, over-permissive answer, missing concept) were all caught.

## 2026-12-30: free voice test
- Ten Supertonic 3 voices tested on 88 clips each with two recognisers. Method, numbers and limits in `spikes/free-voices`.

## 2026-12-30: search for ear-training recordings
- Seven sources assessed, FLEURS tested on 336 clips. Tense sounds remain without a source. See `spikes/ear-training-audio`.

## 2026-12-30: placement plan
- `docs/PLACEMENT_PLAN.md`, one planned question type for all 77 concepts, and `tools/simulate_placement.py` (results in `content/placement/simulation.txt`).
- `check_curriculum.py` now also checks that placement covers every concept once.
- OSF and Hallym recordings ruled out for ear training.

## 2026-12-30: placement pattern questions
- 74 questions for 37 beginner patterns in `content/placement/patterns.yaml`, judged as right, right with a spelling note, wrong with a cause, or can't tell.
- `check_units.py` tests them on 470 sample answers. History sitting removed; word sample cut from 40 to 30 per level.

## 2026-12-30: placement trial page
- `trial/`: a private page for the 74 pattern questions, for phone and tablet. Not the app.
- The page's judge agrees with all 470 sample answers. Invented learners who say "I don't know" need about 12 questions (new), 23 (studied), 26 (patchy) or 29 (finished); see `tools/test_trial.mjs`.
- Browser test covers going back, resuming on another device, disagreeing, restarting and working without shared storage. The storage in that test is simulated; real storage was checked separately with one record.

## 2026-12-30: marking faults fixed after the first real use
- Four questions (`g21-1`, `g21-2`, `g25-1`, `g25-2`) had mistake patterns that also fitted correct answers, so a correct variant not on the list could be marked wrong. Fixed; `check_units.py` now rejects any such pattern.
- New cause "missing word". 인분 accepted as a counter for food portions (listed in the learner's dictionary).
- `shows:` lets one answer count against another pattern: a wrong counter stops numbers being called *likely*.
- Scattered gaps are no longer summed up as "Start with" one unit.

## 2026-12-30: pattern practice page
- `practice/`: seven short written lessons with reviews on later days, for phone and tablet. Content in `content/practice/patterns.yaml`: 28 attested examples, 15 choices, 90 typed questions, 28 of them kept unseen for reviews.
- `check_units.py` covers it: 287 sample answers judged as expected, examples quoted word for word, word forms supported, no answer shared with placement.
- `tools/test_practice.mjs`: 457 checks, 0 problems. `tools/test_practice_page.cjs`: every lesson completed in a browser, resuming on a second device, next-day review. Shared storage is simulated there; the real one was checked separately with one record.
- The evidence rule now also supports -(으)세요, past and regular 하다 forms by their parts.

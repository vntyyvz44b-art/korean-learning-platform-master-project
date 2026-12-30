# Testing

No product code exists yet. In place now: `python3 tools/check_curriculum.py` (broken links, duplicates, loops, band order, coverage of the national standard's levels 1–2), and `python tools/check_units.py` (unit order, sources quoted word for word, frame evidence, vocabulary level, spelling, and each answer pattern against listed right and wrong answers).

| Layer | What must be true |
|---|---|
| Korean tools | Conjugator and sound rules match the dictionary's listed inflected forms and pronunciations; every mismatch explained |
| Answer checking | Every exercise accepts its listed variants and rejects its listed errors. Track wrongly rejected answers above all: they damage trust most. |
| Learner model | Simulated learners: strong reader with weak listening; guesser; returning after 60 days. Multiple choice alone never exceeds *Recognised*. |
| Planner | Never exceeds minutes; silent mode never yields audio or speech; reviews respect the cap |
| Placement | Simulated learners with known gaps are placed correctly; stopping and resuming loses nothing |
| Content | All rules in `CONTENT_STANDARDS.md` |
| App | Offline use, storage survival, export and re-import, keyboard, screen reader, text size, dark mode, on phones and tablets, iPhone/iPad/Android |
| Learning | Unseen material at 4 and 12 weeks, by skill |

Test numbers are recorded in `CHANGELOG.md` with the command used.

# Spike: can Kiwi judge learner answers?

Run with `pip install kiwipiepy==0.26.0`, then `python 02_roundtrip.py`. Output is saved in `02_output.txt`.
Throwaway research code. Not part of the product. The test sentences were written by the AI developer, not sampled from learners.

- **Parsing alone is unsafe.** `덥어요` and `더워요` give identical analyses, as do `듣어요` and `들어요`.
- **Parse, regenerate, compare surfaces** flags 11 of 17 errors. One of the 11 suggests a wrong correction (`의사이에요` -> `의사에요`; the right form is `의사예요`).
- **Missed:** `뭐에요`, `도와줄께요`, `않 가요`, `안되요`, `학생예요`, `어려워은`.
- **Flagged though valid:** 3 of 29, all uncontracted forms (`가시었어요`, `공부하였어요`, `되어요`).
- **Not tested:** particle choice, tense/adverb agreement, register. `저는 커피가 좋아해요` parses without complaint.

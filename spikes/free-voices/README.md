# Test of free Korean voices (2026-12-30)

**Question:** can free voices speak our lesson lines correctly enough to use?

**Answer: yes for lesson lines, provided each clip is checked. No for ear training.** How natural they sound has not been judged by anyone.

## Voice
Supertonic 3 (Supertone Inc.), 8-bit version from the sherpa-onnx releases, 145 MB unpacked, 10 preset voices. Pitch and file order indicate F1–F5 = 0–4 and M1–M5 = 5–9. Model licence OpenRAIL-M: free, no claim on the output, but machine-made audio must be labelled as such.

## Method
Ten voices each spoke 27 lesson lines, 12 sound-change sentences, 10 slowed lines (0.75×) and 39 easily confused words. Two unrelated recognisers (Zeroth-type zipformer, SenseVoice) transcribed them. Raw scores: `results.txt`.

## Results
| Measure | Range over voices |
|---|---|
| Lesson lines, characters misheard | 4.0–7.1% (zipformer), 1.2–6.3% (SenseVoice) |
| Lesson lines fully right for at least one recogniser | 20–25 of 27 |
| Sound-change sentences, same test | 11–12 of 12 |
| Confusable words heard correctly by at least one | 35–37 of 39 |
| Slowed lines, same test as lines | 7–9 of 10 |
| Clipped audio | 0 |

- Recognisers are imperfect judges. On four real recordings that ship with the first one, it misheard 2 of 76 characters and the second misheard 5.
- 에마 was heard as 엠마 in every voice, the commoner spelling of the name; this looks like recogniser habit.
- 깨 was misheard in all ten voices and 탈 in four. The fault could lie with voice or recogniser; that uncertainty alone rules these voices out for teaching 개/깨 or 달/탈/딸.
- Output varies between runs: voice 4 (F5) scored 25 of 27 lesson lines fully right, then 22 of 27 when everything was generated again.
- Two voices had the price line 만 이천 원 misheard by both recognisers, so clips must be checked one by one.
- Generation ran at about 0.4 seconds per second of speech on one processor thread, with four running at once. Clips will be made in advance, not on the learner's device.

## Not usable
- KSS voice (Mimic3): this runtime cannot process Korean text for it.
- MeloTTS-Korean and the Zeroth-Korean recordings: download sites blocked here; untested.
- The learner's own phone or tablet voice: can only be tested on that device.

## Run
`test_voices.py <models dir> <out dir> 0 1 2 …`, then `score.py <out dir>`. Models come from the sherpa-onnx `tts-models` and `asr-models` releases, unpacked into `m_s3`, `m_zk`, `m_sv`.

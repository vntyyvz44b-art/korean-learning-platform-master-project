# Curriculum map

Status: draft, matched to the official standard; no Korean teacher has reviewed it. Units are in `UNIT_PLAN.md`. Checked for broken links and loops by `tools/check_curriculum.py`.

## Bands

Comparisons with TOPIK and CEFR are loose (see `KOREAN_CURRICULUM_RESEARCH.md`).

| Band | Roughly | Can do | New focus | English support |
|---|---|---|---|---|
| 0 Sound and script | pre-TOPIK 1 | Read any syllable aloud; hear basic contrasts | Hangul, contrasts, linking | Full |
| 1 Survival | TOPIK 1 | Introduce, order, shop, ask simple questions | 해요체, core particles, present/past | Full |
| 2 Everyday | TOPIK 2 | Tell short stories, make plans, text a friend | Connectors, 반말, modifiers, honorific basics | Instructions partly Korean |
| 3 Independent | TOPIK 3 | Handle most daily situations; follow clear vlogs | Reported speech, reasons, nuance endings | Hints only |
| 4 Social | TOPIK 4 | Discuss opinions; follow variety shows with effort | Discourse, implied meaning, written style | Korean definitions first |
| 5 Broad | TOPIK 5 | Read novels, news; argue a case | Hanja families, abstract topics, idiom | On request |
| 6 Refined | TOPIK 6 | Adapt style; humour, literature, work | Style, genre, specialised language | On request |

## Strands in every unit

Sound · vocabulary with collocations · pattern · listening · reading · speaking · writing · register and culture · closing task

## Foundation graph (bands 0–2, second draft)

- **Needs:** prerequisites that must be usable first.
- **Std:** item numbers in `data/reference/standard_grammar.csv`, the Korean national standard. Level 1 is items 1–45, level 2 is 46–90. **All 90 are covered**, and the checker enforces this.
- The first draft, made before the official list could be opened, had placed `-고`, `-지만`, `-아/어서`, `-(으)니까`, `-고 있다` and others too late. They are now in band 1.
- Concepts without a number are additions: sounds, irregular verbs, numbers, verb frames, 반말, texting and tasks. `-(으)ㄹ 거예요` is also one: it is not listed under that form in levels 1–2.
- Row order is not teaching order. Band 1 is large and will be split into units.

| ID | Concept | Band | Needs | Purpose | Std |
|---|---|---|---|---|---|
| s01 | Hangul letters and blocks | 0 | - | Read and type | - |
| s02 | Final consonants (받침), seven sounds | 0 | s01 | Read aloud | - |
| s03 | 평음 / 격음 / 경음 contrast | 0 | s01 | Hear 불, 풀, 뿔 | - |
| s04 | Vowel contrasts: ㅓ/ㅗ, ㅡ/ㅜ | 0 | s01 | Hear 걸, 골 | - |
| s05 | Linking (연음) | 0 | s02 | Hear 한국어 as 한구거 | - |
| s06 | Nasalisation (비음화) | 1 | s05 | Hear 합니다 as 함니다 | - |
| s07 | Tensification (경음화) | 1 | s03,s05 | Hear 학교 as 학꾜 | - |
| s08 | ㅎ weakening and aspiration | 1 | s05 | Hear 좋아요 as 조아요 | - |
| s09 | Liquid assimilation (유음화) | 2 | s06 | Hear 신라 as 실라 | - |
| g01 | 이에요/예요 (is) | 1 | s02 | Introduce | 17 |
| g02 | 은/는, topic and contrast | 1 | g01 | Say what you are talking about | 5 |
| g03 | 이/가, identifying | 1 | g01 | Answer "who/which?" | 1 |
| g04 | 이/가 아니에요 | 1 | g01,g03 | Correct a mistake | 37 |
| g05 | 있어요/없어요 | 1 | g03 | Have, exist | - |
| g06 | 해요체 present, regular | 1 | s05 | Describe routines | 36 |
| g07 | 을/를 | 1 | g06 | Say what you do | 7 |
| g08 | Verb frames: 좋다 / 좋아하다 | 1 | g03,g07 | Likes | - |
| g09 | 에 (place, destination, time) | 1 | g05,g06 | Where, when | 11 |
| g10 | 에서 (place of action, from) | 1 | g09 | Where you do things | 13 |
| g11 | 안 / -지 않다 | 1 | g06 | Negate | 41 |
| g12 | Numbers and counters | 1 | s02 | Buy, count, tell time | - |
| g13 | -(으)세요, requests | 1 | g06 | Ask politely | 32 |
| g14 | 주세요 with objects | 1 | g07,g12,g13 | Order | - |
| g15 | Past -았/었- | 1 | g06 | Tell what happened | 21 |
| g16 | ㅂ, ㄷ, ㅡ, 르 irregulars | 1 | g06 | 더워요, 들어요, 바빠요, 몰라요 | - |
| g17 | -고 싶다 | 1 | g07 | Wants | 38 |
| g18 | -(으)ㄹ 거예요 | 1 | g06 | Plans | - |
| g19 | 하고 / (이)랑 / 와/과 | 1 | g02 | With, and | 2,8,15 |
| g20 | 도 / 만 | 1 | g02,g03 | Also, only | 6,16 |
| g21 | 부터 / 까지 | 1 | g09 | Ranges of time and place | 3,10 |
| g22 | (으)로 (direction, means) | 1 | g09 | By bus, to the left | 9 |
| g23 | 에게 / 한테 | 1 | g07 | Give to, say to | 12,18 |
| g24 | 의 and possession | 1 | g01 | Whose | 14 |
| g25 | 보다 | 1 | g02 | Compare | 19 |
| g26 | 못 / -지 못하다 | 1 | g11 | Cannot | 43 |
| g27 | -(으)ㄹ 수 있다/없다 | 1 | g06 | Ability, possibility | 42 |
| g28 | -고 (and); -고요 | 1 | g06 | Link and add | 23,34 |
| g29 | -지만 | 1 | g06 | But | 27 |
| g30 | -아/어서 (reason, sequence) | 1 | g15,g16 | Explain why | 26 |
| g31 | -(으)니까 | 1 | g15 | Reason with suggestion | 24 |
| g32 | -(으)러 / -(으)려고 | 1 | g09 | Purpose, intention | 25,28 |
| g33 | -고 있다 | 1 | g28 | Ongoing action | 39 |
| g34 | -아/어야 되다/하다 | 1 | g16 | Obligation | 40 |
| g35 | -(으)ㄹ까요? / -(으)ㅂ시다 | 1 | g06 | Suggest | 31,35 |
| g36 | -겠- | 1 | g06 | Intention, guess, set phrases | 20 |
| g37 | -기 전에 / -(으)ㄴ 후에 | 1 | g15 | Before, after | 44,45 |
| g38 | -(으)시- and 께서 | 1 | g13,g15 | Speak about elders | 4,22 |
| g39 | 합니다체: 습니다/습니까/(으)십시오 | 1 | s06,g06 | Announcements, formal talk | 29,30,33 |
| g40 | 반말, understanding | 1 | g06 | Read friendly messages | 36 |
| g41 | 반말, producing | 2 | g40,g15 | Text a friend | - |
| g42 | -(으)면 | 2 | g18 | Conditions | 58 |
| g43 | -는데 (background, contrast, reaction) | 2 | g29 | Set the scene | 57,71 |
| g44 | Noun modifiers -는/-(으)ㄴ/-(으)ㄹ | 2 | g15,g16 | Describe people, things | 63,64,65,66 |
| g45 | Nominalising: -기, -(으)ㅁ, -는 것 | 2 | g44 | Talk about activities | 62,67,79 |
| g46 | -아/어 보다 / -(으)ㄴ 적이 있다 | 2 | g15,g44 | Experience, trying | 81,85 |
| g47 | -(으)ㄹ게요 / -(으)ㄹ래요 | 2 | g18 | Promise, preference | 69,73 |
| g48 | -네요 / -군요 / -지요 | 2 | g15 | React, check | 68,70,72 |
| g49 | -아/어 주다 | 2 | g23,g14 | Favours | 87 |
| g50 | -아/어도 되다 / -지 말다 | 2 | g13 | Permission, prohibition | 88,89 |
| g51 | -(으)ㄹ 때 / -는 동안 | 2 | g44 | When, while | 80,83 |
| g52 | -(으)면서 / -다가 | 2 | g28 | Together, interrupted | 59,61 |
| g53 | -기 때문에 | 2 | g45,g30 | Formal reason | 75 |
| g54 | -기로 하다 / -게 되다 | 2 | g45 | Decide, turn out | 74,76 |
| g55 | -는 것 같다 | 2 | g44 | Seems, soft opinions | 77 |
| g56 | -아/어 있다 | 2 | g33 | Resulting state | 86 |
| g57 | -(으)ㄴ 지 | 2 | g44 | Time since | 78 |
| g58 | -게 (purpose, manner) | 2 | g06 | So that | 60 |
| g59 | -(으)ㄹ까 보다 / -(으)ㄹ 수밖에 없다 | 2 | g27,g35 | Leaning, no choice | 84,90 |
| g60 | -거나 / (이)나 | 2 | g07 | Or | 55,56 |
| g61 | 마다 / 밖에 / 처럼 | 2 | g11,g20 | Every, only, like | 47,48,49 |
| g62 | 께, 에게서/한테서, 에게로, 에서부터, 에다가 | 2 | g23,g21,g38 | Finer particles | 46,50,51,52,53,54 |
| g63 | -(으)ㄹ 것 in written instructions | 2 | g39 | Read notices | 82 |
| c01 | Texting style: ㅋㅋ, ㅠㅠ, dropped particles | 2 | g40 | Idol and friend messages | - |
| t01 | Task: introduce yourself | 1 | g02,g04 | Closing task | - |
| t02 | Task: order in a café | 1 | g14,s06 | Closing task | - |
| t03 | Task: tell yesterday's story | 1 | g28,g30,g10 | Closing task | - |
| t04 | Task: plan by text with a friend | 2 | g41,g47,c01 | Closing task | - |

Each concept will also carry vocabulary, contrast partners, common errors, assessment items and review status.

## Vocabulary

Coverage list: `data/reference/standard_vocabulary.csv`, with 735, 1,100, 1,655, 2,200, 2,365 and 2,580 words at levels 1–6. It gives levels, not frequency, so order within a level comes from unit topics, the learner's goals and a spoken-frequency source still to be found.

## Contrast sets (taught apart, practised together)

은/는–이/가 · 에–에서 · 좋다–좋아하다 · -아/어서–(으)니까 · -(으)ㄹ 거예요–겠–(으)ㄹ게요 · 안–못 · -(으)러–(으)려고

"""Synthesise Korean with free voices and check it with two speech recognisers.

Usage: test_voices.py <models dir> <out dir> <voice> [<voice> ...]
       test_voices.py <models dir> <out dir> --human     (control: real recordings)
Voices: 0-4 = F1-F5, 5-9 = M1-M5 (Supertonic 3 presets). Needs: sherpa-onnx numpy soundfile pyyaml

Agreement shows the words are recognisable. It does not show natural rhythm or intonation.
"""
import json, re, sys, time
from pathlib import Path
import numpy as np, sherpa_onnx as so, soundfile as sf, yaml
from textdiff import cer, norm

ROOT = Path(__file__).resolve().parents[2]
M, OUT, VOICES = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]

# Three-way consonants, plain-tense pairs and close vowels. Neutral frame, so the
# recogniser gets little help from context.
PAIRS = ["불 풀 뿔", "달 탈 딸", "방 빵", "공 콩", "자다 차다 짜다", "사다 싸다", "굴 꿀", "비다 피다 삐다",
         "개 깨", "도끼 토끼", "거리 고리", "벌 볼", "어리 오리", "글 굴", "살 쌀", "정 종", "반 밤 방"]
FRAME = "이 단어는 {}입니다."
# Spelling differs from sound (linking, nasals, ㄴ/ㄹ, aspiration, palatalisation, tensing).
SOUND = ["한국말을 배워요.", "작년에 만났어요.", "같이 갈까요?", "신라 시대의 물건입니다.", "축하합니다.", "음식이 맛없어요.",
         "꽃이 많네요.", "못 해요.", "십육 층에 살아요.", "독립문역에서 내리세요.", "설날에 뭐 해요?", "좋은 책을 읽었어요."]

def lines():
    out = []
    for f in sorted((ROOT / "content/units").glob("*.yaml")):
        u = yaml.safe_load(f.read_text("utf-8"))
        out += [x["ko"] for x in u["dialogue"] + u["more_examples"] if x["status"] != "pending"]
    return list(dict.fromkeys(out))

def one(pattern): return str(next(iter(sorted(M.glob(pattern)))))

def tts_for(v):
    g = lambda n: one(f"m_s3/*/{n}")
    m = so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(
        duration_predictor=g("duration_predictor*.onnx"), text_encoder=g("text_encoder*.onnx"),
        vector_estimator=g("vector_estimator*.onnx"), vocoder=g("vocoder*.onnx"), tts_json=g("tts.json"),
        unicode_indexer=g("unicode_indexer.bin"), voice_style=g("voice.bin")), num_threads=1)
    return so.OfflineTts(so.OfflineTtsConfig(model=m))

z = lambda n: one(f"m_zk/*/{n}-epoch-99-avg-1.int8.onnx")
RECS = {"zipformer": so.OfflineRecognizer.from_transducer(encoder=z("encoder"), decoder=z("decoder"), joiner=z("joiner"),
                                                        tokens=one("m_zk/*/tokens.txt"), num_threads=1),
        "sensevoice": so.OfflineRecognizer.from_sense_voice(model=one("m_sv/*/model.int8.onnx"),
                                                        tokens=one("m_sv/*/tokens.txt"), language="ko", use_itn=False, num_threads=1)}

def hear(samples, rate):
    samples = np.concatenate([np.zeros(rate // 3), samples, np.zeros(rate // 2)]).astype(np.float32)
    res = {}
    for n, r in RECS.items():
        s = r.create_stream(); s.accept_waveform(rate, samples); r.decode_stream(s); res[n] = s.result.text
    return res

OUT.mkdir(parents=True, exist_ok=True)
if VOICES == ["--human"]:
    for l in Path(one("m_zk/*/test_wavs/trans.txt")).read_text("utf-8").splitlines():
        n, t = l.split(" ", 1); a, r = sf.read(M / "m_zk" / Path(one("m_zk/*/test_wavs")).parent.name / "test_wavs" / n, dtype="float32")
        print(t, "|", {k: (v, cer(t, v)) for k, v in hear(a, r).items()})
    sys.exit()

for v in VOICES:
    tts = tts_for(v); rows = []; used = dur = 0
    jobs = [("line", t, 1.0) for t in lines()] + [("sound", t, 1.0) for t in SOUND] + [("slow", t, 0.75) for t in lines()[:10]]
    jobs += [("pair", FRAME.format(w), 1.0) for p in PAIRS for w in p.split()]
    (OUT / v).mkdir(exist_ok=True)
    for i, (kind, text, speed) in enumerate(jobs):
        g = so.GenerationConfig(); g.sid = int(v); g.num_steps = 8; g.speed = speed
        g.extra["lang"] = "ko"
        t0 = time.time(); a = tts.generate(text, g); used += time.time() - t0
        x = np.array(a.samples, dtype=np.float32); dur += len(x) / a.sample_rate
        sf.write(OUT / v / f"{i:03}_{kind}.wav", x, a.sample_rate)
        h = hear(x, a.sample_rate)
        rows.append({"voice": v, "kind": kind, "text": text, "sec": len(x) / a.sample_rate, "peak": float(abs(x).max()), "heard": h,
                     "err": {k: [int(n) for n in cer(text, y)] for k, y in h.items()}})
    (OUT / f"{v}.json").write_text(json.dumps({"rtf": used / dur, "rows": rows}, ensure_ascii=False, indent=0), "utf-8")
    print(v, "done", round(used / dur, 2))

"""Build a graded pool of sentences written by Korean lexicographers.

Source: 국립국어원 한국어기초사전 XML (text CC BY-SA 2.0 KR).
Usage:  python tools/build_corpus.py <folder of krdict xml> <output folder>
Needs:  pip install kiwipiepy==0.26.0 defusedxml

Each sentence or dialogue gets the lowest national-standard level (1-6) that
covers all its words, or 0 if a word is outside the list. Word matching ignores
homonym numbers, so a level is an estimate, not a guarantee.
"""
import collections, csv, io, json, os, re, sys
from pathlib import Path
from defusedxml.ElementTree import iterparse
from kiwipiepy import Kiwi

ROOT = Path(__file__).parent.parent
CONTENT = {"NNG", "NNP", "NNB", "NR", "NP", "VV", "VA", "VX", "MM", "MAG", "MAJ", "IC", "XR"}

def load_levels():
    levels = {}
    with open(ROOT / "data/reference/standard_vocabulary.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for w in re.split(r"[/∙·‧・]", r["word"]):
                w = re.sub(r"\d+", "", w).strip()
                if w:
                    levels[w] = min(levels.get(w, 9), int(r["level"]))
    return levels

def feats(el):
    return {f.get("att"): f.get("val") for f in el.findall("feat")}

def read(folder):
    for path in sorted(folder.glob("*.xml")):
        # The published XML has a few unescaped "<" inside values.
        raw = re.sub(rb'val="[^"]*"', lambda m: m[0].replace(b"<", b"&lt;"), path.read_bytes())
        for _, e in iterparse(io.BytesIO(raw)):
            if e.tag != "LexicalEntry":
                continue
            word, top = feats(e.find("Lemma"))["writtenForm"], feats(e)
            pron = next((feats(w).get("pronunciation") for w in e.findall("WordForm") if feats(w).get("type") == "발음"), "")
            senses = []
            for s in e.findall("Sense"):
                en = next((feats(q) for q in s.findall("Equivalent") if feats(q).get("language") == "영어"), {})
                ex = [(feats(x).get("type"), [f.get("val") for f in x.findall("feat") if f.get("att") == "example"]) for x in s.findall("SenseExample")]
                senses.append((feats(s).get("definition"), en.get("lemma"), en.get("definition"), ex))
            yield e.get("val"), word, top, pron, senses
            e.clear()

def lemma(t):
    return t.form + "다" if t.tag.split("-")[0] in ("VV", "VA", "VX") else t.form

def grade(tokens, levels, names):
    worst, unknown = 1, []
    for i, t in enumerate(tokens):
        tag = t.tag.split("-")[0]
        if tag not in CONTENT or t.form in names:
            continue
        w = lemma(t)
        nxt = tokens[i + 1] if i + 1 < len(tokens) else None
        options = [w] + ([t.form + nxt.form + "다"] if nxt and nxt.tag in ("XSV", "XSA") else [])
        lv = min((levels[o] for o in options if o in levels), default=None)
        if lv is None:
            unknown.append(w)
        else:
            worst = max(worst, lv)
    return (0 if unknown else worst), unknown

def main(src, out):
    levels, kiwi = load_levels(), Kiwi(num_workers=os.cpu_count() or 1)
    out.mkdir(parents=True, exist_ok=True)
    items, words = [], []
    for eid, word, top, pron, senses in read(src):
        lv = top.get("vocabularyLevel")
        for definition, en, en_def, examples in senses:
            if lv in ("초급", "중급"):
                words.append(dict(id=eid, word=word, homonym=top.get("homonym_number"), pos=top.get("partOfSpeech"), level=lv, pron=pron, ko=definition, en=en, en_def=en_def))
            items += [(eid, word, kind, lines) for kind, lines in examples if kind in ("문장", "대화") and all(lines)]
    toks = list(kiwi.tokenize([" ".join(i[3]) for i in items]))
    # Names the dictionary reuses in its examples, e.g. 승규, 지수.
    names = {f for f, n in collections.Counter(t.form for ts in toks for t in ts if t.tag == "NNP").items() if n >= 30 and f not in levels}
    tally, seen = collections.Counter(), set()
    with open(out / "graded_examples.jsonl", "w", encoding="utf-8") as f, open(out / "all_examples.tsv", "w", encoding="utf-8") as everything:
        for (eid, word, kind, lines), ts in zip(items, toks):
            if tuple(lines) in seen:
                continue
            seen.add(tuple(lines))
            lv, unknown = grade(ts, levels, names)
            tally[kind, lv] += 1
            everything.write(f"{eid}\t{word}\t{kind}\t{' / '.join(lines)}\n")
            if lv in (1, 2, 3):
                f.write(json.dumps(dict(entry=eid, word=word, kind=kind, level=lv, lines=lines, morph=[f"{t.form}/{t.tag}" for t in ts]), ensure_ascii=False) + "\n")
    with open(out / "words.jsonl", "w", encoding="utf-8") as f:
        f.writelines(json.dumps(w, ensure_ascii=False) + "\n" for w in words)
    for k in ("문장", "대화"):
        print(k, {lv: tally[k, lv] for lv in range(7)}, "total", sum(tally[k, l] for l in range(7)))
    print("word senses kept", len(words))

if __name__ == "__main__":
    main(Path(sys.argv[1]), Path(sys.argv[2]))

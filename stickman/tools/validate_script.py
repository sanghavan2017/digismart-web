#!/usr/bin/env python3
"""Kiểm kịch bản stickman theo công thức: 60-80 chữ, 6-8 cảnh, câu <=12 chữ,
câu chốt <=15 chữ, cụm phụ đề 3-5 chữ, mỗi cụm có đúng 1 từ khóa nằm trong cụm."""
import json, re, sys

def words(s):
    return re.findall(r"[\wÀ-ỹ%]+", s)

def check(path):
    d = json.load(open(path, encoding="utf-8"))
    errs, total, n_scenes = [], 0, len(d["scenes"])
    last_end = 0
    for sc in d["scenes"]:
        last_end = sc["t"][1]
        for ln in sc["lines"]:
            sents = [x for x in re.split(r"(?<=[.!?…])\s+", ln["text"]) if x.strip()]
            w = len(words(ln["text"]))
            total += w
            if max(len(words(s)) for s in sents) > 12:
                errs.append(f'{sc["id"]}: câu quá 12 chữ: {ln["text"]}')
            if sc["id"] == d["punchline_scene"] and w > 15:
                errs.append(f'{sc["id"]}: câu chốt quá 15 chữ ({w})')
            cap_words = 0
            for c in ln["captions"]:
                cw = len(words(c["text"]))
                cap_words += cw
                if not 3 <= cw <= 5:
                    errs.append(f'{sc["id"]}: cụm "{c["text"]}" có {cw} chữ (cần 3-5)')
                if c["hi"].lower() not in c["text"].lower():
                    errs.append(f'{sc["id"]}: từ nhấn "{c["hi"]}" không nằm trong cụm')
            if cap_words != w:
                errs.append(f'{sc["id"]}: phụ đề ({cap_words}) không khớp thoại ({w})')
    if not 60 <= total <= 80: errs.append(f"tổng {total} chữ (cần 60-80)")
    if not 6 <= n_scenes <= 8: errs.append(f"{n_scenes} cảnh (cần 6-8)")
    if not 15 <= last_end <= 25: errs.append(f"dài ước tính {last_end}s (cần 15-25)")
    print(f'{d["id"]}: {total} chữ, {n_scenes} cảnh, ~{last_end}s ->', "OK" if not errs else "LỖI")
    for e in errs: print("  -", e)
    return not errs

if __name__ == "__main__":
    sys.exit(0 if all([check(p) for p in sys.argv[1:]]) else 1)

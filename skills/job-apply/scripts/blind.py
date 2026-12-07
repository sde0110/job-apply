"""블라인드 채용용 점검.

resume.yaml·letter.yaml 에 `blind: true` 를 쓰면:
- 이력서 학력 줄에서 학교명을 뺀다 (render_resume.py)
- 렌더한 글에 학교명이나 `blind_forbid` 단어가 남으면 PDF 를 만들지 않고 멈춘다 (이 모듈)
- build_pdfs.py 는 같은 단어를 PDF 금지어에도 더한다

학교명은 profile.yaml education[].school 에서 모은다. 출신지, 가족, 나이처럼 공고마다 다른
금지 정보는 엔진이 알 수 없으니 `blind_forbid: [부산, 대전]` 처럼 직접 적는다.
"""
from __future__ import annotations

import re
import sys

TAG = re.compile(r"<style.*?</style>|<[^>]+>", re.S)


def school_names(school: str) -> list[str]:
    """'예시대학교 경영대학원' → 전체, 첫 낱말 '예시대학교', 줄임 '예시대'."""
    names = [school]
    first = school.split()[0]
    if first.endswith(("대학교", "대학", "학교")):  # 영문 'Seoul National University' 의 'Seoul' 은 넣지 않는다
        names.append(first)
    if first.endswith("대학교") and len(first) > 4:
        names.append(first[:-2])
    return names


def terms(data: dict, prof: dict) -> list[str]:
    """이번 문서에서 나오면 안 되는 단어. blind 가 아니면 빈 목록."""
    if not data.get("blind"):
        return []
    out = []
    for ed in prof.get("education", []):
        for key in ("school", "school_en"):
            if ed.get(key):
                out += school_names(str(ed[key]))
    out += [str(w) for w in data.get("blind_forbid") or []]
    return sorted({w.strip() for w in out if w and w.strip()})


def guard(html: str, data: dict, prof: dict) -> None:
    words = terms(data, prof)
    if not words:
        return
    text = TAG.sub(" ", html)
    leaked = [w for w in words if w in text]
    if leaked:
        sys.exit("blind: true 인데 블라인드 금지 단어가 문서에 남아 있습니다: " + ", ".join(leaked)
                 + "\n수상명, 활동 기관, 본문 글에서 빼거나 바꾼 뒤 다시 실행하세요.")

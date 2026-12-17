#!/usr/bin/env python3
"""
Sync all <TopicBriefCard :anchors="..."> href slugs in docs/**/*.md to exact
<h2 id="..."> slugs emitted in built docs/.vitepress/dist HTML.
"""

import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
DIST = DOCS / ".vitepress" / "dist"


def norm(s: str) -> str:
    # Keep alphanumeric and CJK characters to robustly match heading slugs
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "", unquote(s).lower())


def best_match(target_href: str, label: str, candidates: list[str]) -> str:
    raw = unquote(target_href.lstrip("#"))
    if raw in candidates:
        return raw

    t_norm = norm(raw)
    l_norm = norm(label)

    # Exact normalized match first
    for cid in candidates:
        if norm(cid) == t_norm:
            return cid

    # Score candidate overlap with href and label
    best_id = None
    best_score = -1
    t_tokens = [t for t in re.split(r"[^a-z0-9\u4e00-\u9fff]+", raw.lower()) if t]
    l_tokens = [t for t in re.split(r"[^a-z0-9\u4e00-\u9fff]+", label.lower()) if t]
    for cid in candidates:
        c_norm = norm(cid)
        score = 0
        if t_norm and (t_norm in c_norm or c_norm in t_norm):
            score += 50
        for tok in t_tokens:
            if tok in c_norm:
                score += len(tok) * 2
        for tok in l_tokens:
            if tok in c_norm:
                score += len(tok)
        # Longest common bigram overlap between t_norm and c_norm
        if len(t_norm) >= 2:
            t_bi = {t_norm[i : i + 2] for i in range(len(t_norm) - 1)}
            c_bi = {c_norm[i : i + 2] for i in range(len(c_norm) - 1)}
            score += len(t_bi & c_bi) * 3
        if score > best_score:
            best_score = score
            best_id = cid
    return best_id or candidates[0]


def main():
    fixed_count = 0
    still_broken = 0

    for md_path in sorted(DOCS.rglob("*.md")):
        raw = md_path.read_text(encoding="utf-8")
        if "<TopicBriefCard" not in raw:
            continue
        rel = md_path.relative_to(DOCS)
        if rel.name == "index.md":
            html_path = DIST / rel.parent / "index.html"
        else:
            html_path = DIST / rel.with_suffix(".html")
        if not html_path.exists():
            continue

        html = html_path.read_text(encoding="utf-8")
        h2_ids = re.findall(r'<h2 id="([^"]+)"[^>]*>', html)
        all_ids = set(re.findall(r'id="([^"]+)"', html))
        if not h2_ids:
            continue

        card_m = re.search(r"<TopicBriefCard[\s\S]*?/>", raw)
        if not card_m:
            continue
        card_src = card_m.group(0)

        def repl_anchor(m):
            nonlocal fixed_count
            prefix, label, mid, href, suffix = m.groups()
            slug = unquote(href[1:])
            if slug in all_ids:
                return m.group(0)
            matched = best_match(href, label, h2_ids)
            fixed_count += 1
            return f"{prefix}{label}{mid}#{matched}{suffix}"

        # Matches `{ label: '...', href: '#...' }` or `{ label: "...", href: "#..." }`
        new_card = re.sub(
            r"(\{\s*label:\s*['\"])([^'\"]+)(['\"],\s*href:\s*['\"])(#[^'\"]+)(['\"]\s*\})",
            repl_anchor,
            card_src,
        )
        if new_card != card_src:
            updated = raw[: card_m.start()] + new_card + raw[card_m.end() :]
            md_path.write_text(updated, encoding="utf-8")

        # Verify all hrefs after replacement
        for m in re.finditer(r"href:\s*['\"](#[^'\"]+)['\"]", new_card):
            slug = unquote(m.group(1)[1:])
            if slug not in all_ids:
                still_broken += 1
                print(f"STILL BROKEN in {rel}: #{slug}")

    print(f"Synced {fixed_count} broken TopicBriefCard anchors; remaining broken: {still_broken}")
    if still_broken > 0:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

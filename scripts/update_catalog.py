#!/usr/bin/env python3
"""
自动扫描仓库内所有包含 SKILL.md 的技能目录：
1. 校验每个 SKILL.md 的基础结构（支持单行及 YAML > / | 多行折叠 frontmatter）；
2. 生成机器可读的 catalog.json（便于跨设备同步与 Obsidian 索引）；
3. 自动更新 README.md 中的 <!-- SKILL-CATALOG:START --> 技能清单表。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

CATEGORY_RULES = [
    ("学术写作与论文润色", {"academic-writing", "nature-polishing", "paper-summarize-academic", "paper-translation"}),
    ("中文表达与风格定制", {"chinese-sentence-correction", "yidie-writing-style"}),
    ("计算科学前沿：食品科学、生物分子与材料", {"computational-food-science-and-bioprocess", "biomolecular-and-materials-ai-workflows"}),
    ("AI 智能体驾驭、情报、量化与商业增长", {"ai-context-and-agent-mastery", "ai-frontier-radar-research", "osint-signal-and-evidence-decision", "quant-microstructure-and-clob-arbitrage", "indie-opencore-and-agent-distribution"}),
    ("开源工程、安全审计与证据驱动", {"github-open-source-radar", "repo-security-hygiene", "security-audit-and-ai-redteam", "bilingual-readme-packager", "evidence-driven-engineering"}),
    ("高性能系统、网关、自动化、UI与射频硬件", {"local-first-and-high-perf-systems", "rf-sdr-and-lora-mesh-engineering", "llm-cache-and-context-compression", "browser-cdp-and-site-adapter", "ui-anti-slop-cjk", "realtime-voice-and-webgl-vfx", "esp32-micropython-debug", "省token"}),
]

CURATED_SHORT_DESC = {
    "nature-polishing": "Nature / Nat. Comms. 顶刊风格学术英语润色、段落重构、中译英及 LaTeX 图表排版排障（含句式库与学科片段）",
}

FALLBACK_DESC = {
    "academic-writing": "学术论文结构组织、严谨表达与写作辅助",
    "chinese-sentence-correction": "中文病句诊断、语序优化与自然校对纠错",
    "nature-polishing": "Nature / Nat. Comms. 风格高水平论文润色（含模块化句式库与学科片段）",
    "paper-summarize-academic": "学术论文核心贡献、方法与结论结构化提炼",
    "paper-translation": "学术论文中英互译与专业术语准确对齐",
    "yidie-writing-style": "特定个人写作语感与叙事风格模仿",
    "省token": "高信噪比对话与降低上下文 Token 消耗的提示词策略",
}


def parse_frontmatter(text: str) -> dict:
    m = re.match(r"^---\s*\r?\n(.*?)\r?\n---\s*\r?\n", text, flags=re.DOTALL)
    if not m:
        return {}
    meta = {}
    lines = m.group(1).splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if ":" in line and not line.startswith((" ", "\t")):
            k, v = line.split(":", 1)
            key = k.strip()
            val = v.strip()
            if val in (">", "|", ">-", "|-"):
                buf = []
                i += 1
                while i < len(lines) and (lines[i].startswith((" ", "\t")) or not lines[i].strip()):
                    if lines[i].strip():
                        buf.append(lines[i].strip())
                    i += 1
                meta[key] = " ".join(buf).strip()
                continue
            else:
                meta[key] = val.strip('"').strip("'")
        i += 1
    return meta


def classify_skill(folder_name: str) -> str:
    for cat, names in CATEGORY_RULES:
        if folder_name in names:
            return cat
    return "通用扩展技能"


def shorten(text: str, max_len: int = 105) -> str:
    t = re.sub(r"\s+", " ", text).strip()
    if len(t) <= max_len:
        return t
    return t[: max_len - 1].rstrip() + "…"


def collect_skills():
    skills = []
    errors = []
    for child in sorted(ROOT.iterdir(), key=lambda p: p.name.lower()):
        if not child.is_dir() or child.name.startswith(".") or child.name == "scripts":
            continue
        skill_md = child / "SKILL.md"
        if not skill_md.exists():
            continue
        content = skill_md.read_text(encoding="utf-8", errors="replace").strip()
        if not content:
            errors.append(f"{child.name}/SKILL.md 内容为空")
            continue
        meta = parse_frontmatter(content)
        raw_desc = meta.get("description") or FALLBACK_DESC.get(child.name, "")
        if not raw_desc or raw_desc in (">", "|"):
            for line in content.splitlines():
                s = line.strip()
                if s and not s.startswith(("#", "---", ">", "-", "*")):
                    raw_desc = s
                    break
        display_desc = CURATED_SHORT_DESC.get(child.name) or shorten(raw_desc or FALLBACK_DESC.get(child.name, "AI 编码与写作辅助技能"))
        file_count = sum(1 for _ in child.rglob("*") if _.is_file())
        skills.append({
            "id": child.name,
            "name": meta.get("name") or child.name,
            "category": classify_skill(child.name),
            "description": display_desc,
            "full_description": raw_desc or display_desc,
            "files": file_count,
            "path": f"{child.name}/SKILL.md",
        })
    return skills, errors


def build_catalog_markdown(skills: list) -> str:
    grouped = {}
    for s in skills:
        grouped.setdefault(s["category"], []).append(s)

    lines = [
        f"当前共收录 **{len(skills)}** 项模块化技能（由 [`scripts/update_catalog.py`](scripts/update_catalog.py) 自动扫描生成）：",
        "",
    ]
    ordered_cats = [c for c, _ in CATEGORY_RULES] + ["通用扩展技能"]
    for cat in ordered_cats:
        items = grouped.get(cat)
        if not items:
            continue
        lines.append(f"### 📂 {cat}")
        lines.append("")
        lines.append("| 技能目录 | 核心用途 | 文件数 |")
        lines.append("| :--- | :--- | :---: |")
        for it in items:
            desc_safe = it["description"].replace("|", "\\|")
            lines.append(f"| [`{it['id']}`]({it['path']}) | {desc_safe} | `{it['files']}` |")
        lines.append("")
    return "\n".join(lines).rstrip()


def main():
    skills, errors = collect_skills()
    if errors:
        for e in errors:
            print(f"[ERROR] {e}", file=sys.stderr)
        sys.exit(1)

    catalog_path = ROOT / "catalog.json"
    catalog_path.write_text(
        json.dumps({"total": len(skills), "skills": skills}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    readme_path = ROOT / "README.md"
    if readme_path.exists():
        readme = readme_path.read_text(encoding="utf-8")
        start_tag = "<!-- SKILL-CATALOG:START -->"
        end_tag = "<!-- SKILL-CATALOG:END -->"
        block = f"{start_tag}\n{build_catalog_markdown(skills)}\n{end_tag}"
        if start_tag in readme and end_tag in readme:
            pattern = re.compile(re.escape(start_tag) + r".*?" + re.escape(end_tag), flags=re.DOTALL)
            new_readme = pattern.sub(lambda _: block, readme)
            if new_readme != readme:
                readme_path.write_text(new_readme, encoding="utf-8")
                print("[OK] 已更新 README.md 技能目录表")
    print(f"[OK] 共校验并索引 {len(skills)} 项技能 -> catalog.json")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""医药 AI 日报 Markdown -> 自包含 HTML 转换器（零外部依赖）

用法:
    python3 md2html.py <input.md> <output.html>

设计目标:
- 输入为「医药 AI 日报」固定结构的 Markdown（h1/h2/h3 + 引用 callout + 表格 + 分隔线）
- 输出为**完全自包含**的 HTML：样式内嵌、无任何外链资源，可直接在内嵌预览面板阅读
- 自动识别: 分级徽标(S/A/B)、价值标签 chips、来源行 + 打开方式徽标(✅/⚠️)、链接体检表格
"""
import sys
import re
import html as _html


def esc(s: str) -> str:
    return _html.escape(s, quote=False)


def inline(s: str) -> str:
    """行内标记: **粗体** / `代码` / 裸 URL（含全角括号包裹）"""
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    # 裸 URL -> 链接（去掉尾随的 ） 等）
    s = re.sub(
        r"(https?://[^\s，、）)】]+)",
        r'<a href="\1" target="_blank" rel="noopener">\1</a>',
        s,
    )
    return s


GRADE_CLASS = {"S": "g-s", "A": "g-a", "B": "g-b", "C": "g-c"}
TAG_RE = re.compile(r"`(\[[^\]]+\])`")
BADGE_OK = '<span class="bd bd-ok">可直接打开</span>'
BADGE_EXT = '<span class="bd bd-warn">需外部浏览器</span>'
BADGE_MOB = '<span class="bd bd-mob">仅桌面浏览器</span>'


def render_source(block_lines):
    """把 '来源：...' 行渲染为来源块"""
    out = ['<div class="src">']
    for i, ln in enumerate(block_lines):
        txt = ln.strip()
        txt = re.sub(r"^来源[:：]\s*", "", txt)
        txt = re.sub(r"^延伸阅读[:：]\s*", "延伸阅读：", txt)
        # 先做行内渲染（转义 + 链接），再注入徽标 HTML，避免徽标被转义
        txt = inline(txt)
        txt = txt.replace("✅", BADGE_OK)
        # 长模式优先：连「警示符 + 说明文字」一起吞掉，避免徽标后重复出现同一句说明
        txt = txt.replace("⚠️仅桌面浏览器", BADGE_MOB).replace("⚠ 仅桌面浏览器", BADGE_MOB)
        txt = txt.replace("⚠️需外部浏览器", BADGE_EXT).replace("⚠ 需外部浏览器", BADGE_EXT)
        txt = txt.replace("⚠️", BADGE_EXT).replace("⚠", BADGE_EXT)
        label = "来源" if i == 0 else "附"
        out.append(f'<span class="src-k">{label}：</span>{txt}')
        out.append("<br/>" if i < len(block_lines) - 1 else "")
    out.append("</div>")
    return "".join(out)


def convert(md: str) -> str:
    lines = md.split("\n")
    body = []          # 已完成片段
    buf = []           # 当前段落缓冲
    card_open = False  # 是否处于条目卡片内
    i = 0

    def flush_para():
        nonlocal buf
        if not buf:
            return
        text = " ".join(x.strip() for x in buf if x.strip())
        buf = []
        if not text:
            return
        if text.startswith("价值标签"):
            tags = TAG_RE.findall(text) or re.findall(r"(\[[^\]]+\])", text)
            chips = "".join(f'<span class="tag">{esc(t)}</span>' for t in tags)
            body.append(f'<div class="tags">{chips}</div>')
            return
        if text.startswith("来源") or text.startswith("延伸阅读"):
            body.append(render_source([text]))
            return
        body.append(f"<p>{inline(text)}</p>")

    def close_card():
        nonlocal card_open
        if card_open:
            body.append("</section>")
            card_open = False

    n = len(lines)
    while i < n:
        line = lines[i]
        raw = line.rstrip()

        # 表格
        if raw.strip().startswith("|"):
            flush_para()
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip())
                i += 1
            rows = []
            for r in tbl:
                cells = [c.strip() for c in r.strip("|").split("|")]
                if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c != ""):
                    continue
                rows.append(cells)
            th = "".join(f"<th>{inline(c)}</th>" for c in rows[0])
            trs = []
            for r in rows[1:]:
                trs.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>")
            body.append(
                f'<div class="tbl-wrap"><table><thead><tr>{th}</tr></thead>'
                f'<tbody>{"".join(trs)}</tbody></table></div>'
            )
            continue

        # 分隔线
        if raw.strip() == "---":
            flush_para()
            close_card()
            body.append('<hr class="sep"/>')
            i += 1
            continue

        # 引用块（callout）
        if raw.strip().startswith(">"):
            flush_para()
            quote = []
            while i < n and lines[i].strip().startswith(">"):
                quote.append(re.sub(r"^\s*>\s?", "", lines[i]).rstrip())
                i += 1
            items = []
            paras = []
            title = None
            for q in quote:
                q = q.strip()
                if not q:
                    continue
                if re.fullmatch(r"\*\*.+?\*\*", q):
                    title = re.sub(r"\*\*(.+?)\*\*", r"\1", q)
                    continue
                if q.startswith("-"):
                    items.append(f"<li>{inline(q[1:].strip())}</li>")
                else:
                    paras.append(f"<p>{inline(q)}</p>")
            inner = ""
            if title:
                inner += f'<div class="callout-t">{esc(title)}</div>'
            if items:
                inner += "<ul>" + "".join(items) + "</ul>"
            inner += "".join(paras)
            # 有标题或有列表项 -> 强调 callout；纯说明段落 -> 弱化备注块
            cls = "callout" if (title or items) else "note"
            body.append(f'<aside class="{cls}">{inner}</aside>')
            continue

        # 标题
        m3 = re.match(
            r"###\s+第\s*(\d+)\s*条\s*(?:[（(]\s*([SABC])\s*级\s*[）)])?\s*[：:]?\s*(.*)$",
            raw.strip(),
        )
        if m3:
            flush_para()
            close_card()
            num, grade, title = m3.groups()
            title = title.strip()
            title_html = inline(title)
            badge = (
                f'<span class="grade {GRADE_CLASS[grade]}">{grade}</span>' if grade else ""
            )
            body.append(
                f'<section class="card">{badge}'
                f'<h3 class="card-t"><span class="num">{num}</span>{title_html}</h3>'
            )
            card_open = True
            i += 1
            continue

        if raw.startswith("### "):
            flush_para()
            close_card()
            body.append(f'<h3 class="sub">{inline(raw[4:].strip())}</h3>')
            i += 1
            continue
        if raw.startswith("## "):
            flush_para()
            close_card()
            body.append(f"<h2>{inline(raw[3:].strip())}</h2>")
            i += 1
            continue
        if raw.startswith("# "):
            flush_para()
            close_card()
            body.append(f"<h1>{inline(raw[2:].strip())}</h1>")
            i += 1
            continue

        # 正文无序列表（- / *）：逐条成 li，避免多行被并成一段
        if re.match(r"^\s*[-*]\s+", raw):
            flush_para()
            items = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(
                    f"<li>{inline(re.sub(r'^\s*[-*]\s+', '', lines[i]).strip())}</li>"
                )
                i += 1
            body.append("<ul>" + "".join(items) + "</ul>")
            continue

        # 正文有序列表（1. / 2.）：用于「链接深读」编号线索
        if re.match(r"^\s*\d+\.\s+", raw):
            flush_para()
            items = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(
                    f"<li>{inline(re.sub(r'^\s*\d+\.\s+', '', lines[i]).strip())}</li>"
                )
                i += 1
            body.append("<ol>" + "".join(items) + "</ol>")
            continue

        if raw.strip() == "":
            flush_para()
            i += 1
            continue

        buf.append(raw)
        i += 1

    flush_para()
    close_card()
    return "\n".join(body)


CSS = """
:root{--fg:#1f2328;--fg2:#57606a;--bg:#f6f7f9;--card:#fff;--line:#e5e7eb;
--orange:#f97316;--orange-bg:#fff7ed;--orange-fg:#7c2d12;--red:#dc2626;--gray:#6b7280;}
*{box-sizing:border-box}
body{margin:0;padding:28px 20px 60px;background:var(--bg);color:var(--fg);
font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","PingFang SC","Hiragino Sans GB",
"Microsoft YaHei",sans-serif;line-height:1.75;font-size:15.5px;}
.wrap{max-width:860px;margin:0 auto}
h1{font-size:24px;margin:0 0 6px;padding:0 0 0 14px;border-left:5px solid var(--orange);
line-height:1.45}
h2{font-size:19px;margin:38px 0 14px;padding-bottom:8px;border-bottom:1px solid var(--line)}
h3{font-size:16.5px}
h3.sub{font-size:17px;margin:30px 0 12px;padding:0 0 0 11px;border-left:4px solid #c7d2fe;
line-height:1.5}
h1+p,h1+.note{margin-top:14px}
p{margin:10px 0}
ul,ol{margin:10px 0;padding-left:22px}
li{margin:6px 0}
a{color:#0b62d6;text-decoration:none;border-bottom:1px solid #bcd6f5;word-break:break-all}
a:hover{color:#0847a0}
code{background:#f0f2f5;border:1px solid var(--line);border-radius:4px;padding:1px 5px;
font-size:13px;font-family:ui-monospace,SFMono-Regular,Menlo,monospace}
strong{color:#111;font-weight:700}
.callout{background:var(--orange-bg);border:1px solid #fed7aa;border-left:5px solid var(--orange);
border-radius:10px;padding:16px 20px;margin:18px 0 8px}
.callout-t{font-weight:700;color:var(--orange-fg);margin-bottom:8px;font-size:16px}
.callout ul{margin:0;padding-left:20px}
.callout li{margin:7px 0;color:#5b2c0a}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;
padding:18px 20px 14px;margin:16px 0;box-shadow:0 1px 2px rgba(16,24,40,.04);position:relative}
.card-t{margin:0 0 10px;font-size:16.5px;line-height:1.6}
.num{display:inline-flex;align-items:center;justify-content:center;width:24px;height:24px;
background:#eef2ff;color:#3730a3;border-radius:7px;font-size:13px;font-weight:700;
margin-right:8px;vertical-align:1px}
.grade{position:absolute;top:-11px;right:16px;display:inline-block;padding:2px 12px;
border-radius:999px;color:#fff;font-size:12.5px;font-weight:700;letter-spacing:.04em;
box-shadow:0 1px 3px rgba(0,0,0,.15)}
.g-s{background:var(--red)}.g-a{background:#ea580c}.g-b{background:#64748b}.g-c{background:#9ca3af}
.tags{margin:10px 0 8px}
.tag{display:inline-block;background:#eef2ff;color:#3730a3;border:1px solid #dfe3ff;
border-radius:999px;padding:1px 10px;font-size:12.5px;margin:0 6px 6px 0;font-weight:600}
.src{background:#fafbfc;border:1px dashed var(--line);border-radius:8px;padding:9px 12px;
font-size:13px;color:var(--fg2);word-break:break-all;line-height:1.9}
.src-k{color:#374151;font-weight:700}
.bd{display:inline-block;font-size:11.5px;border-radius:5px;padding:0 7px;margin-left:4px;
font-weight:600;vertical-align:1px}
.bd-ok{background:#dcfce7;color:#15803d;border:1px solid #bbf7d0}
.bd-warn{background:#fef3c7;color:#92400e;border:1px solid #fde68a}
.bd-mob{background:#e0e7ff;color:#3730a3;border:1px solid #c7d2fe}
.tbl-wrap{overflow-x:auto;margin:14px 0}
table{border-collapse:collapse;width:100%;font-size:13.5px;background:#fff;
border:1px solid var(--line);border-radius:10px;overflow:hidden}
th,td{border-bottom:1px solid var(--line);padding:8px 11px;text-align:left;vertical-align:top}
th{background:#f3f4f6;font-weight:700;white-space:nowrap}
tbody tr:nth-child(even){background:#fafbfc}
tbody tr:last-child td{border-bottom:none}
.sep{border:none;border-top:1px solid var(--line);margin:34px 0}
.note{margin:14px 0;padding:11px 16px;background:#f3f4f6;border:1px solid var(--line);
border-radius:9px;color:#4b5563;font-size:13.5px;line-height:1.8}
"""


def main():
    if len(sys.argv) < 3:
        print("usage: md2html.py <input.md> <output.html>", file=sys.stderr)
        sys.exit(2)
    src, dst = sys.argv[1], sys.argv[2]
    with open(src, encoding="utf-8") as f:
        md = f.read()
    inner = convert(md)
    doc = (
        '<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"/>'
        '<meta name="viewport" content="width=device-width,initial-scale=1"/>'
        "<title>医药 AI 日报</title><style>" + CSS + "</style></head>"
        '<body><div class="wrap">' + inner + "</div></body></html>"
    )
    with open(dst, "w", encoding="utf-8") as f:
        f.write(doc)
    print("written:", dst)


if __name__ == "__main__":
    main()

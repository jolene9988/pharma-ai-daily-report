> 🌐 **Language / 语言**：[**English**](#en) · [简体中文 ↓](#zh)
>
> 本文档英文在前、中文在后；点击链接即可跳转切换。GitHub 与大多数 Markdown 阅读器均支持锚点跳转。

<a id="en"></a>

# Pharma AI Daily · 医药 AI 日报

**Turn hundreds of daily "pharma + AI" headlines into a 10-item decision brief — plus one in-depth analytical essay.**

This is an editorial and writing system packaged as an **Agent Skill** (`SKILL.md`): give it an audience, a scoring rubric and a source registry, and it runs retrieval → deduplication → grading → drafting → link health checks → deep-dive writing → archiving, every day.

> Not a news-scraping script. Not an auto-summarizer.
> Its core asset is the **judgment standard**: what gets in, what must be thrown out, and what looks like today's news but is actually a three-month-old story.

---

<a id="demo-en"></a>

## 🔗 Live demo

**[ai-coffee-daily.app.workbuddy.host](https://ai-coffee-daily.app.workbuddy.host/?sharecode=VGP254DBD4)** — the reader that this skill's daily output feeds.

> **About the data source.** This repository ships methodology and templates only, **no news or intelligence data**. The live app displays real archived issues; if you quote anything from it, credit the original publisher (media name + link + publication date) as required by the usage notice below. The live app is a separate deployment and is not covered by this repository's license.

### 📄 Usage notice

| | |
|---|---|
| **🔗 Attribution is mandatory** | This repository ships methodology and templates only, **no news or intelligence data**. Every item produced with it must credit the original publisher with a media name, a link and a publication date. Do not strip attribution, and do not republish derived work as original. |
| **⚖️ Not investment or medical advice** | All output is for information only and does not constitute investment, business, medical or clinical advice. |
| **📄 License scope** | Documentation and methodology (`README.md`, `SKILL.md`, `references/`, `config/`, `examples/`) → [CC BY 4.0](LICENSE-docs.md); code under `scripts/` → [MIT](LICENSE). |

---

## Contents

- [🔗 Live demo](#demo-en)
- [0. What this is / isn't](#0-what-this-is--isnt)
- [1. Who it's for](#1-who-its-for)
- [2. Purpose](#2-purpose)
- [3. Information priority model](#3-information-priority-model)
- [4. Source management](#4-source-management)
- [5. Outputs](#5-outputs)
- [6. Quick start](#6-quick-start)
- [7. Repository layout](#7-repository-layout)
- [8. Adapting to another market](#8-adapting-to-another-market)
- [9. Known limitations](#9-known-limitations)
- [10. Contributing & license](#10-contributing--license)

---

## 0. What this is / isn't

| Is | Is not |
|---|---|
| A daily decision brief **written for specific people** (≤10 items, no padding) | An industry-wide news aggregator |
| A **computable selection model** (relevance gate → veracity gate → 4-factor scoring → override rules) | "Ask the model to pick 10 important things" |
| A **maintainable source-governance mechanism** (allow/block list + 5 availability checks + source health) | A one-off crawler |
| Daily brief + deep-dive essay + competitor pool, feeding each other | A single paragraph of summary |

It is built for people who **have 8 minutes a day but must make a judgment every day**. So it deliberately gives up coverage: if nothing deserves the Top 10, it publishes fewer items and says so.

---

## 1. Who it's for

### 1.1 Two primary readers

**Audience A — decision-makers at pharma / distribution / retail companies**

| What they're stuck on | What they need | What this delivers |
|---|---|---|
| Policy changed — should the business model change? | Original text, effective date, scope, local rollout status | Policy items must carry **issue date + effective date + scope**, plus an explicit call on which business lines are affected |
| Peers are cutting cost with AI — how far behind are we? | Comparable metrics (inventory days, stockout rate, labor efficiency) | Peer cases with numbers and stated basis (H1 / YoY / unaudited) |
| Build, buy, and how is it priced? | Capability boundaries, business model, benchmark pricing | A competitor pool tracked **by product**, metrics over press releases |
| Where is the compliance red line? | Enforcement cases, prescription review / data-consent boundaries | Policy and enforcement items get priority uplift; every deep dive must include a "compliance red lines" section |

**Audience B — AI enablers / evangelists (vendors, consultants, hospital IT, industrial parks)**

| Their situation | What they need | What this delivers |
|---|---|---|
| They have a tool, clients won't use it | Real deployment scenarios + who pays + where it stalls | A **four-part scenario template**: industry context / the human node / how to land it / compliance red lines |
| They can't articulate the value | Comparable ROI and deliverable formats | A **commercialization ladder** in the deep dive: 2–4 non-skippable steps + the cost of skipping |
| They can't find the next client | Which institutions are being forced to act | "Watch tomorrow" + policy-driven demand-side signals |

### 1.2 An acceptance test

> **After the 10-second scan, the reader should be able to decide whether to call a meeting about it today.**

If not, the selection failed — not the writing.

### 1.3 Who this is not for

- Researchers wanting a **full landscape scan** (this system publishes at most 10 items a day);
- Marketers wanting **auto-generated viral posts** ("blockbuster / shocking / the ultimate guide" phrasing is banned);
- Anyone needing **investment advice** (a fixed disclaimer is appended; no valuation calls).

---

## 2. Purpose

One line: **turn an information stream into judgment, using a fixed standard.**

Three deliverables, each solving one problem:

| Deliverable | Question it answers | Reader's action | Length |
|---|---|---|---|
| **Daily brief** | What happened today | Scan, open 1–2 links | 800–1500 chars / ≤10 items |
| **Deep-dive essay** | What it means together, and what to do | Forward, cite in a meeting, use as client material | 2500–4000 chars |
| **Competitor pool** | How far the rival product has moved | Quarterly review, bid benchmarking | A continuously updated structured file |

**The brief is the information stream, the deep dive is the judgment, the pool is the memory.** All three share one grading standard, so the brief and the essay never contradict each other.

### Anti-goals (explicitly out of scope)

- No news reposting: every item must carry **an increment**; recycled old stories are dropped;
- No "exactly 10 items every day": 6 honest items beat 10 padded ones;
- No data-free claims: "efficiency improved significantly" must become "826,000 follow-ups, average response 3 minutes";
- No verbatim copying: third-party views are paraphrased with attribution.

---

## 3. Information priority model

This is the part most worth stealing. It consists of **4 gates + 1 scoring formula + 3 override rules + 1 time model**.

```
Candidate pool (30–50 items)
   │
   ├─ Gate 1: Relevance — does it hit a decision scenario of Audience A/B?
   ├─ Gate 2: Veracity  — is there a primary source / cross-verification?
   ├─ Gate 3: Recency   — is the event itself ≤ 48h old?
   │
   ├─ 4-factor scoring → value score (0–33)
   │
   ├─ Override rules (structural event / board floor / local mandatory)
   │
   └─ Tie-break → take top 10 → S/A/B bands
```

### 3.1 Gate 1: Relevance (veto)

Ask three questions; one "no" is enough to drop it:

1. Would this change someone's **budget, compliance action, or competitive position**?
2. If not, does it offer a **replicable method** (a method, not a conclusion)?
3. Can the reader **do something about it this week**?

All three "no" → grade C, out of the pool. Typical rejects: "Company X publishes an AI strategy whitepaper", "the industry is about to explode".

### 3.2 Gate 2: Veracity

- Prefer primary sources: government notices, company filings / financials, journal papers, trial registries, tender documents;
- Aggregator-only items with no primary source are labeled "as reported by X" and cannot be the sole source;
- Rumors, screenshots, anonymous leaks: never included, however dramatic.

### 3.3 Gate 3: Recency (where this system has stumbled most)

**The reference point is the event's own date, not the article's publication date.**

Aggregators, roundups and weekly digests repackage months-old events as "recently". Frequent patterns:

| Pattern | How to detect |
|---|---|
| "Recently published" top-journal result | Check the paper DOI's online date |
| "Closes / raises" funding | Cross-check when the round actually closed; delayed English re-releases are common |
| "Newly released" government document | Check document number and issue date; syndication often lags 3–10 days |
| Hospital "launched a new system" | Check the launch / acceptance date; field-visit pieces love "recently" |
| Ministry forwarding a local document | The local original is usually 10+ days earlier |

Rule: **event older than 48h → out of the Top 10** (may be demoted to evidence inside a deep dive); if it still carries an increment, tag `[Update]` and write only the increment.

### 3.4 Four-factor scoring (0–3 per factor, weighted max 33)

| Factor | Code | Weight | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| Decision impact | `DI` | ×3 | Directly changes budget / compliance / access / position | Changes peer practice, indirect | Background | Irrelevant |
| Local relevance | `LR` | ×3 | Local entity / local policy | National but necessarily applies locally | Comparable other region | Irrelevant |
| Actionability | `AC` | ×3 | Full method + data, copy-paste ready | Partial method | Conclusion only | Pure concept |
| Information gain | `IN` | ×2 | First disclosure of data / milestone / first deal | Material progress on a known event | Restates known | Nothing new |

```
value = DI×3 + LR×3 + AC×3 + IN×2      (max 33)
```

| Score | Grade | Treatment |
|---|---|---|
| ≥ 24 | **S** | Positions 1–3, must appear in the 10-second scan |
| 18–23 | **A** | Positions 4–7 |
| 12–17 | **B** | Positions 8–10 (bottom) |
| < 12 | **C** | **Dropped — never pad** |

**Calibration examples:**

| Candidate | DI | LR | AC | IN | Score | Grade |
|---|---|---|---|---|---|---|
| Local payer launches AI-assisted diagnosis pricing pilot, 12 exam items | 3 | 3 | 2 | 2 | **28** | S |
| Leading chain publishes AI replenishment ROI: stockout −50%, 83 inventory days | 3 | 1 | 3 | 2 | **25** | S |
| Competitor ships new pharmacy agent version, 3,000 stores connected | 2 | 2 | 2 | 2 | **22** | A |
| A provincial payer adjusts DRG grouping rules | 3 | 2 | 2 | 1 | **23** | A |
| Overseas pharma signs target-discovery deal with an AI company | 2 | 0 | 2 | 2 | **16** | B |
| "AI will reshape pharma" opinion piece | 0 | 0 | 0 | 0 | **0** | C |

> The score makes judgment explicit; it does **not** replace it. When a score clashes with your intuition, check whether a factor was mis-rated.

### 3.5 Three override rules (so the formula can't kill the right story)

The formula underrates two things, hence overrides. **Overrides only raise the floor, never lower a grade.**

1. **Structural event → at least S**
   A first pharma-specific foundation model from a major platform, an AI drug approved / entering Phase III, a payment-rule change, a regulator defining AI liability for the first time.
2. **Board floor → at least B**
   Across the five boards (policy / enterprise / big tech / global / funding), if any board has an item scoring ≥12, keep at least one from it. **If a board's best item is still <12, leave it empty — do not force it.**
3. **Local mandatory → at least A**
   Material progress by a local entity (government / local company / local hospital) starts at A; major ones at S.

### 3.6 Tie-break

**Local relevance > actionability > recency.**

At equal value, prefer the item the reader can use tomorrow over the one that is louder.

### 3.7 Elimination rules (any one = out)

- Grade C;
- Same entity + same event already present within the 14-day window (see 3.8);
- Generic AI industry gossip with no pharma use case;
- Rumor / no primary source / unverifiable;
- Pure concept PR with no numbers at all.

### 3.8 Deduplication & time model

**Window: the last 7 calendar days + one earlier issue (≈14 days total).** Why not 7 — because "quantified metric" stories (e.g. "a chain cut stockouts by 50%") resurface across outlets and issues; once they slip past day 7 they get collected a second time.

The dedup key is a **triple**, not a title string:

```
dedup key = entity (company / institution / product) + event + key metric
```

Pitfalls to guard against:

| Pitfall | Example | Correct handling |
|---|---|---|
| **Same event, different outlet** | One policy syndicated by 5 outlets | Take the most complete source, collect once |
| **Same product, variant spelling** | One product written under two near-identical names (e.g. "XX Bao" / "XX Bao-er") | Judge by entity + functional positioning + launch date; if identical, drop |
| **One competition, many batches** | Awards, winner list, team profile, consortium launch | Different coverage batches of one event; take the batch with the largest increment |
| **Existing capability rewritten as a feature** | A six-month-old function repackaged as a "field visit" | Apply both conditions: first-release date + new data |

Same entity but **new data / new milestone / new contract** → keep, tag `[Update]`, write only the increment, never restate the old story.

---

## 4. Source management

A brief's credibility = source structure × availability × recency bias. Miss one and the reader gets a blank panel or old news.

### 4.1 Four tiers, four jobs

| Tier | Type | Job | Discipline |
|---|---|---|---|
| **T1** | Government notices, filings / financials, journal papers, trial registries, tenders | **Establish facts** (numbers, dates, scope) | Must be traced back here, especially for numeric basis |
| **T2** | Pharma trade media (trade newspapers, health-industry outlets, etc.) | **Establish interpretation** (industry reading, comparable metrics) | Main citation layer; higher embeddability than general media |
| **T3** | General media (wire services, national newspapers, financial newswires) | **Establish reach** (same-text fallback, embeddable) | First fallback when a government source blocks embedding |
| **T4** | Aggregators / weekly digests / self-media | **Leads only** | Must trace back to the event's own date; never cite directly |

**Order: T1 for facts → T2 for interpretation → T3 as a readable fallback → T4 only as a lead.**

### 4.2 Five availability failures (HTTP 200 ≠ readable)

The most counter-intuitive part: **status 200 with full body can still open as a blank panel.**

| # | Failure | Detection | Handling |
|---|---|---|---|
| ① | Dead link / anti-bot | 403 / 404 / 000 | Change source (Cloudflare 403 is common on English sites) |
| ② | JS-rendered SPA | 200 but 0 body hits, HTML < 15KB | Change source |
| ③ | **Embedding blocked** | `X-Frame-Options: SAMEORIGIN/DENY` or `CSP: frame-ancestors` allowlist | Keep the link with ⚠️, **add an embeddable fallback source** |
| ④ | Mobile JS redirect | `navigator.userAgent` + `Mobile` check jumping to `wap.*` | Label "desktop browser only" or change source |
| ⑤ | https gateway failure | https 000 / timeout, http 200 with no HSTS | Give the http link directly |

**Checks you can copy:**

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

# ① status code
curl -s -o /dev/null -w "%{http_code}" -L --max-time 20 -A "$UA" "<url>"

# ② is the body inside the HTML?
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -c "<body keyword>"

# ③ embedding policy (easiest to miss; preview panels always hit it)
curl -s -I -L --max-time 20 -A "$UA" "<url>" | grep -iE "^(x-frame-options|content-security-policy)"

# ④ mobile redirect
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -oE "if ?\(.{0,220}Mobile.{0,220}" | head -3
```

> **CSP may appear only on HEAD or on specific responses** — check both `curl -I` and GET; looking only at the GET body will miss it.

### 4.3 Encoding detection order (wrong order kills good sources)

```bash
# 1) detect the declaration first
curl -s -L -A "$UA" "<url>" | grep -oiE 'charset=[a-z0-9-]+' | head -2
# 2) no declaration → grep as UTF-8 directly
curl -s -L -A "$UA" "<url>" | grep -c "<keyword>"
# 3) only when hits = 0, try GB18030
curl -s -L -A "$UA" "<url>" | iconv -f GB18030 -t UTF-8//IGNORE | grep -c "<keyword>"
```

**Running iconv on a UTF-8 page garbles perfectly good text into a false "0 hits" negative** — it looks like an SPA but is actually a fully usable source. Some broadcaster sites need conversion; most provincial government sites do not.

### 4.4 Maintaining allow / block lists

What you maintain is not "a domain list" but **the measured fact behind each record**, in a fixed format:

```markdown
| Domain | Status | Measured | Conclusion | Notes |
|---|---|---|---|---|
| example.gov.cn | embedding blocked | 2026-11-10 | ⚠️ external browser | CSP frame-ancestors limited to *.gov.cn |
| news.example.com | OK | 2026-11-10 | ✅ | 200, readable body, no XFO |
```

Four rules:

1. **Never assume by domain category.** Two provincial departments can differ: a health commission may allow embedding while a payer bureau blocks it — measure each one.
2. **One failure is not permanent**; sites change config. Re-check key sources quarterly.
3. **Record the failure-mode number** (①②③④⑤) so the next encounter skips straight to a source swap.
4. **If both the original outlet and its syndication are unusable, drop the item** — don't brute-force sites.

Full registry: [`references/source-policy.md`](references/source-policy.md).

### 4.5 Source health (determines default source order)

Track three metrics per frequently used source:

| Metric | Definition | Use |
|---|---|---|
| Availability | Share of the last 20 fetches with 200 + body hit | < 70% → demote to backup |
| Embeddability | Share without `XFO` / `frame-ancestors` limits | Decides whether it can be the sole source |
| Recency bias | Article publish date − event date (days) | > 3 days → lead only, never primary |

**Rules of thumb:** trade media embed far more often than general long-form outlets (the latter commonly use `SAMEORIGIN`); government sites have the highest 200 rate but the lowest embeddability; English wire syndicators have the lowest availability — swap to a Chinese financial source or an embeddable English trade outlet instead.

### 4.6 Three counter-intuitive takeaways (if you remember only three)

1. **HTTP 200 ≠ readable.** Three of the five failure modes still return 200.
2. **Government sites almost always block embedding.** The server returns a full body, but a preview panel goes blank → always pair a government item with an embeddable same-text media source, or inline the key clauses into the item.
3. **"Recently" is not a date.** Aggregators will date a three-month-old event as today. Judge recency by the event's own date only.

---

## 5. Outputs

### 5.1 Three-layer reading structure

```
① 10-second scan      3–5 one-line conclusions, each with a number
② Top 10 close read   declarative headline (entity + event + key data) + 1–2 facts + tags + source
③ Watch tomorrow     2–3 "verb phrase + entity" lines telling the reader what to track
```

No exclamation marks, no "blockbuster / shocking"; key figures are bolded with their basis stated.

### 5.2 Deep dive (one per day, optional)

One single proposition, not a weekly roundup. Skeleton:

```
Judgment-sentence headline → within 3 sentences, one take-away judgment → 3–4 progressive arguments (each with real data)
→ 2–4 scenarios (industry context / human node / how to land it / compliance red lines / commercial value)
→ commercialization ladder (with the cost of skipping) + ≤3 failure modes → one action instruction
```

**Hard rule:** an "overview / roundup / top-10 list" is a fail. 2500–4000 Chinese characters, measured.

### 5.3 Competitor pool

Tracked **by product**, not by company. Fixed fields: positioning / underlying model / key metrics / core advantage / business model / implication for the local market / priority / next milestone / latest update. Write back on every hit, keeping only the newest entry.

---

## 6. Quick start

### 6.1 Install as an Agent Skill

Any environment supporting the `SKILL.md` convention (WorkBuddy / Claude Code / compatible agents):

```bash
git clone https://github.com/jolene9988/pharma-ai-daily-report.git \
  ~/.workbuddy/skills/pharma-ai-daily-report
```

Then say in a session:

> Generate today's pharma AI daily brief

The skill reads the rubric, templates and source policy under `references/` by itself.

### 6.2 Three things to change before the first run

1. `config/audience.example.yaml` → copy to `config/audience.yaml` and replace the watchlist with **your own market** (city, competitors, regulators, hospitals / clients);
2. `references/doc-channels.md` → fill in your online document ID and push channel (leave empty for local-only delivery);
3. `references/source-policy.md` → keep the general conclusions, append measured records for sources in your market.

### 6.3 Run it manually (no Agent required)

```bash
# 1. write the .md following references/daily-format.md
# 2. render to a self-contained HTML (zero dependencies)
python3 scripts/md2html.py outputs/医药AI日报-2026-12-08.md outputs/医药AI日报-2026-12-08.html
```

The output is a **single HTML file with no external resources**: grade badges, the scan callout, tag chips, source badges and the link-health table are all inlined. Drop it in a browser or an embedded preview panel.

---

## 7. Repository layout

```
pharma-ai-daily-report/
├── SKILL.md                        # Main workflow: retrieve → dedupe → grade → draft → verify → deliver
├── README.md                       # Bilingual: English first, 简体中文 below
├── LICENSE                         # MIT (applies to scripts/ only)
├── LICENSE-docs.md                 # CC BY 4.0 (documentation & methodology)
├── .gitignore
├── config/
│   └── audience.example.yaml       # Audience profile & watchlist (replace with your market)
├── references/
│   ├── selection-rubric.md         # Five boards, audience weights, S/A/B/C table, tie-break rules
│   ├── source-policy.md            # Source tiers, 5 failure modes, allow/block lists, maintenance SOP
│   ├── daily-format.md             # Three-layer template and writing rules
│   ├── deep-dive-format.md         # Six-part essay, four-part scenario, QA checklist
│   ├── competitor-pool.md          # Pool fields, query keywords, write-back rules
│   └── doc-channels.md             # Document / push routing and graceful degradation
├── scripts/
│   └── md2html.py                  # Markdown → self-contained HTML (zero dependencies)
└── examples/
    └── sample-daily.md             # One sample issue (illustrative, all data fictional)
```

---

## 8. Adapting to another market

The method is bound neither to "pharma" nor to any particular city. Switching domains means changing three things:

| Change | File | Note |
|---|---|---|
| **Audience & watchlist** | `config/audience.yaml` | Replace "local" with your city; replace competitors / clients / regulators |
| **Boards & grading** | `references/selection-rubric.md` | Boards can be added or removed; S/A/B definitions follow the industry |
| **Source registry** | `references/source-policy.md` | Keep the general conclusions (§1–3) as-is; rebuild only the local source list |

**Do not change**: the four-factor formula, recency rule, dedup triple, availability checks, three-layer reading structure — these are domain-independent.

---

## 9. Known limitations

- **Not a substitute for human review.** LLMs misjudge dates and entities; spot-check the Top 3 numbers and dates before publishing. A model score is a discussable draft, not a final verdict.
- **The source registry expires.** Sites change anti-bot rules, CSP and URL structure. Every record carries a measurement date; re-test after a quarter.
- **Platform capabilities vary.** Writing to online documents and pushing messages require host-provided connectors; without them it degrades to local md + html, which does not affect the main deliverables.
- **Not investment / business / medical advice.** A fixed disclaimer is appended — please keep it.
- **Respect robots.txt and terms of service**, rate-limit your requests. This system reads public pages only and never bypasses paywalls.

---

## 10. Contributing & license

PRs are welcome, especially **source measurement records** — the most perishable and most valuable part. A valid record must include: domain, status, measurement date, failure-mode number, conclusion.

```
Fixes #<issue>
Source: xxx.com
Measured: 2026-12-08
Status: embedding blocked (XFO: SAMEORIGIN)
Suggestion: keep original link with ⚠️, use news.qq.com for same-text fallback
```

Documents & methodology: [CC BY 4.0](LICENSE-docs.md) · Code (`scripts/`): [MIT](LICENSE) · © 2026 [jolene](https://github.com/jolene9988)

---

> 🌐 [↑ Back to top / English](#en) · **简体中文在下一段** · [跳到中文 ↓](#zh)

---

<a id="zh"></a>

# 医药 AI 日报 · Pharma AI Daily

> 🌐 [English ↑](#en) · **简体中文（当前）**
>
> 本段为中文完整版；点击上方链接可回到英文版。

**把每天几百条「医药 + AI」资讯，压缩成 10 条能改变决策的简报，外加 1 篇深度分析研判。**

这是一个以 **Agent Skill**（`SKILL.md`）形式发布的选题与写作系统：给它一个受众、一套判级标准和一份信源库，它每天自动完成检索、去重、分级、成稿、链接体检、深度稿撰写与归档。

> 不是「资讯搬运脚本」，也不是「自动摘要工具」。
> 它的核心资产是**判断标准**：什么该进，什么必须扔，什么今天看着像新闻其实是三个月前的旧事。

---

<a id="demo-zh"></a>

## 🔗 在线体验

**[ai-coffee-daily.app.workbuddy.host](https://ai-coffee-daily.app.workbuddy.host/?sharecode=VGP254DBD4)** —— 本 skill 每日产出日报所对接的查阅应用。

> **关于数据源**：本仓库只开源方法论与模板，**不附带任何新闻或情报数据**。线上应用展示的是真实往期日报；如需引用其中任一内容，请按下方使用声明标注原始出处（媒体名称 + 原文链接 + 发布日期）。线上应用为独立部署，不在本仓库许可范围内。

### 📄 使用声明

| | |
|---|---|
| **🔗 数据源必须注明来源** | 本仓库只提供方法论与模板，**不附带任何新闻或情报数据**。使用本方法产出的任何内容，**每一条都必须标注原始出处**（媒体名称 + 原文链接 + 发布日期）；转载、引用、二次分发时不得删除出处，也不得抹去来源后以原创名义发布。 |
| **⚖️ 非投资 / 医疗建议** | 所有输出仅供信息参考，不构成投资、经营、用药或诊疗建议。 |
| **📄 许可范围** | 文档与方法论（`README.md`、`SKILL.md`、`references/`、`config/`、`examples/`）适用 [CC BY 4.0](LICENSE-docs.md)；`scripts/` 下的代码适用 [MIT](LICENSE)。 |

---

## 目录

- [🔗 在线体验](#demo-zh)
- [0. 这是什么 / 不是什么](#0-这是什么--不是什么)
- [1. 用户对象](#1-用户对象)
- [2. 目的](#2-目的)
- [3. 信息优先级判断模型](#3-信息优先级判断模型)
- [4. 信息源管理](#4-信息源管理)
- [5. 输出形态](#5-输出形态)
- [6. 快速开始](#6-快速开始)
- [7. 目录结构](#7-目录结构)
- [8. 换一个市场怎么改](#8-换一个市场怎么改)
- [9. 已知限制](#9-已知限制)
- [10. 贡献与许可](#10-贡献与许可)

---

## 0. 这是什么 / 不是什么

| 是 | 不是 |
|---|---|
| 一份**写给特定人**的每日决策简报（10 条以内，宁缺毋滥） | 全行业资讯聚合页 |
| 一套**可计算的选稿模型**（相关性门 → 真实性门 → 四维打分 → 覆盖规则） | 「让模型挑 10 条重要的」 |
| 一套**可维护的信源治理机制**（白/黑名单 + 五类可用性检测 + 源健康度） | 一次性抓取脚本 |
| 日报 + 深度研判稿 + 竞品池，三件套互相喂养 | 只有一段摘要 |

它面向的是**「每天只能读 8 分钟，但每天都要做判断」的人**。因此它刻意放弃覆盖率：一天没有值得进 Top10 的事，就如实少写几条。

---

## 1. 用户对象

### 1.1 两类主要读者

**受众 A：医药企业 / 医药流通零售的决策者**

| 他在纠结什么 | 他需要的信息 | 本系统交付什么 |
|---|---|---|
| 政策变了，我的业务模型要不要改 | 政策原文、生效日、适用口径、本地落地进度 | 政策条目必须带**印发日 + 施行日 + 适用范围**，并判断对哪类业务有直接影响 |
| 同行已经在用 AI 降本，我落后多少 | 可比的量化指标（周转天数、缺货率、人效） | 带数字的同行案例，标注口径（上半年 / 同比 / 未经审计） |
| 要不要自建、买谁家的、怎么收费 | 产品能力边界、商业模式、标杆报价 | 竞品池按「产品维度」持续跟踪，不看公关稿只看指标 |
| 合规红线在哪 | 监管处罚案例、审方/处方/数据授权边界 | 政策与处罚类条目优先级上调；深度稿强制写「合规红线」 |

**受众 B：AI 应用的赋能者 / 布道者（厂商、咨询、医院信息科、产业园区）**

| 他的处境 | 他需要的信息 | 本系统交付什么 |
|---|---|---|
| 有工具，客户不用 | 真实落地场景 + 谁在付费 + 卡在哪 | 「场景四段式」：产业背景 / 核心人节点 / 怎么落 / 合规红线 |
| 方案讲不清价值 | 可对标的 ROI 与交付物形态 | 深度稿的「商业化台阶」：不可跳跃的 2–4 级阶梯 + 跳过代价 |
| 找不到下一个客户 | 哪类机构正在被迫做这件事 | 「明日关注」+ 政策驱动的需求侧信号 |

### 1.2 一个可验收的标准

> **读者读完 10 秒速览，应该能决定「今天要不要为这件事开个会」。**

做不到，就是选题失败——不是文笔问题。

### 1.3 不适用的人

- 想要「全行业全景扫描」的研究员（本系统每天最多 10 条）；
- 想要「自动生成公众号爆款」的运营（本系统禁用「重磅 / 震惊 / 一文读懂」式表达）；
- 需要**投资建议**的人（文末固定免责声明，且不做估值判断）。

---

## 2. 目的

一句话：**用固定的判断标准，把信息流变成判断力。**

三个交付物，各解决一个问题：

| 交付物 | 回答的问题 | 读者的动作 | 篇幅 |
|---|---|---|---|
| **每日日报** | 今天发生了什么 | 扫读、点 1–2 个链接 | 800–1500 字 / ≤10 条 |
| **深度研判稿** | 这些事合起来意味着什么、该怎么干 | 转发、开会引用、当客户材料 | 2500–4000 字 |
| **竞品池** | 对手的产品走到哪一步了 | 季度复盘、投标对标 | 持续滚动的结构化档案 |

**日报是信息流，深度稿是判断力，竞品池是记忆。** 三者共用同一套判级标准，避免「日报说重要、深度稿说另一件事」。

### 反目标（明确不做）

- 不做新闻搬运：每条必须有**增量**，旧事重炒一律淘汰；
- 不做「每日必 10 条」：宁可 6 条，也不凑数；
- 不做无数据的观点：写「效率显著提升」必须改成「随访 82.6 万人次、平均响应 3 分钟」；
- 不做整段摘抄：引用他人观点只转述 + 标出处。

---

## 3. 信息优先级判断模型

这是整个系统最值得抄走的部分。它由 **4 道闸门 + 1 个打分公式 + 3 条覆盖规则 + 1 套时序判定**组成。

```
候选池（30–50 条）
   │
   ├─ 闸门 1：相关性 —— 命中受众 A/B 的决策场景？
   ├─ 闸门 2：真实性 —— 有一手源 / 可交叉验证？
   ├─ 闸门 3：时效   —— 事件本体日期 ≤ 48h？
   │
   ├─ 四维打分 → 价值分（0–33）
   │
   ├─ 覆盖规则（结构性事件 / 板块保底 / 本地强制）
   │
   └─ 同分排序 → 取前 10 → S/A/B 分段
```

### 3.1 闸门 1：相关性（一票否决）

问三个问题，任一为「否」即淘汰：

1. 这条信息会不会改变某个人的**预算、合规动作或竞争位置**？
2. 如果不改变，它是否提供了**可复制的做法**（不是结论，是做法）？
3. 读者能不能在**本周内**对它做点什么？

三条全否 → C 级，不进候选池。典型被拦下的：「某公司发布 AI 战略白皮书」「行业将迎来爆发式增长」。

### 3.2 闸门 2：真实性

- 优先一手源：政府公告、企业公告 / 财报、期刊论文、临床试验登记、招投标文件；
- 只有聚合稿、没有一手源的，标「据 XX 报道」，且不得作为唯一来源；
- 传闻、截图、无署名爆料：一律不进（哪怕很劲爆）。

### 3.3 闸门 3：时效（本系统踩坑最多的一环）

**判定基准是「事件本体日期」，不是「文章发布日期」。**

聚合稿、盘点稿、行业周报会把数月前的旧事重新包装成「近日」发布。已知的高发类型：

| 高发形态 | 识别方法 |
|---|---|
| 顶刊成果「近日发表」 | 回查论文 DOI 的 online date |
| 融资「closes / raises」 | 交叉核对轮次关闭时间，英文稿延迟重发极常见 |
| 政府文件「最新发布」 | 查文号与印发日期，转载常晚 3–10 天 |
| 医院「上线新系统」 | 查首次发布会 / 验收时间，探访稿常写「近日」 |
| 部委转发地方文件 | 地方政府原文日期通常早 10 天以上 |

规则：**事件本体超过 48 小时 → 不进 Top10**（可下沉为深度稿的场景证据）；超过窗口但仍有信息增量 → 标 `[更新]`，只写增量。

### 3.4 四维打分（0–3 分／维，加权满分 33）

| 维度 | 代号 | 权重 | 3 分 | 2 分 | 1 分 | 0 分 |
|---|---|---|---|---|---|---|
| 决策影响度 | `DI` | ×3 | 直接改变预算/合规/准入/竞争位置 | 改变同行做法，间接影响 | 背景信息 | 与决策无关 |
| 本地相关性 | `LR` | ×3 | 本地主体 / 本地政策 | 全国性但本地必然适用 | 其他区域可类比 | 无关 |
| 可复制性 | `AC` | ×3 | 有完整做法 + 数据，可照抄 | 有部分做法 | 只有结论 | 纯概念 |
| 信息增量 | `IN` | ×2 | 首次披露的新数据 / 新节点 / 首单 | 已知事件的实质进展 | 复述已知 | 无新增 |

```
价值分 = DI×3 + LR×3 + AC×3 + IN×2      （满分 33）
```

| 价值分 | 等级 | 处置 |
|---|---|---|
| ≥ 24 | **S** | 前 1–3 条，速览必提 |
| 18–23 | **A** | 4–7 条 |
| 12–17 | **B** | 8–10 条（垫底） |
| < 12 | **C** | **淘汰，不凑数** |

**打分示例（校准用）：**

| 候选 | DI | LR | AC | IN | 分 | 级 |
|---|---|---|---|---|---|---|
| 本地医保局上线 AI 辅助诊断定价试点，覆盖 12 项检查 | 3 | 3 | 2 | 2 | **28** | S |
| 头部连锁公布 AI 补货 ROI：缺货率 −50%、周转 83 天 | 3 | 1 | 3 | 2 | **25** | S |
| 竞对发布药店智能体新版本，接入 3000 家门店 | 2 | 2 | 2 | 2 | **22** | A |
| 某省医保局调整 DRG 分组规则 | 3 | 2 | 2 | 1 | **23** | A |
| 海外药企与 AI 公司达成靶点发现合作 | 2 | 0 | 2 | 2 | **16** | B |
| 「AI 将重塑医药行业」行业评论 | 0 | 0 | 0 | 0 | **0** | C |

> 分数只是把判断显性化，**不是替代判断**。任何一条打分结果与你直觉冲突时，先检查是不是某个维度给错了。

### 3.5 三条覆盖规则（防止公式误杀）

公式会低估两类东西，因此设覆盖规则。**覆盖只抬升下限，不降级。**

1. **结构性事件 → 至少 S**
   大厂首发医药专用模型、AI 药物获批 / 进入 III 期、支付规则变更、监管首次明确 AI 责任边界。
2. **板块保底 → 至少 B**
   政策监管 / 企业动态 / AI 大厂 / 国际前沿 / 投融资 五大板块，若当日有 ≥12 分的内容，至少保留 1 条。**若某板块最高分仍 < 12，如实空缺，不硬塞。**
3. **本地强制 → 至少 A**
   本地主体（政府 / 本地企业 / 本地医院）的实质进展，一律 A 起评；重大者 S。

### 3.6 同分排序

**本地相关性 > 可复制性 > 时效**。

同等价值下，优先选「读者明天就能用」的那条，而不是「更轰动」的那条。

### 3.7 淘汰规则（任一命中即出局）

- 判为 C 级；
- 同主体 + 同事件已在近 14 天窗口内出现（见 3.8）；
- 纯 AI 行业八卦、与医药场景无关的通用 AI 新闻；
- 谣言 / 无一手来源 / 无法交叉验证；
- 纯概念宣传稿、无任何数字的 PR。

### 3.8 去重与时序模型

**窗口：近 7 个自然日 + 再往前 1 期（合计约 14 天）。**为什么不是 7 天——因为「量化指标类内容」（如「某连锁缺货率降 50%」）会在不同媒体、不同期反复出现，一旦滑出 7 天就会被二次收录。

去重键是**三元组**，不是标题字符串：

```
去重键 = 主体（公司/机构/产品） + 事件 + 关键指标
```

两个必须防的坑：

| 坑 | 例子 | 正确处理 |
|---|---|---|
| **同事件换媒体** | 同一政策被 5 家媒体转载 | 取信息最完整的一源，只收 1 条 |
| **同产品异写** | 同一产品被媒体写成两个近似名（如「XX 小保」/「XX 小宝」） | 按「主体 + 功能定位 + 上线时间」三元组判定，确认同一物即淘汰 |
| **同一赛事多批次** | 颁奖、获奖名单、单队特写、协作组成立 | 属同一事件的不同报道批次，只取增量最大的一批 |
| **存量能力被写成特写** | 上线半年的功能被「实地探访」稿重写 | 以「发布时间 + 新增数据」双条件判断 |

同主体但**有新数据 / 新节点 / 新签约** → 不淘汰，标 `[更新]`，正文只写增量，不复述旧内容。

---

## 4. 信息源管理

日报的可信度 = 信源结构 × 可用性 × 时效偏差。三者缺一，读者点开就是白屏或旧闻。

### 4.1 四层信源，各有分工

| 层级 | 类型 | 作用 | 使用方式 |
|---|---|---|---|
| **T1** | 政府公告、企业公告/财报、期刊论文、临床试验登记、招投标 | **定事实**（数字、日期、适用范围） | 必须回溯到这一层核对，尤其是数字口径 |
| **T2** | 医药垂媒（医药经济报、健康界、动脉网、医药魔方等） | **定口径**（行业怎么解读、可比指标） | 主要引用层，可内嵌率高于综合媒体 |
| **T3** | 综合媒体（新华社、人民网、财联社、第一财经等） | **定传播**（同文替代源、可内嵌） | 政府稿被禁内嵌时的首选替代 |
| **T4** | 聚合稿 / 行业周报 / 自媒体 | **只作线索** | 必须回溯源事件本体日期，不得直接引用 |

**取源顺序：T1 定事实 → T2 定口径 → T3 做可读性替代 → T4 只当线索。**

### 4.2 五类可用性失败（HTTP 200 ≠ 可读）

这是本系统最"反直觉"的部分：**状态码 200、正文完整，用户点开仍可能是一片空白。**

| # | 失败模式 | 判定 | 处置 |
|---|---|---|---|
| ① | 死链 / 反爬 | 403 / 404 / 000 | 换源（英文站 Cloudflare 403 极常见） |
| ② | JS 渲染 SPA | 200 但正文命中 0，HTML < 15KB | 换源 |
| ③ | **禁止内嵌** | `X-Frame-Options: SAMEORIGIN/DENY` 或 `CSP: frame-ancestors` 限白名单 | 保留原链标 ⚠️，**另配一个可内嵌替代源** |
| ④ | 移动端 JS 跳转 | 含 `navigator.userAgent` + `Mobile` 判定跳 `wap.*` | 标「仅桌面浏览器」或换源 |
| ⑤ | https 网关异常 | https 000 / 超时，http 200 且无 HSTS | 直接给 http 链接 |

**检查命令（可直接抄）：**

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"

# ① 状态码
curl -s -o /dev/null -w "%{http_code}" -L --max-time 20 -A "$UA" "<url>"

# ② 正文是否在 HTML 内
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -c "<正文关键词>"

# ③ 是否禁止内嵌（最容易漏，预览面板必踩）
curl -s -I -L --max-time 20 -A "$UA" "<url>" | grep -iE "^(x-frame-options|content-security-policy)"

# ④ 移动端跳转
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -oE "if ?\(.{0,220}Mobile.{0,220}" | head -3
```

> **CSP 可能只在 HEAD 或特定响应出现** —— `curl -I` 与 GET 各查一次，只看 GET 正文会漏判。

### 4.3 编码探测顺序（顺序错了会误杀）

```bash
# 1) 先探测声明
curl -s -L -A "$UA" "<url>" | grep -oiE 'charset=[a-z0-9-]+' | head -2
# 2) 无声明时，直接按 UTF-8 检索
curl -s -L -A "$UA" "<url>" | grep -c "<关键词>"
# 3) 仅当命中 0 时，才尝试 GB18030
curl -s -L -A "$UA" "<url>" | iconv -f GB18030 -t UTF-8//IGNORE | grep -c "<关键词>"
```

**对 UTF-8 页面套 iconv，会把正常中文转成乱码，得到「命中 0」的假阴性**——看起来像 SPA，实际是一个完全可用的源。已知需转换的如央广网；已知无需转换的如多数省级政府站。

### 4.4 白名单 / 黑名单怎么维护

维护的不是「域名清单」，而是**每条记录的实测事实**，格式固定：

```markdown
| 域名 | 状态 | 实测日期 | 结论 | 备注 |
|---|---|---|---|---|
| example.gov.cn | 禁内嵌 | 2026-11-10 | ⚠️ 需外部浏览器 | CSP frame-ancestors 限 *.gov.cn |
| news.example.com | 可用 | 2026-11-10 | ✅ | 200，正文可读，无 XFO |
```

四条铁律：

1. **不按域名类别预设。** 同为省级政府部门，卫健委官网可能可内嵌，医保局官网可能禁内嵌——必须逐条实测。
2. **一次失败不等于永久失败**，站点会改配置；关键源每季度复核一次。
3. **失败要记「失败模式编号」**（①②③④⑤），下次遇到同类直接换源，不重复试探。
4. **同一稿首发站与转载站都不可用时，直接弃用该条目**，不要逐站试错。

完整清单见 [`references/source-policy.md`](references/source-policy.md)。

### 4.5 源健康度（决定默认取源顺序）

对每个常用源记三个指标：

| 指标 | 定义 | 用途 |
|---|---|---|
| 可用率 | 最近 20 次抓取中 HTTP 200 且正文命中的比例 | < 70% 降为备用源 |
| 可内嵌率 | 无 `XFO` / `frame-ancestors` 限制的比例 | 决定能否作为「唯一来源」 |
| 时效偏差 | 文章发布日 − 事件本体日（天） | > 3 天只作线索，不作主源 |

**经验值**：中文垂媒的可内嵌率显著高于综合深度媒体（后者普遍 `SAMEORIGIN`）；政府站 200 率最高但可内嵌率最低；英文首发站（路透系转载站）可用率最低，宜直接换中文财经源或可内嵌英文垂媒。

### 4.6 三条反直觉结论（如果只记三件事）

1. **HTTP 200 ≠ 可读。** 五种失败模式里，有三种状态码都是 200。
2. **政府官网几乎都禁内嵌。** 服务端返回完整正文，但预览面板必白屏 → 政府稿必须配一个可内嵌的媒体同文源，或把关键条款全文内联进条目。
3. **「近日」不是日期。** 聚合稿会把三个月前的事写成今天。判断时效只看事件本体日期。

---

## 5. 输出形态

### 5.1 三层阅读结构

```
① 10 秒速览      3–5 条一句话结论，每条必带数字
② Top 10 精读    陈述式标题（主体 + 事件 + 关键数据）+ 1–2 句事实 + 标签 + 来源
③ 明日关注       2–3 条「动词短语 + 主体」，告诉读者明天盯什么
```

标题禁止感叹号与「重磅 / 震惊」，正文关键数据加粗且标注口径。

### 5.2 深度稿（每日一篇，可关）

单一命题立论，不是「本周盘点」。骨架：

```
判断句标题 → 开场 3 句内落到一句可抄走的判断 → 3–4 个递进论点（每点挂真实数据）
→ 2–4 个场景（产业背景 / 核心人节点 / 怎么落 / 合规红线 / 商业价值）
→ 商业化台阶（明说跳过代价）+ ≤3 条失败模式 → 一句行动指令
```

**铁律**：写成「综述 / 盘点 / 十大看点」即为不合格。字数 2500–4000（按中文字符实测）。

### 5.3 竞品池

按「产品维度」而非「公司维度」跟踪，字段固定：定位 / 底层模型 / 关键指标 / 核心优势 / 商业模式 / 对本地市场的启示 / 优先级 / 跟踪关注点 / 最新动态。命中即回写，只留最新一条。

---

## 6. 快速开始

### 6.1 作为 Agent Skill 安装

支持 `SKILL.md` 约定（WorkBuddy / Claude Code / 兼容 Agent）的环境：

```bash
git clone https://github.com/jolene9988/pharma-ai-daily-report.git \
  ~/.workbuddy/skills/pharma-ai-daily-report
```

然后在会话里说：

> 生成今天的医药 AI 日报

技能会自行读取 `references/` 下的判级表、模板与信源策略。

### 6.2 首次运行前必须改的三处

1. `config/audience.example.yaml` → 复制为 `config/audience.yaml`，把重点名单换成**你自己的市场**（城市、竞对、监管主体、医院/客户）；
2. `references/doc-channels.md` → 填你的在线文档 ID 与推送渠道（没有就留空，走本地交付）；
3. `references/source-policy.md` → 保留通用结论，追加你所在市场的本地源实测记录。

### 6.3 手动跑一遍（不用 Agent 也能用）

```bash
# 1. 按 references/daily-format.md 手写出 md
# 2. 渲染成自包含 HTML（零依赖）
python3 scripts/md2html.py outputs/医药AI日报-2026-12-08.md outputs/医药AI日报-2026-12-08.html
```

输出是一个**没有任何外部资源**的单文件 HTML：分级徽标、速览 callout、标签 chips、来源徽标、链接体检表全部内联，可直接丢进浏览器或内嵌预览面板。

---

## 7. 目录结构

```
pharma-ai-daily-report/
├── SKILL.md                        # 主流程：检索 → 去重 → 分级 → 成稿 → 校验 → 交付
├── README.md                       # 双语：英文在前，中文在后，顶部锚点切换
├── LICENSE                         # MIT（仅适用于 scripts/ 代码）
├── LICENSE-docs.md                 # CC BY 4.0（文档与方法论，可商用）
├── .gitignore
├── config/
│   └── audience.example.yaml       # 受众画像与重点名单（改成你自己的市场）
├── references/
│   ├── selection-rubric.md         # 五大板块、受众权重、S/A/B/C 判级表、排序细则
│   ├── source-policy.md            # 信源分层、五类可用性、白/黑名单、维护 SOP
│   ├── daily-format.md             # 三层阅读结构模板与写作要求
│   ├── deep-dive-format.md         # 深度稿六段式、场景四段式、质量自检清单
│   ├── competitor-pool.md          # 竞品池字段、检索关键词、回写规则
│   └── doc-channels.md             # 在线文档与推送渠道的路由与降级
├── scripts/
│   └── md2html.py                  # Markdown → 自包含 HTML（零外部依赖）
└── examples/
    └── sample-daily.md             # 一期样例（演示用，数据为虚构）
```

---

## 8. 换一个市场怎么改

这套方法不绑定「医药」，也不绑定某个城市。换赛道只需改三样：

| 要改的 | 文件 | 说明 |
|---|---|---|
| **受众与重点名单** | `config/audience.yaml` | 把「本地」换成你的城市；把竞对/客户/监管主体换成你的 |
| **板块与判级口径** | `references/selection-rubric.md` | 五板块可增删；S/A/B 的定义随行业调整 |
| **信源库** | `references/source-policy.md` | 通用结论（第 1–3 节）可原样保留，只需重建本地源清单 |

**不用改的**：四维打分公式、时效判定、去重三元组、可用性检测、三层阅读结构——这些是跨行业通用的。

---

## 9. 已知限制

- **不能替代人工复核。** LLM 会误判时效与主体，发布前必须抽检 Top3 的数字与日期；模型给的分数是「可讨论的初稿」，不是终审。
- **信源库有时效。** 站点会改反爬、改 CSP、改 URL 结构；清单里每条都带实测日期，超过一个季度建议重测。
- **平台能力依赖。** 在线文档写入、消息推送需要宿主提供对应连接器；没有时降级为本地 md + html 交付，不影响主产物。
- **不构成投资 / 经营 / 用药建议。** 文末固定免责声明，请勿移除。
- **抓取请遵守目标站点的 robots 与服务条款**，控制频率；本系统只读取公开页面，不绕过付费墙。

---

## 10. 贡献与许可

欢迎提 PR，尤其是**信源实测记录**——这是最容易过期、也最有价值的部分。一条合格的信源记录必须包含：域名、状态、实测日期、失败模式编号、结论。

```
Fixes #<issue>
源：xxx.com
实测：2026-12-08
状态：禁内嵌（XFO: SAMEORIGIN）
建议：保留原链标 ⚠️，同文改取 news.qq.com
```

文档与方法论：[CC BY 4.0](LICENSE-docs.md) · 代码（`scripts/`）：[MIT](LICENSE) · © 2026 [jolene](https://github.com/jolene9988)

---

> 🌐 [↑ 回到英文版](#en) · **简体中文（文末）**

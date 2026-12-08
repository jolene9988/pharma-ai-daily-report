# 信源策略与可用性治理（Source Policy）

> 本文是 Step 3.5 的完整执行依据。**每次成稿后、交付前必读。**
> 核心命题：**HTTP 200 ≠ 可读。** 读者点开链接能否看到正文，取决于五类失败模式，其中三类状态码都是 200。

---

## 一、信源分层与分工

| 层级 | 类型 | 作用 | 使用纪律 |
|---|---|---|---|
| **T1** | 政府公告、企业公告/财报、期刊论文、临床试验登记、招投标 | 定**事实** | 数字、日期、适用范围必须回溯到这一层核对 |
| **T2** | 医药垂媒（医药经济报、健康界、动脉网、医药魔方、医学界等） | 定**口径** | 主要引用层；可内嵌率高于综合媒体 |
| **T3** | 综合媒体（新华社、人民网、央广网、财联社、第一财经、腾讯新闻、新浪财经） | 定**传播** | 政府稿被禁内嵌时的首选同文替代 |
| **T4** | 聚合稿 / 行业周报 / 公众号 / 自媒体 | 只作**线索** | 必须回溯源事件本体日期，不得直接引用 |

**取源顺序：T1 定事实 → T2 定口径 → T3 做可读性替代 → T4 只当线索。**

一条合格的主源应满足：T1 或 T2 出身 + 无禁内嵌头 + 正文可直达。三者缺一，就要准备替代源。

---

## 二、五类失败模式

| # | 失败模式 | 判定特征 | 处置 |
|---|---|---|---|
| ① | 死链 / 反爬 | 状态码 403 / 404 / 000 | **必须换源**（英文站 Cloudflare 403 极常见） |
| ② | JS 渲染 SPA | 200 但正文命中 0；HTML < 15KB 且无 `charset` 声明 | 换源，省一轮编码复测 |
| ③ | **禁止内嵌** | `X-Frame-Options: SAMEORIGIN/DENY/ALLOW-FROM`，或 `CSP: frame-ancestors` 限白名单 | **保留原链标 ⚠️，另补一个可内嵌同文源** |
| ④ | 移动端 JS 跳转 | 页面含 `navigator.userAgent` + `Mobile` 判定并跳 `wap.*` | 标「仅桌面浏览器」或换源 |
| ⑤ | https 网关异常 | https 返回 000/504，http 返回 200 且正文完整、无 HSTS | 直接给 http 链接 |

### 检查命令

```bash
UA="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
MUA="Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"

# ① 状态码
curl -s -o /dev/null -w "%{http_code}" -L --max-time 20 -A "$UA" "<url>"

# ② 正文是否在 HTML 内（先探编码，见第三节）
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -oiE 'charset=[a-z0-9-]+' | head -2
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -c "<正文关键词>"

# ③ 内嵌策略（最易漏，预览面板必踩）
curl -s -I -L --max-time 20 -A "$UA" "<url>" | grep -iE "^(x-frame-options|content-security-policy)"

# ④ 移动端跳转
curl -s -L --max-time 25 -A "$UA" "<url>" | grep -oE "if ?\(.{0,220}Mobile.{0,220}" | head -3
```

> **CSP 可能只在 HEAD 或特定响应出现**：`curl -I` 与 GET 各查一次，只看 GET 正文会漏判。

### 四项全过才算 ✅

`200` + 正文命中 > 0 + 无禁内嵌头 + 无移动跳转。任一失败按上表处置，**不允许「先发出去再说」**。

---

## 三、编码探测顺序（顺序错了会误杀）

```bash
# 1) 探测声明
curl -s -L -A "$UA" "<url>" | grep -oiE 'charset=[a-z0-9-]+' | head -2
# 2) 无声明时直接按 UTF-8 检索
curl -s -L -A "$UA" "<url>" | grep -c "<关键词>"
# 3) 仅当命中 0 时，才尝试 GB18030
curl -s -L -A "$UA" "<url>" | iconv -f GB18030 -t UTF-8//IGNORE | grep -c "<关键词>"
```

**对 UTF-8 页面套 iconv，会把正常中文转成乱码，得到「命中 0」的假阴性**——看起来像 SPA，实际是完全可用的源。

- 已知需 iconv：`cnr.cn`（央广网）、部分地方新闻站（gb2312）、`pad.zol.com.cn`（GBK）
- 已知**无需** iconv：`m.cnpharm.com`、绝大多数省级政府站

---

## 四、可内嵌白名单（实测记录）

> 判定为「200 + 正文可读 + 未返回禁内嵌头」。日期为最近一次实测，超过一个季度建议重测。

### 4.1 门户与财经（优先级最高的替代源）

| 域名 | 实测 | 备注 |
|---|---|---|
| `news.qq.com` / `new.qq.com` / `gu.qq.com` | 2026-11-13 | 政府稿、地方稿最常用的同文替代源 |
| `k.sina.com.cn` | 2026-10-14 | 同上，移动端友好 |
| `finance.sina.com.cn` / `finance.sina.cn` / `cj.sina.com.cn` / `wap.cj.sina.cn` | 2026-11-30 | 地方党报稿常用转载源 |
| `163.com/dy/article/*` / `dy.163.com` | 2026-10-26 | 网易号，复测稳定 |
| `caifuhao.eastmoney.com` | 2026-11-25 | 财经/公告类主源 |
| `cls.cn`（财联社） | 2026-10-16 | 医药一级市场快讯 |
| `cnstock.com`（中国证券网） | 2026-10-16 | 上市公司动态 |
| `cfi.net.cn`（中财网） | 2026-11-10 | 财报与研报摘要 |
| `21jingji.com` | 2026-09-28 | 深度稿可用 |
| `eeo.com.cn` / `cet.com.cn` / `cb.com.cn` / `jingjiribao.cn` | 2026-10-13 | 财经与产业报道 |
| `finance.china.com.cn` / `news.china.com` | 2026-11-13 | 中国网财经、中华网 |
| `i.ifeng.com` | 2026-11-23 | 凤凰网正文页 |

### 4.2 央媒与地方党报

| 域名 | 实测 | 备注 |
|---|---|---|
| `xinhuanet.com` 各频道（`news.cn` 及各省市频道、`jjckb.xinhuanet.com` 等） | 2026-10-21 | 部分频道 https 异常时走 http |
| `mrdx.cn`（新华每日电讯） | 2026-10-22 | — |
| `cnr.cn`（央广网） | 2026-11-05 | **需 iconv GB18030** |
| `chinadaily.com.cn` / `cn.chinadaily.com.cn` | 2026-10-12 | `ex.chinadaily.com.cn` 例外（DENY） |
| `stdaily.com`（科技日报） | 2026-11-26 | 复测稳定 |
| `thepaper.cn`（澎湃） | 2026-10-14 | — |
| `chinanews.com` 及地方站 | 2026-11-30 | 部分地方站为 gb2312 |
| `gmw.cn` 部分频道 | 2026-09-24 | `difang.gmw.cn` 为 SPA 空壳，不可用 |
| `<地方党报数字报>` / `<地方新闻客户端>` / `<地方新闻网>` | 换市场后补录 | 本地稿首选：党报数字报、省级新闻客户端、地方新闻网，按 `market.city` 实测后填入 |
| `newspaper.jxnews.com.cn` / `zjrb.zjol.com.cn` | 2026-11-23 | 地方党报数字报，多为静态 HTML |
| `hinews.cn` / `linyi.iqilu.com` / `dzwww.com` / `news.dayoo.com` / `icswb.com` / `qx.tynews.com.cn` / `ori.hangzhou.com.cn` / `xm.fjsen.com` / `news.hubeidaily.net` / `hb.cri.cn` / `nw.eastday.com` | 2026-10 至 2026-11 | 地方新闻与政务稿替代源 |

### 4.3 医药垂直媒体

| 域名 | 实测 | 备注 |
|---|---|---|
| `vbdata.cn`（动脉网） | 2026-11-26 | 深度稿主源 |
| `vcbeathealth.com` | 2026-10-13 | 动脉网英文站 |
| `phirda.com`（医药地理） | 2026-11-13 | 可内嵌 |
| `cn-healthcare.com`（健康界） | 2026-11-13 | 可内嵌 |
| `qianfanghub.com`（千方医数集） | 2026-11-23 | 医药 AI 深度内容 |
| `jkb.com.cn`（健康报） | 2026-09-24 | — |
| `cntcm.com.cn`（中国中医药网） | 2026-09-24 | — |
| `medical.sciencenet.cn` / `news.sciencenet.cn` | 2026-10-12 | 科研稿 |
| `hhmglobal.com` | 2026-10-22 | 监管类英文稿 |
| `global.pharmcube.com` | 2026-09-29 | 仅 `upgrade-insecure-requests`，可内嵌 |

### 4.4 政府 / 监管（少数可内嵌，必须逐条实测）

| 域名 | 实测 | 结论 |
|---|---|---|
| `nhsa.gov.cn`（国家医保局） | 2026-09-24 | 未返回禁内嵌头，可直接内嵌 |
| `cfdi.org.cn`（药监局核查中心） | 2026-10-09 | 可内嵌 |
| `kw.beijing.gov.cn` | 2026-10-10 | 可内嵌 |
| `wjw.jiangsu.gov.cn` | 2026-10-12 | 省级卫健委**未**禁内嵌 |
| `mpa.jl.gov.cn` | 2026-10-22 | 省药监局转载国家局全文，`nmpa.gov.cn` 412 时的替代 |
| `yuhang.gov.cn` | 2026-11-05 | 区级政府站中的正面例 |

> ★ **不得按域名类别预设。** 同为省级政府部门：卫健委（某省）可内嵌，医保局（另一省）禁内嵌。政府站一律逐条实测。

### 4.5 英文与海外

| 域名 | 实测 | 备注 |
|---|---|---|
| `venturecapital.com` / `unite.ai` / `vohnetwork.com` | 2026-11-11 | AI/医疗科技垂媒，复测稳定 |
| `european-biotechnology.com` / `worldpharmatoday.com` / `biopharmaapac.com` | 2026-09-28 | 生物医药 |
| `miragenews.com` | 2026-10-14 | 常载哈佛医学院等科研稿 |
| `irpharm.com` | 2026-10-14 | 韩国医疗 AI 垂媒 |
| `biotechniques.com` | 2026-10-14 | CSP 仅 `report-only`，不拦内嵌 |
| `healthnewspapers.com` | 2026-11-10 | 无 `frame-ancestors` |
| `medisimaging.com` | 2026-11-04 | 影像 AI 官方新闻 |
| `chosun.com/english` | 2026-11-26 | 产业分析带数据 |
| `manilatimes.net` | 2026-10-09 | PR Newswire 转载页 |
| `simbiosys.com` / `ascoai.org` | 2026-10-21 | 机构官网，未禁内嵌 |

### 4.6 深度与科技媒体

| 域名 | 实测 | 备注 |
|---|---|---|
| `huxiu.com`（虎嗅） | 2026-11-26 | 深度稿可用 |
| `jiqizhixin.com`（机器之心） | 2026-11-13 | 英文 AI 论文的中文替代 |
| `hub.baai.ac.cn`（智源社区） | 2026-10-23 | 转彭博/外媒稿，中文可内嵌 |
| `donews.com` / `ebrun.com` / `m.c114.com.cn` / `admin5.com` | 2026-09~10 | 产业动态 |
| `news.10jqka.com.cn` / `field.10jqka.com.cn` | 2026-10-12 | 与 `m.10jqka.com.cn` 不同，未禁内嵌 |

---

## 五、禁内嵌 / 不可用黑名单

### 5.1 政府与企业官网（普遍禁内嵌或反爬）

| 域名 | 现象 |
|---|---|
| `<某市政府>.gov.cn` 及其移动 / 子站 | `frame-ancestors https://*.gov.cn` |
| `<省级医保局>` | `XFO: SAMEORIGIN` + `frame-ancestors` |
| `<市卫健委>` / `<市药监局>` / `<市科委>` 等 | 同上 |
| `nmpa.gov.cn` / `nhc.gov.cn` | **412 反爬**，须换同文源 |
| `openai.com` | `frame-ancestors 'none'` |
| `astrazeneca.com` / `cstonepharma.com` | 药企官网禁内嵌 |
| `<本地高校>.edu.cn` | 高校站常为 `SAMEORIGIN` + `default-src 'self'` |
| `bdagh.com` / `ybj.xlgl.gov.cn` / `pib.gov.in` | 政府/园区站禁内嵌 |
| `qcc.com`（企查查） | `SAMEORIGIN` |

### 5.2 媒体与平台

| 域名 | 现象 |
|---|---|
| `mp.weixin.qq.com` | `frame-ancestors` 仅腾讯自有域名；正文抓取时灵时不灵，**不可作唯一来源** |
| `toutiao.com` | `frame-ancestors` 限字节系 + 正文需 JS 渲染 |
| `stcn.com` / `m.cnpharm.com` / `cnpharm.com` | `XFO: SAMEORIGIN` / `ALLOW-FROM` |
| `bydrug.pharmcube.com` | `XFO: ALLOW-FROM` |
| `m.10jqka.com.cn` | `frame-ancestors` 限自有域名 |
| `tmtpost.com` / `jiemian.com` / `yicai.com` | 综合深度媒体，普遍 `SAMEORIGIN` |
| `jwview.com` / `ipaper.ce.cn` / `ex.chinadaily.com.cn` | 禁内嵌 |
| `morningstar.com` / `curetoday.com` / `diagnosticimaging.com` / `medicaleconomics.com` / `epaper.tianjinwe.com` | `SAMEORIGIN` |
| `thehindubusinessline.com` / `ksl.com` / `kalkinemedia.com` / `pharmato.ai` | `SAMEORIGIN` / `DENY` |
| `nfnews.com` / `item.btime.com` / `valueaddvc.com` | `frame-ancestors` 限自有域名 |
| `superpowerdaily.com` / `lifesciences.digital` | Business Wire 转载页，`SAMEORIGIN` |

### 5.3 不可用 / SPA 空壳 / 连接失败

`marketscreener.com`、`tradingview.com`、`247wallst.com`、`pharma.economictimes.indiatimes.com`（路透系转载站，几乎全 403/000）、`firstwordpharma.com`（200 但正文 0）、`thepharmaletter.com`（202 空壳）、`biotechreality.com`、`deccanherald.com`、`ground.news`、`nationpress.com`、`qizhiwang.org.cn`、`epaper.zqrb.cn`、`sx.people.com.cn`、`district.ce.cn`、`www1.cfi.net.cn`、`cnii.com.cn`、`m.voc.com.cn`、`jfdaily.com` 详情页、`difang.gmw.cn`、`health.ycwb.com`、`news.pharmnet.com.cn`、`shobserver.com`、`m.chinanews.com`（移动端 SPA）、`wisevoter.com`、`shangdaovc.cn`（204 空壳）。

### 5.4 失败模式⑤（https 异常，改给 http 即可）

`people.com.cn` 的部分地方频道 —— 均为 **https 000 / http 200 且正文完整、无 HSTS**，直接给 http 链接。
但 `finance.people.com.cn` 的 https 与 http 均 200 —— **人民网子站仍须逐条实测，不能按母域推断**。

---

## 六、换源原则

### 6.1 优先级

1. **同文异源**：同一篇稿的另一家转载（头条稿 → 腾讯新闻稿）> 直接删来源。
2. **政府稿替代路径**（命中率从高到低）：
   地方党报数字报（`newspaper.*` / `epaper.*`）→ 新华社/人民网地方频道 → 省级卫健委或药监局官网转载。
3. **英文稿替代路径**：中文财经源（`news.qq.com` / `finance.sina.cn` / `k.sina.com.cn`）→ 可内嵌英文垂媒（`unite.ai` / `vohnetwork.com` / `miragenews.com`）→ 放弃该条。
4. **确实只有单一来源**：保留并加注打开方式，同时把关键条款/数据**全文内联进条目正文**，保证读者不点链接也能拿到事实。

### 6.2 三条止损规则

- 同一稿的首发站与 2 个常见转载站都不可用 → **直接弃用该条**，不逐站试探；
- 政府当日新发文件常无同文转载 → 不要为找替代源耗掉半轮检索，内联条款 + 标 ⚠️ 即可；
- 英文 Reuters 系稿件的转载站（marketscreener / tradingview / 247wallst / economictimes）几乎全不可用 → 不要按域名逐个试。

### 6.3 标记约定

| 标记 | 含义 |
|---|---|
| `✅` | 可直接打开，正文可读，可内嵌 |
| `⚠️需外部浏览器` | 正文可读，但禁内嵌（政府站、公众号、部分媒体） |
| `⚠️仅桌面浏览器` | 移动端会跳转或被拦 |

---

## 七、时效核验（与信源同等重要）

**判定基准是事件本体日期，不是文章发布日期。** 高发形态：

| 形态 | 识别方法 | 实例 |
|---|---|---|
| 顶刊成果「近日发表」 | 查论文 DOI 的 online date | 某肝癌 AI 研究 8 月发表，10 月被集中转载 |
| 融资「closes / raises」 | 交叉核对轮次关闭时间 | 某 AI 制药 $2.1B B 轮实为 5 月关闭，10 月才被报道 |
| 政府文件「最新发布」 | 查文号与印发日期 | 某省方案 9-18 印发，10-30 起集中报道 |
| 医院「上线新系统」 | 查首次发布/验收时间 | 儿科 AI 家庭医生 4 月上线，11 月被「探访」稿重写 |
| 部委转发地方文件 | 查地方政府原文日期 | 常晚 10 天以上 |

规则：**超 48 小时不进 Top10**（可下沉为深度稿的场景证据）；有实质增量则标 `[更新]` 写增量。

---

## 八、维护 SOP

### 8.1 每条实测记录必须含五个字段

```markdown
| 域名 | 状态 | 实测日期 | 失败模式 | 结论/备注 |
|---|---|---|---|---|
| example.gov.cn | 禁内嵌 | 2026-11-10 | ③ | CSP frame-ancestors 限 *.gov.cn，须配同文源 |
```

失败模式编号对应第二节 ①–⑤，便于下次直接按类型处置。

### 8.2 节奏

| 频率 | 动作 |
|---|---|
| 每期 | 新增实测源即时追加；发现失效源标日期与现象 |
| 每月 | 抽查 20% 高频源；统计可用率与可内嵌率 |
| 每季 | 全量复核白名单；清理连续 3 个月不可用的源 |

### 8.3 源健康度指标

| 指标 | 定义 | 阈值 |
|---|---|---|
| 可用率 | 最近 20 次抓取中 200 且正文命中的比例 | < 70% 降为备用 |
| 可内嵌率 | 无 `XFO` / `frame-ancestors` 限制的比例 | 为 0 时不得作唯一来源 |
| 时效偏差 | 文章发布日 − 事件本体日 | > 3 天只作线索 |

---

## 九、合规与边界

- 只读取公开页面，**不绕过付费墙、不破解登录、不伪造 UA 绕过封禁**（UA 仅用于正常浏览器兼容）。
- 控制请求频率，遵守目标站 `robots.txt` 与服务条款。
- 引用一律「转述 + 标出处」，**不整段照搬**；数据回溯源出机构。
- 涉及个人健康信息、未公开财报、内幕信息的内容一律不收。

# 知识库扩充：2026-10-20 待审核增量

**状态：PROPOSED / PENDING。** 本批新增来源与片段均为 `pending`，没有复审人、审核日期或
批准记录；没有生成向量，没有发布，也没有改动当前线上知识包 `approved-20261011b`
（158 个来源、287 个片段、`kb-f08fa4fd8b583700`）。

> 后续的 2026 级新生入学批次建在本批之上；最终候选见
> [新生入学知识库 2026-10-21](KNOWLEDGE_FRESHMAN_20261021.zh-CN.md)
> （`kb-6f76c1470e03b638`，178 来源 / 364 片段，包含本批与新生批）。

## 为什么扩

对现有 287 个片段按主题盘点后，最明显的缺口不是“资料不够多”，而是**高频、长期可用的
办事信息太薄**：

| 主题 | 现有片段 | 问题 |
|---|---:|---|
| 教师名录 | 102 | 已较完整，但不是本轮重点 |
| 新生指南 | 31 | 2024/2025 学院指南，部分已过期 |
| 校园卡 | 3 | 只有“小程序可挂失”“费用地点待核实”，没有补卡、充值、虚拟卡、电费细节 |
| 图书馆 | 7 | 借阅数量、逾期赔偿、预约、校外访问只有一句话摘要 |
| 食堂 | 0 | 只有一条被排除的后勤暑假通知 |
| 作息/校历 | 0 | 没有上课时间、熄灯时间 |
| 调寝/校外住宿/留校 | 6 | 来自旧指南，缺当前流程与材料 |
| 档案 | 5 | 以 2023 年毕业转递通知为主，缺查档/去向/调档 |
| 报修 | 17 | 多为楼寓维修摘要，缺当前报修电话 |
| 四六级 | 3 | 只有 2026 年上半年，已过期 |

本轮优先补“学生会在 10—12 月问、且明年仍然适用”的内容，而不是再堆一批会过期的新闻。

## 新增内容

### RAG 待审核包

目录：`data/cdut/rag/packages/pending-20261020/`

- `sources.json`：10 个官方来源
- `chunks.jsonl`：32 个片段，全部 `verification_status=pending`
- `PACKAGE_README.md`：来源、限制和未做的事
- `REVIEW_CHECKLIST.md`：审核清单

待审核快照候选：`data/cdut/rag/candidates/pending-20261020/`
（`kb-12d524c26b406a77`，168 个来源、319 个片段；包含基线全部内容，只追加，不删除）。

| source_id | 页面 | 日期 | 时效 | 新增片段 |
|---|---|---|---:|---:|
| `cdut:source:schedule` | [作息时间](https://www.aao.cdut.edu.cn/xlzx/zxsj.htm) | 无 | unknown | 2 |
| `cdut:source:canteen-guide` | [餐饮服务简介](https://clhq.cdut.edu.cn/info/1067/2468.htm) | 无 | unknown | 3 |
| `cdut:source:canteen-booking` | [餐饮服务（订餐）](https://clhq.cdut.edu.cn/fwdt1/cyfw.htm) | 无 | unknown | 1 |
| `cdut:source:dorm-service` | [楼寓服务内容](https://clhq.cdut.edu.cn/info/1037/2472.htm) | 无 | unknown | 4 |
| `cdut:source:repair-service` | [零星维修](https://clhq.cdut.edu.cn/fwdt1/lxwx.htm) | 无 | unknown | 1 |
| `cdut:source:archive-guide` | [学生档案服务指南](https://dag.cdut.edu.cn/info/1038/1250.htm) | 无 | unknown | 3 |
| `cdut:source:card-guide-2024-v4` | [学生版指南第四版 PDF](https://wxc.cdut.edu.cn/__local/8/1C/3C/0F34CEA8E563BE8802193833FE4_CFB792C4_36A72F.pdf) | 2024-08 | unknown | 6 |
| `cdut:source:lib-faq-current` | [图书馆常见问题](https://lib.cdut.edu.cn/fw/qtfw/cjwt.htm) | 无 | unknown | 6 |
| `cdut:source:cet-2026h2` | [2026 下半年四六级](https://www.cdut.edu.cn/info/1064/23905.htm) | 2026-09-10 | current | 3 |
| `cdut:source:scholarship-mee-2026` | [机电 2026 国家奖助学金](https://mee.cdut.edu.cn/info/1049/3837.htm) | 2026-09-28 | current | 3 |

### 通知与资料（`data/cdut/knowledge.json`）

新增 9 条 `official_document` 记录，原 6 条保留；`cdut:knowledge:library-borrowing-current`
以 `supersedes` 取代 2017 年的新生借书条目，旧记录仍可在历史筛选中看到。

| record_id | 标题 | 类型 |
|---|---|---|
| `cdut:knowledge:academic-schedule` | 成都理工大学教学作息时间 | guide |
| `cdut:knowledge:canteen-hours` | 食堂营业时间与特色餐饮 | guide |
| `cdut:knowledge:dorm-adjustment` | 调寝、校外住宿与假期留校办理 | guide |
| `cdut:knowledge:campus-card-2024` | 校园卡挂失、补卡、充值与虚拟卡 | guide |
| `cdut:knowledge:library-borrowing-current` | 图书馆借阅、逾期赔偿与校外访问 | guide |
| `cdut:knowledge:archive-service` | 学生档案查阅、去向查询与调档 | guide |
| `cdut:knowledge:repair-service` | 零星维修与市政服务电话 | guide |
| `cdut:knowledge:cet-2026h2` | 2026 年下半年全国大学英语四六级考试安排 | notice |
| `cdut:knowledge:scholarship-mee-2026` | 机电工程学院 2026 年本科生国家奖助学金评审 | notice |

## 关键事实（逐条来自原文）

- 作息：第一节课 08:10—08:55，熄灯 22:30；职工上午 08:00—12:00、下午 14:30—18:00。
- 食堂：芙蓉餐厅早餐 6:40—8:40；美食城 7:20—21:30；北苑售卖点 6:30—21:30。
- 校园卡：挂失/解挂可在自助机或“成理校园卡”小程序；自助补卡要求卡内余额大于 20 元；
  小程序充值仅支持微信，支付宝走生活号“缴费大厅”；默认消费限额每餐 50 元、每天 80 元。
- 图书馆：本科生 40 本、研究生/教职工 50 本，借期两个月，续借 1 个月；逾期不罚款但
  影响继续借书；丢书可赔书（2 元编目加工费）或按原价 5—20 倍赔款。
- 调寝：松林 2 号公寓 102，电话 028-84076460；校外住宿仅限办理学年内有效。
- 档案：毕业生可用学号姓名查去向；调档需调档函；退学学生另需离校通知单、退学文件、成绩单。
- 四六级：口试 11 月 21—22 日，笔试 12 月 12 日；报名已于 9 月 28 日 17:00 截止。
- 奖助学金：国家助学金 2500/3700/4900 元三档；国奖要求参评学年无不及格、成绩和综测均前 10%。

## 明确保留的未知

- 校园卡补卡的**工本费金额**和**补卡机具体位置**：2024 年指南没有写，保持未知，片段内
  明确提示以校园卡中心最新公告/设备提示为准。
- 食堂假期营业时间、校历具体日期、2026 年秋季期末考试安排：没有可靠正文，不补造。
- 机电工程学院奖助学金细则只适用于该学院，不写成全校规则。

## 访问方式与限制

- 直接请求 `*.cdut.edu.cn` 返回 HTTP 412；正文通过只读公开文本提取服务读取，未登录、
  未访问受限内容。PDF 为直接下载，SHA-256 与 `data/cdut/README.md` 记录一致。
- 无发布日期页面标 `temporal_status=unknown`，不把“采集日期”当“发布日期”。
- 没有运行 embedding：本地没有 `CF_ACCOUNT_ID` / `CF_API_TOKEN`，因此候选没有
  `vectors.sqlite`，不能 `preview`/`publish`。这是有意的停点，不是失败。

## 审核与发布步骤

```powershell
# 1. 只读校验包与候选
.venv\Scripts\python.exe -m pytest -q tests\test_knowledge_expansion.py

# 2. 人工审核 PACKAGE_README.md 与 REVIEW_CHECKLIST.md
#    通过后，按现有流程生成 approved 包和审批记录；不要直接发布 pending 快照。

# 3. 生成向量（需要真实 Cloudflare 凭据，从仓库外注入）
.venv\Scripts\python.exe scripts\knowledge_release.py embed --candidate <approved-candidate>

# 4. 预览后发布；`expected-current` 必须是当前线上版本
.venv\Scripts\python.exe scripts\knowledge_release.py preview --candidate <approved-candidate> --store data/cdut/rag
.venv\Scripts\python.exe scripts\knowledge_release.py publish --candidate <approved-candidate> --store data/cdut/rag --expected-current kb-f08fa4fd8b583700
```

发布到线上 VPS 仍需单独授权；本文件不构成部署记录。

## 验证记录

| 命令 | 结果 |
|---|---|
| `pytest -q tests/test_knowledge_expansion.py` | 4 passed |
| `pytest -q tests/test_knowledge.py tests/test_knowledge_release.py` | 29 passed |
| `import_knowledge.py --check-only` | 9 条记录通过格式/来源校验 |
| `read_candidate(candidates/pending-20261020)` | 168 sources / 319 chunks / pending=true，校验和与 manifest 一致 |

已知与本次改动无关的 Windows 基线失败：`tests/test_knowledge_package.py` 的
`approved-20261011` 校验和（工作区 CRLF 与提交内容不一致）和 `bootstrap.json` 版本比较；
`tests/test_wechat_package.py` 同一校验和问题。未修改这些基线文件。

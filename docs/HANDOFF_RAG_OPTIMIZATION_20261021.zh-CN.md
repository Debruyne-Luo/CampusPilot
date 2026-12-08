# Codex 交接：RAG 检索与发布优化（2026-10-21）

**状态：PROPOSED。** 数据侧已完成待审核包、评测集和审计；本单只交接代码/检索/向量/发布
优化，不改变官方事实，不代替 Product Owner 审批。Codex 接受后再建 Issue 并确认范围。

## 模块名称

Retrieval / RAG 优化（教师片段隔离、有效期字段、向量与混合检索评估、发布流程）。

## 目标

在不改变既有官方事实和权限边界的前提下：

1. 让教师结构化片段不再与长文档知识混排；
2. 让 `valid_from` / `valid_until` 从 package 进入 `RagChunk`，过期内容可硬过滤；
3. 为 `pending-20261021-freshman` 生成向量并用新题集比较 BM25 / vector / hybrid；
4. 修复 `cp-086` 类“泛化片段压过具体片段”的排序问题；
5. 在审批通过前不服务 pending 快照，不擅自 publish/deploy。

## 当前状态

- 线上：`approved-20261011b` / `kb-f08fa4fd8b583700`，158 来源 / 287 片段。
- 在审候选：`data/cdut/rag/candidates/pending-20261021-freshman/`，
  `kb-6f76c1470e03b638`，178 来源 / 364 片段，**pending，无 vectors.sqlite**。
- 数据包：
  - `data/cdut/rag/packages/pending-20261020/`
  - `data/cdut/rag/packages/pending-20261021-freshman/`
- 审计与指标：`docs/KNOWLEDGE_RAG_AUDIT_20261021.zh-CN.md`
- 新生题集：`evaluation/freshman-20261021/cases.jsonl`（34 题，`authored_unreviewed`）
- 最新词法报告：`evaluation/reports/freshman-lexical-20261021.json`
- 回归：158 passed（新生 + 知识 + Agent/检索相关）。

## 上游输入

- 已审核/待审核的知识包（`sources.json`、`chunks.jsonl`、README、审核清单）。
- 现有 `KnowledgeSnapshot` / `RagChunk` / `RagSource` 契约。
- 现有 `knowledge_release.py`、`knowledge_package.py`、`retrieval/*` 实现。
- 真实 `CF_ACCOUNT_ID` / `CF_API_TOKEN`（从仓库外注入，不写入仓库）。
- Product Owner 的审批记录和发布授权。

## 下游输出

- 可复现的候选：`snapshot.json` + `vectors.sqlite` + manifest。
- 检索对比报告：BM25 / vector / hybrid 在旧 56 题 + 新生 34 题上的 R@1/R@5/MRR、
  拒绝/误拒、延迟、降级。
- 变更说明：代码改动、测试结果、未执行项、残余风险。
- 发布建议；实际 publish/deploy 仍由 Tech Lead 决定。

## 接口 / schemas

- `backend/src/campuspilot/rag.py`：`RagChunk.valid_from/valid_until` 已存在；当前
  `knowledge_package.build()` 未传入。建议在 package source/chunk 字段与 RagChunk 之间补映射。
- `backend/src/campuspilot/retrieval/bm25.py`：`eligible()` 已处理有效期和 stale；
  教师片段过滤应在这里之前或索引构建时完成。
- `backend/src/campuspilot/knowledge_release.py`：`write_candidate` / `embed_candidate` /
  `publish`；不要绕过 pending 门禁。
- `evaluation/freshman-20261021/cases.jsonl`：字段与 `eval_colloquial.py` 兼容。
- 未批准字段一律标 PROPOSED，不新增未登记 schema。

## 依赖

- Cloudflare Workers AI `@cf/baai/bge-m3`（1024 维）与凭据。
- 现有 `knowledge_release.py embed` 路径和 sqlite-vec/numpy 回退。
- Product Owner 对来源和事实的审批（数据侧不替代）。
- 当前 `approved-20261011b` 作为 `expected-current`。

## 允许修改范围

- `backend/src/campuspilot/knowledge_package.py`：有效期字段映射、教师片段排除/标记。
- `backend/src/campuspilot/retrieval/*`：教师片段隔离、候选集过滤、必要的测试。
- `backend/src/campuspilot/rag.py`：只做与已存在 `valid_from/valid_until` 一致的读取/过滤。
- `tests/test_retrieval_tuning.py`、`tests/test_hybrid_retrieval.py`、必要的回归测试。
- 运行 `knowledge_release.py embed/preview`（不 publish，除非另行授权）。
- 生成/更新评测报告，不改官方事实。

## 禁止修改范围

- 不修改 `data/cdut/knowledge.json` 或 pending 包中的官方事实、日期、电话、金额。
- 不把 pending 来源/片段标成 approved/verified，不自行生成审批记录。
- 不删除既有片段来“提高指标”；需要排除时走显式排除/历史标记。
- 不登录砚湖易办个人中心，不读取个人数据，不把姓名/学号/手机号写入知识库或日志。
- 不自行 merge、push、publish、deploy。
- 不引入未批准的新向量数据库、模型供应商或基础设施。

## 数据来源

- `pending-20261021-freshman` 的 10 个来源见包 README；2026 新生须知是官方页面二维码指向的
  48 页电子书，片段 `ocr=true`，引用带“图片识别，请以原文为准”。
- `pending-20261020` 的 10 个来源见其 README；无发布日期页面标 `unknown`。
- 教师/办公室/地点结构化数据保持原目录来源，不因本单改写。
- 正式验收缺件原件已保存在 `docs/research/originals-20261021/`：选课通知 PDF+正文、成绩复核
  2026-03-16 正文。成绩复核“2 周”与学籍管理办法“10 个工作日”冲突，标 OPEN，未作为现行
  规则集成；见 `docs/KNOWLEDGE_CONFLICTS_20261021.zh-CN.md` 第 9 项。

## 已知问题

1. `cp-086 统一身份认证安全手机换了怎么办？`：数据侧已补 `fresh2026:40`，新片段排第一；
   旧 gold `identity2021:03` 已过时。Codex 不需要再补数据，但要确保新片段不被教师/泛化片段
   挤出；必要时用 rerank/意图过滤。
2. 教师片段 103/364（28%），中位 49 字；与长文档混排会占据向量索引。
3. 86/364 stale；`valid_until` 当前未从 package 写入，日期不能硬过滤。
4. 候选无向量；hybrid 无法测量。旧 56 题 BM25 R@5 0.786，候选 0.768（新片段未标旧 gold）。
5. 34 题新生集是 `authored_unreviewed`，同源标注，不能当独立基准。
6. 生产 `grounding=flag`，误拒/拒答阈值未定；不要直接切 `block`。

## 风险等级

中等。涉及检索排序和发布链路；不涉及写操作或个人数据。向量/发布错误会影响回答可信度，
需要 Tech Lead 审批和回归证据。未知项标 OPEN，不假装已解决。

## 测试

```powershell
# 数据/候选完整性
.venv\Scripts\python.exe -m pytest -q tests\test_knowledge_expansion.py tests\test_freshman_expansion.py

# 检索/Agent 回归
.venv\Scripts\python.exe -m pytest -q tests\test_hybrid_retrieval.py tests\test_retrieval_tuning.py tests\test_agent_loop.py

# 词法评测（当前候选，无向量）
.venv\Scripts\python.exe evaluation\eval_colloquial.py `
  --cases evaluation\freshman-20261021\cases.jsonl `
  --snapshot-dir data\cdut\rag\candidates\pending-20261021-freshman `
  --modes lexical `
  --output evaluation\reports\freshman-lexical-20261021.json

# 向量生成（需仓库外凭据；不要打印密钥）
.venv\Scripts\python.exe scripts\knowledge_release.py embed --candidate <approved-candidate>
```

未执行项：embedding、preview、publish、线上部署。没有真实凭据前不得声称 hybrid 已改善。

## Tested Commit SHA

OPEN。当前是工作区改动，未提交；Codex 接单后从核实的基线开始，记录 base commit 和工作区
改动。数据包/候选的版本为 `kb-6f76c1470e03b638`。

## QA 结果

未执行。按 AGENTS 2026-10-14，Muse 强制 QA 已取消；Codex 负责实现、自动回归、来源和安全
检查，并向 Tech Lead 报告证据。不要等待 Muse。

## 验收标准

1. 教师查询仍通过 `FindTeacherTool` 命中；知识查询不再被 `teacher_lookup` 片段挤占。
2. `valid_from/valid_until` 从 package 正确进入快照；过期片段在默认过滤下不返回。
3. `cp-086` 的新片段保持在前 5；旧 gold `identity2021:03` 更新为历史或新片段，
   且旧 56 题不出现新的明确回归。
4. 有 `vectors.sqlite` 且 `preview` 通过；BM25/vector/hybrid 对比报告包含旧 56 题和新生 34 题，
   报告注明标签限制。
5. pending 快照不可服务；publish 仍受审批和 `expected-current` 保护。
6. 全部相关测试通过；失败项、未执行项和残余风险写入交接。

## 相关 ADR / 文档

- [知识库与 RAG 审计](KNOWLEDGE_RAG_AUDIT_20261021.zh-CN.md)
- [新生入学知识库](KNOWLEDGE_FRESHMAN_20261021.zh-CN.md)
- [检索实现](RETRIEVAL.zh-CN.md)
- [知识包说明](../data/cdut/rag/packages/pending-20261021-freshman/PACKAGE_README.md)
- [新生评测集](../evaluation/freshman-20261021/README.md)

## 负责人 / 评审人 / QA

- 负责人：Codex
- 数据侧：本会话 agent（只继续数据包、冲突清单、题集，不改代码）
- 评审人：Product Owner / Tech Lead
- QA：Codex 自动回归 + Tech Lead 验收（Muse 强制 QA 已取消）

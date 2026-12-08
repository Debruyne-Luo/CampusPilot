# 新生入学知识库扩充：2026-10-21

**状态：PROPOSED / PENDING。** 本批在 `pending-20261020` 候选之上追加 10 个来源、45 个片段，
全部为待审核；没有生成向量，没有发布，线上仍是 `approved-20261011b`
（158 个来源、287 个片段、`kb-f08fa4fd8b583700`）。

## 当前知识库盘点

| 层 | 内容 | 规模 |
|---|---|---:|
| 线上基线 `approved-20261011b` | 教师、办公室、新生指南、奖助、缴费、图书馆、校园卡等 | 158 来源 / 287 片段 |
| 在审候选 `pending-20261021-freshman` | 基线 + 2026-10-20 生活办事增量 + 本批新生增量 | 178 来源 / 364 片段 |
| 旧版“通知与资料” `knowledge.json` | 18 条可筛选记录（校庆、网络、校园卡、食堂、调寝、新生报到等） | 18 条 |

线上基线中主题片段最多的是教师名录 102 条、报修 17 条、奖助 11 条、图书馆 7 条；
2024/2025 学院新生指南另有 31 条片段，分散在 `freshman`、档案、贷款、军训、医保等主题。
本批新增后：教师 103、新生相关 31、奖助 18、图书馆 14、档案 12、缴费 12、调寝 11、校园卡 10。

旧库的主要问题不是“没有新生内容”，而是：

- 新生内容主要来自 **2024/2025 计算机与网络安全学院** 的学院指南，不是学校层面的 2026 版；
- 报到、缴费、户口、档案、绿色通道、军训、公寓门禁、校医院、校车等分散或缺失；
- 2026 年学校官方《新生入学须知》没有进入知识库；
- 砚湖易办只有登录手册片段，没有“能办什么”的总览。

## 本批新增

### 来源

| source_id | 页面 | 日期 | 片段 |
|---|---|---|---:|
| `cdut:source:freshman-guide-2026` | [2026 年新生入学须知](https://www.zs.cdut.edu.cn/info/1146/8401.htm)（页面二维码指向 48 页电子书） | 2026-07 | 30 |
| `cdut:source:green-channel-2026` | [2026 级新生绿色通道](https://xsc.cdut.edu.cn/info/1025/4787.htm) | 2026-08-24 | 3 |
| `cdut:source:portal-home` | [砚湖易办](https://bsdt.cdut.edu.cn/EIP/nonlogin/homePage.htm) | 无 | 2 |
| `cdut:source:faculty-portal` | [教师个人主页平台](https://faculty.cdut.edu.cn/) | 无 | 1 |
| `cdut:source:admissions-charter-2026` | [2026 本科招生章程](https://www.zs.cdut.edu.cn/info/1147/8354.htm) | 无 | 3 |
| `cdut:source:portal-service-guide` | [砚湖易办办事指南](https://bsdt.cdut.edu.cn/EIP/nonlogin/serviceGuide/serviceGuideToPage.htm) | 无 | 2 |
| `cdut:source:identity-help-current` | [统一身份认证使用手册](https://wxc.cdut.edu.cn/info/1013/1560.htm) | 无 | 1 |
| `cdut:source:psych-fall-2026` | [2026 秋季心理咨询](https://xljk.cdut.edu.cn/info/1072/3678.htm) | 2026-08-28 | 1 |
| `cdut:source:welcome-site` | [迎新网](https://yx.cdut.edu.cn/) | 无 | 1 |
| `cdut:source:student-email-guide` | [学生邮箱激活方法](https://wxc.cdut.edu.cn/info/1012/3873.htm) | 2022-05-26 | 1 |

### 新生须知覆盖

- 报到：2026-08-29/30、8:30—21:00、请假、迎新网、无迎新接待站、招生办电话
- 交通：双流/天府机场、火车北站、东客站、南站、西站到“理工大学站 E 口”
- 材料：录取通知书、户口迁移证、团组织关系、纸质档案
- 户口：自愿迁移、四川人口信息服务网、10-30/11-06 节点、迁移证编号顺序
- 团组织：智慧团建、线下档案/团员证/介绍信
- 档案：自带/邮寄、成都与宜宾地址、密封骑缝章
- 缴费：微信/网上平台/支付宝、2026 级学费与住宿费表、电子票据
- 资助：生源地贷款、绿色通道、爱心助学包、缓缴学费
- 生活：床上用品 590 元/套、军训、学院电话、奖助体系、图书馆、餐厅
- 校园：一卡通、公寓门禁/用电/报修/洗衣/开水、运动场馆、小白龙、校医院/医保、
  学生综合保险、安全提示、易班、团学社团、校区地址、修业年限、入学复查
- 办事入口：砚湖易办入口/登录/高频服务、办事指南 135 项服务、新生统一身份认证账号激活、安全手机更换、教师主页平台、迎新网在线报到

## 抓取结论

你问的两个地址都可以抓，但方式不同：

| 地址 | 直接请求 | 只读文本提取 | 结论 |
|---|---|---|---|
| `https://bsdt.cdut.edu.cn/EIP/nonlogin/homePage.htm` | HTTP 200，45 KB HTML | 200，可读首页导航/高频事项 | 可直接抓；只取未登录公开首页，不登录个人中心 |
| `https://faculty.cdut.edu.cn/` | HTTP 412（反爬挑战） | 200，72 KB 文本 | 可通过只读文本提取服务抓公开首页；未登录、未访问教师后台 |

`faculty.cdut.edu.cn` 是教师主页平台，不是新生办事系统。本批只收录“平台入口/用途”一个片段，
没有新增教师个人字段，避免把教师主页信息当成课程或办公时间保证。

### 通知与资料（旧版卡片）

`data/cdut/knowledge.json` 新增 3 条 `official_document` 记录：2026 级新生报到与入学材料、
2026 级新生缴费标准与方式、2026 级新生绿色通道。旧记录保留，仍按时间筛选显示“已结束”或
“参考”。

## 重要限制

- **新生须知是图片电子书 OCR**：48 页图片先下载，再用 RapidOCR 识别；关键数字（学费表、
  学院电话、医保比例、保险金额）已对照原图复核，但 OCR 仍可能有错字。所有 28 个 guide 片段
  都带 `ocr=true`，引用时会附加“图片识别，请以原文为准”。
- 日期型片段（报到、床上用品、学生综合保险、绿色通道）标 `stale=true`，检索降权并提示
  可能已过期；2026-10-21 时这些节点多数已过。
- 学费表是 2026 级普通本科标准；具体专业归类、住宿安排和最终金额以录取专业/缴费平台为准。
- 砚湖易办只取未登录首页；页面上的“30 个部门、161 个服务”等数字会变化。
- 没有生成向量、没有发布；候选是 `pending`，`SnapshotStore` 会拒绝服务 pending 快照。

## 文件

- 待审核包：`data/cdut/rag/packages/pending-20261021-freshman/`
- 候选快照：`data/cdut/rag/candidates/pending-20261021-freshman/`
  （`kb-6f76c1470e03b638`，178 来源 / 364 片段）
- OCR 原文与页图：`output/freshman-20261021/`（本地工作产物，未提交）
- 回归测试：`tests/test_freshman_expansion.py`

## 审核与发布

1. 对照 48 页原图核对报到日期、缴费表、学院电话、医保比例、保险金额。
2. 决定本批与 `pending-20261020` 是合并成一个 approved 包，还是分两批审批。
3. 审批通过后再 `embed`（需要仓库外 Cloudflare 凭据）、`preview`、`publish`。
4. 发布到线上 VPS 仍需单独授权。

## 验证记录

评测集与优化建议见 [知识库与 RAG 审计 2026-10-21](KNOWLEDGE_RAG_AUDIT_20261021.zh-CN.md)。

| 命令 | 结果 |
|---|---|
| `pytest -q tests/test_freshman_expansion.py` | 4 passed |
| `read_candidate(candidates/pending-20261021-freshman)` | 178 sources / 364 chunks / pending=true，校验和与 manifest 一致 |
| 45 个新片段哈希 | 全部与 `text_sha256` 一致 |
| OCR 标记 | 29 个 guide 片段 `ocr=true`；8 个日期型片段 `stale=true` |
| `import_knowledge.py --check-only` | 3 条新生卡片记录通过格式/来源校验；`knowledge.json` 现 18 条 |

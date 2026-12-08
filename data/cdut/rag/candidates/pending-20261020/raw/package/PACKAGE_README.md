# CampusPilot 待审核知识包 — pending-20261020

状态：**pending**。本包中所有来源和片段均为待审核，没有复审人、审核日期或批准记录。
它是在 `approved-20261011b` 基础上的增量包，只新增来源和片段，不删除、不覆盖既有内容。

## 这一包解决什么

现有知识库 287 个片段中，教师名录 102 个、新生指南 31 个，而校园卡只有 3 个很薄的片段，
食堂 0 个片段，调寝/校外住宿、作息时间、档案、报修、图书馆借阅细节也不完整。本包补充
10 个官方来源、32 个片段，重点覆盖学生高频、可长期使用的办事与生活信息：

- 作息时间与上课/熄灯时间
- 食堂营业时间、特色餐饮和订餐
- 调寝、校外住宿、延期毕业住宿、寒暑假留校
- 零星维修与市政服务电话
- 学生档案查阅、去向查询、调档
- 校园卡挂失/解挂、自助补卡、充值、虚拟卡消费、电费、人脸采集
- 图书馆借阅数量/期限、逾期/遗失赔偿、预约、校外访问、Wi-Fi、找书
- 2026 年下半年四六级考试安排（考试尚未举行）
- 机电工程学院 2026 年国家奖助学金评审细则（学院细则）

## 来源与限制

| source_id | 页面 | 页面日期 | 时效 | 说明 |
|---|---|---|---|---|
| `cdut:source:schedule` | [作息时间](https://www.aao.cdut.edu.cn/xlzx/zxsj.htm) | 无 | unknown | 常规作息；节假日/寒暑假以当期通知为准 |
| `cdut:source:canteen-guide` | [餐饮服务简介](https://clhq.cdut.edu.cn/info/1067/2468.htm) | 无 | unknown | 常规营业时间，假期可能调整 |
| `cdut:source:canteen-booking` | [餐饮服务（订餐）](https://clhq.cdut.edu.cn/fwdt1/cyfw.htm) | 无 | unknown | 订餐/团餐服务 |
| `cdut:source:dorm-service` | [楼寓服务内容](https://clhq.cdut.edu.cn/info/1037/2472.htm) | 无 | unknown | 调寝、外住、延期住宿、假期留校 |
| `cdut:source:repair-service` | [零星维修](https://clhq.cdut.edu.cn/fwdt1/lxwx.htm) | 无 | unknown | 报修电话与市政电话 |
| `cdut:source:archive-guide` | [学生档案服务指南](https://dag.cdut.edu.cn/info/1038/1250.htm) | 无 | unknown | 查档、去向查询、调档 |
| `cdut:source:card-guide-2024-v4` | [学生版指南第四版 PDF](https://wxc.cdut.edu.cn/__local/8/1C/3C/0F34CEA8E563BE8802193833FE4_CFB792C4_36A72F.pdf) | 2024-08 | unknown | 2024 年 8 月第四版；补卡工本费和补卡机位置未写明 |
| `cdut:source:lib-faq-current` | [图书馆常见问题](https://lib.cdut.edu.cn/fw/qtfw/cjwt.htm) | 无 | unknown | 借阅、赔偿、预约、校外访问、Wi-Fi |
| `cdut:source:cet-2026h2` | [2026 下半年四六级](https://www.cdut.edu.cn/info/1064/23905.htm) | 2026-09-10 | current | 报名已截止；口试/笔试尚未举行 |
| `cdut:source:scholarship-mee-2026` | [机电 2026 国家奖助学金](https://mee.cdut.edu.cn/info/1049/3837.htm) | 2026-09-28 | current | 学院细则，其他学院以本学院通知为准 |

访问说明：源站对直接请求返回 HTTP 412；以上页面正文经只读公开文本提取服务读取，未登录、
未访问受限内容。PDF 为直接下载，SHA-256 与 `data/cdut/README.md` 记录一致
（`825729937cfd2791c768c2682d1bc1ac41b57a4a6ded57033b0de63f419239b9`）。

## 明确没有做的事

- 没有补造补卡工本费、补卡机具体位置、食堂假期营业时间、校历日期等页面未写的数字。
- 没有把 2024 年校园卡指南说成 2026 年现行规则；片段内保留“以最新公告/设备提示为准”。
- 没有把机电工程学院的奖助学金细则外推为全校规则。
- 没有删除旧片段；后续审核时可用 `supersedes`/排除机制处理冲突。
- 没有生成向量、没有发布、没有改动 `approved-20261011b`。

## 审核与发布

1. 逐条核对来源、日期、适用范围和片段正文；重点核对电话、金额、比例和办理地点。
2. 通过后，用现有 `knowledge_release.py import-package` 流程生成已批准候选（需要审批记录）。
3. 用 `knowledge_release.py embed --candidate <dir>` 生成 `vectors.sqlite`（需要 Cloudflare 凭据）。
4. `preview` 通过后再 `publish`；本包本身不会自动上线。

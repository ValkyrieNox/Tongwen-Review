# Tongwen Review

本仓库收录三种形态的 mathlib review 规则与工具：按主题整理的早期规则、迭代归纳后的高层 review skill，以及带可追溯规则库的 review agent。

## 目录

### `rules/early-topic-rules/`

早期按主题整理的 mathlib review 规则。顶层 `SKILL.md` 是汇总入口，`INDEX.md` 是主题索引，正文分为命名、证明、泛化、API 设计、文档、废弃与移植、常见模式、PR 流程和官方规范九组。

该目录保留规则正文，不包含原项目中的评测代码、评测结果、缓存、网页展示文件和项目过程记录。

### `rules/iterative-skill/SKILL.md`

迭代规则实验得到的当前高层 skill 文档，共 80 条 governing rules，分为 10 个类别。它由完整 master rule corpus 和聚类结果继续抽象而来；本仓库只保留最终文档，不包含训练循环、中间轮次、缓存或模型输出。

### `reference-materials/`

与 review 规则直接相关、但不属于 `rulelib_v3_fresh` 冻结输入面的背景材料。这些文件用于理解工作流和来源，不参与当前 1,639 条运行时规则的构建。

`reference-materials/lean4-skills/` 包含：

| 文件 | 内容 |
|---|---|
| `SKILL.md` | Lean 4 skill 的能力、工作流、质量门槛和参考资料入口 |
| `review-command.md` | `/lean4:review` 的范围、检查项、输出结构和外部 review 接口 |
| `review-hook-schema.md` | review hook 的 JSON 输入输出约定 |
| `proof-refactoring.md` | proof refactoring、现有 API 复用和辅助引理整理参考 |

`reference-materials/mathlib-conventions/` 包含：

| 文件 | 内容 |
|---|---|
| `README.md` | 792 条 conventions 的来源、提取方法和统计说明 |
| `conventions.md` | `conventions.json` 的人类可读规则版本 |
| `comparison-with-botbaki.md` | conventions 与 BotBaki review 规则的对照 |

### `review-agent/source-families/`

`rulelib_v3_fresh` 的冻结输入，共 7 个 source families、42 个输入文件：

| Source family | 内容 |
|---|---|
| `mathlib_official_style` | mathlib 官方 library style 文档快照 |
| `mathlib_style` | 精简的 mathlib style 参考 |
| `mathlib_conventions` | 从 PR review 与 Zulip 讨论整理的 792 条 conventions |
| `mathlib_guide` | mathlib 搜索、导入与工作流参考 |
| `agent_b_prompt.core` | reviewer prompt 与检查清单 |
| `mathlib_taste_loop_abstract` | 迭代规则实验的 80 条高层规则 JSON |
| `mathlib_taste` | 早期主题规则中被 parser manifest 纳入的 36 个文件 |

### `review-agent/rulelib_v3_fresh/`

从上述冻结输入构建的完整 review-agent 发行目录。

| 路径 | 内容 |
|---|---|
| `L0_archive/` | 2,883 个带原文位置与来源信息的 atom，以及逐来源归档和 parser manifest |
| `L1_classified/` | 15-angle 分类结果；2,883 个 atom 中 2,871 个进入 L2，12 个标记为 meta |
| `L2_consolidated/` | 1,639 条合并规则、15 本 rulebook、冲突信息和合并审计记录 |
| `L3_runtime/` | SQLite 规则库、rules MCP server、reviewer MCP server、Codex/Claude 适配材料和规则导出 |
| `build/` | L0、L1、L2、L3 与整套重建入口 |
| `pipeline/` | 分层解析、分类、合并、投影和验证实现 |
| `evaluation/` | 获取历史 mathlib PR 样本和运行评测的代码；下载的样本与生成报告不在仓库中 |
| `verification_report.*` | 当前发行版的一致性检查结果；L0、L1、L2 与 SQLite 计数一致，状态为 `PASS` |

规则查询 MCP 位于 `L3_runtime/mcp_server/`，对 diff 或 Lean 文件执行 review 的 MCP 位于 `L3_runtime/reviewer_mcp_server/`。两者各自的 README 包含启动、配置与验证方式。

## 来源关系

| 本仓库内容 | 来源 | 关系 |
|---|---|---|
| `rules/early-topic-rules/` | `mathlib-taste` | 规则正文的原样副本 |
| `rules/iterative-skill/SKILL.md` | `mathlib-taste-loop/skills/SKILL_abstract.md` | 当前最终高层文档的原样副本 |
| `review-agent/source-families/` | `mathlib-review-agent/source-families` 及其对应原始目录 | 42 个冻结输入；与对应原始文件内容一致 |
| `review-agent/rulelib_v3_fresh/` | `mathlib-review-agent/rulelib_v3_fresh` | 去除本机缓存、批量评测语料和生成报告后的可移植发行目录 |
| `reference-materials/lean4-skills/` | `lean4-skills` | 与 review 直接相关的 skill、command 和参考文档原样副本 |
| `reference-materials/mathlib-conventions/` | `mathlib-conventions` | 方法说明、人类可读规则和对照报告原样副本 |

`mathlib_conventions` 对应 [Vilin97/mathlib-conventions](https://github.com/Vilin97/mathlib-conventions) 的 `conventions.json`；`mathlib_style` 与 `mathlib_guide` 来自 [cameronfreer/lean4-skills](https://github.com/cameronfreer/lean4-skills) 的参考文档；官方 style 内容对应 [mathlib4](https://github.com/leanprover-community/mathlib4) 的贡献规范。其余 source families 是本仓库所列早期规则、迭代规则和 reviewer prompt 的冻结版本。

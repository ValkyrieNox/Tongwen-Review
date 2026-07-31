# rulelib_v3_fresh

这是一个完全独立的新实现，按 `execution/DATASET.md` 的 L0/L1/L2/L3 方案从零搭建，不复用现有 `rulelib/`、`src/`、`scripts/` 中的旧逻辑。

当前目录约定：

- `L0_archive/`：原文档案层，保存可追溯 atom 与 parser manifest。
- `L1_classified/`：15-angle 分类层，包含 `angle_spec.md`、分类表和分桶索引。
- `L2_consolidated/`：按 angle 合并后的规则书和审计日志。
- `L3_runtime/`：只从 L2 自动投影出的 reviewer/modifier/skill 产物。
- `build/`：分层构建入口与一键重建脚本。
- `pipeline/`：这套 clean-room 实现的内部代码。

输入面冻结规则：

- 只读取同级目录 `../source-families` 里的 7 个 source families。
- 总 source file 数固定为 42。
- `mathlib-taste` 只纳入 `SKILL.md` 与 `01-09` 下的正文文档。
- 显式排除 `mathlib-taste/INDEX.md`、`PROJECT.md`、`eval/`、`show/`、`__pycache__/` 等元数据或产物目录。

重建方式：

```bash
python build/build_l0.py
python build/build_l1.py
python build/build_l2.py
python build/build_l3.py
python build/verify.py
```

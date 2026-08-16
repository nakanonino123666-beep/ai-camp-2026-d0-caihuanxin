# Day 0 报告：验证智能体生成的 Day 1 学习计划

## 使用者与问题

使用者是第一次完成真实编程项目、需要知道"下一步做什么"的学生小组（本报告对应预习演练场景）。问题是：智能体可以很快生成一份看起来很完整的 Day 1 学习计划，但它可能引用不存在的文件、漏掉提交物、超出课堂时间。Day 0 的任务是把智能体的建议变成一份**路径真实、时间可控、每步有证据和停止条件**的计划，并用程序检查它，而不是直接相信它。

## 真实数据与来源

本单元不下载数据集。真实输入是课程仓库本身与真实 Day 1 课程文件：

- 计划依据：`course/zh-CN/day-01-prediction/` 下的 `01-problem.md`、`README.md`、`02-success-criteria.md`、`08-submission.md`、`starter/README.md`、`starter/train.py`、`starter/tests/test_pipeline.py`
- Day 1 数据契约（供核对）：Titanic `data/raw/train.csv`，Kaggle 页面 https://www.kaggle.com/datasets/hesh97/titanicdataset-traincsv，891 行，幸存计数 {0: 549, 1: 342}

## 基线与候选

- **基线**：直接相信智能体生成的计划，不检查路径、时间和证据。
- **候选**：把计划保存为结构化 JSON（`learning-plan.json`），用检查器（`learning_plan_check.py`）+ 单元测试 + 真实路径核验来验证。
- 公平性：两者面对同一份智能体草稿和同一批真实 Day 1 文件；检查器规则只由课程测试契约定义，不因人而异。

## 运行与测试命令

```powershell
cd student-work\day-00-learning-plan
python -m unittest discover -s tests -v
python learning_plan_check.py learning-plan.json --course-root ..\..
```

## 结果（同一条件下）

- 单元测试：5/5 通过（`test_complete_plan_passes`、`test_long_plan_and_missing_purpose_are_reported`、`test_missing_field_and_file_are_reported`、`test_non_positive_minutes_are_reported`、`test_valid_stage_has_no_errors`）
- 真实计划检查：`LEARNING PLAN CHECK PASSED`，Day 1，6 个阶段，总时间 180 分钟
- 计划中每个 `course_file` 都指向课程仓库中真实存在的文件

## 真实失败案例

演练过程中发现的实际问题：guided-practice 的 README 给出的 JSON 示例字段（`files`、`stop_if`、`evidence`）与检查器的必需字段（`course_file`、`stop_condition`）不一致。若照 README 示例写计划，检查器会报"missing required field"。这正是本单元要教的教训：**以测试和检查器为契约，不以外观正确的示例为准**。处理方式：按检查器契约生成计划字段，而不是削弱检查器去迁就示例。

## 证据不能支持的结论

检查器通过只证明计划结构正确、路径存在、时间不超限，**不能**证明该计划的学习顺序最优、命令安全、学生理解或结果真实。学生仍需逐条打开文件核对、运行命令并用自己的话解释。

## 智能体贡献与学生检查

本演练中，智能体（Claude Code）完成了：读取真实 Day 1 文件、生成 `learning-plan.json` 草稿、实现检查器的两个验证函数。学生需要检查与修改的部分：逐条确认计划路径与分钟数、解释检查器每一段验证逻辑、亲自运行测试与检查命令、完成 commit/push/邮件。正式提交前，学生必须能脱离智能体解释：每个验证规则检查什么、测试里哪一行定义了该规则、以及改变一个字段（如 minutes=0 或引用不存在的文件）时检查器会报什么。

## 下一步最小改进

1. 把 README 示例字段与检查器字段的差异作为"计划必须匹配现实"的案例讲给组员；
2. 给检查器增加"重复 course_file"和"minutes 为浮点数"两个边界用例并验证；
3. 在正式上课时按教师验证的 Codex 路线重走一遍生成→检查→复述流程，并练习教师追问。

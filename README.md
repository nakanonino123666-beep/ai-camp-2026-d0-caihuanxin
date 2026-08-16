# Day 0：学习计划检查器（预习演练版）

把智能体生成的 Day 1 学习计划变成可执行、可检查、可解释的计划：让智能体读真实 Day 1 课程文件生成 `learning-plan.json`，再用本检查器验证文件路径、时间预算和停止条件。

## 目录结构

```text
learning_plan_check.py   # 检查器（验证计划结构、路径、时间）
learning-plan.json       # 基于真实 Day 1 文件生成的学习计划
tests/                   # 检查器的单元测试（契约）
README.md                # 本文件
report.md                # 书面报告
presentation.pptx        # 3 分钟答辩
submission.json          # 提交清单
```

## 环境要求

- Windows + Python 3（无需第三方库，只用标准库）
- 课程仓库完整副本（`course/zh-CN/` 必须存在）

## 从零运行

```powershell
# 1. 进入本目录
cd student-work\day-00-learning-plan

# 2. 运行检查器单元测试（5 个测试应全部通过）
python -m unittest discover -s tests -v

# 3. 用检查器验证真实学习计划（--course-root 指向课程仓库根目录）
python learning_plan_check.py learning-plan.json --course-root ..\..
```

预期输出：

```text
Ran 5 tests in ... OK
LEARNING PLAN CHECK PASSED
Day: Day 1
Stages: 6
Total minutes: 180
```

## 检查器验证什么

- 每个阶段必须是字典，且 6 个必需字段齐全：`purpose`、`course_file`、`action`、`expected_result`、`stop_condition`、`minutes`
- `minutes` 是正整数；`course_file` 在课程仓库中真实存在
- 计划有非空 `day` 和至少 5 个阶段；总分钟 ≤ 180
- 所有阶段的 `purpose` 合并后必须包含 `data`、`baseline`、`candidate`、`errors`、`finish`

## 限制

检查器只能证明结构和路径正确，不能证明学习顺序最优、命令安全或学生理解。计划和代码仍须由学生逐条核对并口头解释。

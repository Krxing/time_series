# Git 版本迭代记录截图说明

本文件用于配合第二周硬性产出中的“完整 Git 版本迭代记录截图与说明文档”。

## 推荐提交记录

建议按以下顺序提交：

```text
1. init: create week02 bike sharing project
   说明：创建项目目录结构、依赖文件、README 初稿。

2. test: add preprocessing behavior tests
   说明：新增预处理单元测试，覆盖缺失值、异常值、脱敏、归一化和数据集划分。

3. feat: add preprocessing pipeline
   说明：实现标准化数据预处理流水线，包括清洗、归一化、脱敏、7:2:1 划分。

4. data: generate cleaned and split datasets
   说明：生成 `hour_cleaned.csv`、`train.csv`、`val.csv`、`test.csv`。

5. docs: add README and git iteration notes
   说明：补充项目说明、运行方式、数据集来源和 Git 截图说明。
```

## 推荐分支记录

如果需要展示团队协作或分支管理，可以创建以下分支：

```text
main                  稳定主分支
dev                   开发整合分支
feature/preprocess    数据预处理功能分支
```

参考流程：

```bash
git checkout -b dev
git checkout -b feature/preprocess
git add .
git commit -m "feat: add preprocessing pipeline"
git checkout dev
git merge feature/preprocess
git checkout main
git merge dev
git push origin main
```

## 需要截图的位置

建议提交以下截图：

```text
1. Gitee 仓库首页
   证明仓库创建成功，能看到项目 README。

2. Gitee 提交记录页面
   证明有多次 commit，体现版本迭代过程。

3. Gitee 分支页面
   证明掌握分支管理。

4. 本地 `git log --oneline` 输出
   证明本地 Git 提交历史完整。

5. 项目文件结构截图
   证明代码、数据、文档组织完整。
```

## 本地 Git 命令参考

如果这是一个新仓库，可以在项目根目录执行：

```bash
git init
git add .
git commit -m "init: create week02 bike sharing project"
git branch -M main
git remote add origin https://gitee.com/kkk6668/week02-bike-sharing-data-analysis.git
git push -u origin main
```

如果 Gitee 创建仓库时已经初始化了 README、`.gitignore` 或许可证，第一次推送前可能需要先执行：

```bash
git pull origin main --allow-unrelated-histories
```

再解决可能出现的文件冲突、重新提交并推送。


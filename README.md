# 第二周数据分析与 Git 团队协作实训

本项目使用 UCI Bike Sharing Dataset 共享单车数据集，完成数据清洗、归一化、脱敏处理，并按照 7:2:1 比例划分训练集、验证集和测试集。

## 数据集说明

- 数据来源：UCI Machine Learning Repository
- 数据集页面：https://archive.ics.uci.edu/dataset/275/bike%2Bsharing%2Bdataset
- 原始数据目录：`data/raw/`
- 主数据文件：`hour.csv`
- 参考数据文件：`day.csv`

本项目主要使用 `hour.csv`。它是小时级数据，共 17379 条记录，更适合做时序数据处理。`day.csv` 是按天统计的数据，和 `hour.csv` 的时间粒度不同，所以不直接合并。

## 项目结构

```text
week02-bike-sharing-data-analysis/
├── data/
│   ├── raw/              # 原始数据
│   ├── processed/        # 清洗后的数据
│   └── splits/           # 训练集、验证集、测试集
├── docs/
│   └── git_iteration_notes.md
├── src/
│   └── preprocess.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 数据预处理步骤

代码文件：`src/preprocess.py`

主要处理流程：

1. 读取 `data/raw/hour.csv`
2. 查看数据行列数、缺失值和重复值
3. 删除重复行
4. 将 `dteday` 转换为日期格式，并按日期、小时排序
5. 删除 `instant`、`casual`、`registered`
6. 对缺失值进行填充
7. 使用 IQR 方法处理异常值
8. 对 `temp`、`atemp`、`hum`、`windspeed`、`cnt` 进行 0-1 归一化
9. 将真实日期转换为 `day_index`，完成简单脱敏
10. 按时间顺序划分训练集、验证集、测试集
11. 保存处理后的 CSV 文件

说明：`cnt = casual + registered`，所以预测 `cnt` 时不能把 `casual` 和 `registered` 当作输入特征，否则会造成数据泄露。

## 输出文件

运行脚本后会生成：

```text
data/processed/hour_cleaned.csv
data/splits/train.csv
data/splits/val.csv
data/splits/test.csv
```

当前划分结果：

```text
训练集：12165 条
验证集：3475 条
测试集：1739 条
```

## 运行方式

安装依赖：

```bash
pip install -r requirements.txt
```

运行数据预处理：

```bash
python src/preprocess.py
```

## Git 说明

本项目使用 Git 和 Gitee 进行版本管理。提交记录包括项目初始化、预处理代码、数据文件生成、说明文档整理等内容。

Git 截图说明见：

```text
docs/git_iteration_notes.md
```

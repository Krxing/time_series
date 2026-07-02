# 第二周数据分析与 Git 团队协作实训

本项目基于 UCI Machine Learning Repository 的 Bike Sharing Dataset，完成共享单车小时级时序数据的数据清洗、归一化、脱敏处理，并按照 7:2:1 比例划分训练集、验证集和测试集。

## 数据集说明

- 数据来源：UCI Bike Sharing Dataset
- 数据集页面：https://archive.ics.uci.edu/dataset/275/bike%2Bsharing%2Bdataset
- 原始数据目录：`data/raw/`
- 主数据文件：`hour.csv`
- 参考数据文件：`day.csv`

本项目选用 `hour.csv` 作为主数据集，因为它是小时级时序数据，共 17379 条记录，更适合完成时序数据处理任务。`day.csv` 是日级聚合数据，和 `hour.csv` 时间粒度不同，因此不直接合并，避免样本粒度混乱。

## 项目结构

```text
week02-bike-sharing-data-analysis/
├── data/
│   ├── raw/              # UCI 原始数据
│   ├── processed/        # 清洗、归一化、脱敏后的数据
│   └── splits/           # 训练集、验证集、测试集
├── docs/
│   └── git_iteration_notes.md
├── src/
│   └── preprocess.py
├── tests/
│   └── test_preprocess.py
├── README.md
├── requirements.txt
└── .gitignore
```

## 预处理内容

`src/preprocess.py` 完成以下处理：

1. 读取 `data/raw/hour.csv`
2. 删除重复记录
3. 将 `dteday` 转换为日期类型并按日期、小时排序
4. 使用中位数填充数值型缺失值
5. 使用众数填充分类型缺失值
6. 使用 IQR 方法对数值型异常值进行截断处理
7. 删除无意义索引列 `instant`
8. 删除数据泄露列 `casual`、`registered`
9. 对 `temp`、`atemp`、`hum`、`windspeed`、`cnt` 做 Min-Max 归一化
10. 将真实日期 `dteday` 脱敏为相对日期编号 `day_index`
11. 按时间顺序划分训练集、验证集、测试集

说明：`cnt = casual + registered`，因此预测总租车量 `cnt` 时不能把 `casual` 和 `registered` 作为输入特征，否则会造成目标泄露。

## 输出文件

运行预处理脚本后生成：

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

运行测试：

```bash
python -m unittest discover -s tests
```

运行预处理流水线：

```bash
python src/preprocess.py
```

## Git 提交建议

建议至少保留以下提交记录，便于截图说明：

```text
init: create week02 bike sharing project
test: add preprocessing behavior tests
feat: add preprocessing pipeline
data: generate cleaned and split datasets
docs: add README and git iteration notes
```

详细截图说明见 `docs/git_iteration_notes.md`。


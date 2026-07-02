import numpy as np
import pandas as pd
from pathlib import Path


# 1. 设置项目中的数据路径
project_dir = Path(__file__).resolve().parent.parent
raw_file = project_dir / "data" / "raw" / "hour.csv"
processed_dir = project_dir / "data" / "processed"
split_dir = project_dir / "data" / "splits"

processed_dir.mkdir(parents=True, exist_ok=True)
split_dir.mkdir(parents=True, exist_ok=True)


# 2. 读取小时级共享单车数据
df = pd.read_csv(raw_file)

print("原始数据行列数：", df.shape)
print("缺失值统计：")
print(df.isnull().sum())
print("重复行数量：", df.duplicated().sum())


# 3. 去除重复值，并按照日期和小时排序
df = df.drop_duplicates()
df["dteday"] = pd.to_datetime(df["dteday"])
df = df.sort_values(["dteday", "hr"])


# 4. 删除不适合作为特征的字段
# instant 是编号；casual 和 registered 相加就是 cnt，预测 cnt 时会造成数据泄露。
df = df.drop(columns=["instant", "casual", "registered"])


# 5. 缺失值处理
# 这个数据集本身基本没有缺失值，这里仍然写出处理流程，保证代码更完整。
num_cols = ["temp", "atemp", "hum", "windspeed", "cnt"]
cat_cols = ["season", "yr", "mnth", "hr", "holiday", "weekday", "workingday", "weathersit"]

for col in num_cols:
    df[col] = df[col].fillna(df[col].median())

for col in cat_cols:
    df[col] = df[col].fillna(df[col].mode()[0])


# 6. 异常值处理
# 使用 IQR 方法识别异常值。为了不误删真实高峰需求，这里采用截断而不是删除。
for col in num_cols:
    q1 = df[col].quantile(0.25)
    q3 = df[col].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    df[col] = df[col].clip(lower, upper)


# 7. 归一化处理
# 将主要数值列缩放到 0-1 之间，方便后续建模使用。
for col in num_cols:
    min_value = df[col].min()
    max_value = df[col].max()
    df[col] = (df[col] - min_value) / (max_value - min_value)


# 8. 日期脱敏
# 不直接保留真实日期，而是转换成从第一天开始计算的 day_index。
first_day = df["dteday"].min()
df["day_index"] = (df["dteday"] - first_day).dt.days
df = df.drop(columns=["dteday"])


# 9. 按照时间顺序划分训练集、验证集、测试集
# 时序数据不要随机打乱，否则会破坏时间先后关系。
train_end = int(np.floor(len(df) * 0.7))
val_end = train_end + int(np.floor(len(df) * 0.2))

train_df = df.iloc[:train_end]
val_df = df.iloc[train_end:val_end]
test_df = df.iloc[val_end:]


# 10. 保存处理后的数据
df.to_csv(processed_dir / "hour_cleaned.csv", index=False)
train_df.to_csv(split_dir / "train.csv", index=False)
val_df.to_csv(split_dir / "val.csv", index=False)
test_df.to_csv(split_dir / "test.csv", index=False)

print("处理后数据行列数：", df.shape)
print("训练集行数：", len(train_df))
print("验证集行数：", len(val_df))
print("测试集行数：", len(test_df))
print("数据预处理完成。")

import pandas as pd
import os

# 读取数据
base_dir = os.path.dirname(os.path.abspath(__file__))

# 使用 glob 查找文件
import glob
file1_pattern = os.path.join(base_dir, '同一树种*差异.xlsx')
file1_files = glob.glob(file1_pattern)
file1 = file1_files[0]

df1 = pd.read_excel(file1)

print("=" * 80)
print("表 1 完整数据")
print("=" * 80)
print(df1)

print("\n" + "=" * 80)
print("查找包含'平均'的行")
print("=" * 80)
for idx, row in df1.iterrows():
    if '平均' in str(row['分类']) or '平均' in str(row.iloc[0]):
        print(f"\n行 {idx}:")
        print(row)

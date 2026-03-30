"""
检查数据结构
"""
import pandas as pd
import os
import glob

base_dir = os.path.dirname(os.path.abspath(__file__))

# 读取文件
file1_pattern = os.path.join(base_dir, '同一树种*差异.xlsx')
file1 = glob.glob(file1_pattern)[0]

df1 = pd.read_excel(file1)

print("=" * 80)
print("表 1 数据结构")
print("=" * 80)
print(df1.head(20))

print("\n" + "=" * 80)
print("检查'分类'列的内容")
print("=" * 80)
for idx, val in enumerate(df1['分类'].values):
    if idx < 25:
        print(f"行{idx}: {val} (类型：{type(val)})")

print("\n" + "=" * 80)
print("检查包含'方法'的行")
print("=" * 80)
for idx, row in df1.iterrows():
    if pd.notna(row['分类']) and '方法' in str(row['分类']):
        print(f"\n行{idx}: {row['分类']}")
        print(f"龄组：{row['龄组']}")
        print(f"落叶松：{row['落叶松']}")

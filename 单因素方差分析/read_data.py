import pandas as pd
import os

# 获取当前目录
current_dir = os.path.dirname(os.path.abspath(__file__))

# 读取两个 Excel 文件
files = [f for f in os.listdir(current_dir) if f.endswith('.xlsx') and not f.startswith('~$')]
print("找到的 Excel 文件:", files)

for file in files:
    print(f"\n{'='*80}")
    print(f"文件：{file}")
    print(f"{'='*80}")
    try:
        df = pd.read_excel(file)
        print(df)
        print("\n列名:", df.columns.tolist())
        print(f"\n形状：{df.shape}")
    except Exception as e:
        print(f"读取错误：{e}")

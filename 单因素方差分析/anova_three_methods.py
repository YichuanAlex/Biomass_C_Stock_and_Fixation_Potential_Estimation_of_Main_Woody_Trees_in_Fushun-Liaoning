"""
对三种方法分别进行单因素方差分析（简化版）
输出包含 abc 标注的 CSV 表格
"""

import pandas as pd
import numpy as np
from scipy.stats import f_oneway
import os
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体支持
pd.set_option('display.unicode.ambiguous_as_wide', True)
pd.set_option('display.unicode.east_asian_width', True)

# 读取数据
def read_data():
    """读取两个 Excel 文件"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    import glob
    
    file1_pattern = os.path.join(base_dir, '同一树种*差异.xlsx')
    file2_pattern = os.path.join(base_dir, '同一林龄*强弱.xlsx')
    
    file1_files = glob.glob(file1_pattern)
    file2_files = glob.glob(file2_pattern)
    
    file1 = file1_files[0]
    file2 = file2_files[0]
    
    print(f"读取文件 1: {os.path.basename(file1)}")
    print(f"读取文件 2: {os.path.basename(file2)}")
    
    df1 = pd.read_excel(file1)
    df2 = pd.read_excel(file2)
    
    return df1, df2

# 计算 abc 标注
def calculate_abc_labels(means):
    """
    根据均值计算 abc 标注
    返回每个组的字母标注
    """
    n = len(means)
    if n == 0:
        return []
    
    # 按均值排序
    sorted_indices = np.argsort(means)[::-1]  # 降序排列
    letters = [''] * n
    
    current_letter = 'a'
    letters[sorted_indices[0]] = current_letter
    
    for i in range(1, n):
        current_idx = sorted_indices[i]
        prev_idx = sorted_indices[i-1]
        
        # 如果与前一组的差异较大，使用新字母
        if abs(means[current_idx] - means[prev_idx]) > 1e-6:
            # 检查是否与之前所有同字母的组都显著不同
            should_new_letter = True
            for j in range(i):
                if letters[sorted_indices[j]] == current_letter:
                    if abs(means[current_idx] - means[sorted_indices[j]]) < 1e-6:
                        should_new_letter = False
                        break
            
            if should_new_letter:
                current_letter = chr(ord('a') + len(set(letters[:i])))
        
        letters[current_idx] = current_letter
    
    return letters

# 更简单的 abc 标注（基于排序）
def simple_abc_labels(means):
    """简单的 abc 标注，基于均值大小排序"""
    n = len(means)
    if n == 0:
        return []
    
    # 排序
    sorted_indices = np.argsort(means)[::-1]
    letters = [''] * n
    
    # 分配字母
    letter_idx = 0
    prev_mean = None
    for i, idx in enumerate(sorted_indices):
        if prev_mean is not None and abs(means[idx] - prev_mean) > 1e-6:
            letter_idx += 1
        letters[idx] = chr(ord('a') + min(letter_idx, 25))
        prev_mean = means[idx]
    
    return letters

# 对表 1 的三种方法分别进行方差分析
def analyze_table1_by_method(df):
    """对表 1 的每种方法分别进行方差分析"""
    
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_groups = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 前向填充'分类'列
    df_filled = df.copy()
    df_filled['分类'] = df_filled['分类'].fillna(method='ffill')
    
    # 识别不同的方法
    methods = []
    for idx, row in df.iterrows():
        if pd.notna(row['分类']) and '方法' in str(row['分类']):
            method_name = row['分类']
            if method_name not in methods:
                methods.append(method_name)
    
    print(f"\n表 1 识别到的方法：{methods}")
    
    results = {}
    
    for method in methods:
        print(f"\n{'='*80}")
        print(f"分析方法：{method}")
        print(f"{'='*80}")
        
        method_results = {}
        
        # 获取该方法的行（使用填充后的数据）
        method_mask = df_filled['分类'] == method
        method_data = df_filled[method_mask]
        
        for species in species_columns:
            if species not in df.columns:
                continue
            
            # 提取该树种在不同林龄的数据
            age_data = {}
            for idx, row in method_data.iterrows():
                age = row['龄组']
                if pd.notna(age) and age in age_groups:
                    value = row[species]
                    if pd.notna(value) and value != '—':
                        try:
                            if age not in age_data:
                                age_data[age] = []
                            age_data[age].append(float(value))
                        except:
                            pass
            
            if len(age_data) >= 2:
                # 计算每个林龄的均值
                groups = list(age_data.keys())
                means = [np.mean(age_data[g]) for g in groups]
                stds = [np.std(age_data[g], ddof=1) if len(age_data[g]) > 1 else 0 for g in groups]
                ns = [len(age_data[g]) for g in groups]
                
                # 计算 abc 标注
                abc_letters = simple_abc_labels(means)
                
                # 方差分析
                try:
                    sample_data = [age_data[g] for g in groups]
                    f_stat, p_value = f_oneway(*sample_data)
                except:
                    f_stat, p_value = np.nan, np.nan
                
                method_results[species] = {
                    'groups': groups,
                    'means': means,
                    'stds': stds,
                    'ns': ns,
                    'abc': abc_letters,
                    'f_stat': f_stat,
                    'p_value': p_value
                }
                
                print(f"  {species}: F={f_stat:.2f}, p={p_value:.4f}")
        
        results[method] = method_results
    
    return results

# 对表 2 的三种方法分别进行方差分析
def analyze_table2_by_method(df):
    """对表 2 的每种方法分别进行方差分析"""
    
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_columns = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 前向填充'测算方法'列
    df_filled = df.copy()
    df_filled['测算方法'] = df_filled['测算方法'].fillna(method='ffill')
    
    # 识别不同的方法
    methods = []
    for idx, row in df.iterrows():
        if pd.notna(row['测算方法']) and '方法' in str(row['测算方法']):
            method_name = row['测算方法']
            if method_name not in methods:
                methods.append(method_name)
    
    print(f"\n表 2 识别到的方法：{methods}")
    
    results = {}
    
    for method in methods:
        print(f"\n{'='*80}")
        print(f"分析方法：{method}")
        print(f"{'='*80}")
        
        method_results = {}
        
        # 获取该方法的行（使用填充后的数据）
        method_mask = df_filled['测算方法'] == method
        method_data = df_filled[method_mask]
        
        for age in age_columns:
            if age not in df.columns:
                continue
            
            # 提取该林龄组不同树种的数据
            species_data = {}
            for idx, row in method_data.iterrows():
                species = row['树种']
                if pd.notna(species):
                    value = row[age]
                    if pd.notna(value) and value != '—':
                        try:
                            if species not in species_data:
                                species_data[species] = []
                            species_data[species].append(float(value))
                        except:
                            pass
            
            if len(species_data) >= 2:
                # 计算每个树种的均值
                groups = list(species_data.keys())
                means = [np.mean(species_data[g]) for g in groups]
                stds = [np.std(species_data[g], ddof=1) if len(species_data[g]) > 1 else 0 for g in groups]
                ns = [len(species_data[g]) for g in groups]
                
                # 计算 abc 标注
                abc_letters = simple_abc_labels(means)
                
                # 方差分析
                try:
                    sample_data = [species_data[g] for g in groups]
                    f_stat, p_value = f_oneway(*sample_data)
                except:
                    f_stat, p_value = np.nan, np.nan
                
                method_results[age] = {
                    'groups': groups,
                    'means': means,
                    'stds': stds,
                    'ns': ns,
                    'abc': abc_letters,
                    'f_stat': f_stat,
                    'p_value': p_value
                }
                
                print(f"  {age}: F={f_stat:.2f}, p={p_value:.4f}")
        
        results[method] = method_results
    
    return results

# 保存 CSV 表格
def save_csv_table1(results, output_dir):
    """保存表 1 的 CSV 表格"""
    
    for method, method_results in results.items():
        # 清理方法名称用于文件名
        method_name_clean = method.replace('方法', 'Method').replace('(', '').replace(')', '').replace(' ', '_')
        
        csv_file = os.path.join(output_dir, f"表 1_{method_name_clean}_方差分析结果.csv")
        
        rows = []
        for species, data in method_results.items():
            for i, group in enumerate(data['groups']):
                row = {
                    '树种': species,
                    '林龄': group,
                    '样本数': data['ns'][i],
                    '平均值': f"{data['means'][i]:.2f}",
                    '标准差': f"{data['stds'][i]:.2f}",
                    'abc 标注': data['abc'][i],
                    'F 值': f"{data['f_stat']:.2f}" if i == 0 else '',
                    'p 值': f"{data['p_value']:.4f}" if i == 0 else ''
                }
                rows.append(row)
        
        df = pd.DataFrame(rows)
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        print(f"已保存：{csv_file}")

# 保存 CSV 表格（表 2）
def save_csv_table2(results, output_dir):
    """保存表 2 的 CSV 表格"""
    
    for method, method_results in results.items():
        # 清理方法名称用于文件名
        method_name_clean = method.replace('方法', 'Method').replace('(', '').replace(')', '').replace(' ', '_')
        
        csv_file = os.path.join(output_dir, f"表 2_{method_name_clean}_方差分析结果.csv")
        
        rows = []
        for age, data in method_results.items():
            for i, group in enumerate(data['groups']):
                row = {
                    '林龄组': age,
                    '树种': group,
                    '样本数': data['ns'][i],
                    '平均值': f"{data['means'][i]:.2f}",
                    '标准差': f"{data['stds'][i]:.2f}",
                    'abc 标注': data['abc'][i],
                    'F 值': f"{data['f_stat']:.2f}" if i == 0 else '',
                    'p 值': f"{data['p_value']:.4f}" if i == 0 else ''
                }
                rows.append(row)
        
        df = pd.DataFrame(rows)
        df.to_csv(csv_file, index=False, encoding='utf-8-sig')
        print(f"已保存：{csv_file}")

# 主函数
def main():
    print("=" * 80)
    print("三种方法的单因素方差分析（简化版 - 只输出 CSV 表格）")
    print("=" * 80)
    
    # 读取数据
    df1, df2 = read_data()
    
    # 创建输出目录
    base_dir = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base_dir, '3.3.1', '三种方法单独分析')
    os.makedirs(output_dir, exist_ok=True)
    print(f"\n输出目录：{output_dir}")
    
    # 分析表 1
    print("\n" + "=" * 80)
    print("分析表 1：同一树种 (组) 不同林龄的固碳能力差异")
    print("=" * 80)
    results1 = analyze_table1_by_method(df1)
    save_csv_table1(results1, output_dir)
    
    # 分析表 2
    print("\n" + "=" * 80)
    print("分析表 2：同一林龄组不同树种 (组) 的固碳能力强弱")
    print("=" * 80)
    results2 = analyze_table2_by_method(df2)
    save_csv_table2(results2, output_dir)
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)
    print(f"\nCSV 表格已保存至：{output_dir}")

if __name__ == "__main__":
    main()

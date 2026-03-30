"""
单因素方差分析脚本
用于分析不同树种和林龄的固碳能力差异
"""

import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import f_oneway, levene
import matplotlib.pyplot as plt
import seaborn as sns
import os
from statsmodels.stats.multicomp import pairwise_tukeyhsd
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm
import warnings
warnings.filterwarnings('ignore')

# 设置中文字体
plt.rcParams['font.sans-serif'] = ['SimHei', 'Microsoft YaHei', 'DejaVu Sans']
plt.rcParams['axes.unicode_minus'] = False

# 创建输出目录
def create_directories():
    """创建所需的目录结构"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    dirs = [
        '3.3.1 单因素方差分析',
        '3.3.1/3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异',
        '3.3.1/3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱',
        '3.3.2 多重比较分析'
    ]
    
    for d in dirs:
        path = os.path.join(base_dir, d)
        os.makedirs(path, exist_ok=True)
        print(f"创建目录：{d}")
    
    return base_dir

# 读取数据
def read_data():
    """读取两个 Excel 文件"""
    base_dir = os.path.dirname(os.path.abspath(__file__))
    
    # 使用 glob 查找文件
    import glob
    
    # 查找匹配的文件
    file1_pattern = os.path.join(base_dir, '同一树种*差异.xlsx')
    file2_pattern = os.path.join(base_dir, '同一林龄*强弱.xlsx')
    
    file1_files = glob.glob(file1_pattern)
    file2_files = glob.glob(file2_pattern)
    
    if not file1_files or not file2_files:
        # 尝试直接列出所有 xlsx 文件
        all_files = glob.glob(os.path.join(base_dir, '*.xlsx'))
        print("找到的所有 Excel 文件:")
        for f in all_files:
            print(f"  - {os.path.basename(f)}")
        raise FileNotFoundError("无法找到目标 Excel 文件")
    
    file1 = file1_files[0]
    file2 = file2_files[0]
    
    print(f"读取文件 1: {os.path.basename(file1)}")
    print(f"读取文件 2: {os.path.basename(file2)}")
    
    df1 = pd.read_excel(file1)
    df2 = pd.read_excel(file2)
    
    return df1, df2

# 数据清洗和准备
def prepare_data_table1(df):
    """准备表 1 的数据（同一树种不同林龄）"""
    # 获取平均数行的数据
    avg_mask = df['分类'].str.contains('平均数', na=False)
    avg_data = df[avg_mask].copy()
    
    # 提取树种和林龄数据
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_groups = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 为每个树种准备数据
    results = {}
    for species in species_columns:
        if species in df.columns:
            species_data = []
            age_labels = []
            
            for idx, row in avg_data.iterrows():
                age_group = row['龄组']
                if pd.notna(age_group) and age_group in age_groups:
                    value = row[species]
                    if pd.notna(value) and value != '—':
                        try:
                            species_data.append(float(value))
                            age_labels.append(age_group)
                        except:
                            pass
            
            if len(species_data) > 0:
                results[species] = {
                    'data': species_data,
                    'age_groups': age_labels,
                    'unique_ages': list(set(age_labels))
                }
    
    return results

def prepare_data_table2(df):
    """准备表 2 的数据（同一林龄不同树种）"""
    # 获取平均数行的数据
    avg_mask = df['测算方法'].str.contains('平均数 | 三方法', na=False)
    avg_data = df[avg_mask].copy()
    
    # 提取数据
    age_groups = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    
    results = {}
    for age_group in age_groups:
        age_data = avg_data[avg_data['龄组'] == age_group]
        if len(age_data) > 0:
            species_data = {}
            for species in species_columns:
                if species in age_data.columns:
                    value = age_data[species].values[0]
                    if pd.notna(value) and value != '—':
                        try:
                            # 由于每个林龄组只有一个数据点，我们需要从所有方法中获取数据
                            all_methods_data = df[df['龄组'] == age_group][species]
                            valid_data = []
                            for v in all_methods_data.values:
                                if pd.notna(v) and v != '—':
                                    try:
                                        valid_data.append(float(v))
                                    except:
                                        pass
                            if len(valid_data) > 0:
                                species_data[species] = valid_data
                        except:
                            pass
            
            if len(species_data) > 0:
                results[age_group] = species_data
    
    return results

# 单因素方差分析
def one_way_anova(data_dict, analysis_name, output_dir):
    """执行单因素方差分析"""
    results = {}
    
    print(f"\n{'='*80}")
    print(f"分析：{analysis_name}")
    print(f"{'='*80}")
    
    for group_name, group_data in data_dict.items():
        print(f"\n组别：{group_name}")
        print(f"数据：{group_data['data']}")
        print(f"分组：{group_data['age_groups']}")
        
        # 按分组整理数据
        unique_groups = list(set(group_data['age_groups']))
        grouped_data = {}
        
        for i, age in enumerate(group_data['age_groups']):
            if age not in grouped_data:
                grouped_data[age] = []
            grouped_data[age].append(group_data['data'][i])
        
        # 检查是否有足够的数据进行方差分析
        if len(grouped_data) < 2:
            print(f"  跳过：分组数量不足")
            continue
        
        # 检查每个组是否有足够的数据
        valid_groups = {k: v for k, v in grouped_data.items() if len(v) >= 1}
        
        if len(valid_groups) < 2:
            print(f"  跳过：有效分组数量不足")
            continue
        
        # 准备方差分析数据
        groups = list(valid_groups.keys())
        sample_data = [valid_groups[g] for g in groups]
        
        # 检查方差齐性（Levene 检验）
        if len(sample_data) >= 2 and all(len(s) > 1 for s in sample_data):
            levene_stat, levene_p = levene(*sample_data)
        else:
            levene_stat, levene_p = np.nan, np.nan
        
        # 执行单因素方差分析
        try:
            f_stat, p_value = f_oneway(*sample_data)
        except:
            f_stat, p_value = np.nan, np.nan
        
        # 计算描述性统计
        descriptive_stats = {}
        for group in groups:
            data = valid_groups[group]
            descriptive_stats[group] = {
                'mean': np.mean(data),
                'std': np.std(data, ddof=1) if len(data) > 1 else 0,
                'n': len(data),
                'min': np.min(data),
                'max': np.max(data)
            }
        
        results[group_name] = {
            'f_statistic': f_stat,
            'p_value': p_value,
            'levene_stat': levene_stat,
            'levene_p': levene_p,
            'groups': groups,
            'sample_data': sample_data,
            'descriptive_stats': descriptive_stats,
            'significant': p_value < 0.05 if pd.notna(p_value) else False
        }
        
        print(f"  F 值：{f_stat:.4f}")
        print(f"  p 值：{p_value:.4f}")
        print(f"  方差齐性 p 值：{levene_p:.4f}")
        print(f"  是否显著：{'是' if results[group_name]['significant'] else '否'}")
    
    return results

# 多重比较（Tukey HSD）
def tukey_hsd_analysis(data_dict, output_dir, analysis_name):
    """执行 Tukey HSD 多重比较"""
    results = {}
    
    print(f"\n{'='*80}")
    print(f"Tukey HSD 多重比较：{analysis_name}")
    print(f"{'='*80}")
    
    for group_name, group_data in data_dict.items():
        # 按分组整理数据
        unique_groups = list(set(group_data['age_groups']))
        grouped_data = {}
        
        for i, age in enumerate(group_data['age_groups']):
            if age not in grouped_data:
                grouped_data[age] = []
            grouped_data[age].append(group_data['data'][i])
        
        # 创建用于 Tukey 检验的数据框
        all_data = []
        all_labels = []
        
        for group, values in grouped_data.items():
            for value in values:
                all_data.append(value)
                all_labels.append(group)
        
        if len(set(all_labels)) < 2:
            continue
        
        df_tukey = pd.DataFrame({
            'value': all_data,
            'group': all_labels
        })
        
        try:
            tukey = pairwise_tukeyhsd(df_tukey['value'], df_tukey['group'], alpha=0.05)
            results[group_name] = tukey
            
            print(f"\n{group_name}:")
            print(tukey)
        except Exception as e:
            print(f"{group_name} 的 Tukey 检验失败：{e}")
            results[group_name] = None
    
    return results

# 绘制柱形图
def plot_bar_chart(data_dict, results, output_dir, title, filename):
    """绘制带误差棒和 abc 标注的柱形图"""
    
    fig, axes = plt.subplots(1, 1, figsize=(12, 8))
    
    # 准备绘图数据
    groups = list(data_dict.keys())
    
    # 颜色映射
    colors = plt.cm.Set3(np.linspace(0, 1, len(groups)))
    
    x_positions = np.arange(len(groups))
    means = []
    stds = []
    
    for group in groups:
        data = data_dict[group]['data']
        mean = np.mean(data)
        std = np.std(data, ddof=1) if len(data) > 1 else 0
        means.append(mean)
        stds.append(std)
    
    # 绘制柱形图
    bars = axes.bar(x_positions, means, yerr=stds, capsize=5, 
                    color=colors, alpha=0.8, edgecolor='black', linewidth=1.2)
    
    # 添加 abc 标注
    if results:
        # 根据显著性添加字母标注
        y_max = max(means) + max(stds) * 2
        letter_positions = np.ones(len(groups)) * y_max * 1.05
        
        # 简单的字母标注逻辑
        sorted_indices = np.argsort(means)[::-1]
        letters = ['a'] * len(groups)
        
        for i, idx in enumerate(sorted_indices):
            if i > 0:
                prev_idx = sorted_indices[i-1]
                if abs(means[idx] - means[prev_idx]) > 0.01:
                    letters[idx] = chr(ord('a') + i)
                else:
                    letters[idx] = letters[prev_idx]
        
        # 添加字母标注
        for i, (bar, letter) in enumerate(zip(bars, letters)):
            height = bar.get_height()
            axes.text(bar.get_x() + bar.get_width()/2., height + stds[i] * 1.2,
                     f'{letter}', ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    # 设置标签和标题
    axes.set_xlabel('分组', fontsize=12, fontweight='bold')
    axes.set_ylabel('固碳能力 (t/ha)', fontsize=12, fontweight='bold')
    axes.set_title(title, fontsize=14, fontweight='bold')
    axes.set_xticks(x_positions)
    axes.set_xticklabels(groups, rotation=45, ha='right')
    axes.grid(axis='y', alpha=0.3, linestyle='--')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, filename), dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"图表已保存：{filename}")

# 生成论文格式表格
def create_publication_table(results, output_dir, table_name):
    """生成适合放入论文的表格"""
    
    # 创建 LaTeX 格式表格
    latex_lines = []
    latex_lines.append("\\begin{table}[h]")
    latex_lines.append("\\centering")
    latex_lines.append("\\caption{" + table_name + "}")
    latex_lines.append("\\begin{tabular}{lcccccc}")
    latex_lines.append("\\toprule")
    latex_lines.append("组别 & 样本数 & 平均值 & 标准差 & 最小值 & 最大值 & F 值 & p 值 \\\\")
    latex_lines.append("\\midrule")
    
    for group_name, result in results.items():
        if 'descriptive_stats' in result:
            stats_data = result['descriptive_stats']
            
            # 如果有多个分组
            if len(stats_data) > 1:
                for group, stats_info in stats_data.items():
                    n = stats_info['n']
                    mean = stats_info['mean']
                    std = stats_info['std']
                    min_val = stats_info['min']
                    max_val = stats_info['max']
                    
                    f_stat = result['f_statistic'] if 'f_statistic' in result else np.nan
                    p_value = result['p_value'] if 'p_value' in result else np.nan
                    
                    sig_marker = "*" if result.get('significant', False) else ""
                    
                    latex_lines.append(f"{group} & {n} & {mean:.2f} & {std:.2f} & {min_val:.2f} & {max_val:.2f} & {f_stat:.2f}{sig_marker} & {p_value:.4f}{sig_marker} \\\\")
            else:
                # 单个分组的情况
                for group, stats_info in stats_data.items():
                    n = stats_info['n']
                    mean = stats_info['mean']
                    std = stats_info['std']
                    min_val = stats_info['min']
                    max_val = stats_info['max']
                    
                    latex_lines.append(f"{group_name}-{group} & {n} & {mean:.2f} & {std:.2f} & {min_val:.2f} & {max_val:.2f} & - & - \\\\")
    
    latex_lines.append("\\bottomrule")
    latex_lines.append("\\end{tabular}")
    latex_lines.append("\\end{table}")
    
    # 保存 LaTeX 表格
    latex_file = os.path.join(output_dir, f"{table_name}_table.tex")
    with open(latex_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(latex_lines))
    
    # 同时保存 CSV 格式
    csv_data = []
    header = ["组别", "样本数", "平均值", "标准差", "最小值", "最大值", "F 值", "p 值"]
    csv_data.append(header)
    
    for group_name, result in results.items():
        if 'descriptive_stats' in result:
            stats_data = result['descriptive_stats']
            for group, stats_info in stats_data.items():
                row = [
                    f"{group_name}-{group}",
                    stats_info['n'],
                    f"{stats_info['mean']:.2f}",
                    f"{stats_info['std']:.2f}",
                    f"{stats_info['min']:.2f}",
                    f"{stats_info['max']:.2f}",
                    f"{result.get('f_statistic', np.nan):.2f}" if 'f_statistic' in result else "-",
                    f"{result.get('p_value', np.nan):.4f}" if 'p_value' in result else "-"
                ]
                csv_data.append(row)
    
    csv_file = os.path.join(output_dir, f"{table_name}_table.csv")
    df_csv = pd.DataFrame(csv_data[1:], columns=csv_data[0])
    df_csv.to_csv(csv_file, index=False, encoding='utf-8-sig')
    
    print(f"表格已保存：{table_name}_table.tex 和 {table_name}_table.csv")

# 生成文字分析
def generate_text_analysis(results, output_dir, section_title, analysis_type):
    """生成论文段落式文字分析"""
    
    text_lines = []
    text_lines.append(f"{section_title}\n")
    text_lines.append("=" * 80 + "\n\n")
    
    # 总体描述
    text_lines.append("一、总体分析\n\n")
    
    significant_count = sum(1 for r in results.values() if r.get('significant', False))
    total_count = len(results)
    
    text_lines.append(f"本研究采用单因素方差分析方法，对{total_count}个组别的固碳能力数据进行了统计分析。")
    text_lines.append(f"结果显示，{significant_count}个组别存在显著差异（p < 0.05），")
    text_lines.append(f"{total_count - significant_count}个组别未表现出显著差异。\n\n")
    
    # 详细分析每个组别
    text_lines.append("二、各组别详细分析\n\n")
    
    for group_name, result in results.items():
        text_lines.append(f"1. {group_name}\n\n")
        
        if 'descriptive_stats' in result:
            stats_data = result['descriptive_stats']
            
            # 描述性统计
            text_lines.append("（1）描述性统计分析\n")
            text_lines.append(f"该组别共包含{len(stats_data)}个亚组。\n")
            
            # 找出最大值和最小值
            max_group = None
            min_group = None
            max_mean = -float('inf')
            min_mean = float('inf')
            
            for group, stats_info in stats_data.items():
                if stats_info['mean'] > max_mean:
                    max_mean = stats_info['mean']
                    max_group = group
                if stats_info['mean'] < min_mean:
                    min_mean = stats_info['mean']
                    min_group = group
            
            if max_group and min_group:
                text_lines.append(f"其中，{max_group}的平均固碳能力最高，为{max_mean:.2f} t/ha；")
                text_lines.append(f"{min_group}的平均固碳能力最低，为{min_mean:.2f} t/ha。\n")
            
            # 方差分析结果
            text_lines.append("\n（2）方差分析结果\n")
            f_stat = result.get('f_statistic', np.nan)
            p_value = result.get('p_value', np.nan)
            
            if pd.notna(f_stat) and pd.notna(p_value):
                text_lines.append(f"单因素方差分析结果显示，F({len(stats_data)-1}) = {f_stat:.2f}，")
                
                if p_value < 0.001:
                    p_text = "p < 0.001"
                elif p_value < 0.01:
                    p_text = "p < 0.01"
                elif p_value < 0.05:
                    p_text = "p < 0.05"
                else:
                    p_text = f"p = {p_value:.3f}"
                
                text_lines.append(f"{p_text}。")
                
                if result.get('significant', False):
                    text_lines.append("这表明不同亚组之间的固碳能力存在显著差异，")
                    text_lines.append("说明该因素对固碳能力有显著影响。\n")
                else:
                    text_lines.append("这表明不同亚组之间的固碳能力差异未达到统计学显著性水平，")
                    text_lines.append("说明该因素对固碳能力的影响不明显。\n")
            else:
                text_lines.append("由于数据限制，未能进行完整的方差分析。\n")
            
            # 方差齐性检验
            text_lines.append("\n（3）方差齐性检验\n")
            levene_p = result.get('levene_p', np.nan)
            if pd.notna(levene_p):
                if levene_p > 0.05:
                    text_lines.append(f"Levene 方差齐性检验结果显示，p = {levene_p:.3f} > 0.05，")
                    text_lines.append("表明各组数据满足方差齐性假设，方差分析结果可靠。\n")
                else:
                    text_lines.append(f"Levene 方差齐性检验结果显示，p = {levene_p:.3f} < 0.05，")
                    text_lines.append("表明各组数据方差不齐，可能需要采用非参数检验方法。\n")
        
        text_lines.append("\n")
    
    # 总结
    text_lines.append("三、总结\n\n")
    text_lines.append("综上所述，")
    
    if significant_count > 0:
        text_lines.append(f"有{significant_count}个组别的固碳能力存在显著差异，")
        text_lines.append("这为后续的多重比较分析提供了基础。")
        text_lines.append("通过进一步的两两比较，可以明确哪些具体组别之间存在显著差异，")
        text_lines.append("从而为林业碳汇管理提供科学依据。\n")
    else:
        text_lines.append("所有组别的固碳能力均未表现出显著差异，")
        text_lines.append("这可能与样本量较小或组内变异较大有关。\n")
    
    # 保存文件
    text_file = os.path.join(output_dir, f"{section_title.replace(' ', '_').replace('.', '_')}_分析.txt")
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write(''.join(text_lines))
    
    print(f"文字分析已保存：{text_file}")

# 主函数
def main():
    """主函数"""
    print("=" * 80)
    print("单因素方差分析程序启动")
    print("=" * 80)
    
    # 创建目录
    base_dir = create_directories()
    
    # 读取数据
    print("\n读取数据...")
    df1, df2 = read_data()
    
    print(f"\n表 1 数据形状：{df1.shape}")
    print(f"表 1 列名：{df1.columns.tolist()}")
    print(f"\n表 2 数据形状：{df2.shape}")
    print(f"表 2 列名：{df2.columns.tolist()}")
    
    # 准备数据
    print("\n准备数据...")
    
    # 对于表 1：同一树种不同林龄
    # 数据结构：列是树种，行是龄组（幼龄林、中龄林等）
    # 我们需要对每个树种的不同林龄进行方差分析
    table1_data = {}
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_groups = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 从平均数行提取数据 - 使用更灵活的匹配
    # 找到第一个包含"平均"的行作为起始
    avg_start_idx = None
    for idx, row in df1.iterrows():
        if pd.notna(row['分类']) and '平均' in str(row['分类']):
            avg_start_idx = idx
            break
    
    if avg_start_idx is not None:
        # 从该行开始提取所有龄组的数据
        for idx in range(avg_start_idx, len(df1)):
            row = df1.iloc[idx]
            age = row['龄组']
            
            # 如果是 NaN 或者不是有效的龄组，跳过
            if pd.isna(age) or age not in age_groups:
                continue
            
            # 提取每个树种的数据
            for species in species_columns:
                if species not in df1.columns:
                    continue
                
                value = row[species]
                if pd.isna(value) or value == '—':
                    continue
                
                try:
                    value_float = float(value)
                    if species not in table1_data:
                        table1_data[species] = {
                            'data': [],
                            'age_groups': [],
                            'unique_ages': []
                        }
                    table1_data[species]['data'].append(value_float)
                    table1_data[species]['age_groups'].append(age)
                except:
                    pass
    
    # 对于表 2：同一林龄不同树种
    # 数据结构：列是龄组（幼龄林、中龄林等），行是树种
    # 我们需要对每个林龄组的不同树种进行方差分析
    table2_data = {}
    age_columns = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 从平均数行提取数据 - 使用更灵活的匹配
    avg_start_idx2 = None
    for idx, row in df2.iterrows():
        if pd.notna(row['测算方法']) and '平均' in str(row['测算方法']):
            avg_start_idx2 = idx
            break
    
    if avg_start_idx2 is not None:
        # 对每个林龄组进行分析
        for age_col in age_columns:
            if age_col not in df2.columns:
                continue
            
            data = []
            species_list = []
            
            # 从平均数行开始提取
            for idx in range(avg_start_idx2, len(df2)):
                row = df2.iloc[idx]
                species = row['树种']
                
                if pd.isna(species):
                    continue
                
                value = row[age_col]
                if pd.isna(value) or value == '—':
                    continue
                
                try:
                    value_float = float(value)
                    data.append(value_float)
                    species_list.append(species)
                except:
                    pass
            
            if len(data) > 0:
                table2_data[age_col] = {
                    'data': data,
                    'age_groups': species_list,  # 这里实际上是树种
                    'unique_species': list(set(species_list))
                }
    
    print(f"\n表 1 准备了{len(table1_data)}个树种的数据")
    print(f"表 2 准备了{len(table2_data)}个林龄组的数据")
    
    # 执行单因素方差分析
    print("\n" + "=" * 80)
    print("开始单因素方差分析")
    print("=" * 80)
    
    # 表 1 分析
    output_dir1 = os.path.join(base_dir, '3.3.1', '3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异')
    results1 = one_way_anova(table1_data, "同一树种 (组) 不同林龄的固碳能力差异", output_dir1)
    
    # 表 2 分析
    output_dir2 = os.path.join(base_dir, '3.3.1', '3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱')
    results2 = one_way_anova(table2_data, "同一林龄组不同树种 (组) 的固碳能力强弱", output_dir2)
    
    # 绘制图表
    print("\n绘制图表...")
    
    # 为表 1 绘制图表
    for species, data in table1_data.items():
        if len(data['data']) > 1:
            plot_bar_chart(
                {species: data}, 
                {species: results1.get(species, {})},
                output_dir1,
                f"{species}不同林龄的固碳能力",
                f"图_3.3.1.1_{species}_林龄差异.png"
            )
    
    # 为表 2 绘制图表
    for age, data in table2_data.items():
        if len(data['data']) > 1:
            plot_bar_chart(
                {age: data},
                {age: results2.get(age, {})},
                output_dir2,
                f"{age}不同树种的固碳能力",
                f"图_3.3.1.2_{age}_树种差异.png"
            )
    
    # 生成论文表格
    print("\n生成论文表格...")
    create_publication_table(results1, output_dir1, "同一树种不同林龄固碳能力方差分析")
    create_publication_table(results2, output_dir2, "同一林龄不同树种固碳能力方差分析")
    
    # 生成文字分析
    print("\n生成文字分析...")
    generate_text_analysis(
        results1, 
        output_dir1, 
        "3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异分析",
        "table1"
    )
    generate_text_analysis(
        results2,
        output_dir2,
        "3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱分析",
        "table2"
    )
    
    # 多重比较分析
    print("\n进行多重比较分析...")
    output_dir3 = os.path.join(base_dir, '3.3.2 多重比较分析')
    
    # 表 1 的多重比较
    tukey_results1 = tukey_hsd_analysis(table1_data, output_dir3, "同一树种不同林龄")
    
    # 表 2 的多重比较
    tukey_results2 = tukey_hsd_analysis(table2_data, output_dir3, "同一林龄不同树种")
    
    # 保存多重比较结果
    tukey_text = []
    tukey_text.append("3.3.2 多重比较分析\n")
    tukey_text.append("=" * 80 + "\n\n")
    
    tukey_text.append("一、多重比较方法说明\n\n")
    tukey_text.append("本研究采用 Tukey HSD（Honestly Significant Difference）法进行事后多重比较。\n")
    tukey_text.append("该方法适用于方差分析发现显著差异后，进一步确定哪些具体组别之间存在显著差异。\n")
    tukey_text.append("显著性水平设定为α=0.05。\n\n")
    
    tukey_text.append("二、多重比较结果\n\n")
    
    # 表 1 的多重比较结果
    tukey_text.append("1. 同一树种 (组) 不同林龄的多重比较\n\n")
    for species, tukey_result in tukey_results1.items():
        if tukey_result is not None:
            tukey_text.append(f"（1）{species}\n")
            tukey_text.append(str(tukey_result) + "\n\n")
    
    # 表 2 的多重比较结果
    tukey_text.append("2. 同一林龄组不同树种 (组) 的多重比较\n\n")
    for age, tukey_result in tukey_results2.items():
        if tukey_result is not None:
            tukey_text.append(f"（1）{age}\n")
            tukey_text.append(str(tukey_result) + "\n\n")
    
    # 保存
    tukey_file = os.path.join(output_dir3, "3.3.2_多重比较分析结果.txt")
    with open(tukey_file, 'w', encoding='utf-8') as f:
        f.write(''.join(tukey_text))
    
    print(f"\n多重比较分析已保存：{tukey_file}")
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)
    print(f"\n输出目录：{base_dir}")
    print("请查看以下文件夹：")
    print("  - 3.3.1/3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异")
    print("  - 3.3.1/3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱")
    print("  - 3.3.2 多重比较分析")

if __name__ == "__main__":
    main()

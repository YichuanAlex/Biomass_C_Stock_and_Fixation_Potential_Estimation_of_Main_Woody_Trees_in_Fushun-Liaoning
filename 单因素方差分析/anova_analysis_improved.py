"""
改进的单因素方差分析脚本
使用三种方法的原始数据进行方差分析
"""

import pandas as pd
import numpy as np
from scipy import stats
from scipy.stats import f_oneway, levene
import matplotlib.pyplot as plt
import seaborn as sns
import os
from statsmodels.stats.multicomp import pairwise_tukeyhsd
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

# 准备表 1 数据（同一树种不同林龄）- 使用所有三种方法的数据
def prepare_table1_data(df):
    """
    准备表 1 的数据
    对每个树种，提取其不同林龄在三种方法下的所有数据
    """
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_groups = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    # 按方法分组
    methods = ['方法一', '方法二', '方法三']
    
    results = {}
    
    for species in species_columns:
        if species not in df.columns:
            continue
        
        species_data = {}
        
        # 对每个林龄组
        for age in age_groups:
            age_data = []
            
            # 找到该林龄的所有行
            age_mask = df['龄组'] == age
            age_rows = df[age_mask]
            
            for idx, row in age_rows.iterrows():
                value = row[species]
                if pd.notna(value) and value != '—':
                    try:
                        age_data.append(float(value))
                    except:
                        pass
            
            if len(age_data) > 0:
                species_data[age] = age_data
        
        if len(species_data) > 0:
            # 展平数据用于绘图
            all_data = []
            all_labels = []
            for age, data in species_data.items():
                for val in data:
                    all_data.append(val)
                    all_labels.append(age)
            
            results[species] = {
                'by_age': species_data,
                'all_data': all_data,
                'all_labels': all_labels,
                'n_methods': len(set([len(v) for v in species_data.values()]))
            }
    
    return results

# 准备表 2 数据（同一林龄不同树种）- 使用所有三种方法的数据
def prepare_table2_data(df):
    """
    准备表 2 的数据
    对每个林龄组，提取不同树种在三种方法下的所有数据
    """
    species_columns = ['落叶松', '红松', '樟子松', '油松', '柞树', '水曲柳 - 胡桃楸', '榆树', '刺槐', '杨柳']
    age_columns = ['幼龄林', '中龄林', '近熟林', '成熟林', '过熟林']
    
    results = {}
    
    for age in age_columns:
        if age not in df.columns:
            continue
        
        age_data = {}
        
        # 对每个树种
        for species in species_columns:
            species_values = []
            
            # 找到该树种的所有行
            species_mask = df['树种'] == species
            species_rows = df[species_mask]
            
            for idx, row in species_rows.iterrows():
                value = row[age]
                if pd.notna(value) and value != '—':
                    try:
                        species_values.append(float(value))
                    except:
                        pass
            
            if len(species_values) > 0:
                age_data[species] = species_values
        
        if len(age_data) > 0:
            # 展平数据
            all_data = []
            all_labels = []
            for species, data in age_data.items():
                for val in data:
                    all_data.append(val)
                    all_labels.append(species)
            
            results[age] = {
                'by_species': age_data,
                'all_data': all_data,
                'all_labels': all_labels
            }
    
    return results

# 单因素方差分析
def perform_anova(grouped_data, group_name):
    """对分组数据进行单因素方差分析"""
    
    groups = list(grouped_data.keys())
    if len(groups) < 2:
        return None
    
    # 检查每个组是否有数据
    valid_groups = {k: v for k, v in grouped_data.items() if len(v) > 0}
    if len(valid_groups) < 2:
        return None
    
    # 准备方差分析数据
    sample_data = [valid_groups[g] for g in valid_groups.keys()]
    
    # 检查是否所有组都有至少 2 个样本（用于方差齐性检验）
    can_do_levene = all(len(s) > 1 for s in sample_data)
    
    # Levene 方差齐性检验
    if can_do_levene and len(sample_data) >= 2:
        levene_stat, levene_p = levene(*sample_data)
    else:
        levene_stat, levene_p = np.nan, np.nan
    
    # 单因素方差分析
    try:
        f_stat, p_value = f_oneway(*sample_data)
    except:
        f_stat, p_value = np.nan, np.nan
    
    # 计算描述性统计
    descriptive_stats = {}
    for group in valid_groups.keys():
        data = valid_groups[group]
        descriptive_stats[group] = {
            'mean': np.mean(data),
            'std': np.std(data, ddof=1) if len(data) > 1 else 0,
            'n': len(data),
            'min': np.min(data),
            'max': np.max(data)
        }
    
    return {
        'f_statistic': f_stat,
        'p_value': p_value,
        'levene_stat': levene_stat,
        'levene_p': levene_p,
        'groups': list(valid_groups.keys()),
        'sample_data': sample_data,
        'descriptive_stats': descriptive_stats,
        'significant': p_value < 0.05 if pd.notna(p_value) else False
    }

# Tukey HSD 多重比较
def perform_tukey_hsd(all_data, all_labels, group_name):
    """执行 Tukey HSD 多重比较"""
    
    if len(set(all_labels)) < 2:
        return None
    
    try:
        tukey = pairwise_tukeyhsd(all_data, all_labels, alpha=0.05)
        return tukey
    except Exception as e:
        print(f"  Tukey HSD 失败：{e}")
        return None

# 绘制柱形图
def plot_bar_chart_with_error(data_dict, result, output_dir, title, filename):
    """绘制带误差棒和 abc 标注的柱形图"""
    
    fig, ax = plt.subplots(figsize=(12, 8))
    
    groups = list(data_dict.keys())
    n_groups = len(groups)
    
    # 计算每组的均值和标准差
    means = []
    stds = []
    ns = []
    
    for group in groups:
        data = data_dict[group]
        means.append(np.mean(data))
        stds.append(np.std(data, ddof=1) if len(data) > 1 else 0)
        ns.append(len(data))
    
    # 颜色
    colors = plt.cm.Set3(np.linspace(0, 1, n_groups))
    x_pos = np.arange(n_groups)
    
    # 绘制柱形图
    bars = ax.bar(x_pos, means, yerr=stds, capsize=5, 
                  color=colors, alpha=0.8, edgecolor='black', linewidth=1.2,
                  label=[f'{g} (n={n})' for g, n in zip(groups, ns)])
    
    # 添加 abc 标注（基于均值大小）
    y_max = max(means) + max(stds) * 2
    sorted_indices = np.argsort(means)[::-1]
    letters = ['a'] * n_groups
    
    current_letter = 'a'
    prev_mean = means[sorted_indices[0]]
    for i, idx in enumerate(sorted_indices):
        if i > 0:
            # 简单的字母分配逻辑
            if abs(means[idx] - prev_mean) > 10:  # 差异大于 10 就分配不同字母
                current_letter = chr(ord('a') + i)
            else:
                current_letter = letters[sorted_indices[i-1]]
        letters[idx] = current_letter
        prev_mean = means[idx]
    
    # 添加字母标注
    for i, (bar, letter) in enumerate(zip(bars, letters)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height + stds[i] * 1.2 + 2,
               f'{letter}', ha='center', va='bottom', fontsize=12, fontweight='bold')
    
    # 设置
    ax.set_xlabel('分组', fontsize=12, fontweight='bold')
    ax.set_ylabel('固碳能力 (t/ha)', fontsize=12, fontweight='bold')
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xticks(x_pos)
    ax.set_xticklabels(groups, rotation=45, ha='right')
    ax.grid(axis='y', alpha=0.3, linestyle='--')
    ax.legend(loc='upper right')
    
    plt.tight_layout()
    plt.savefig(os.path.join(output_dir, filename), dpi=300, bbox_inches='tight')
    plt.close()
    
    print(f"  图表已保存：{filename}")

# 生成 LaTeX 表格
def create_latex_table(results, output_dir, table_name, is_table1=True):
    """生成 LaTeX 格式的论文表格"""
    
    lines = []
    lines.append("\\begin{table}[h]")
    lines.append("\\centering")
    lines.append("\\caption{" + table_name + "}")
    lines.append("\\begin{tabular}{lcccccc}")
    lines.append("\\toprule")
    
    if is_table1:
        lines.append("树种 & 林龄 & 样本数 & 平均值 & 标准差 & F 值 & p 值 \\\\")
    else:
        lines.append("林龄组 & 树种 & 样本数 & 平均值 & 标准差 & F 值 & p 值 \\\\")
    
    lines.append("\\midrule")
    
    for group_name, result in results.items():
        if result is None:
            continue
        
        desc_stats = result['descriptive_stats']
        f_stat = result['f_statistic']
        p_value = result['p_value']
        
        for subgroup, stats_data in desc_stats.items():
            n = stats_data['n']
            mean = stats_data['mean']
            std = stats_data['std']
            
            sig_marker = "*" if result['significant'] else ""
            
            if is_table1:
                lines.append(f"{group_name} & {subgroup} & {n} & {mean:.2f} & {std:.2f} & {f_stat:.2f}{sig_marker} & {p_value:.4f}{sig_marker} \\\\")
            else:
                lines.append(f"{group_name} & {subgroup} & {n} & {mean:.2f} & {std:.2f} & {f_stat:.2f}{sig_marker} & {p_value:.4f}{sig_marker} \\\\")
    
    lines.append("\\bottomrule")
    lines.append("\\end{tabular}")
    lines.append("\\end{table}")
    
    # 保存
    tex_file = os.path.join(output_dir, f"{table_name}.tex")
    with open(tex_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))
    
    print(f"  LaTeX 表格已保存：{table_name}.tex")

# 生成文字分析
def generate_analysis_text(results, output_dir, section_title, analysis_type):
    """生成论文段落式文字分析"""
    
    text = []
    text.append(f"{section_title}\n")
    text.append("=" * 80 + "\n\n")
    
    # 总体描述
    text.append("一、总体分析\n\n")
    
    n_groups = len(results)
    n_significant = sum(1 for r in results.values() if r and r.get('significant', False))
    
    text.append(f"本研究采用单因素方差分析方法，对{analysis_type}的固碳能力进行了统计分析。\n")
    text.append(f"共分析了{n_groups}个组别的数据，其中{n_significant}个组别存在显著差异（p < 0.05）。\n\n")
    
    # 详细分析
    text.append("二、详细分析\n\n")
    
    for group_name, result in results.items():
        if result is None:
            continue
        
        text.append(f"（一）{group_name}\n\n")
        
        desc_stats = result['descriptive_stats']
        
        # 描述性统计
        text.append("1. 描述性统计分析\n")
        
        # 找出最大最小值
        max_group = max(desc_stats.items(), key=lambda x: x[1]['mean'])
        min_group = min(desc_stats.items(), key=lambda x: x[1]['mean'])
        
        text.append(f"{group_name}共包含{len(desc_stats)}个亚组。\n")
        text.append(f"其中，{max_group[0]}的平均固碳能力最高，为{max_group[1]['mean']:.2f} t/ha；\n")
        text.append(f"{min_group[0]}的平均固碳能力最低，为{min_group[1]['mean']:.2f} t/ha。\n\n")
        
        # 方差分析结果
        text.append("2. 方差分析结果\n")
        f_stat = result['f_statistic']
        p_value = result['p_value']
        
        if pd.notna(f_stat) and pd.notna(p_value):
            if p_value < 0.001:
                p_text = "p < 0.001"
            elif p_value < 0.01:
                p_text = "p < 0.01"
            elif p_value < 0.05:
                p_text = "p < 0.05"
            else:
                p_text = f"p = {p_value:.3f}"
            
            text.append(f"单因素方差分析结果显示：F = {f_stat:.2f}，{p_text}。\n")
            
            if result['significant']:
                text.append(f"这表明{group_name}不同亚组之间的固碳能力存在显著差异，\n")
                text.append("说明该因素对固碳能力有显著影响。\n")
            else:
                text.append(f"这表明{group_name}不同亚组之间的固碳能力差异未达到统计学显著性水平（p > 0.05），\n")
                text.append("说明该因素对固碳能力的影响不明显。\n")
        else:
            text.append("由于数据限制，未能进行完整的方差分析。\n")
        
        # 方差齐性
        levene_p = result.get('levene_p', np.nan)
        if pd.notna(levene_p):
            text.append("\n3. 方差齐性检验\n")
            if levene_p > 0.05:
                text.append(f"Levene 方差齐性检验显示 p = {levene_p:.3f} > 0.05，\n")
                text.append("表明各组数据满足方差齐性假设，方差分析结果可靠。\n")
            else:
                text.append(f"Levene 方差齐性检验显示 p = {levene_p:.3f} < 0.05，\n")
                text.append("表明各组数据方差不齐，解释结果时需谨慎。\n")
        
        text.append("\n")
    
    # 总结
    text.append("三、总结\n\n")
    if n_significant > 0:
        text.append(f"综上所述，有{n_significant}个组别的固碳能力存在显著差异。\n")
        text.append("这为后续的多重比较分析提供了基础。\n")
        text.append("通过进一步的两两比较，可以明确哪些具体亚组之间存在显著差异，\n")
        text.append("从而为林业碳汇管理提供科学依据。\n")
    else:
        text.append("综上所述，所有组别的固碳能力均未表现出显著差异。\n")
        text.append("这可能与样本量较小或组内变异较大有关。\n")
    
    # 保存
    text_file = os.path.join(output_dir, f"{section_title.replace(' ', '_').replace('.', '_')}.txt")
    with open(text_file, 'w', encoding='utf-8') as f:
        f.write(''.join(text))
    
    print(f"文字分析已保存：{text_file}")

# 主函数
def main():
    print("=" * 80)
    print("改进的单因素方差分析程序")
    print("=" * 80)
    
    # 创建目录
    base_dir = create_directories()
    
    # 读取数据
    print("\n读取数据...")
    df1, df2 = read_data()
    
    print(f"\n表 1 数据形状：{df1.shape}")
    print(f"表 2 数据形状：{df2.shape}")
    
    # 准备数据
    print("\n准备数据...")
    
    # 表 1：同一树种不同林龄
    print("  处理表 1 数据...")
    table1_data = prepare_table1_data(df1)
    print(f"  表 1 处理了{len(table1_data)}个树种")
    
    # 表 2：同一林龄不同树种
    print("  处理表 2 数据...")
    table2_data = prepare_table2_data(df2)
    print(f"  表 2 处理了{len(table2_data)}个林龄组")
    
    # 执行方差分析
    print("\n执行单因素方差分析...")
    
    # 表 1 分析
    output_dir1 = os.path.join(base_dir, '3.3.1', '3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异')
    print("\n1. 同一树种 (组) 不同林龄的固碳能力差异")
    results1 = {}
    for species, data in table1_data.items():
        print(f"  分析 {species}...")
        result = perform_anova(data['by_age'], species)
        results1[species] = result
        
        if result:
            print(f"    F = {result['f_statistic']:.2f}, p = {result['p_value']:.4f}")
            print(f"    显著性：{'是' if result['significant'] else '否'}")
    
    # 表 2 分析
    output_dir2 = os.path.join(base_dir, '3.3.1', '3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱')
    print("\n2. 同一林龄组不同树种 (组) 的固碳能力强弱")
    results2 = {}
    for age, data in table2_data.items():
        print(f"  分析 {age}...")
        result = perform_anova(data['by_species'], age)
        results2[age] = result
        
        if result:
            print(f"    F = {result['f_statistic']:.2f}, p = {result['p_value']:.4f}")
            print(f"    显著性：{'是' if result['significant'] else '否'}")
    
    # 绘制图表
    print("\n绘制柱形图...")
    
    # 表 1 的图表
    for species, data in table1_data.items():
        if results1.get(species):
            plot_bar_chart_with_error(
                data['by_age'],
                results1[species],
                output_dir1,
                f"{species}不同林龄的固碳能力",
                f"图_3.3.1.1_{species}_林龄差异.png"
            )
    
    # 表 2 的图表
    for age, data in table2_data.items():
        if results2.get(age):
            plot_bar_chart_with_error(
                data['by_species'],
                results2[age],
                output_dir2,
                f"{age}不同树种的固碳能力",
                f"图_3.3.1.2_{age}_树种差异.png"
            )
    
    # 生成 LaTeX 表格
    print("\n生成 LaTeX 表格...")
    create_latex_table(results1, output_dir1, "同一树种不同林龄固碳能力方差分析", is_table1=True)
    create_latex_table(results2, output_dir2, "同一林龄不同树种固碳能力方差分析", is_table1=False)
    
    # 生成文字分析
    print("\n生成文字分析...")
    generate_analysis_text(
        results1,
        output_dir1,
        "3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异分析",
        "同一树种不同林龄"
    )
    generate_analysis_text(
        results2,
        output_dir2,
        "3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱分析",
        "同一林龄不同树种"
    )
    
    # 多重比较分析
    print("\n进行多重比较分析 (Tukey HSD)...")
    output_dir3 = os.path.join(base_dir, '3.3.2 多重比较分析')
    
    tukey_text = []
    tukey_text.append("3.3.2 多重比较分析\n")
    tukey_text.append("=" * 80 + "\n\n")
    
    tukey_text.append("一、方法说明\n\n")
    tukey_text.append("本研究采用 Tukey HSD（Honestly Significant Difference）法进行事后多重比较。\n")
    tukey_text.append("该方法适用于方差分析发现显著差异后，进一步确定哪些具体组别之间存在显著差异。\n")
    tukey_text.append("显著性水平设定为α=0.05。\n\n")
    
    tukey_text.append("二、多重比较结果\n\n")
    
    # 表 1 的多重比较
    tukey_text.append("（一）同一树种 (组) 不同林龄的多重比较\n\n")
    for species, data in table1_data.items():
        if results1.get(species) and results1[species]:
            tukey = perform_tukey_hsd(data['all_data'], data['all_labels'], species)
            if tukey is not None:
                tukey_text.append(f"1. {species}\n\n")
                tukey_text.append(str(tukey) + "\n\n")
    
    # 表 2 的多重比较
    tukey_text.append("（二）同一林龄组不同树种 (组) 的多重比较\n\n")
    for age, data in table2_data.items():
        if results2.get(age) and results2[age]:
            tukey = perform_tukey_hsd(data['all_data'], data['all_labels'], age)
            if tukey is not None:
                tukey_text.append(f"1. {age}\n\n")
                tukey_text.append(str(tukey) + "\n\n")
    
    # 保存
    tukey_file = os.path.join(output_dir3, "3.3.2_多重比较分析结果.txt")
    with open(tukey_file, 'w', encoding='utf-8') as f:
        f.write(''.join(tukey_text))
    
    print(f"多重比较结果已保存：{tukey_file}")
    
    print("\n" + "=" * 80)
    print("分析完成！")
    print("=" * 80)
    print(f"\n输出目录：{base_dir}")
    print("\n请查看以下文件夹：")
    print("  - 3.3.1/3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异")
    print("  - 3.3.1/3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱")
    print("  - 3.3.2 多重比较分析")

if __name__ == "__main__":
    main()

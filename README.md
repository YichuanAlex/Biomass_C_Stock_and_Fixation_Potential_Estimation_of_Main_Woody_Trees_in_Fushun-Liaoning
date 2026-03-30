# 辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究

<div align="center">

**Biomaass C Stock and Fixation Potential Estimation of Main Woody Trees in Fushun-Liaoning**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Research Area](https://img.shields.io/badge/Research-Forestry%20%26%20Carbon%20Cycle-green.svg)]()

**作者 | Author**: YichuanAlex (Zixi Jiang)  
**Email**: jiangzixi1527435659@gmail.com  
**最后更新 | Last Updated**: 2026-03-30

</div>

---

## 目录 | Table of Contents

- [研究概述](#研究概述)
- [研究背景与意义](#研究背景与意义)
- [研究目标](#研究目标)
- [研究区域](#研究区域)
- [数据与方法](#数据与方法)
- [技术路线](#技术路线)
- [系统架构](#系统架构)
- [核心功能](#核心功能)
- [项目结构](#项目结构)
- [安装与配置](#安装与配置)
- [使用指南](#使用指南)
- [主要研究结果](#主要研究结果)
- [数据分析方法](#数据分析方法)
- [可视化成果](#可视化成果)
- [论文结构](#论文结构)
- [引用建议](#引用建议)
- [许可证](#许可证)
- [联系方式](#联系方式)

---

## 研究概述

**English:**  
This project presents a comprehensive study on biomass carbon stock estimation and carbon fixation potential of main woody tree species (groups) in Fushun County, Liaoning Province. The research utilizes three measurement methods to analyze carbon sequestration capabilities across different tree species and age groups, providing scientific basis for forest carbon sink management and climate change mitigation strategies.

**中文:**  
本项目是对辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力的综合研究。研究利用三种测算方法，分析了不同树种和林龄组的固碳能力，为森林碳汇管理和气候变化减缓策略提供科学依据。

---

## 研究背景与意义

### 研究背景

**English:**  
Forest ecosystems play a crucial role in the global carbon cycle, serving as important carbon sinks. Accurate estimation of forest biomass carbon stocks is essential for:
1. Understanding regional carbon budgets
2. Formulating climate change mitigation policies
3. Implementing forest sustainable management
4. Achieving carbon neutrality goals

**中文:**  
森林生态系统在全球碳循环中起着至关重要的作用，是重要的碳汇。准确估算森林生物量碳储量对于以下方面至关重要：
1. 理解区域碳预算
2. 制定气候变化减缓政策
3. 实施森林可持续经营
4. 实现碳中和目标

### 研究意义

**English:**
- **Theoretical Significance**: Improves the methodology system for forest biomass carbon stock estimation
- **Practical Value**: Provides data support for forest carbon sink trading and ecological compensation
- **Policy Reference**: Supports government decision-making on forestry development and carbon emission reduction

**中文:**
- **理论意义**: 完善森林生物量碳储量估算方法体系
- **实用价值**: 为森林碳汇交易和生态补偿提供数据支撑
- **政策参考**: 支持政府林业发展和碳减排决策

---

## 研究目标

**English:**
1. Estimate biomass carbon stocks of main woody tree species in Fushun County using three measurement methods
2. Analyze differences in carbon sequestration capacity across different tree species and age groups
3. Evaluate carbon fixation potential of different forest types
4. Provide scientific basis for forest carbon sink management and optimal allocation

**中文:**
1. 使用三种测算方法估算抚顺县主要乔木树种的生物量碳储量
2. 分析不同树种和林龄组的固碳能力差异
3. 评估不同林型的固碳潜力
4. 为森林碳汇管理和优化配置提供科学依据

---

## 研究区域

**English:**  
**Fushun County**, located in eastern Liaoning Province, China (41°23′N-42°07′N, 123°33′E-125°28′E), is characterized by:
- **Climate**: Temperate continental monsoon climate
- **Topography**: Mountainous and hilly terrain
- **Vegetation**: Mixed coniferous and broadleaved forests
- **Main Tree Species**: 
  - Coniferous: Larix principis-rupprechtii, Pinus sylvestris var. mongolica, Pinus tabuliformis, Pinus koraiensis
  - Broadleaved: Quercus mongolica, Fraxinus mandshurica-Juglans mandshurica, Ulmus pumila, Robinia pseudoacacia, Populus spp.

**中文:**  
**抚顺县**, 位于中国辽宁省东部 (41°23′N-42°07′N, 123°33′E-125°28′E), 其特征为:
- **气候**: 温带大陆性季风气候
- **地形**: 山地丘陵地貌
- **植被**: 针阔混交林
- **主要树种**: 
  - 针叶树：落叶松、樟子松、油松、红松
  - 阔叶树：柞树、水曲柳 - 胡桃楸、榆树、刺槐、杨柳

---

## 数据与方法

### 数据来源

**English:**
- **Forest Resource Inventory Data**: From Fushun County Forestry Bureau
- **Sample Plot Data**: Permanent and temporary sample plots
- **Tree Species**: 9 main woody tree species (groups)
- **Age Groups**: Young forest, Middle-aged forest, Near-mature forest, Mature forest, Over-mature forest
- **Measurement Methods**: Three biomass carbon stock estimation methods

**中文:**
- **森林资源清查数据**: 抚顺县林业局提供
- **样地数据**: 固定和临时样地
- **树种**: 9 个主要乔木树种（组）
- **林龄组**: 幼龄林、中龄林、近熟林、成熟林、过熟林
- **测算方法**: 三种生物量碳储量测算方法

### 三种测算方法

**English:**

#### Method 1: Biomass-Stock Volume Method
- **Principle**: Convert forest stock volume to biomass using biomass expansion factors
- **Formula**: `Biomass = Stock Volume × Biomass Expansion Factor`
- **Advantages**: Simple calculation, suitable for large-scale estimation
- **Limitations**: Lower precision, relies on empirical parameters

#### Method 2: Univariate Carbon Stock Compatibility Model
- **Principle**: Establish compatibility model based on single variable (e.g., DBH, height)
- **Formula**: `Carbon Stock = f(DBH, Height, ...) + Error Term`
- **Advantages**: Higher precision, considers tree morphology
- **Limitations**: Requires detailed measurement data

#### Method 3: Bivariate Carbon Stock Compatibility Model
- **Principle**: Establish compatibility model based on two variables
- **Formula**: `Carbon Stock = f(DBH, Height, Species, Age) + Error Term`
- **Advantages**: Highest precision, comprehensive consideration
- **Limitations**: Complex modeling, high data requirements

**中文:**

#### 方法一：生物量 - 蓄积量换算方法
- **原理**: 利用生物量扩展因子将林木蓄积量换算为生物量
- **公式**: `生物量 = 蓄积量 × 生物量扩展因子`
- **优点**: 计算简单，适用于大尺度估算
- **局限**: 精度较低，依赖经验参数

#### 方法二：一元立木含碳量相容性模型
- **原理**: 基于单变量（如胸径、树高）建立相容性模型
- **公式**: `含碳量 = f(胸径，树高，...) + 误差项`
- **优点**: 精度较高，考虑树木形态
- **局限**: 需要详细测量数据

#### 方法三：二元立木含碳量相容性模型
- **原理**: 基于双变量建立相容性模型
- **公式**: `含碳量 = f(胸径，树高，树种，林龄) + 误差项`
- **优点**: 精度最高，综合考虑
- **局限**: 建模复杂，数据要求高

---

## 技术路线

```
┌─────────────────────────────────────────────────────────────┐
│                   数据收集与预处理                          │
│              Data Collection and Preprocessing              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • 森林资源清查数据                                  │    │
│  │  • 样地调查数据                                      │    │
│  │  • 文献资料                                          │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              三种测算方法数据处理                            │
│          Three Measurement Methods Processing               │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐          │
│  │  方法一     │  │  方法二     │  │  方法三     │          │
│  │  生物量 -   │  │  一元立木   │  │  二元立木   │          │
│  │  蓄积量     │  │  含碳量模型 │  │  含碳量模型 │          │
│  └─────────────┘  └─────────────┘  └─────────────┘          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              碳储量估算与统计分析                            │
│          Carbon Stock Estimation and Statistics             │
│  • 各树种不同林龄组碳储量计算                               │
│  • 描述性统计（平均值、标准差）                             │
│  • 三种方法平均值计算                                       │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              单因素方差分析                                  │
│              One-way ANOVA Analysis                         │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异          │    │
│  │  3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱        │    │
│  │  3.3.2 多重比较分析 (Tukey HSD)                      │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              结果可视化与解释                                │
│          Visualization and Interpretation                   │
│  • 柱形图（带误差棒和显著性标注）                           │
│  • LaTeX 表格                                               │
│  • 文字分析报告                                             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│              固碳潜力评估与建议                              │
│          Carbon Fixation Potential Assessment               │
│  • 优势树种识别                                             │
│  • 最优林龄结构                                             │
│  • 林业经营建议                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## 系统架构

```
┌─────────────────────────────────────────────────────────────┐
│                     数据输入层                              │
│                  Data Input Layer                           │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  Excel 数据文件 (.xlsx)                              │    │
│  │  • 三章 + 四章：论文最新数据（全）.xlsx              │    │
│  │  • 碳储量数据.xlsx                                   │    │
│  │  • 单因素方差分析.xlsx                               │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  数据预处理层                               │
│               Data Preprocessing Layer                      │
│  • 数据读取 (read_data.py)                                  │
│  • 数据检查 (check_data.py)                                 │
│  • 数据清洗和整理                                           │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  统计分析层                                 │
│               Statistical Analysis Layer                    │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  方差分析模块 (anova_analysis.py)                   │    │
│  │  • 单因素方差分析                                    │    │
│  │  • Levene 方差齐性检验                               │    │
│  │  • Tukey HSD 多重比较                                │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  可视化层                                   │
│                Visualization Layer                          │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  图表生成模块                                        │    │
│  │  • 柱形图（带误差棒）                                │    │
│  │  • 显著性标注 (abc 标记法)                           │    │
│  │  • LaTeX 表格生成                                    │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│                  输出层                                     │
│                   Output Layer                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │  • PNG 图表文件                                       │    │
│  │  • LaTeX 表格文件 (.tex)                             │    │
│  │  • CSV 数据文件                                       │    │
│  │  • 文字分析报告 (.txt, .md)                          │    │
│  └─────────────────────────────────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
```

---

## 核心功能

**English:**
1. **Multi-Method Estimation**: Three biomass carbon stock measurement methods for cross-validation
2. **Hierarchical Analysis**: Tree species × Age group two-dimensional analysis framework
3. **Statistical Testing**: Complete ANOVA analysis with homogeneity tests and post-hoc comparisons
4. **Automated Visualization**: Batch generation of publication-quality figures and tables
5. **LaTeX Integration**: Direct output of LaTeX table code for academic papers
6. **Result Interpretation**: Automatic generation of text analysis reports

**中文:**
1. **多方法估算**: 三种生物量碳储量测算方法，相互验证
2. **层次分析**: 树种 × 林龄组二维分析框架
3. **统计检验**: 完整的方差分析，包括齐性检验和事后比较
4. **自动化可视化**: 批量生成出版级图表
5. **LaTeX 集成**: 直接输出 LaTeX 表格代码，便于学术论文写作
6. **结果解释**: 自动生成文字分析报告

---

## 项目结构

```
辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究/
│
├── README.md                              # 项目文档（本文件）
├── 辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究.docx
│                                          # 论文主文档
├── 三章 + 四章：论文最新数据（全）.xlsx   # 完整数据集
├── 碳储量数据.xlsx                        # 碳储量原始数据
├── 单因素方差分析.xlsx                    # 方差分析数据
├── 目录及论文思路.docx                    # 论文大纲
├── 新 - 目录及论文思路 (1).docx           # 更新版大纲
├── 树种立木含碳量相容性模型 (1).docx      # 方法学文档
│
├── 单因素方差分析/                        # 方差分析目录
│   ├── read_data.py                       # 数据读取脚本
│   ├── check_data.py                      # 数据检查脚本
│   ├── check_structure.py                 # 数据结构检查
│   ├── anova_analysis.py                  # 方差分析主脚本
│   ├── anova_analysis_improved.py         # 改进版分析脚本
│   ├── anova_three_methods.py             # 三种方法比较分析
│   │
│   ├── 3.3.1/                             # 单因素方差分析结果
│   │   ├── 3.3.1.1 同一树种 (组) 不同林龄的固碳能力差异/
│   │   │   ├── 3_3_1_1_同一树种_(组)_不同林龄的固碳能力差异分析.txt
│   │   │   ├── 3_3_1_1_同一树种_(组)_不同林龄的固碳能力差异分析_分析.txt
│   │   │   ├── 同一树种不同林龄固碳能力方差分析.tex
│   │   │   ├── 同一树种不同林龄固碳能力方差分析_table.csv
│   │   │   ├── 同一树种不同林龄固碳能力方差分析_table.tex
│   │   │   ├── 图_3.3.1.1_落叶松_林龄差异.png
│   │   │   ├── 图_3.3.1.1_红松_林龄差异.png
│   │   │   ├── 图_3.3.1.1_樟子松_林龄差异.png
│   │   │   ├── 图_3.3.1.1_油松_林龄差异.png
│   │   │   ├── 图_3.3.1.1_柞树_林龄差异.png
│   │   │   ├── 图_3.3.1.1_水曲柳 - 胡桃楸_林龄差异.png
│   │   │   ├── 图_3.3.1.1_榆树_林龄差异.png
│   │   │   ├── 图_3.3.1.1_刺槐_林龄差异.png
│   │   │   └── 图_3.3.1.1_杨柳_林龄差异.png
│   │   │
│   │   ├── 3.3.1.2 同一林龄组不同树种 (组) 的固碳能力强弱/
│   │   │   ├── 3_3_1_2_同一林龄组不同树种_(组)_的固碳能力强弱分析.txt
│   │   │   ├── 3_3_1_2_同一林龄组不同树种_(组)_的固碳能力强弱_分析.txt
│   │   │   ├── 同一林龄不同树种固碳能力方差分析.tex
│   │   │   ├── 同一林龄不同树种固碳能力方差分析_table.csv
│   │   │   ├── 同一林龄不同树种固碳能力方差分析_table.tex
│   │   │   ├── 图_3.3.1.2_幼龄林_树种差异.png
│   │   │   ├── 图_3.3.1.2_中龄林_树种差异.png
│   │   │   ├── 图_3.3.1.2_近熟林_树种差异.png
│   │   │   ├── 图_3.3.1.2_成熟林_树种差异.png
│   │   │   └── 图_3.3.1.2_过熟林_树种差异.png
│   │   │
│   │   ├── 三种方法单独分析/
│   │   │   ├── 表 1_Method 一生物量_-_蓄积量_方差分析结果.csv
│   │   │   ├── 表 1_Method 二一元立木含碳量相容性模型_方差分析结果.csv
│   │   │   ├── 表 1_Method 三二元立木含碳量相容性模型_方差分析结果.csv
│   │   │   ├── 表 1_平均数三个 Method 的平均值_方差分析结果.csv
│   │   │   ├── 表 2_Method 一_方差分析结果.csv
│   │   │   ├── 表 2_Method 二_方差分析结果.csv
│   │   │   ├── 表 2_Method 三_方差分析结果.csv
│   │   │   └── 表 2_三 Method 平均值_方差分析结果.csv
│   │   │
│   │   └── 3.3.2 多重比较分析/
│   │       └── 3.3.2_多重比较分析结果.txt
│   │
│   ├── 分析说明.md                        # 分析方法说明
│   ├── 分析结果总结.md                    # 结果总结
│   ├── 单因素方差分析 (1).xlsx            # 方差分析数据备份
│   ├── 同一林龄组不同树种 (组) 的 固碳能力强弱.xlsx
│   ├── 同一树种 (组) 不同林龄的固碳能力差异.xlsx
│   └── 辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究 (1).docx
│
└── .vscode/                               # VS Code 配置
    └── commands/                          # 命令设置
```

---

## 安装与配置

### 前置条件

**English:**
- Python 3.8 or higher
- pip package manager
- Git (for cloning the repository)

**中文:**
- Python 3.8 或更高版本
- pip 包管理器
- Git（用于克隆仓库）

### 安装步骤

**English:**
```bash
# 1. Clone the repository
git clone https://github.com/YichuanAlex/Biomass_C_Stock_and_Fixation_Potential_Estimation_of_Main_Woody_Trees_in_Fushun-Liaoning.git

# 2. Navigate to project directory
cd "辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究/单因素方差分析"

# 3. Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 4. Install dependencies
pip install pandas numpy scipy matplotlib seaborn openpyxl
```

**中文:**
```bash
# 1. 克隆仓库
git clone https://github.com/YichuanAlex/Biomass_C_Stock_and_Fixation_Potential_Estimation_of_Main_Woody_Trees_in_Fushun-Liaoning.git

# 2. 进入项目目录
cd "辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究/单因素方差分析"

# 3. 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 4. 安装依赖
pip install pandas numpy scipy matplotlib seaborn openpyxl
```

### 依赖包

**English:**
```txt
numpy>=1.20.0          # Numerical computing
pandas>=1.3.0          # Data manipulation and analysis
scipy>=1.7.0           # Statistical tests
matplotlib>=3.4.0      # Visualization
seaborn>=0.11.0        # Statistical visualization
openpyxl>=3.0.0        # Excel file reading
```

**中文:**
```txt
numpy>=1.20.0          # 数值计算
pandas>=1.3.0          # 数据处理和分析
scipy>=1.7.0           # 统计检验
matplotlib>=3.4.0      # 可视化
seaborn>=0.11.0        # 统计可视化
openpyxl>=3.0.0        # Excel 文件读取
```

---

## 使用指南

### 快速开始

**English:**
```bash
# 1. Navigate to analysis directory
cd "单因素方差分析"

# 2. Run data check
python check_data.py

# 3. Run complete analysis pipeline
python anova_analysis_improved.py

# 4. View results in output directories
ls 3.3.1/3.3.1.1/
ls 3.3.1/3.3.1.2/
```

**中文:**
```bash
# 1. 进入分析目录
cd "单因素方差分析"

# 2. 运行数据检查
python check_data.py

# 3. 运行完整分析流程
python anova_analysis_improved.py

# 4. 查看结果目录
ls 3.3.1/3.3.1.1/
ls 3.3.1/3.3.1.2/
```

### 分步执行

**English:**
```bash
# Step 1: Read and check data
python read_data.py
python check_structure.py

# Step 2: Run ANOVA for different age groups within same species
# Results saved in: 3.3.1/3.3.1.1/

# Step 3: Run ANOVA for different species within same age group
# Results saved in: 3.3.1/3.3.1.2/

# Step 4: Run Tukey HSD post-hoc tests
# Results saved in: 3.3.1/3.3.2/

# Step 5: Compare three methods separately
python anova_three_methods.py
```

**中文:**
```bash
# 步骤 1: 读取和检查数据
python read_data.py
python check_structure.py

# 步骤 2: 运行同一树种不同林龄组的方差分析
# 结果保存在：3.3.1/3.3.1.1/

# 步骤 3: 运行同一林龄组不同树种的方差分析
# 结果保存在：3.3.1/3.3.1.2/

# 步骤 4: 运行 Tukey HSD 事后检验
# 结果保存在：3.3.1/3.3.2/

# 步骤 5: 三种方法单独比较
python anova_three_methods.py
```

---

## 主要研究结果

### 3.3.1.1 同一树种（组）不同林龄的固碳能力差异

**English:**
Analysis of 9 tree species across 5 age groups revealed:

**Significant Differences (p < 0.05)**:
1. **Red Pine (Pinus koraiensis)**: F = 4.22, p < 0.05
   - Highest in mature forest: 78.00 t/ha
   - Lowest in young forest: 27.67 t/ha
   - Significant difference between young and mature forests (p = 0.0306)

2. **Elm (Ulmus pumila)**: F = 8.56, p < 0.001
   - Highest in over-mature forest: 87.67 t/ha
   - Lowest in young forest: 48.67 t/ha
   - Significant differences between young and mature/over-mature forests

3. **Black Locust (Robinia pseudoacacia)**: F = 18.49, p < 0.001
   - Highest in mature forest: 66.00 t/ha
   - Lowest in young forest: 21.33 t/ha
   - Highly significant differences between young and mature/over-mature forests

**No Significant Differences**:
- Larix principis-rupprechtii, Pinus sylvestris, Pinus tabuliformis, Quercus mongolica, Fraxinus-Juglans, Populus spp.

**中文:**
对 9 个树种在 5 个林龄组的分析显示：

**存在显著差异（p < 0.05）**:
1. **红松**: F = 4.22, p < 0.05
   - 成熟林最高：78.00 t/ha
   - 幼龄林最低：27.67 t/ha
   - 幼龄林与成熟林之间存在显著差异 (p = 0.0306)

2. **榆树**: F = 8.56, p < 0.001
   - 过熟林最高：87.67 t/ha
   - 幼龄林最低：48.67 t/ha
   - 幼龄林与成熟林、过熟林之间存在显著差异

3. **刺槐**: F = 18.49, p < 0.001
   - 成熟林最高：66.00 t/ha
   - 幼龄林最低：21.33 t/ha
   - 幼龄林与成熟林、过熟林之间存在极显著差异

**无显著差异**:
- 落叶松、樟子松、油松、柞树、水曲柳 - 胡桃楸、杨柳

### 3.3.1.2 同一林龄组不同树种（组）的固碳能力强弱

**English:**
All 5 age groups showed significant differences among tree species:

1. **Young Forest** (F = 4.12, p < 0.01)
   - Highest: Pinus sylvestris (117.00 t/ha)
   - Lowest: Robinia pseudoacacia (18.00 t/ha)

2. **Middle-aged Forest** (F = 2.55, p < 0.05)
   - Highest: Pinus sylvestris (110.67 t/ha)
   - Lowest: Robinia pseudoacacia (33.00 t/ha)

3. **Near-mature Forest** (F = 6.18, p < 0.001)
   - Highest: Larix principis-rupprechtii (92.67 t/ha)
   - Lowest: Robinia pseudoacacia (33.33 t/ha)

4. **Mature Forest** (F = 4.09, p < 0.01)
   - Highest: Pinus sylvestris (86.00 t/ha)
   - Lowest: Populus spp. (34.33 t/ha)

5. **Over-mature Forest** (F = 6.74, p < 0.001)
   - Highest: Larix principis-rupprechtii (101.67 t/ha)
   - Lowest: Populus spp. (44.67 t/ha)

**中文:**
所有 5 个林龄组在树种间均存在显著差异：

1. **幼龄林** (F = 4.12, p < 0.01)
   - 最高：樟子松 (117.00 t/ha)
   - 最低：刺槐 (18.00 t/ha)

2. **中龄林** (F = 2.55, p < 0.05)
   - 最高：樟子松 (110.67 t/ha)
   - 最低：刺槐 (33.00 t/ha)

3. **近熟林** (F = 6.18, p < 0.001)
   - 最高：落叶松 (92.67 t/ha)
   - 最低：刺槐 (33.33 t/ha)

4. **成熟林** (F = 4.09, p < 0.01)
   - 最高：樟子松 (86.00 t/ha)
   - 最低：杨柳 (34.33 t/ha)

5. **过熟林** (F = 6.74, p < 0.001)
   - 最高：落叶松 (101.67 t/ha)
   - 最低：杨柳 (44.67 t/ha)

---

## 数据分析方法

### 单因素方差分析 (One-way ANOVA)

**English:**
- **Purpose**: Test differences among three or more groups
- **Null Hypothesis (H0)**: All group means are equal
- **Alternative Hypothesis (H1)**: At least one group mean differs
- **Significance Level**: α = 0.05
- **Assumptions**: 
  - Independence of observations
  - Normality of residuals
  - Homogeneity of variances

**中文:**
- **用途**: 检验三个或三个以上组别之间的差异
- **原假设 (H0)**: 所有组的均值相等
- **备择假设 (H1)**: 至少有一组均值与其他组不同
- **显著性水平**: α = 0.05
- **前提假设**: 
  - 观测值独立
  - 残差正态性
  - 方差齐性

### Levene 方差齐性检验

**English:**
- **Purpose**: Test equality of variances across groups
- **Importance**: Prerequisite for ANOVA
- **Result**: All analyses in this study satisfied homogeneity assumption (p > 0.05)

**中文:**
- **用途**: 检验各组数据的方差是否相等
- **重要性**: 方差分析的前提条件
- **结果**: 本研究所有分析均满足方差齐性假设 (p > 0.05)

### Tukey HSD 多重比较

**English:**
- **Purpose**: Identify which specific groups differ after significant ANOVA
- **Method**: Honest Significant Difference test
- **Advantage**: Controls family-wise error rate
- **Interpretation**: `reject=True` indicates significant difference

**中文:**
- **用途**: 方差分析显著后，确定哪些具体组别之间存在差异
- **方法**: 诚实显著差异检验
- **优点**: 控制整体 I 类错误率
- **解释**: `reject=True` 表示两组之间存在显著差异

---

## 可视化成果

### 图表类型

**English:**
1. **Bar Charts with Error Bars**
   - Shows mean carbon stock for each group
   - Error bars represent standard deviation
   - Letters (abc) indicate significance groups

2. **LaTeX Tables**
   - Publication-ready table format
   - Includes N, Mean, Std, F-value, p-value
   - Significance marked with asterisks

3. **CSV Data Files**
   - Machine-readable format
   - Includes all statistical results
   - Easy to import into other software

**中文:**
1. **带误差棒的柱形图**
   - 展示各组的平均碳储量
   - 误差棒表示标准差
   - 字母 (abc) 标注显著性分组

2. **LaTeX 表格**
   - 出版级表格格式
   - 包含样本数、均值、标准差、F 值、p 值
   - 显著性用星号标记

3. **CSV 数据文件**
   - 机器可读格式
   - 包含所有统计结果
   - 易于导入其他软件

### 图表文件清单

**English:**
- **3.3.1.1 Directory**: 9 bar charts (one per tree species)
- **3.3.1.2 Directory**: 5 bar charts (one per age group)
- **Total**: 14 high-resolution PNG figures

**中文:**
- **3.3.1.1 目录**: 9 个柱形图（每个树种 1 个）
- **3.3.1.2 目录**: 5 个柱形图（每个林龄组 1 个）
- **总计**: 14 张高分辨率 PNG 图表

---

## 论文结构

**English:**
```
Chapter 1: Introduction
  - Research background and significance
  - Research objectives and content
  - Technical framework

Chapter 2: Study Area and Data Sources
  - Natural geographic overview
  - Data sources and processing
  - Three measurement methods

Chapter 3: Methods and Methodology
  - Biomass carbon stock estimation methods
  - Statistical analysis methods
  - Technical workflow

Chapter 4: Results and Analysis
  - Carbon stock estimation results
  - ANOVA results (3.3.1, 3.3.1.1, 3.3.1.2)
  - Post-hoc comparison results (3.3.2)
  - Method comparison

Chapter 5: Discussion
  - Differences in carbon sequestration capacity
  - Carbon fixation potential assessment
  - Method applicability analysis

Chapter 6: Conclusions and Recommendations
  - Main conclusions
  - Forestry management recommendations
  - Research limitations and prospects
```

**中文:**
```
第 1 章 绪论
  - 研究背景和意义
  - 研究目标和内容
  - 技术框架

第 2 章 研究区概况与数据来源
  - 自然地理概况
  - 数据来源与处理
  - 三种测算方法

第 3 章 研究方法与 methodology
  - 生物量碳储量测算方法
  - 统计分析方法
  - 技术流程

第 4 章 结果与分析
  - 碳储量估算结果
  - 方差分析结果 (3.3.1, 3.3.1.1, 3.3.1.2)
  - 多重比较结果 (3.3.2)
  - 方法比较

第 5 章 讨论
  - 固碳能力差异分析
  - 固碳潜力评估
  - 方法适用性分析

第 6 章 结论与建议
  - 主要结论
  - 林业经营建议
  - 研究局限与展望
```

---

## 引用建议

**English:**
```bibtex
@mastersthesis{jiang2026biomass,
  title={Biomaass C Stock and Fixation Potential Estimation of Main Woody Trees in Fushun-Liaoning},
  author={Jiang, Zixi},
  school={Liaoning Normal University},
  year={2026},
  address={Dalian, Liaoning, China},
  language={Chinese}
}
```

**中文:**
```
姜子西。(2026). 辽宁省抚顺县主要乔木树种（组）生物量碳储量估算及固碳潜力研究 (硕士学位论文). 辽宁师范大学，大连.
```

---

## 许可证

**English:**
This project is licensed under the MIT License. You are free to use, modify, and distribute this work for academic and non-commercial purposes. Please cite the original author when using this research.

**中文:**
本项目采用 MIT 许可证。您可以自由地使用、修改和分发本作品用于学术和非商业目的。使用本研究时请注明原作者。

---

## 联系方式

**English:**
For questions, suggestions, or collaborations, please contact:

- **Author**: Zixi Jiang (YichuanAlex)
- **Email**: jiangzixi1527435659@gmail.com
- **GitHub**: https://github.com/YichuanAlex
- **Institution**: Liaoning Normal University, Dalian, China

**中文:**
如有问题、建议或合作意向，请联系：

- **作者**: 姜子西 (YichuanAlex)
- **邮箱**: jiangzixi1527435659@gmail.com
- **GitHub**: https://github.com/YichuanAlex
- **单位**: 辽宁师范大学，中国大连

---

<div align="center">

**🌲 保护森林资源 · 应对气候变化 🌍**

**Protect Forest Resources · Combat Climate Change**

[![Carbon Neutral](https://img.shields.io/badge/Carbon-Neutral-green.svg)]()
[![Sustainable Development](https://img.shields.io/badge/SDG-13%20Climate%20Action-blue.svg)]()

**感谢使用本研究项目！**

**Thank you for using this research project!**

</div>

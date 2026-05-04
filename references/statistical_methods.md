# 统计方法选择指南

## 实验设计类型与统计方法对应表

### 1. 完全随机设计（Completely Randomized Design）

**设计特征：**
- 动物完全随机分配到各处理组
- 各组样本量可以相等或不等
- 单次测量或重复测量（时间因素）

**统计方法选择：**

| 数据类型 | 组数 | 条件 | 推荐方法 | 备选方法 |
|---------|------|------|---------|---------|
| 连续变量 | 2组 | 正态分布、方差齐 | **独立样本t检验** | Mann-Whitney U检验 |
| 连续变量 | 3组及以上 | 正态分布、方差齐 | **单因素方差分析（One-way ANOVA）** | Kruskal-Wallis H检验 |
| 连续变量 | 3组及以上 | 方差不齐 | **Welch's ANOVA** | 秩转换后ANOVA |
| 分类变量 | 2组 | 期望频数>5 | **卡方检验（Pearson χ²）** | Fisher精确检验 |
| 分类变量 | 3组及以上 | 期望频数>5 | **卡方检验** | 似然比检验 |
| 生存数据 | 2组及以上 | - | **Kaplan-Meier + Log-rank检验** | Cox比例风险模型 |

**方差分析后多重比较：**
- Tukey HSD（最严格，推荐）
- Bonferroni校正（保守）
- LSD（不推荐，Ⅰ类错误率高）
- Dunnett（与对照组比较时使用）

### 2. 随机区组设计（Randomized Block Design）

**设计特征：**
- 按某个或某几个因素配对/区组
- 区内随机分配处理
- 控制了区组因素的影响

**统计方法选择：**

| 数据类型 | 组数 | 条件 | 推荐方法 |
|---------|------|------|---------|
| 连续变量 | 2组 | 正态分布 | **配对t检验** |
| 连续变量 | 3组及以上 | 正态分布 | **两因素方差分析（Two-way ANOVA）**<br>（处理因素 + 区组因素） |
| 连续变量 | 重复测量 | 正态分布、球对称 | **重复测量方差分析（Repeated Measures ANOVA）** |
| 连续变量 | 重复测量 | 球对称不满足 | **Greenhouse-Geisser校正** 或 **混合效应模型** |

**重复测量设计注意：**
- 需要检验球对称性（Mauchly检验）
- 不满足时使用校正自由度
- 或多水平模型（Mixed Model）

### 3. 析因设计（Factorial Design）

**设计特征：**
- 两个或多个处理因素
- 所有因素的所有水平组合
- 可检验主效应和交互效应

**统计方法选择：**

| 因素数 | 测量类型 | 推荐方法 |
|--------|---------|---------|
| 2因素 | 单次测量 | **两因素方差分析（Two-way ANOVA）** |
| 2因素 | 重复测量 | **重复测量两因素方差分析** |
| 3因素及以上 | 单次测量 | **多因素方差分析（N-way ANOVA）** |
| 3因素及以上 | 重复测量 | **混合效应模型（Mixed Effects Model）** |

**交互效应解释：**
- 交互效应显著：分别分析各因素在不同水平下的简单效应
- 交互效应不显著：仅解释主效应
- 绘制交互作用图（线图）

### 4. 拉丁方设计（Latin Square Design）

**设计特征：**
- 控制两个干扰因素（如时间、操作者）
- 每个处理在每行、每列只出现一次
- 要求无交互作用

**统计方法选择：**
- **三因素方差分析（Three-way ANOVA）**
  - 因素1：处理
  - 因素2：行区组
  - 因素3：列区组

## 数据分布检验

### 正态性检验
**方法选择：**
| 样本量 | 推荐方法 | 说明 |
|--------|---------|------|
| <50 | Shapiro-Wilk检验 | 最灵敏，推荐 |
| 50-300 | Shapiro-Wilk 或 Kolmogorov-Smirnov | 均可 |
| >300 | Kolmogorov-Smirnov 或 Q-Q图 | 大样本时检验效能低 |

**判断标准：**
- P > 0.05：不能拒绝正态分布假设，可使用参数检验
- P ≤ 0.05：拒绝正态分布，使用非参数检验

### 方差齐性检验
**方法选择：**
| 组数 | 推荐方法 |
|------|---------|
| 2组 | F检验（Levene检验更稳健） |
| 3组及以上 | **Levene检验**（推荐）或 Brown-Forsythe检验 |

**判断标准：**
- P > 0.05：方差齐，可使用标准方差分析
- P ≤ 0.05：方差不齐，使用Welch's ANOVA或非参数检验

## 非参数统计方法

### 何时使用非参数方法
1. 数据明显偏离正态分布
2. 样本量小（n<10/组）
3. 有序分类数据（如评分量表）
4. 存在极端值/离群值

### 方法对应表

| 参数方法 | 非参数替代方法 | 适用场景 |
|---------|--------------|---------|
| 独立样本t检验 | **Mann-Whitney U检验** | 2组独立，连续或有序数据 |
| 配对t检验 | **Wilcoxon符号秩检验** | 2组配对，连续或有序数据 |
| One-way ANOVA | **Kruskal-Wallis H检验** | 3组及以上独立，连续或有序数据 |
| Repeated Measures ANOVA | **Friedman检验** | 3组及以上配对/重复测量 |
| Pearson相关 | **Spearman秩相关** | 两个连续/有序变量的相关性 |

## 脾虚模型常用统计方法

### 造模前后比较（自身对照）
- **连续变量**：配对t检验 或 Wilcoxon符号秩检验
- **分类变量**：McNemar检验（配对卡方）

### 多组比较（模型组 vs 各治疗组）
- **连续变量**：One-way ANOVA + Tukey事后检验
- **非正态**：Kruskal-Wallis H + Dunn事后检验
- **方差不齐**：Welch's ANOVA + Games-Howell事后检验

### 时间×处理交互（重复测量）
- **设计**：造模前、造模后、治疗后多个时间点
- **方法**：重复测量方差分析 或 混合效应模型
- **获益**：提高统计效能，减少动物用量

### 多指标综合评价
- **主成分分析（PCA）**：降维，找出主要变异方向
- **聚类分析**：将动物分组（如脾虚轻、中、重度）
- **判别分析**：建立脾虚诊断模型

## 软件实现

### R语言（推荐）
```r
# 正态性检验
shapiro.test(data$weight)

# 方差齐性检验
library(car)
leveneTest(weight ~ group, data = data)

# One-way ANOVA
model <- aov(weight ~ group, data = data)
summary(model)
TukeyHSD(model)  # 事后检验

# 非参数
kruskal.test(weight ~ group, data = data)
library(dunn.test)
dunn.test(data$weight, data$group, method = "bonferroni")

# 重复测量ANOVA
library(rstatix)
model <- anova_test(
  data = data,
  dv = weight,
  wid = id,
  within = time,
  between = group
)
get_anova_table(model)
```

### Python（推荐）
```python
import scipy.stats as stats
import pingouin as pg

# 正态性检验
stats.shapiro(data['weight'])

# 方差齐性检验
stats.levene(*[group['weight'] for name, group in data.groupby('group')])

# One-way ANOVA
pg.anova(data=data, dv='weight', between='group')

# 事后检验
pg.pairwise_tukey(data=data, dv='weight', between='group')

# 非参数
stats.kruskal(*[group['weight'] for name, group in data.groupby('group')])

# 重复测量ANOVA
pg.rm_anova(data=data, dv='weight', within='time', subject='id', between='group')
```

### SPSS（图形界面）
- **Analyze → Compare Means → One-Way ANOVA**
- **Analyze → Nonparametric Tests → Independent Samples**
- **Analyze → General Linear Model → Repeated Measures**

## 统计结果报告规范

### 必须报告的信息
1. **检验统计量**：t = ?, F = ?, χ² = ?, H = ?
2. **自由度**：df = ?
3. **P值**：P = ?（精确值，不写P<0.05）
4. **效应量**：η², Cohen's d, 等
5. **置信区间**：95% CI
6. **样本量**：n = ?

### 示例
**正确：**
"脾虚模型组体重较空白对照组显著下降（t(14) = 3.45, P = 0.004, Cohen's d = 1.73, 95% CI [15.2, 52.8] g）。"

**错误：**
"两组有显著性差异（P<0.05）。"

### 表格规范
- 表头：组别、指标、统计检验结果
- 数值：均值 ± 标准差（Mean ± SD）
- 统计标记：*P<0.05, **P<0.01, ***P<0.001
- 脚注：说明使用的统计方法和事后检验

## 常见统计错误

### 错误1：多次t检验代替ANOVA
- **错误**：3组比较，做3次t检验
- **后果**：Ⅰ类错误率膨胀（0.05→0.14）
- **正确**：使用One-way ANOVA + 事后检验

### 错误2：忽略重复测量
- **错误**：多个时间点数据当独立样本分析
- **后果**：低估标准误，夸大显著性
- **正确**：使用重复测量ANOVA或混合模型

### 错误3：数据转换不当
- **错误**：直接对百分数做ANOVA（0-100%边界）
- **正确**：arcsin平方根转换后再分析

### 错误4：忽略方差齐性
- **错误**：方差不齐仍用标准ANOVA
- **后果**：Ⅰ类错误率增加
- **正确**：Welch's ANOVA或非参数检验

### 错误5：剔除"异常值"
- **错误**：随意剔除离群值使结果显著
- **正确**：预设剔除标准，透明报告
- **注意**：必须使用ITT（意向治疗）分析

## 功效分析（Power Analysis）

### 目的
确定达到预期功效所需的样本量

### 参数
- **α（显著性水平）**：通常0.05
- **β（Ⅱ类错误）**：通常0.20，功效=1-β=0.80
- **效应量（Effect Size）**：Cohen's d
  - 小效应：d = 0.2
  - 中效应：d = 0.5
  - 大效应：d = 0.8

### R语言实现
```r
library(pwr)

# 两样本t检验功效分析
pwr.t.test(d = 0.8, power = 0.8, sig.level = 0.05, type = "two.sample")
# 结果：n = 26（每组26只）

# ANOVA功效分析
pwr.anova.test(k = 3, f = 0.4, power = 0.8, sig.level = 0.05)
# 结果：n = 21（每组21只）
```

### Python实现
```python
from statsmodels.stats.power import TTestIndPower, FTestAnovaPower

# t检验
analysis = TTestIndPower()
sample_size = analysis.solve_power(effect_size=0.8, power=0.8, alpha=0.05)
print(f"每组需要：{sample_size:.0f}只")

# ANOVA
analysis = FTestAnovaPower()
sample_size = analysis.solve_power(effect_size=0.4, power=0.8, alpha=0.05, k_groups=3)
print(f"每组需要：{sample_size:.0f}只")
```

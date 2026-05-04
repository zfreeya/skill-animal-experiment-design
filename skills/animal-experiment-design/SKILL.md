---
name: animal-experiment-design
description: 动物医学实验设计专家技能，涵盖实验设计三大原则（随机、对照、重复）、动物模型选择、样本量计算、随机分组、伦理规范、统计方法选择全流程。适用于家兔脾虚模型等中医证候动物实验设计。触发条件：用户提到动物实验、实验设计、造模、脾虚模型、样本量计算、随机分组、动物伦理、统计方法选择、实验方案制定。
---

# 动物医学实验设计技能

本技能提供动物医学实验设计的全流程指导，从实验规划、动物模型选择、样本量计算、随机分组、伦理审查到统计方法选择。

## 使用场景

本技能应在以下情况使用：
- 用户需要设计动物实验方案
- 用户提到"动物实验"、"实验设计"、"造模"等关键词
- 用户需要计算样本量或随机分组
- 用户询问动物模型选择或伦理规范
- 用户需要制定脾虚模型等中医证候动物实验方案
- 用户需要统计分析建议

## 核心工作流程

### Phase 1: 理解实验需求

首先询问或确认以下信息：
1. **研究目的**：探索性/验证性/剂量探索？
2. **物种选择**：小鼠/大鼠/家兔/其他？（脾虚模型推荐家兔）
3. **处理因素**：造模方法、干预措施、剂量设置
4. **对照组设置**：空白对照/阴性对照/阳性对照/模型对照？
5. **主要终点**：体重、生化指标、组织病理、行为学？
6. **实验周期**：预计多长？

### Phase 2: 选择实验设计类型

根据实验需求选择合适的设计类型：

| 设计类型 | 适用场景 | 脾虚模型示例 |
|---------|---------|--------------|
| 完全随机设计 | 各组条件一致，无分层因素 | 简单比较模型组vs对照组 |
| 随机区组设计 | 存在个体差异（体重、性别） | 按体重分层后随机 |
| 析因设计 | 多个处理因素（造模+治疗） | 3种造模×4种治法 |
| 拉丁方设计 | 控制时间/操作者效应 | 多批次实验 |

**推荐**：家兔脾虚模型通常使用**随机区组设计**（按体重、性别分层）。

### Phase 3: 确定样本量

使用 `scripts/sample_size_calculator.py` 计算样本量，或参考以下经验：

#### 快速估算（基于效应量）
| 效应量（Cohen's d） | 每组最少样本量（功效80%） |
|-------------------|----------------------|
| 小效应（d=0.2） | n = 193 |
| 中效应（d=0.5） | n = 64 |
| 大效应（d=0.8） | n = 26 |
| 超大效应（d=1.2） | n = 12 |

#### 脾虚模型推荐
- **两组比较**（模型vs对照）：每组12-15只（考虑20%脱落率，实际需15-18只）
- **多组比较**（3-5组）：每组10-12只（考虑脱落率）
- **最低要求**：每组不少于6只（统计检验的最低要求）

#### 使用脚本计算
```bash
# t检验样本量计算
python scripts/sample_size_calculator.py --test ttest --delta 30 --sigma 50 --attrition 0.2

# ANOVA样本量计算
python scripts/sample_size_calculator.py --test anova --k 3 --f 0.4 --attrition 0.2
```

详细方法参见 `references/sample_size_calculator.md`。

### Phase 4: 随机分组

使用 `scripts/random_grouping.py` 进行随机分组：

```bash
# 简单随机化
python scripts/random_grouping.py --animals R001-R030 --groups 模型组 对照组 治疗组 --method simple --seed 12345

# 分层随机化（按体重和性别）
python scripts/random_grouping.py --csv animals.csv --groups 模型组 对照组 --method stratified --strata weight gender --seed 12345

# 区组随机化
python scripts/random_grouping.py --animals R001-R030 --groups 模型组 对照组 --method block --block-size 6 --seed 12345
```

**推荐**：家兔实验使用**区组随机化**（block size=6-8），确保各时期各组样本量均衡。

详细方法参见 `references/experiment_design_principles.md` 中的"随机化原则"部分。

### Phase 5: 制定实验方案

完整的实验方案应包含：

1. **标题**：简明扼要，体现研究内容
2. **研究目的**：主要终点、次要终点、假设陈述
3. **动物信息**：物种、品系、性别、年龄、体重、来源
4. **分组方案**：组名、每组数量、随机化方法
5. **造模方法**：方法、剂量、周期、成功标准
6. **干预措施**：药物、剂量、给药途径、频次、周期
7. **观察指标**：
   - 主症：体重、饮食量、大便性状、精神状态
   - 生化：GAS、MTL、DAO、D-木糖等
   - 形态学：小肠绒毛、组织病理
8. **样本采集**：时间、方法、保存条件
9. **统计分析**：方法、软件、显著性水平、功效
10. **伦理审查**：批准号、3R原则、人道终点

### Phase 6: 伦理审查准备

指导用户准备伦理审查材料：
- 协助填写伦理审查申请表
- 提供动物福利措施说明
- 制定镇痛麻醉方案
- 设置人道终点和安乐死方案

详细规范参见 `references/ethics_guidelines.md`。

**重要**：提醒用户实验前必须获得伦理委员会批准！

### Phase 7: 数据管理与统计

根据实验设计类型推荐统计方法：

| 设计类型 | 统计方法 | 软件实现 |
|---------|---------|---------|
| 两组比较（独立） | 独立样本t检验 | ttest_ind( ) |
| 两组比较（配对） | 配对t检验 | ttest_rel( ) |
| 多组比较 | One-way ANOVA + Tukey | f_oneway( ) |
| 重复测量 | 重复测量ANOVA | pg.rm_anova( ) |
| 非正态数据 | Mann-Whitney U / Kruskal-Wallis | mannwhitneyu( ) |

详细方法选择参见 `references/statistical_methods.md`。

## 脾虚模型专项指导

### 推荐造模方案

| 方法 | 剂量 | 周期 | 成功率 | 推荐指数 |
|------|------|------|--------|---------|
| 利血平法 | 0.5-1.0 mg/kg，肌注 | 7-14天 | 高（80-90%） | ★★★★★ |
| 苦寒破气法 | 大黄3-5g/kg + 番泻叶2-3g/kg | 14-21天 | 中（70-80%） | ★★★★☆ |
| 复合造模法 | 利血平+大黄+限制饮食 | 14-21天 | 高（85-95%） | ★★★★★ |

**推荐**：使用**利血平法**或**复合造模法**，稳定性好，重复性强。

### 造模成功标准

**主症（需具备2项以上）：**
- 体重下降 >10%
- 大便稀溏（Bristol 5-6级）
- 饮食减少 >30%
- 精神萎靡，活动减少

**生化指标（参考）：**
- 血清胃泌素（GAS）↓ 30-50%
- 血浆胃动素（MTL）↓ 30-50%
- 二胺氧化酶（DAO）↑ 2-3倍
- D-木糖排泄率 ↓ 30-50%

详细动物模型信息参见 `references/animal_models.md`。

### 论治方案设计

**阳性对照**：四君子汤（10g/kg，人用剂量换算）
**剂量设置**：低、中、高三个剂量（1:2:4比例）
**给药途径**：灌胃（ig）
**给药体积**：10 ml/kg体重
**给药时间**：造模结束后，连续7-14天

## 脚本使用详解

### 样本量计算器（sample_size_calculator.py）

**功能：**
- t检验样本量计算
- ANOVA样本量计算
- 率比较样本量计算
- 相关性分析样本量计算
- 自动考虑脱落率

**使用示例：**
```bash
# 计算t检验样本量
python scripts/sample_size_calculator.py --test ttest --delta 30 --sigma 50 --attrition 0.2

# 计算ANOVA样本量（3组）
python scripts/sample_size_calculator.py --test anova --k 3 --f 0.4 --attrition 0.2

# 计算率比较样本量
python scripts/sample_size_calculator.py --test proportion --p1 0.6 --p2 0.8 --attrition 0.2
```

### 随机分组脚本（random_grouping.py）

**功能：**
- 简单随机化
- 分层随机化（按体重、性别等）
- 区组随机化（确保各时期均衡）
- 最小化法（平衡多个预后因素）

**使用示例：**
```bash
# 简单随机化（20只动物分3组）
python scripts/random_grouping.py --animals R001-R020 --groups 空白对照 模型组 治疗组 --method simple --seed 12345

# 区组随机化（推荐）
python scripts/random_grouping.py --animals R001-R030 --groups 模型组 对照组 --method block --block-size 6 --seed 12345

# 分层随机化（需要CSV文件）
echo "id,weight,gender" > animals.csv
echo "R001,2.3,M" >> animals.csv
echo "R002,2.1,F" >> animals.csv
python scripts/random_grouping.py --csv animals.csv --groups 模型组 对照组 --method stratified --strata weight gender --seed 12345
```

**输出：**
- 控制台打印分组结果
- 自动保存至 `random_grouping_result.csv`

## 参考文档索引

| 文档 | 内容 | 何时使用 |
|------|------|---------|
| `references/experiment_design_principles.md` | 实验设计三大原则、设计类型、标准流程 | 设计实验时 |
| `references/animal_models.md` | 物种选择、品系比较、造模方法、成功标准 | 选择动物模型时 |
| `references/ethics_guidelines.md` | 3R原则、伦理审查、福利措施、安乐死规范 | 准备伦理审查时 |
| `references/statistical_methods.md` | 统计方法选择、软件实现、功效分析 | 设计统计分析方案时 |
| `references/sample_size_calculator.md` | 样本量公式、考虑脱落率、经验法则 | 计算样本量时 |

## 输出格式规范

### 实验方案摘要（输出给用户）

```markdown
# 动物实验方案摘要

## 基本信息
- 项目名称：[项目名称]
- 物种品系：新西兰白兔，2.0-2.5kg，3-4月龄，雌雄各半
- 实验周期：[天数]天
- 总样本量：[数字]只（含20%脱落备用量）

## 分组方案
| 组别 | 数量 | 处理 |
|------|------|------|
| 空白对照组 | X只 | 正常饲养 |
| 模型组 | X只 | [造模方法] |
| 治疗组 | X只 | [造模方法] + [治疗药物] |

## 主要终点
1. [指标1]：[测量方法]、[测量时间]
2. [指标2]：[测量方法]、[测量时间]

## 统计方法
- 主要分析：[统计方法]
- 软件：[软件名称]
- 显著性水平：α=0.05（双侧）
- 预期功效：1-β=0.80

## 伦理审查
- 已提交伦理审查申请表
- 预计疼痛分级：C类（中度痛苦）
- 镇痛方案：[药物、剂量、途径]
- 人道终点：[具体标准]
```

## 注意事项

1. **伦理优先**：所有动物实验必须获得伦理委员会批准后方可执行
2. **3R原则**：替代、减少、优化，符合动物福利要求
3. **随机化**：必须使用随机化方法分配动物，避免选择性偏差
4. **盲法**：尽可能实施盲法评估，减少测量偏差
5. **预实验**：新模型或新方法建议先做预实验（pilot study）
6. **记录完整**：所有原始数据必须可追溯、可验证
7. **脱落率**：计算样本量时必须考虑20-30%脱落率
8. **统计分析**：预设统计方法，避免事后"fishing"导致Ⅰ类错误膨胀

## 验证与打包

完成SKILL.md编辑后，使用以下命令验证和打包技能：

```bash
python d:/WorkBuddy/resources/app/extensions/genie/out/extension/builtin/skill-creator/scripts/package_skill.py C:/Users/33303/.workbuddy/skills/animal-experiment-design
```

验证通过后，技能包（animal-experiment-design.zip）将生成在指定目录，可分享给其他用户使用。

#!/usr/bin/env python3
"""
动物实验样本量计算器（简化版，不依赖scipy）
支持：t检验、ANOVA、卡方检验的样本量计算
"""

import math
import argparse


def sample_size_t_test(delta, sigma, alpha=0.05, power=0.8, two_sided=True):
    """
    两样本t检验样本量计算
    """
    if two_sided:
        z_alpha = get_z_value(1 - alpha/2)
    else:
        z_alpha = get_z_value(1 - alpha)
    
    z_beta = get_z_value(power)
    
    n = 2 * (z_alpha + z_beta)**2 * sigma**2 / delta**2
    return math.ceil(n)


def get_z_value(p):
    """
    获取标准正态分布的分位数（简化版）
    使用近似公式：Z = t_inv(p, inf)
    常用值：0.95 -> 1.645, 0.975 -> 1.96, 0.995 -> 2.576
    """
    # 常用Z值近似
    z_values = {
        0.90: 1.282,
        0.95: 1.645,
        0.975: 1.96,
        0.99: 2.326,
        0.995: 2.576,
        0.80: 0.842,
        0.85: 1.036,
        0.70: 0.524,
    }
    
    # 寻找最接近的值
    closest = min(z_values.items(), key=lambda x: abs(x[0] - p))
    return closest[1]


def sample_size_anova(k, f_value, alpha=0.05, power=0.8):
    """
    ANOVA样本量计算（简化版）
    """
    z_alpha = get_z_value(1 - alpha)
    z_beta = get_z_value(power)
    
    n = 2 * (z_alpha + z_beta)**2 / (f_value**2 * k / (k - 1))
    return math.ceil(n)


def sample_size_proportion(p1, p2, alpha=0.05, power=0.8, two_sided=True):
    """
    两样本率比较样本量计算
    """
    if two_sided:
        z_alpha = get_z_value(1 - alpha/2)
    else:
        z_alpha = get_z_value(1 - alpha)
    
    z_beta = get_z_value(power)
    
    p = (p1 + p2) / 2
    q = 1 - p
    q1 = 1 - p1
    q2 = 1 - p2
    
    n = (z_alpha * math.sqrt(2 * p * q) + z_beta * math.sqrt(p1*q1 + p2*q2))**2 / (p1 - p2)**2
    return math.ceil(n)


def adjust_for_attrition(n, attrition_rate):
    """
    根据脱落率调整样本量
    """
    adjusted = n / (1 - attrition_rate)
    return math.ceil(adjusted)


def print_result(test_type, n_per_group, total_n, params):
    """打印计算结果"""
    print("\n" + "="*60)
    print(f"【{test_type}】样本量计算结果")
    print("="*60)
    print(f"每组样本量：{n_per_group} 只/头")
    print(f"总样本量：{total_n} 只/头")
    print("\n参数设置：")
    for key, value in params.items():
        print(f"  {key}: {value}")
    print("="*60 + "\n")


def main():
    parser = argparse.ArgumentParser(
        description='动物实验样本量计算器（简化版）',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例用法：

1. t检验（两组均数比较）：
   python sample_size_calculator.py --test ttest --delta 30 --sigma 50

2. ANOVA（多组均数比较）：
   python sample_size_calculator.py --test anova --k 3 --f 0.4

3. 率比较（两组率比较）：
   python sample_size_calculator.py --test proportion --p1 0.6 --p2 0.8

4. 考虑脱落率：
   python sample_size_calculator.py --test ttest --delta 30 --sigma 50 --attrition 0.2

效应量参考：
  Cohen's d: 0.2 (小), 0.5 (中), 0.8 (大)
  Cohen's f: d/2 (近似换算)
  
脾虚模型参考值：
  - 体重差异：delta=30-50g, sigma=50-80g
  - 推荐每组：12-15只（考虑20%脱落率）
        """
    )
    
    parser.add_argument('--test', type=str, required=True,
                        choices=['ttest', 'anova', 'proportion'],
                        help='检验类型')
    parser.add_argument('--delta', type=float, help='均数差值（ttest）')
    parser.add_argument('--sigma', type=float, help='标准差（ttest）')
    parser.add_argument('--k', type=int, help='组数（anova）')
    parser.add_argument('--f', type=float, help='效应量f（anova）')
    parser.add_argument('--p1', type=float, help='第一组率（proportion）')
    parser.add_argument('--p2', type=float, help='第二组率（proportion）')
    parser.add_argument('--alpha', type=float, default=0.05, help='显著性水平（默认0.05）')
    parser.add_argument('--power', type=float, default=0.8, help='统计功效（默认0.8）')
    parser.add_argument('--attrition', type=float, default=0.2, help='脱落率（默认0.2，即20%%）')
    parser.add_argument('--two-sided', action='store_true', default=True, help='双侧检验')
    
    args = parser.parse_args()
    
    if args.test == 'ttest':
        if args.delta is None or args.sigma is None:
            print("错误：t检验需要提供 --delta 和 --sigma 参数")
            return
        n = sample_size_t_test(args.delta, args.sigma, args.alpha, args.power, args.two_sided)
        params = {
            '检验类型': '两样本t检验',
            '均数差值(delta)': args.delta,
            '标准差(sigma)': args.sigma,
            '显著性水平(alpha)': args.alpha,
            '统计功效(power)': args.power
        }
        print_result('两样本t检验', n, n*2, params)
        
    elif args.test == 'anova':
        if args.k is None or args.f is None:
            print("错误：ANOVA需要提供 --k 和 --f 参数")
            return
        n = sample_size_anova(args.k, args.f, args.alpha, args.power)
        params = {
            '检验类型': '单因素ANOVA',
            '组数(k)': args.k,
            '效应量(f)': args.f,
            '显著性水平(alpha)': args.alpha,
            '统计功效(power)': args.power
        }
        print_result('单因素ANOVA', n, n*args.k, params)
        
    elif args.test == 'proportion':
        if args.p1 is None or args.p2 is None:
            print("错误：率比较需要提供 --p1 和 --p2 参数")
            return
        n = sample_size_proportion(args.p1, args.p2, args.alpha, args.power, args.two_sided)
        params = {
            '检验类型': '两样本率比较（卡方检验）',
            '第一组率(p1)': args.p1,
            '第二组率(p2)': args.p2,
            '显著性水平(alpha)': args.alpha,
            '统计功效(power)': args.power
        }
        print_result('两样本率比较', n, n*2, params)
    
    # 考虑脱落率
    if args.test in ['ttest', 'anova', 'proportion']:
        if args.test == 'anova':
            n_adjusted = adjust_for_attrition(n, args.attrition)
            print(f"【考虑脱落率 {args.attrition*100:.0f}%】")
            print(f"调整后每组样本量：{n_adjusted} 只")
            print(f"调整后总样本量：{n_adjusted * args.k} 只\n")
        else:
            n_adjusted = adjust_for_attrition(n, args.attrition)
            print(f"【考虑脱落率 {args.attrition*100:.0f}%】")
            print(f"调整后每组样本量：{n_adjusted} 只")
            print(f"调整后总样本量：{n_adjusted * 2} 只\n")


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
import random
import argparse
import csv

def simple_random(animals, groups, seed=None):
    if seed is not None:
        random.seed(seed)
    shuffled = animals.copy()
    random.shuffle(shuffled)
    result = {}
    for g in groups:
        result[g] = []
    for i, animal in enumerate(shuffled):
        g = groups[i % len(groups)]
        result[g].append(animal)
    return result

def block_random(animals, groups, block_size=6, seed=None):
    if seed is not None:
        random.seed(seed)
    result = {}
    for g in groups:
        result[g] = []
    blocks = []
    for i in range(0, len(animals), block_size):
        blocks.append(animals[i:i+block_size])
    for block in blocks:
        valid = [a for a in block if a is not None]
        random.shuffle(valid)
        for i, animal in enumerate(valid):
            g = groups[i % len(groups)]
            result[g].append(animal)
    return result

def print_result(allocation, title):
    print()
    print('=' * 60)
    print('【' + title + '】')
    print('=' * 60)
    total = 0
    for g, animals in allocation.items():
        print(g + ': ' + str(len(animals)) + ' 只')
        total += len(animals)
    print('-' * 60)
    print('总计: ' + str(total) + ' 只')
    print('=' * 60)
    print()

def save_csv(allocation, filename):
    rows = []
    for g, animals in allocation.items():
        for animal in animals:
            rows.append({'Group': g, 'Animal_ID': animal})
    with open(filename, 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=['Group', 'Animal_ID'])
        writer.writeheader()
        writer.writerows(rows)
    print('结果已保存至: ' + filename)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--animals', nargs='+', required=True)
    parser.add_argument('--groups', nargs='+', required=True)
    parser.add_argument('--method', choices=['simple', 'block'], default='simple')
    parser.add_argument('--block-size', type=int, default=6)
    parser.add_argument('--seed', type=int)
    parser.add_argument('--output', type=str)
    args = parser.parse_args()
    
    animals = args.animals
    if len(animals) == 1 and '-' in animals[0]:
        item = animals[0]
        parts = item.split('-')
        prefix = ''.join(c for c in parts[0] if not c.isdigit())
        start = int(''.join(c for c in parts[0] if c.isdigit()))
        end = int(''.join(c for c in parts[1] if c.isdigit()))
        width = len(''.join(c for c in parts[0] if c.isdigit()))
        animals = [prefix + str(i).zfill(width) for i in range(start, end+1)]
    
    if args.method == 'simple':
        allocation = simple_random(animals, args.groups, args.seed)
    else:
        allocation = block_random(animals, args.groups, args.block_size, args.seed)
    
    print_result(allocation, args.method + '随机分组结果')
    
    if args.output:
        save_csv(allocation, args.output)
    else:
        save_csv(allocation, 'random_grouping_result.csv')

if __name__ == '__main__':
    main()

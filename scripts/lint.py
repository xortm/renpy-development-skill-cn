#!/usr/bin/env python3
import os
import re
import argparse
from pathlib import Path

def check_rpy_syntax(file_path):
    """检查单个rpy文件的语法和常见错误"""
    errors = []
    warnings = []
    
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
    
    # 常见错误模式
    patterns = {
        "missing_colon": (r'^\s*(label|menu|if|elif|else|screen|init python|python|define|default)\s+.*[^:]$', "行尾缺少冒号"),
        "invalid_indent": (r'^\s{1,3}\w', "缩进应该是4个空格"),
        "hard_tab": (r'\t', "使用了制表符缩进，请改用空格"),
        "missing_quote": (r'".*[^"]$|^\s*".*[^"]\s*$', "引号不匹配"),
        "undefined_character": (r'^[A-Za-z0-9_]+\s+"[^"]+"$', "可能使用了未定义的角色"),
        "invalid_show": (r'^show\s+\w+\s+.*\.(png|jpg|jpeg)$', "show语句不需要带文件扩展名"),
        "invalid_scene": (r'^scene\s+\w+\s+.*\.(png|jpg|jpeg)$', "scene语句不需要带文件扩展名")
    }
    
    for line_num, line in enumerate(lines, 1):
        line_stripped = line.strip()
        if not line_stripped or line_stripped.startswith('#'):
            continue
            
        # 检查各种错误模式
        for err_name, (pattern, msg) in patterns.items():
            if re.search(pattern, line):
                errors.append(f"第{line_num}行：{msg} - {line_stripped}")
        
        # 检查中文标点错误
        if '，' in line_stripped and '"' in line_stripped.split('#')[0]:
            warnings.append(f"第{line_num}行：对话中使用了中文逗号，建议检查是否正确 - {line_stripped}")
        if '。' in line_stripped and '"' in line_stripped.split('#')[0]:
            warnings.append(f"第{line_num}行：对话中使用了中文句号，建议检查是否正确 - {line_stripped}")
    
    return errors, warnings

def lint_project(path):
    """检查整个项目的rpy文件"""
    total_errors = 0
    total_warnings = 0
    
    path = Path(path)
    rpy_files = list(path.rglob("*.rpy"))
    
    if not rpy_files:
        print("❌ 未找到任何 .rpy 文件")
        return
    
    print(f"🔍 正在检查 {len(rpy_files)} 个rpy文件...\n")
    
    for rpy_file in rpy_files:
        rel_path = rpy_file.relative_to(path)
        errors, warnings = check_rpy_syntax(rpy_file)
        
        if errors or warnings:
            print(f"📄 {rel_path}:")
            for err in errors:
                print(f"  ❌ {err}")
                total_errors += 1
            for warn in warnings:
                print(f"  ⚠️  {warn}")
                total_warnings += 1
            print()
    
    print(f"✅ 检查完成：发现 {total_errors} 个错误，{total_warnings} 个警告")
    if total_errors == 0:
        print("🎉 没有语法错误！")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="检查Ren'Py脚本语法错误")
    parser.add_argument("--path", default="./game", help="要检查的文件或目录路径")
    
    args = parser.parse_args()
    lint_project(args.path)

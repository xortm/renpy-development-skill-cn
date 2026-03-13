#!/usr/bin/env python3
import os
import argparse
import shutil

def create_project_structure(project_path, project_name):
    # 创建目录结构
    dirs = [
        f"{project_path}/game",
        f"{project_path}/game/images",
        f"{project_path}/game/images/bg",
        f"{project_path}/game/images/chara",
        f"{project_path}/game/images/cg",
        f"{project_path}/game/images/ui",
        f"{project_path}/game/audio",
        f"{project_path}/game/audio/bgm",
        f"{project_path}/game/audio/sfx",
        f"{project_path}/game/audio/voice",
        f"{project_path}/game/script",
        f"{project_path}/game/screens",
        f"{project_path}/game/fonts"
    ]
    
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    
    # 创建基础脚本文件
    with open(f"{project_path}/game/script.rpy", "w", encoding="utf-8") as f:
        f.write(f'''# {project_name} 主脚本
init python:
    config.name = "{project_name}"
    config.version = "1.0.0"
    config.author = ""
    config.save_name = "{project_name}"
    config.window_title = "{project_name}"

label start:
    "欢迎来到{project_name}！"
    return
''')
    
    # 创建gitignore
    with open(f"{project_path}/.gitignore", "w", encoding="utf-8") as f:
        f.write('''# Ren'Py generated files
*.rpyc
*.rpymc
*.rpyb
*.rpymb
*.bak
*.pyc
__pycache__/
saves/
cache/
tmp/
log.txt
errors.txt
traceback.txt
''')
    
    # 创建README
    with open(f"{project_path}/README.md", "w", encoding="utf-8") as f:
        f.write(f'''# {project_name}

基于 Ren'Py 引擎开发的视觉小说项目。

## 运行方法
1. 安装 Ren'Py 引擎：https://www.renpy.org/
2. 将项目文件夹放到 Ren'Py 工作目录
3. 在 Ren'Py 启动器中选择项目并运行

## 打包发布
在 Ren'Py 启动器中选择 "Build Distributions" 即可生成多平台安装包。
''')
    
    print(f"✅ Ren'Py 项目 '{project_name}' 已创建成功！")
    print(f"📁 项目路径：{os.path.abspath(project_path)}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="初始化 Ren'Py 项目")
    parser.add_argument("--name", required=True, help="项目名称")
    parser.add_argument("--path", default="./", help="项目保存路径")
    
    args = parser.parse_args()
    
    project_path = os.path.join(args.path, args.name.replace(" ", "-").lower())
    create_project_structure(project_path, args.name)

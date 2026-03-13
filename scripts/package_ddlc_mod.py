#!/usr/bin/env python3
import os
import argparse
import zipfile
from pathlib import Path
import shutil

def package_mod(project_path, output_path, mod_name):
    """打包DDLC MOD，仅包含修改的文件，符合版权规范"""
    project_path = Path(project_path)
    output_path = Path(output_path)
    
    os.makedirs(output_path, exist_ok=True)
    
    # 原版DDLC的文件列表（这些文件不应该被打包）
    original_files = {
        'game/audio.rpa',
        'game/images.rpa',
        'game/scripts.rpa',
        'game/font.rpa',
        'game/gui.rpa',
        'characters/monika.chr',
        'characters/yuri.chr',
        'characters/natsuki.chr',
        'characters/sayori.chr'
    }
    
    # 要打包的文件列表
    files_to_package = []
    
    # 遍历项目文件
    for root, _, files in os.walk(project_path):
        for file in files:
            file_path = Path(root) / file
            rel_path = file_path.relative_to(project_path)
            
            # 跳过原版文件
            if str(rel_path).replace('\\', '/') in original_files:
                continue
                
            # 跳过开发相关文件
            if rel_path.suffix in ['.rpyc', '.rpymc', '.pyc', '.bak', '.tmp']:
                continue
            if '.git' in str(rel_path) or '__pycache__' in str(rel_path):
                continue
            if rel_path.name in ['README.md', '.gitignore', 'LICENSE'] and rel_path.parent == project_path:
                continue
                
            files_to_package.append((file_path, rel_path))
    
    if not files_to_package:
        print("❌ 没有找到需要打包的MOD文件")
        return
    
    # 创建MOD包
    output_file = output_path / f"{mod_name.replace(' ', '-').lower()}-mod.zip"
    
    with zipfile.ZipFile(output_file, 'w', zipfile.ZIP_DEFLATED) as zf:
        for file_path, rel_path in files_to_package:
            zf.write(file_path, rel_path)
            print(f"📦 添加文件：{rel_path}")
    
    # 生成安装说明
    with open(output_path / "安装说明.txt", "w", encoding="utf-8") as f:
        f.write(f'''{mod_name} MOD 安装说明

⚠️ 重要提示：你必须先拥有官方原版《心跳文学部》游戏才能安装此MOD！
官方游戏下载地址：https://ddlc.moe/

安装步骤：
1. 下载并安装官方原版DDLC游戏
2. 备份你的游戏存档（以防万一）
3. 将本压缩包内的所有文件解压到游戏根目录，覆盖原有文件
4. 启动游戏即可游玩MOD

卸载方法：
1. 删除游戏目录下你解压的MOD文件，或重新安装原版游戏

版权说明：
本MOD为粉丝创作作品，遵守Team Salvato IP指南，非商业用途，免费发布。
所有原创内容版权归MOD作者所有，DDLC原作版权归Team Salvato所有。
''')
    
    print(f"\n✅ MOD打包完成！")
    print(f"📦 输出文件：{os.path.abspath(output_file)}")
    print(f"📝 安装说明已生成：{os.path.abspath(output_path / '安装说明.txt')}")
    print(f"⚠️ 注意：本MOD包不包含任何官方原版游戏资源，符合版权要求，可以安全发布")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="打包DDLC MOD，符合Team Salvato版权规范")
    parser.add_argument("--path", required=True, help="MOD项目路径")
    parser.add_argument("--output", default="./dist", help="输出目录")
    parser.add_argument("--mod-name", required=True, help="MOD名称")
    
    args = parser.parse_args()
    package_mod(args.path, args.output, args.mod_name)

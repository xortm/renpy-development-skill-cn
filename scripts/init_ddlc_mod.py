#!/usr/bin/env python3
import os
import argparse

def create_ddlc_mod_structure(mod_path, mod_name, author):
    # 创建目录结构
    dirs = [
        f"{mod_path}/game",
        f"{mod_path}/game/mod_assets",
        f"{mod_path}/game/mod_assets/images",
        f"{mod_path}/game/mod_assets/audio",
        f"{mod_path}/game/mod_script"
    ]
    
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    
    # 创建MOD主文件
    with open(f"{mod_path}/game/mod_main.rpy", "w", encoding="utf-8") as f:
        f.write(f'''# {mod_name} MOD 主文件
# 作者：{author}
# 版本：1.0.0

init 999 python:
    # MOD 配置
    mod_info = {{
        "name": "{mod_name}",
        "author": "{author}",
        "version": "1.0.0",
        "description": ""
    }}
    
    # 注入MOD菜单
    if not hasattr(persistent, "mod_list"):
        persistent.mod_list = []
    persistent.mod_list.append(mod_info)

label mod_{mod_name.lower().replace(" ", "_")}_start:
    "欢迎游玩 {mod_name} MOD！"
    # 在这里编写你的MOD剧情
    return
''')
    
    # 创建版权说明文件
    with open(f"{mod_path}/README.md", "w", encoding="utf-8") as f:
        f.write(f'''# {mod_name}

DDLC 同人MOD，作者：{author}

## 安装方法
1. 你需要拥有官方原版《心跳文学部》游戏
2. 将本MOD的 `game` 文件夹复制到官方游戏根目录，覆盖原有文件
3. 启动游戏即可游玩

## 版权说明
本MOD仅为粉丝创作，遵守Team Salvato IP指南：
- 非商业用途，免费发布
- 不包含官方原版游戏资源
- 所有原创内容版权归MOD作者所有

官方游戏下载：https://ddlc.moe/
Team Salvato IP指南：http://teamsalvato.com/ip-guidelines/
''')
    
    print(f"✅ DDLC MOD 项目 '{mod_name}' 已创建成功！")
    print(f"📁 项目路径：{os.path.abspath(mod_path)}")
    print(f"⚠️ 注意：开发完成后请仅发布修改的文件，不要包含官方原版游戏资源")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="初始化 DDLC MOD 开发项目")
    parser.add_argument("--mod-name", required=True, help="MOD名称")
    parser.add_argument("--author", required=True, help="作者名称")
    parser.add_argument("--path", default="./", help="项目保存路径")
    
    args = parser.parse_args()
    
    mod_path = os.path.join(args.path, args.mod_name.replace(" ", "-").lower())
    create_ddlc_mod_structure(mod_path, args.mod_name, args.author)

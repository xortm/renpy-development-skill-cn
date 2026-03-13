#!/usr/bin/env python3
import argparse
import json
import os
from pathlib import Path

def generate_script(prompt, characters, scene_count=5, output_file=None):
    """生成Ren'Py格式的剧情脚本"""
    
    # 基础脚本模板
    script = f'''# AI生成的剧情脚本
# 生成提示：{prompt}

# 角色定义
'''
    
    # 添加角色定义
    for char_name, char_config in characters.items():
        color = char_config.get('color', '#ffffff')
        script += f'define {char_name.lower()} = Character("{char_name}", color="{color}")\n'
    
    script += '''
# 剧情开始
label start:
    scene bg black with fade
'''
    
    # 生成示例剧情
    scenes = [
        {
            "bg": "classroom",
            "dialogues": [
                (characters[list(characters.keys())[0]], "大家好，欢迎来到我们的故事！"),
                (characters[list(characters.keys())[1]], "今天会发生什么有趣的事情呢？")
            ]
        },
        {
            "bg": "park",
            "dialogues": [
                (characters[list(characters.keys())[0]], "天气真好啊，适合出来散步。"),
                (characters[list(characters.keys())[1]], "是啊，我很久没有这么放松了。")
            ]
        }
    ]
    
    for i, scene in enumerate(scenes):
        script += f'''
    # 场景 {i+1}
    scene bg {scene['bg']} with dissolve
'''
        for char, dialogue in scene['dialogues']:
            script += f"    {char['name'].lower()} \"{dialogue}\"\n"
    
    script += '''
    "故事未完待续..."
    return
'''
    
    if output_file:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(script)
        print(f"✅ 脚本已生成：{os.path.abspath(output_file)}")
    else:
        print(script)
    
    print("\n💡 提示：这是基础生成的脚本，你可以根据需求继续扩展剧情内容")
    print("   更多AI生成功能可以对接你常用的大模型API实现")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="AI辅助生成Ren'Py剧情脚本")
    parser.add_argument("--prompt", required=True, help="剧情描述提示词")
    parser.add_argument("--characters", required=True, help='角色配置，JSON格式：[{"name":"角色名","color":"#ff99cc"},...]')
    parser.add_argument("--scenes", type=int, default=5, help="生成场景数量")
    parser.add_argument("--output", help="输出脚本文件路径")
    
    args = parser.parse_args()
    
    try:
        characters = json.loads(args.characters)
        char_dict = {c['name']: c for c in characters}
        generate_script(args.prompt, char_dict, args.scenes, args.output)
    except json.JSONDecodeError:
        print("❌ 角色配置JSON格式错误")
        print('示例格式：--characters \'[{"name":"艾丽","color":"#ff99cc"},{"name":"小明","color":"#99ccff"}]\'')

# Ren'Py 常用 API 速查表

## 基础语法
### 对话
```renpy
# 普通对话
"角色名" "对话内容"

# 不带角色名的旁白
"旁白内容"

# 带颜色的角色名
define e = Character("艾丽", color="#ff99cc")
e "你好呀！"
```

### 场景切换
```renpy
# 显示背景
scene bg classroom with fade

# 显示角色立绘
show eileen happy at left with dissolve

# 隐藏角色
hide eileen with dissolve
```

### 分支选择
```renpy
menu:
    "选项1":
        "你选择了选项1"
    "选项2":
        "你选择了选项2"
```

### 变量与逻辑
```renpy
# 定义变量
default affection = 0

# 条件判断
if affection >= 100:
    "好感度达标！"
elif affection >= 50:
    "好感度一般"
else:
    "好感度不足"
```

---

## 常用函数
### 界面相关
| 函数 | 功能 |
| --- | --- |
| `show screen 屏幕名()` | 显示自定义屏幕 |
| `hide screen 屏幕名()` | 隐藏自定义屏幕 |
| `renpy.notify("提示内容")` | 显示顶部通知 |
| `renpy.quit()` | 退出游戏 |

### 存档相关
| 函数 | 功能 |
| --- | --- |
| `renpy.save("存档名")` | 手动存档 |
| `renpy.load("存档名")` | 手动读档 |
| `renpy.load_save(slot)` | 加载指定槽位存档 |

### 系统相关
| 函数 | 功能 |
| --- | --- |
| `renpy.get_screen("屏幕名")` | 检查屏幕是否显示 |
| `renpy.restart_interaction()` | 刷新交互 |
| `renpy.timeout(秒数)` | 设置超时自动跳转 |

---

## 常用配置
```python
init python:
    # 游戏基本信息
    config.name = "游戏名称"
    config.version = "1.0.0"
    config.window_title = "窗口标题"
    config.author = "作者名"
    
    # 分辨率设置
    config.screen_width = 1920
    config.screen_height = 1080
    
    # 文本速度
    config.default_text_cps = 30
    
    # 跳过设置
    config.allow_skipping = True
    config.skip_unseen = False
    
    # 存档设置
    config.save_directory = "游戏存档目录名"
```

---

## 屏幕语法示例
```renpy
screen custom_menu():
    frame:
        xalign 0.5
        yalign 0.5
        vbox:
            text "自定义菜单"
            textbutton "返回" action Return()
```

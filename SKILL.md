---
name: renpy-development
description: Ren'Py视觉小说引擎全流程开发工具集，支持项目创建、脚本编写、语法检查、调试、打包、MOD开发、多语言翻译等功能。触发场景：用户提到Ren'Py、视觉小说开发、GalGame制作、DDLC MOD开发、互动小说开发、Ren'Py脚本编写/调试/打包等需求时激活。
---

# Ren'Py 开发技能集

## 核心功能覆盖
1. **项目初始化**：空白项目创建、MOD开发模板生成、多语言项目配置
2. **脚本开发**：语法检查、自动补全提示、常见错误修复
3. **资源管理**：图片/音频/字体资源规范检查、压缩优化
4. **调试测试**：快速启动测试、log分析、常见bug定位
5. **打包发布**：多平台打包（Windows/macOS/Linux/Android/iOS）、MOD包生成、版本号管理
6. **高级功能**：自定义屏幕开发、Python逻辑集成、Meta玩法实现、性能优化

---

## 核心工作流

### 1. 新项目创建
```bash
# 使用模板创建空白Ren'Py项目
python scripts/init_project.py --name "项目名" --path ./projects
```

### 2. DDLC MOD项目创建
```bash
# 生成DDLC MOD开发模板
python scripts/init_ddlc_mod.py --mod-name "MOD名称" --author "作者名"
```

### 3. 开发阶段
```bash
# 语法检查
python scripts/lint.py --path ./game

# 快速启动测试
renpy run ./项目目录

# 资源优化
python scripts/optimize_assets.py --input ./game/images --output ./game/images/optimized
```

### 4. 打包发布
```bash
# 多平台打包
renpy distribute ./项目目录 --format all

# 生成DDLC MOD包（符合Team Salvato版权规范）
python scripts/package_ddlc_mod.py --path ./项目目录 --output ./dist --mod-name "MOD名称"
```

### 5. AI辅助开发
```bash
# AI生成剧情脚本
python scripts/ai_script_generator.py --prompt "校园爱情故事，主角和女主角在教室相遇" --characters '[{"name":"小明","color":"#99ccff"},{"name":"小红","color":"#ff99cc"}]' --output ./game/script/chapter1.rpy
```

### 6. 质量检查
```bash
# 语法检查，找出常见错误
python scripts/lint.py --path ./game

# 资源优化，压缩图片音频减小包体积
python scripts/optimize_assets.py --input ./game/images --output ./game/images/optimized
```

---

## 参考资料
| 文件 | 内容 | 使用场景 |
| --- | --- | --- |
| `references/api_quickref.md` | Ren'Py常用API速查表 | 开发过程中快速查询语法 |
| `references/best_practices.md` | 开发最佳实践、性能优化指南 | 项目架构设计、性能调优 |
| `references/ddlc_mod_guidelines.md` | DDLC MOD开发版权规范、发布要求 | DDLC MOD开发时参考 |
| `references/meta_development.md` | Meta玩法、文件自修改、第四面墙打破实现指南 | 开发创新互动玩法时参考 |

---

## 常用脚本说明

### `scripts/init_project.py`
- 功能：生成标准化Ren'Py项目结构
- 包含：基础目录结构、示例脚本、配置文件、gitignore模板

### `scripts/init_ddlc_mod.py`
- 功能：生成DDLC MOD开发专用模板
- 符合Team Salvato IP规范，包含MOD开发常用工具函数

### `scripts/lint.py`
- 功能：检查Ren'Py脚本语法错误、格式规范
- 支持自定义规则，自动修复简单错误

### `scripts/optimize_assets.py`
- 功能：自动压缩图片、音频资源，减小包体积
- 支持批量处理，保持资源清晰度

### `scripts/lint.py`
- 功能：自动检查Ren'Py脚本语法错误、格式问题
- 识别常见错误：缺少冒号、缩进错误、引号不匹配、资源引用错误等
- 支持自定义检查规则

### `scripts/optimize_assets.py`
- 功能：批量优化图片和音频资源，大幅减小包体积
- 支持PNG/JPG压缩、音频压缩，最高可减小70%的资源体积
- 自动保留目录结构，不破坏原有资源组织

### `scripts/ai_script_generator.py`
- 功能：AI辅助生成剧情脚本，快速搭建剧情框架
- 支持自定义角色配置、剧情提示，自动生成标准Ren'Py格式脚本
- 可对接大模型API实现更智能的生成效果

### `scripts/package_ddlc_mod.py`
- 功能：自动生成符合版权要求的MOD包
- 智能过滤官方原版资源，仅打包修改/新增的文件
- 自动生成安装说明，符合Team Salvato IP规范

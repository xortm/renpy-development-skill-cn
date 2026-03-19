# Ren'Py 官方中文API参考文档

> 来源：[https://doc.renpy.cn/zh-CN/](https://doc.renpy.cn/zh-CN/)
> 版本：最新官方版
> 更新时间：2026-03-19

---

## 📚 文档结构

### 1. 入门指南
| 模块 | 内容 |
| --- | --- |
| [快速入门](https://doc.renpy.cn/zh-CN/quickstart.html) | 启动器使用、简单游戏开发流程、角色/图像/转场/音乐基本用法 |
| [GUI定制化指导](https://doc.renpy.cn/zh-CN/gui.html) | 简单/中级/高级GUI定制，尺寸颜色、字体、按钮、菜单、样式系统 |
| [Options.rpy配置](https://doc.renpy.cn/zh-CN/gui.html#options-rpy) | 项目基础配置文件说明 |

### 2. Ren'Py 核心语言
| 模块 | 内容 |
| --- | --- |
| [编程语言基础](https://doc.renpy.cn/zh-CN/language_basics.html) | Ren'Py语法基础 |
| [标签和主控流程](https://doc.renpy.cn/zh-CN/label.html) | label、jump、call等流程控制 |
| [对话和旁白](https://doc.renpy.cn/zh-CN/dialogue.html) | 角色对话、旁白文本实现 |
| [显示图像](https://doc.renpy.cn/zh-CN/displaying_images.html) | 图像显示、位置、变换、动画 |
| [游戏内菜单](https://doc.renpy.cn/zh-CN/menus.html) | 选项菜单、分支选择实现 |
| [Python语句](https://doc.renpy.cn/zh-CN/python.html) | Python代码集成方法 |
| [条件语句](https://doc.renpy.cn/zh-CN/conditional.html) | if/else分支逻辑 |
| [音频系统](https://doc.renpy.cn/zh-CN/audio.html) | 音乐、音效、语音播放控制 |
| [音频滤波器](https://doc.renpy.cn/zh-CN/audio_filters.html) | 音效处理、滤镜效果 |
| [影片播放](https://doc.renpy.cn/zh-CN/movie.html) | 视频文件集成播放 |
| [语音系统](https://doc.renpy.cn/zh-CN/voice.html) | 角色语音匹配和管理 |

### 3. GUI & 界面开发
| 模块 | 内容 |
| --- | --- |
| [样式系统](https://doc.renpy.cn/zh-CN/style.html) | 样式定义、继承、优先级 |
| [样式特性](https://doc.renpy.cn/zh-CN/style_properties.html) | 所有样式属性说明 |
| [界面语言](https://doc.renpy.cn/zh-CN/screens.html) | Screen语言语法、组件使用 |
| [界面行为和值](https://doc.renpy.cn/zh-CN/screen_actions.html) | 按钮动作、数据绑定 |
| [特殊界面名称](https://doc.renpy.cn/zh-CN/screen_special.html) | 内置界面（主菜单、存档页等）说明 |
| [配置项变量](https://doc.renpy.cn/zh-CN/config.html) | 全局配置变量列表 |
| [环境设定配置](https://doc.renpy.cn/zh-CN/preferences.html) | 用户偏好设置管理 |
| [定制鼠标光标](https://doc.renpy.cn/zh-CN/mouse.html) | 自定义光标样式 |
| [文本着色器](https://doc.renpy.cn/zh-CN/textshaders.html) | 文本特效实现 |

### 4. 工具 & 调试
| 模块 | 内容 |
| --- | --- |
| [启动器使用](https://doc.renpy.cn/zh-CN/launcher.html) | 启动器功能说明 |
| [开发者工具](https://doc.renpy.cn/zh-CN/developer_tools.html) | 调试工具、控制台、变量查看 |
| [交互式编导器](https://doc.renpy.cn/zh-CN/director.html) | 可视化编排工具使用 |
| [自动化测试](https://doc.renpy.cn/zh-CN/testcases.html) | 测试用例编写、自动测试 |

### 5. 高级功能
| 模块 | 内容 |
| --- | --- |
| [NVL模式](https://doc.renpy.cn/zh-CN/nvl_mode.html) | 小说式文本显示模式 |
| [气泡式台词](https://doc.renpy.cn/zh-CN/bubble.html) | 对话气泡效果 |
| [文本输入](https://doc.renpy.cn/zh-CN/input.html) | 用户文本输入功能 |
| [头像显示](https://doc.renpy.cn/zh-CN/side_image.html) | 对话侧头像实现 |
| [画廊/音乐室/场景回放](https://doc.renpy.cn/zh-CN/rooms.html) | 解锁内容系统实现 |
| [拖放组件](https://doc.renpy.cn/zh-CN/drag_drop.html) | 可拖动界面元素 |
| [精灵系统](https://doc.renpy.cn/zh-CN/sprites.html) | 动画精灵、碰撞检测 |
| [定制按键映射](https://doc.renpy.cn/zh-CN/keymap.html) | 自定义快捷键 |
| [成就系统](https://doc.renpy.cn/zh-CN/achievement.html) | 成就解锁、Steamworks集成 |
| [对话历史](https://doc.renpy.cn/zh-CN/history.html) | 历史对话查看功能 |
| [多角色对话](https://doc.renpy.cn/zh-CN/multiple.html) | 多人对话实现 |
| [启动界面和加载](https://doc.renpy.cn/zh-CN/splashscreen_presplash.html) | 启动页、加载动画 |
| [游戏生命周期](https://doc.renpy.cn/zh-CN/lifecycle.html) | 游戏启动、运行、退出流程 |

### 6. Python 扩展开发
| 模块 | 内容 |
| --- | --- |
| [等效语句](https://doc.renpy.cn/zh-CN/statement_equivalents.html) | Ren'Py语句对应的Python实现 |
| [存档/读档/回滚](https://doc.renpy.cn/zh-CN/save_load_rollback.html) | 存档系统原理和自定义 |
| [持久化数据](https://doc.renpy.cn/zh-CN/persistent.html) | 跨存档数据存储 |
| [高级GUI开发](https://doc.renpy.cn/zh-CN/gui_advanced.html) | 复杂界面实现 |
| [界面与Python](https://doc.renpy.cn/zh-CN/screen_python.html) | 在Python中操作界面 |
| [自定义可视组件](https://doc.renpy.cn/zh-CN/cdd.html) | Creator Defined Displayable开发 |
| [自定义语句](https://doc.renpy.cn/zh-CN/cds.html) | Creator Defined Statement开发 |
| [自定义文本标签](https://doc.renpy.cn/zh-CN/custom_text_tags.html) | 文本标签扩展 |
| [角色回调函数](https://doc.renpy.cn/zh-CN/character_callbacks.html) | 对话事件回调 |
| [文件读写](https://doc.renpy.cn/zh-CN/file_python.html) | 本地文件操作 |
| [Color类](https://doc.renpy.cn/zh-CN/color_class.html) | 颜色处理工具 |
| [Matrix矩阵](https://doc.renpy.cn/zh-CN/matrix.html) | 变换矩阵操作 |
| [HTTP请求](https://doc.renpy.cn/zh-CN/fetch.html) | 网络请求功能 |
| [截图功能](https://doc.renpy.cn/zh-CN/screenshot.html) | 游戏截图实现 |

### 7. 索引查询
| 索引类型 | 链接 |
| --- | --- |
| 样式特性索引 | [std-style-property-index.html](https://doc.renpy.cn/zh-CN/std-style-property-index.html) |
| 变换特性索引 | [std-transform-property-index.html](https://doc.renpy.cn/zh-CN/std-transform-property-index.html) |
| 变量和定义索引 | [std-var-index.html](https://doc.renpy.cn/zh-CN/std-var-index.html) |
| 函数和类索引 | [py-function-class-index.html](https://doc.renpy.cn/zh-CN/py-function-class-index.html) |
| 保留名称索引 | [reserved.html](https://doc.renpy.cn/zh-CN/reserved.html) |
| 着色器索引 | [shader_parts.html](https://doc.renpy.cn/zh-CN/shader_parts.html) |
| 总索引 | [genindex.html](https://doc.renpy.cn/zh-CN/genindex.html) |

---

## 📌 常用脚本样例
- 基础游戏样例：["The Question"游戏脚本](https://doc.renpy.cn/zh-CN/thequestion.html)
- NVL模式样例：[NVL版"The Question"脚本](https://doc.renpy.cn/zh-CN/thequestion_nvl.html)
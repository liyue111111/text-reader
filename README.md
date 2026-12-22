# text-reader 文本阅读器 Skill

一个标准 Agent Skill，用于读取本地 txt 文本文件，支持读取内容、统计字数、归纳要点和提取信息。

## 目录结构

```
text-reader/
├── SKILL.md            # 技能定义（触发条件、能力、流程）
├── reader.py           # 阅读器工具：read_text、count_words
├── agent.py            # 智能体：接收指令，对照 Skill 调用阅读器
├── test.txt            # 示例测试文本
└── README.md
```

## 功能

- 读取 UTF-8 编码的 txt 文件
- 统计字符数量
- 归纳文本要点、提取关键词和条目

## 运行方式

- 直接调用阅读器：`python reader.py`（需当前目录有 `test.txt`）
- 运行智能体：`python agent.py`，按提示输入指令（如“读文件”“统计字数”）

## 在线链接

- 仓库主页：https://github.com/liyue111111/text-reader
- Skill（SKILL.md）：https://github.com/liyue111111/text-reader/blob/main/SKILL.md
- 智能体（agent.py）：https://github.com/liyue111111/text-reader/blob/main/agent.py
- 文本阅读器（reader.py）：https://github.com/liyue111111/text-reader/blob/main/reader.py
- 示例文本（test.txt）：https://github.com/liyue111111/text-reader/blob/main/test.txt

## 说明

- 仅支持 UTF-8 编码的纯文本文件。
- SKILL.md 头部的 `name` 与文件夹名一致，`display_name` 为中文显示名。

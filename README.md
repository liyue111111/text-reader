# text-reader 文本阅读器 Skill

一个标准 Agent Skill，用于读取本地 txt 文本文件，支持读取内容、统计字数、归纳要点和提取信息。

## 目录结构

```
text-reader/
├── SKILL.md            # 技能定义（触发条件、能力、流程）
├── scripts/
│   └── reader.py       # 工具脚本：read_text、count_words
└── README.md
```

## 功能

- 读取 UTF-8 编码的 txt 文件
- 统计字符数量
- 归纳文本要点、提取关键词和条目

## 运行测试

在 `scripts` 目录旁准备一个 `test.txt`，执行：

```bash
python scripts/reader.py
```

## 说明

- 仅支持 UTF-8 编码的纯文本文件。
- SKILL.md 头部的 `name` 与文件夹名一致，`display_name` 为中文显示名。

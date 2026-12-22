# -*- coding: utf-8 -*-
# 智能体主程序：对照 Skill 规则，调用文本阅读器完成任务

import sys
from reader import read_text, count_words

# Windows 终端中文编码处理，避免输入输出乱码
if hasattr(sys.stdin, "reconfigure"):
    sys.stdin.reconfigure(encoding="utf-8")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")


def agent_run(user_command: str, file_name: str):
    # 匹配 SKILL.md 里定义的触发关键词
    keywords = ["读文件", "读取文本", "统计字数", "看文档"]
    if any(k in user_command for k in keywords):
        content = read_text(file_name)
        if "错误" in content:
            return content
        total = count_words(content)
        return "==== 文件内容 ====\n" + content + "\n\n==== 统计结果 ====\n字符总数：" + str(total)
    else:
        return "【智能体提示】该指令不在文本阅读技能范围内，我只能读取 txt 文件、统计字数。"


if __name__ == "__main__":
    print("==== 文本阅读智能体启动 ====")
    cmd = input("请输入你的指令：")
    result = agent_run(cmd, "test.txt")
    print(result)

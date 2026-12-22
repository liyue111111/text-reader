# -*- coding: utf-8 -*-
# 文本阅读器工具：读取 txt 文件、统计字符数

def read_text(file_path: str):
    """读取 txt 文件，返回全部文本内容；文件不存在时返回错误提示"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        return "错误：找不到该文件"


def count_words(text: str):
    """统计字符数量（不含换行符）"""
    return len(text.replace("\n", ""))


if __name__ == "__main__":
    content = read_text("test.txt")
    print(content)
    print("字符总数：", count_words(content))

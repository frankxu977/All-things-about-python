#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
转义字符测试 - 简单版本
专门测试各种转义字符的效果
"""

print("转义字符测试")
print("=" * 30)

# 测试换行符 \n
print("第一行\n第二行\n第三行")

# 测试制表符 \t
print("姓名\t年龄\t城市")
print("张三\t25\t北京")
print("李四\t30\t上海")

# 测试退格符 \b
print("Hello\bWorld")  # 应该显示 "HellWorld"

# 测试回车符 \r
print("旧内容\r新内容")

# 测试纵向制表符 \v
print("第一列\v第二列\v第三列")

# 测试引号转义
print("他说：\"你好！\"")
print('I\'m a student')

# 测试反斜杠转义
print("这是一个\\反斜杠")

print("\n测试完成！")

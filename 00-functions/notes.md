# Week 0 — Functions, Variables

## 题目列表

[Indoor Voice](https://cs50.harvard.edu/python/psets/0/indoor/) [My Answer](indoor.py) ✅

[Playback Speed](https://cs50.harvard.edu/python/psets/0/playback/) [My Answer](playback.py) ✅

[Making Faces](https://cs50.harvard.edu/python/psets/0/faces/) [My Answer](faces.py) ✅

[Einstein](https://cs50.harvard.edu/python/psets/0/einstein/) [My Answer](einstein.py) ✅

[Tip Calculator](https://cs50.harvard.edu/python/psets/0/tip/) [My Answer](tip.py) ✅

## 笔记

- `input()` 返回的永远是 str，算数前先转 `int()` / `float()`。字符串乘数字是重复拼接，不是乘法。
- 字符串方法（官方教程未系统讲）：`lower()` 转小写，`replace(old, new)` 全部替换，`removeprefix(x)` 去掉开头，`removesuffix(x)` 去掉结尾。字符串不可变，这些都返回新字符串，原字符串不变。
- f-string 格式：`f"{变量:.2f}"` 保留两位小数，冒号后是格式说明。
- Python 没有 main 入口，文件逐行执行。`if __name__ == "__main__":` 表示直接运行才调 main，被 import 当库用时不跑。
- 数字可用下划线分隔：`300_000_000`。

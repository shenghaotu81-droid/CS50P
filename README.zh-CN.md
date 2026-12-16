# CS50P

[英文版](README.md) | [中文版](README.zh-CN.md)

个人 CS50P 习题解答与笔记——哈佛《Python 编程导论》。

课程：[CS50's Introduction to Programming with Python](https://cs50.harvard.edu/python/)

## 学习进度

| 周 | 主题 | 状态 |
| -- | ---- | ---- |
| 0 | 函数与变量 | ⬜ |
| 1 | 条件语句 | ⬜ |
| 2 | 循环 | ⬜ |
| 3 | 异常处理 | ⬜ |
| 4 | 库 | ⬜ |
| 5 | 单元测试 | ⬜ |
| 6 | 文件读写 | ⬜ |
| 7 | 正则表达式 | ⬜ |
| 8 | 面向对象编程 | ⬜ |
| 9 | 其他 | ⬜ |
| — | 期末项目 | ⬜ |

## 仓库结构

- `00-functions/` – `09-et-cetera/`：每周的习题解答
- `final-project/`：期末项目
- 每个周文件夹里有一份 `notes.md`，记录学习心得。

## 环境与判题

首次安装（check50 装在仓库自己的虚拟环境里，不污染系统 Python）：

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

每次做题前激活环境，再到题目目录判题：

```sh
source .venv/bin/activate
cd 00-functions
check50 cs50/problems/2022/python/indoor
```

每道题的 check50 命令写在题目页面上（最后一部分是题名），一题一判，在代码所在目录运行。

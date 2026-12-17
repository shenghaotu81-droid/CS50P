# Learning Python by the Official Tutorial

Notes and examples from working through the official Python tutorial, written from the perspective of someone coming from C++.

## Structure

- `01-fundamentals/` — Chapters 1–5: syntax, control flow, data structures
- `02-advanced/` — Chapters 6–9: modules, input/output, exceptions, classes
- `03-standard-library/` — Chapters 10–16: standard library tour and reference

## How to learn Python with a C++ background

The biggest shift is the object model. In C++, a variable is a box holding a value. In Python, a name is a binding attached to an object: assignment rebinds the name, and only mutating the object is visible through other bindings.

With that model in place, most of Python reads as familiar containers and algorithms with less ceremony: no types to declare, no headers to include, `import` instead, and comprehensions instead of explicit loops.

Work through the fundamentals carefully, skim the advanced part for entry points, and treat the standard library as a dictionary to look up when needed.

## 跟官方教程学 Python

跟着 Python 官方教程学习的笔记与示例，从学过 C++ 的视角写。

## 结构

- `01-fundamentals/` — 第 1–5 章：语法、控制流、数据结构
- `02-advanced/` — 第 6–9 章：模块、输入输出、异常、类
- `03-standard-library/` — 第 10–16 章：标准库巡礼与参考

## 学过 C++ 的人怎么学 Python

最大的转变是对象模型。C++ 里变量是装值的盒子；Python 里名字是贴在对象上的绑定：赋值是换绑定，只有改对象本身，别名才看得到。

这个模型想通之后，Python 大部分就是熟悉的容器和算法，只是仪式少了：不用声明类型，不用 include 头文件，改用 import；显式循环很多时候换成推导式。

基础部分认真过，进阶部分扫一遍知道入口在哪，标准库当字典，用到再查。

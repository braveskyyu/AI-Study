<p align="right"><b>中文</b> | <a href="README.md">English</a></p>

# 00-01 Python：10 分钟够用的语法

[⬆ 返回首页](../../README_CN.md) | [00. Getting Started](../README_CN.md)

**目标**：看懂本项目所有 `main.py`。不追求全面，只讲用得到的。

## 文件说明

| 文件 | 作用 |
|---|---|
| [main.py](main.py) | 10 个小段落，每段一个知识点，直接读代码和注释即可 |

## 和 Java 的对照

| 想做的事 | Java | Python |
|---|---|---|
| 定义变量 | `int age = 30;` | `age = 30`（不写类型、不写分号） |
| 代码块 | `{ ... }` | **缩进**（4 个空格），缩进错了就是语法错误 |
| 动态数组 | `List<Integer> a = new ArrayList<>();` | `a = [1, 2, 3]`（list） |
| 键值对 | `Map<String, Object> m = new HashMap<>();` | `m = {"name": "Bob", "age": 25}`（dict） |
| 循环 | `for (int s : scores)` | `for s in scores:` |
| 字符串拼接 | `"Hi " + name` / `String.format` | `f"Hi {name}"`（f-string） |
| 空值 | `null` | `None` |
| 布尔 | `true` / `false` | `True` / `False` |
| 导入 | `import java.util.*;` | `import json` / `from pathlib import Path` |
| 构造函数 | `public Account(String owner)` | `def __init__(self, owner):` |
| `this` | `this.owner` | `self.owner` |

## 最常用的 3 个写法

```python
# 1. 列表推导式：从一个 list 生成另一个 list（Java 的 stream().filter().map()）
passed = [s for s in scores if s >= 75]

# 2. list 里装 dict：最常见的数据形状。调用大模型时的 messages 就是这样
messages = [{"role": "user", "content": "你好"}]

# 3. 函数的默认参数和关键字参数：库函数大多这样调用
model = LogisticRegression(class_weight="balanced")
```

## 运行步骤

```powershell
docker compose exec lab python "00. Getting Started/01-python/main.py"
```

## 运行结果

```
1. 变量: Alice 30 1234.5 True <class 'float'>
2. f-string: Alice 今年 30 岁，余额 1234.50，余额的两倍 2469.0
3. list: [88, 92, 75, 60] 长度 4 第一个 88 最后一个 60 前两个 [88, 92]
4. dict: Bob 没有 email ['name', 'age', 'skills', 'city']
5. for/if: 88 -> B
5. for/if: 92 -> A
5. for/if: 75 -> B
5. for/if: 60 -> C
6. 列表推导式: [88, 92, 75] [176, 184, 150, 120]
7. 函数: Carol: 通过 | Dave: 未通过
8. system     你是助手
8. user       你好
8. assistant  你好！有什么可以帮你？
9. JSON: {"name": "Bob", "age": 25, "skills": ["SQL", "Java"], "city": "Singapore"} | 读回来: ['SQL', 'Java']
10. 类: Eve 的余额 100.0
```

几个容易意外的地方：`scores[-1]` 是**最后一个**元素；`scores[:2]` 是前两个（切片，不含结束位置）；`person.get("email", "默认值")` 取不到 key 时不会报错。

## 想一想

- 改 `main.py`：写一个函数 `average(nums)` 返回平均值，用列表推导式算出所有及格分数的平均分。

想系统学 Python：[Python 官方教程（中文）](https://docs.python.org/zh-cn/3/tutorial/index.html)，前 5 章就够用。

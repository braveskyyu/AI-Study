# AI 学习路线：从零开始

> **适合谁**：会一点编程（Java、Python、SQL 任何一种都行），但**完全没有接触过 AI**。
> **需要多久**：12 周，每周 5~8 小时。
> **学完能做到**：说清楚 AI、机器学习、深度学习、大模型之间的关系；看懂常见的 AI 名词和文章；自己动手做出大模型问答系统（RAG）和简单的 Agent，并知道它们在哪里会出错。
> **配套代码**：本文件夹的 [README](README_CN.md)，每个阶段都有对应的可运行 case。名词看不懂时查 **[AI 术语表](GLOSSARY.md)**。

---

## 一、开始之前：几个常见的担心

**“我数学不好，能学吗？”** 能。本路线不要求先学数学。需要的数学（向量、导数的直觉）会在用到时用代码和图讲。想往算法研究方向走，再回头系统补数学。

**“我没有显卡（GPU），能学吗？”** 能。本项目所有代码都能在普通笔记本的 CPU 上运行，包括一个本地的大模型。

**“现在都用大模型了，还要学机器学习吗？”** 建议学，但不用学很深。大模型应用里随处可见的概念：训练和测试、过拟合、评估指标、向量和相似度，都来自机器学习。前两个阶段花 4 周，后面会轻松很多。

**“我完全不会编程怎么办？”** 先花 3~4 周学 Python 基础（推荐 [Python 官方教程中文版](https://docs.python.org/zh-cn/3/tutorial/index.html)前 5 章，或任何一门 Python 入门视频课），能写简单的循环和函数后再回来。

---

## 二、先看一张地图

```
人工智能 AI：让计算机做“需要智能”的事
└── 机器学习 ML：不写规则，让程序从例子中学规则              ← 阶段 1
    └── 深度学习 DL：用多层神经网络来学                        ← 阶段 2
        └── 大语言模型 LLM：在海量文本上训练的超大神经网络      ← 阶段 3
            └── 大模型应用：
                ├── RAG：让模型根据你的资料回答               ← 阶段 4
                └── Agent：让模型调用工具、多步完成任务        ← 阶段 5
```

整条路线就是沿着这张图**从外往里、一层一层**走。每一层都建立在上一层的概念上。

---

## 三、12 周路线

每个阶段都包括：**目标**、**看什么**（视频 / 文章）、**做什么**（本项目的 case + 一个小练习）、**自测**（能回答这些问题，就可以进入下一阶段）。

### 阶段 0：建立直觉 + 准备工具（第 1 周）

**目标**：知道 AI 大概是怎么回事；把环境装好；能看懂 Python 代码。

**看什么**
- [李宏毅：生成式 AI 导论 2024](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php) 第 0、1 讲（中文，台大公开课，零基础友好）
- [Andrej Karpathy：Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)（1 小时，英文，可开自动翻译字幕）。看不完全懂没关系，先留个整体印象，阶段 3 再看一遍

**做什么**
- 按[首页](README_CN.md#安装)装好环境
- [00. Getting Started](00.%20Getting%20Started/README_CN.md) 的 4 个 case，重点是 [00-04 人写规则 vs 从数据中学](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md)
- 练习：改 [00-04](00.%20Getting%20Started/04-rules-vs-learning/main.py) 的数据，看学到的阈值怎么变

**自测**
- [ ] “传统编程”和“机器学习”的区别是什么？
- [ ] 数据、模型、参数、训练、评估，这 5 个词分别是什么意思？
- [ ] 为什么要在“没见过的数据”上评估？

### 阶段 1：机器学习（第 2~3 周）

**目标**：理解机器学习的完整流程：准备数据 → 训练 → 评估；能判断一个模型好不好。

**看什么**
- [吴恩达 Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) 第 1 门课（可免费旁听），或 [李宏毅 机器学习 2023](https://speech.ee.ntu.edu.tw/~hylee/ml/2023-spring.php) 前几讲（中文）
- 遇到不懂的名词，查 [AI 术语表](GLOSSARY.md)

**做什么**
- [01. Machine Learning](01.%20Machine%20Learning/README_CN.md) 的 4 个 case：回归、分类、不平衡数据、聚类
- 练习：在 [Kaggle](https://www.kaggle.com/) 注册，做入门比赛 *Titanic*：预测乘客能否生还。网上有大量中文教程，用的就是本阶段学到的 pandas + scikit-learn

**自测**
- [ ] 回归和分类有什么区别？各举一个例子。
- [ ] 准确率 99% 的欺诈检测模型，可能完全没用吗？为什么？
- [ ] 精确率和召回率分别回答什么问题？
- [ ] 什么是无监督学习？

### 阶段 2：深度学习（第 4~5 周）

**目标**：理解神经网络是怎么“学”的；知道大模型的训练本质上也是这样。

**看什么**
- [3Blue1Brown：神经网络系列](https://www.3blue1brown.com/topics/neural-networks) 第 1~4 集（**强烈推荐**，用动画讲神经网络和反向传播，B 站有中文字幕版）
- 想动手多练：[动手学深度学习（中文）](https://zh.d2l.ai/) 第 2、3 章

**做什么**
- [02. Deep Learning](02.%20Deep%20Learning/README_CN.md) 的 3 个 case：梯度下降、神经网络、过拟合
- 练习：跟着 [PyTorch 60 分钟入门](https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html)训练一个图片分类器（CPU 上几分钟就能跑完）

**自测**
- [ ] loss、梯度、学习率分别是什么？学习率太大会怎样？
- [ ] 训练循环的 4 个步骤是什么？
- [ ] 怎么从 train loss 和 val loss 的曲线看出过拟合？有哪些办法防止？

### 阶段 3：大语言模型基础（第 6~7 周）

**目标**：知道大模型是怎么来的；会用代码调用大模型；会写、会**评测**提示词；能让模型输出程序能用的 JSON。

**看什么**
- 再看一遍 [Karpathy：Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g)，这次应该能看懂大部分了
- [李宏毅：生成式 AI 导论 2024](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php) 第 2~5 讲（提示词、模型能力）
- [3Blue1Brown：Transformer 和注意力机制](https://www.3blue1brown.com/topics/neural-networks) 第 5、6 集，或 [图解 Transformer](https://jalammar.github.io/illustrated-transformer/)：能大致说出“注意力在做什么”即可

**做什么**
- [03. LLM Basics](03.%20LLM%20Basics/README_CN.md) 的 4 个 case
- 练习：写一个命令行聊天程序，支持多轮对话、输入 `/reset` 清空历史
- 练习：选一个你自己的分类任务（比如把工作邮件分成“需要回复 / 仅供参考 / 广告”），标注 20 条，迭代提示词直到准确率 90% 以上

**自测**
- [ ] 大模型是怎么训练出来的？（预训练 → 指令微调 / RLHF）
- [ ] 什么是 token？为什么说模型“没有记忆”？聊天机器人是怎么“记住”对话的？
- [ ] temperature 是什么？分类任务该设高还是低？
- [ ] 为什么不能完全相信模型输出的 JSON？

### 阶段 4：RAG（第 8~9 周）

**目标**：让模型根据**你自己的资料**回答问题；会评测和改进 RAG。

**看什么**
- [李宏毅：生成式 AI 导论 2024](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php) 中关于检索和工具使用的部分
- [DeepLearning.AI](https://www.deeplearning.ai/courses) 上任意一门 RAG 主题的免费短课程（每门 1~2 小时）

**做什么**
- [04. RAG](04.%20RAG/README_CN.md) 的 4 个 case
- 练习：把你自己的笔记、某个开源项目的文档放进 [04-03 的 docs 文件夹](04.%20RAG/03-rag-qa/data/docs/)，做成一个问答助手
- 练习：给它写 20 道评测题，试试不同的切分方式、`k` 值，看 [04-04](04.%20RAG/04-rag-evaluation/README_CN.md) 的指标怎么变

**自测**
- [ ] embedding 是什么？为什么“意思相近的句子”向量也相近？
- [ ] 向量搜索比关键词搜索好在哪里？什么时候反而不如关键词搜索？
- [ ] RAG 答错了，怎么判断是检索的问题还是生成的问题？
- [ ] 怎么让 RAG 在资料里没有答案时说“不知道”？

### 阶段 5：工具调用和 Agent（第 10~11 周）

**目标**：让模型调用你写的函数；理解 Agent 循环；知道 Agent 的主要风险。

**看什么**
- [Anthropic：Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)（什么时候该用 Agent、几种常见模式）
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)：浏览一遍大模型应用的十大安全风险
- [MCP 官方文档](https://modelcontextprotocol.io/) 的入门部分

**做什么**
- [05. Agents](05.%20Agents/README_CN.md) 的 3 个 case
- 练习：做一个“个人助手” Agent，给它 3 个工具：读本地文件、算数、查当前时间，让它完成“读 notes.txt，统计里面提到了几个日期，告诉我离今天最近的是哪个”这样的多步任务

**自测**
- [ ] 工具调用时，代码是谁执行的？模型返回的是什么？
- [ ] Agent 循环为什么需要步数上限？
- [ ] 哪些操作必须让人确认？
- [ ] 什么是提示词注入？为什么说“在提示词里告诉模型别上当”不够？

### 阶段 6：综合项目 + 选方向（第 12 周）

**做什么**
- 把本项目第 3~5 章的模型换成一个强的云端模型（见[首页](README_CN.md#换成云端模型可选)），重跑一遍，对比小模型和大模型的差距。这能帮你建立“什么问题靠换模型能解决、什么问题不能”的判断
- 做一个完整的小项目，例如：**个人知识库助手** = RAG（问你的笔记）+ 工具（新增笔记、按日期搜索）+ 评测集 + 一个简单的界面（[Gradio](https://www.gradio.app/) 或 [Streamlit](https://streamlit.io/) 几十行就能做出网页）

**然后选一个方向继续**（见下一节）。

---

## 四、学完之后往哪走

| 方向 | 做什么 | 下一步学什么 |
|---|---|---|
| **AI 应用开发**（大部分开发者） | 用大模型做产品功能、内部工具、自动化 | Agent 框架（LangGraph 等）、MCP、向量数据库、混合检索与重排序、评测体系、成本和延迟优化。书：《AI Engineering》（Chip Huyen） |
| **机器学习 / 数据科学** | 用数据训练模型做预测（风控、推荐、预测） | 梯度提升树（XGBoost、LightGBM）、特征工程、统计学、模型上线和监控。书：《Hands-On Machine Learning》（Aurélien Géron） |
| **深度学习 / 大模型原理** | 理解、训练、微调模型 | 线性代数和概率、[Karpathy：Zero to Hero](https://karpathy.ai/zero-to-hero.html)（从零写出 GPT）、[Hugging Face LLM Course](https://huggingface.co/learn/llm-course)、LoRA 微调。书：《Build a Large Language Model (From Scratch)》（Sebastian Raschka） |

---

## 五、推荐资料汇总

上面各阶段提到的资料都在这里。**不要全看**，按阶段需要挑。

| 资料 | 语言 | 用在 | 说明 |
|---|---|---|---|
| [李宏毅：生成式 AI 导论 2024](https://speech.ee.ntu.edu.tw/~hylee/genai/2024-spring.php) | 中文 | 阶段 0、3、4 | 零基础友好，讲大模型、提示词、RAG、Agent |
| [李宏毅：机器学习 2023](https://speech.ee.ntu.edu.tw/~hylee/ml/2023-spring.php) | 中文 | 阶段 1、2 | 从机器学习讲到 Transformer |
| [Karpathy：Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) | 英文 | 阶段 0、3 | 1 小时讲清大模型是什么 |
| [Karpathy：Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | 英文 | 阶段 3 之后 | 3.5 小时，大模型训练全流程 |
| [吴恩达：Machine Learning Specialization](https://www.coursera.org/specializations/machine-learning-introduction) | 英文（有中文字幕） | 阶段 1 | 最经典的机器学习入门课 |
| [3Blue1Brown：神经网络系列](https://www.3blue1brown.com/topics/neural-networks) | 英文（B 站有中文字幕） | 阶段 2、3 | 用动画讲神经网络和 Transformer，最直观 |
| [动手学深度学习](https://zh.d2l.ai/) | 中文 | 阶段 2 | 免费在线书，每节都有代码 |
| [PyTorch 60 分钟入门](https://pytorch.org/tutorials/beginner/deep_learning_60min_blitz.html) | 英文 | 阶段 2 | 第 2 章用的框架 |
| [scikit-learn Getting Started](https://scikit-learn.org/stable/getting_started.html) | 英文 | 阶段 1 | 第 1 章用的库 |
| [图解 Transformer](https://jalammar.github.io/illustrated-transformer/) | 英文 | 阶段 3 | 用图讲注意力机制 |
| [Prompt Engineering Guide](https://www.promptingguide.ai/zh) | 中文 | 阶段 3 | 提示词技巧汇总 |
| [Microsoft：Generative AI for Beginners](https://github.com/microsoft/generative-ai-for-beginners) | 有中文翻译 | 阶段 3~5 | 21 课，偏应用 |
| [Datawhale：Happy-LLM](https://github.com/datawhalechina/happy-llm) | 中文 | 阶段 3 之后 | 从零搭一个小大模型 |
| [DeepLearning.AI 课程](https://www.deeplearning.ai/courses) | 英文 | 阶段 4、5 | 大量 1~2 小时的免费短课 |
| [Anthropic：Building Effective Agents](https://www.anthropic.com/research/building-effective-agents) | 英文 | 阶段 5 | Agent 设计的实用建议 |
| [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/) | 英文 | 阶段 5 | 大模型应用安全风险 |
| [Ollama 模型库](https://ollama.com/library) | 英文 | 随时 | 本项目用的工具，可以换其他模型试 |

---

## 六、学习中常见的坑

1. **只看不练**：AI 的很多“手感”（提示词怎么改、模型什么时候会胡说）只能靠自己试出来。每个 case 至少改一个参数再跑一次。
2. **先啃数学**：对应用方向来说可以边用边补。先有直觉，再看公式会轻松很多。
3. **凭感觉判断好坏**：“我试了 3 个问题都挺好”不是评测。从阶段 3 开始，养成**每个 AI 功能都配一个小测试集**的习惯。
4. **一上来就用框架**：LangChain 之类的框架封装了很多东西，出了问题很难排查。先用本项目这种几十行的手写版搞懂原理，再用框架。
5. **追每一个新名词**：AI 领域每周都有新模型、新工具。抓住不变的东西：数据和评估、token 和上下文、embedding 和检索、工具调用、安全。
6. **把模型当成数据库**：模型不知道训练之后发生的事，也不知道你的私有资料，而且会编造。需要事实的地方，用 RAG 或工具，并要求它标出来源。

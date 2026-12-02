# AI 术语表（零基础版）

[⬆ 返回首页](README_CN.md) | [学习路线](LEARNING_ROADMAP.md)

学 AI 最先遇到的困难往往是名词太多。这里按**学习顺序**分组，每个词用一两句大白话解释，并指向本项目里第一次用到它的 case。遇到不认识的词，先在这里查。

## 1. 最基本的概念

| 术语 | 大白话 | 第一次出现 |
|---|---|---|
| 人工智能 AI | 让计算机做“需要智能”的事情的总称。范围很大，下面的都属于它 | — |
| 机器学习 ML | 不是人写规则，而是程序从**带答案的例子**里自己找规则 | [00-04](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md) |
| 模型 model | 找到的“规则”本身。可以是一个公式、一棵树、一个神经网络 | [00-04](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md) |
| 参数 parameter / 权重 weight | 模型里可以调的数字。训练就是调它们。“7B 模型”= 70 亿个参数 | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |
| 训练 training / 拟合 fit | 用数据把参数调到最好的过程 | [00-04](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md) |
| 推理 inference / 预测 predict | 用训练好的模型处理新数据。调用大模型 API 就是推理 | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |
| 样本 sample | 一条数据，比如一个客户、一封邮件 | [00-04](00.%20Getting%20Started/04-rules-vs-learning/README_CN.md) |
| 特征 feature | 模型的输入，表格里的一列，比如年龄、收入 | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |
| 标签 label | 正确答案，比如“违约 / 不违约” | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |

## 2. 机器学习

| 术语 | 大白话 | 第一次出现 |
|---|---|---|
| 监督学习 | 数据有标签（有标准答案）的学习 | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |
| 无监督学习 | 数据没有标签，让模型自己找结构，比如分群 | [01-04](01.%20Machine%20Learning/04-clustering/README_CN.md) |
| 回归 regression | 预测一个数字（价格、额度） | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md) |
| 分类 classification | 预测属于哪一类（是/否、5 个类别之一） | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 聚类 clustering | 把相似的样本分到一组 | [01-04](01.%20Machine%20Learning/04-clustering/README_CN.md) |
| 训练集 / 验证集 / 测试集 | 训练用的、训练中途检查用的、最后打分用的。测试集必须是模型**没见过**的 | [01-01](01.%20Machine%20Learning/01-linear-regression/README_CN.md)、[02-03](02.%20Deep%20Learning/03-overfitting/README_CN.md) |
| 准确率 accuracy | 判对的比例。数据不均衡时会骗人 | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 精确率 precision | 模型说“是”的里面，真的是的比例（报警准不准） | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 召回率 recall | 真正“是”的里面，被模型找出来的比例（漏没漏） | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 混淆矩阵 | 把预测结果分成“对的是 / 对的否 / 误报 / 漏报”4 格的表 | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 阈值 threshold | 概率超过多少才算“是”。调阈值就是在误报和漏报之间取舍 | [01-03](01.%20Machine%20Learning/03-imbalanced-fraud/README_CN.md) |
| 特征缩放 scaling | 把不同单位的特征调到差不多的数值范围 | [01-02](01.%20Machine%20Learning/02-classification/README_CN.md) |
| 过拟合 overfitting | 模型把训练数据“背”下来了，遇到新数据就不行 | [02-03](02.%20Deep%20Learning/03-overfitting/README_CN.md) |
| 泛化 generalization | 在没见过的数据上也表现好的能力。机器学习真正追求的东西 | [02-03](02.%20Deep%20Learning/03-overfitting/README_CN.md) |

## 3. 深度学习

| 术语 | 大白话 | 第一次出现 |
|---|---|---|
| 神经网络 neural network | 很多层“加权求和 + 非线性变换”叠起来的模型 | [02-02](02.%20Deep%20Learning/02-neural-network/README_CN.md) |
| 深度学习 deep learning | 用层数很多的神经网络做机器学习 | [02-02](02.%20Deep%20Learning/02-neural-network/README_CN.md) |
| 损失函数 loss | 衡量“错了多少”的数，越小越好。训练就是让它变小 | [02-01](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) |
| 梯度 gradient | loss 往哪个方向变大最快。往反方向调参数，loss 就变小 | [02-01](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) |
| 梯度下降 gradient descent | 一步步沿着梯度的反方向调参数，直到 loss 足够小 | [02-01](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) |
| 学习率 learning rate | 每一步调多大。太大会震荡发散，太小学得慢 | [02-01](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) |
| 反向传播 backpropagation | 一次性算出网络里所有参数梯度的方法。PyTorch 的 `loss.backward()` | [02-01](02.%20Deep%20Learning/01-gradient-descent/README_CN.md) |
| epoch | 把全部训练数据完整过一遍 | [02-02](02.%20Deep%20Learning/02-neural-network/README_CN.md) |
| 激活函数 activation（ReLU） | 每层之后的非线性变换。没有它，多层网络等于一层 | [02-02](02.%20Deep%20Learning/02-neural-network/README_CN.md) |
| 优化器 optimizer（SGD、Adam） | 根据梯度更新参数的具体方法 | [02-02](02.%20Deep%20Learning/02-neural-network/README_CN.md) |
| Dropout / weight decay / early stopping | 三种防止过拟合的方法 | [02-03](02.%20Deep%20Learning/03-overfitting/README_CN.md) |
| GPU | 擅长大量并行计算的芯片。大模型训练和推理都靠它；本项目的小模型用 CPU 就够 | — |

## 4. 大语言模型

| 术语 | 大白话 | 第一次出现 |
|---|---|---|
| 大语言模型 LLM | 在海量文本上训练、能“接着往下写”的超大神经网络。GPT、Claude、Qwen、DeepSeek 都是 | [03-01](03.%20LLM%20Basics/01-first-chat/README_CN.md) |
| Transformer | 2017 年提出的神经网络结构，几乎所有大模型都基于它。核心是“注意力机制” | [学习路线](LEARNING_ROADMAP.md) |
| 注意力 attention | 让模型在处理每个词时，去“看”上下文里和它最相关的其他词 | [学习路线](LEARNING_ROADMAP.md) |
| token | 模型读写文字的最小单位，大约是一个词、半个词或一个汉字。按 token 计费、计算长度 | [03-02](03.%20LLM%20Basics/02-tokens-and-context/README_CN.md) |
| 上下文窗口 context window | 模型一次能看到的最多 token 数（输入 + 输出）。超了就要截断 | [03-02](03.%20LLM%20Basics/02-tokens-and-context/README_CN.md) |
| 提示词 prompt | 发给模型的输入文字 | [03-01](03.%20LLM%20Basics/01-first-chat/README_CN.md) |
| system prompt | 开发者写的、规定模型身份和规则的那段提示词 | [03-01](03.%20LLM%20Basics/01-first-chat/README_CN.md) |
| temperature | 输出的随机程度。0 最稳定，越高越有创意 | [03-01](03.%20LLM%20Basics/01-first-chat/README_CN.md) |
| few-shot | 在提示词里给几个示范例子 | [03-03](03.%20LLM%20Basics/03-prompt-engineering/README_CN.md) |
| 幻觉 hallucination | 模型一本正经地编造不存在的事实 | [04-03](04.%20RAG/03-rag-qa/README_CN.md) |
| 结构化输出 | 让模型按指定的 JSON 格式输出，方便程序使用 | [03-04](03.%20LLM%20Basics/04-structured-output/README_CN.md) |
| JSON Schema | 描述 JSON 应该长什么样（有哪些字段、什么类型）的标准格式 | [03-04](03.%20LLM%20Basics/04-structured-output/README_CN.md) |
| 预训练 pre-training | 让模型读海量文本、学会“预测下一个 token”。最贵的一步，只有大公司做 | [学习路线](LEARNING_ROADMAP.md) |
| 微调 fine-tuning | 在预训练好的模型上，用少量特定数据继续训练 | [学习路线](LEARNING_ROADMAP.md) |
| RLHF | 用人类反馈做强化学习，让模型更会听指令、更安全 | [学习路线](LEARNING_ROADMAP.md) |
| 开源 / 开放权重模型 | 模型参数可以下载到自己电脑上运行，比如 Qwen、Llama、DeepSeek。本项目用的就是 | [03. LLM Basics](03.%20LLM%20Basics/README_CN.md) |
| Ollama | 在自己电脑上运行开源大模型的工具 | [首页](README_CN.md) |
| OpenAI 兼容 API | 最通用的大模型调用接口格式，大部分服务商和 Ollama 都支持 | [03-01](03.%20LLM%20Basics/01-first-chat/README_CN.md) |
| 量化 quantization | 用更少的位数存参数（如 4 bit），模型变小变快，效果略降 | [学习路线](LEARNING_ROADMAP.md) |

## 5. RAG 和 Agent

| 术语 | 大白话 | 第一次出现 |
|---|---|---|
| Embedding（向量化） | 把一段文字变成一串数字，意思相近的文字，数字也相近 | [04-01](04.%20RAG/01-embeddings/README_CN.md) |
| 向量 vector | 一串数字，可以看成空间里的一个方向 | [00-02](00.%20Getting%20Started/02-numpy/README_CN.md) |
| 余弦相似度 | 两个向量方向有多接近，1 最像，0 无关 | [00-02](00.%20Getting%20Started/02-numpy/README_CN.md) |
| 语义搜索 | 按意思而不是按关键字搜索 | [04-02](04.%20RAG/02-semantic-search/README_CN.md) |
| 向量数据库 | 专门存向量、能快速找“最相似的 k 个”的数据库 | [04-02](04.%20RAG/02-semantic-search/README_CN.md) |
| RAG | 先从资料里检索相关内容，再让模型根据这些内容回答 | [04-03](04.%20RAG/03-rag-qa/README_CN.md) |
| chunk / 切分 | 把长文档切成小段，便于检索 | [04-03](04.%20RAG/03-rag-qa/README_CN.md) |
| top-k / Hit@k | 检索最相似的 k 段 / 正确答案是否在这 k 段里 | [04-04](04.%20RAG/04-rag-evaluation/README_CN.md) |
| 评测 eval | 用一组有标准答案的题，量化衡量 AI 功能好不好 | [03-03](03.%20LLM%20Basics/03-prompt-engineering/README_CN.md)、[04-04](04.%20RAG/04-rag-evaluation/README_CN.md) |
| 工具调用 tool calling / function calling | 模型请求程序调用某个函数，程序执行后把结果告诉模型 | [05-01](05.%20Agents/01-tool-calling/README_CN.md) |
| Agent（智能体） | 能自己决定下一步、多次调用工具来完成任务的 LLM 程序 | [05-02](05.%20Agents/02-agent-loop/README_CN.md) |
| MCP | 把工具接给 AI 应用的标准协议 | [05. Agents](05.%20Agents/README_CN.md) |
| 提示词注入 prompt injection | 外部内容里藏着指令，让模型做了不该做的事 | [05-03](05.%20Agents/03-prompt-injection/README_CN.md) |
| Human-in-the-loop | 关键操作要人确认后才执行 | [05-02](05.%20Agents/02-agent-loop/README_CN.md) |

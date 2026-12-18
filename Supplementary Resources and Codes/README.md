# 配套数据与示例

[返回目录](../README.md) · [全书笔记](../book/) · [图表](../图表/)

| 小节 | 文件 | 用途 |
| --- | --- | --- |
| [6.4 经典漂移扩散模型](../book/chapter06/6.4.ipynb) | [exampledata.txt](chapter06/exampledata.txt) · [ddm.py](chapter06/ddm.py) | 反应时与选择数据、漂移扩散模型函数 |
| [7.2 风险决策](../book/chapter07/7.2.ipynb) | [pachur_2018_gambles.csv](chapter07/pachur_2018_gambles.csv) | 风险选择任务的 91 道题目 |
| [8.1 机器学习强化学习基础](../book/chapter08/8.1.ipynb) | [utils](chapter08/utils/) | 冰湖与二阶段任务环境、可视化工具 |
| [10.1 神经网络基础](../book/chapter10/10.1.ipynb) | [猫狗图像](chapter10/HuggingFace/cifar10-cat-dog-toy/data/) · [神经元放电计数](chapter10/HuggingFace/spike-toy-dataset/data/) | 两组数据各含训练集和验证集的 Parquet 文件 |
| [10.2.1 感知觉的编解码](../book/chapter10/10.2.ipynb) | [cnn_example.npz](chapter10/cnn_example.npz) · [AlexNet 权重](chapter10/AlexNet/) | 图片、视觉脑区响应与感受野参数，以及预训练模型的下载说明 |
| [10.2.3 价值决策](../book/chapter10/10.2.ipynb) | [mlp_example.json](chapter10/mlp_example.json) | 比较前景理论模型与神经网络的选择预测 |
| [10.2.4 强化学习](chapter10/reversal_learning.ipynb) | [monkey_V_blocks.csv](chapter10/data/monkey_V_blocks.csv) · [配套说明](chapter10/README.md) | 猴子 V 的反转学习行为数据和独立示例 |

第 10.1 节的代码从 Hugging Face 加载 [cifar10-cat-dog-toy](https://huggingface.co/datasets/crystalhuang0228/cifar10-cat-dog-toy) 和 [spike-toy-dataset](https://huggingface.co/datasets/crystalhuang0228/spike-toy-dataset)。这里也提供了两组数据的本地副本。

运行第 10.2 节时，请按[运行说明](../README.md#第-10-章)将工作目录设为本目录下的 chapter10。三个例子分别读取该目录中的 cnn_example.npz、mlp_example.json 和 data/monkey_V_blocks.csv。

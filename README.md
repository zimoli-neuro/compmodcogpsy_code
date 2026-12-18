# 《认知行为的计算原理》配套笔记与代码

[在线教材](https://ruyuanzhang.gitbook.io/compmodcogpsy/) · [全书笔记](book/) · [图表](图表/) · [数据与配套代码](Supplementary%20Resources%20and%20Codes/)

点击下表中的小节即可阅读对应的 Jupyter 笔记。想动手运行示例时，请通过 **Code → Download ZIP** 下载整个仓库并解压，保留各文件夹的相对位置。部分插图来自在线教材，查看时需要联网。

## 目录

| 章节 | 笔记 |
| --- | --- |
| [书前内容](book/chapter00/) | [首页](book/chapter00/首页.ipynb) · [我为什么要写这本书？](book/chapter00/前言.ipynb) |
| [第 1 章　计算认知科学导论](book/chapter01/) | [前言](book/chapter01/前言.ipynb) · [1.1 交叉学科三角](book/chapter01/1.1.ipynb) · [1.2 认知科学的特点](book/chapter01/1.2.ipynb) · [1.3 认知科学的发展历史](book/chapter01/1.3.ipynb) · [1.4 认知科学的基础——信息处理假设](book/chapter01/1.4.ipynb) · [1.5 具身认知科学](book/chapter01/1.5.ipynb) · [1.6 计算认知的必要性](book/chapter01/1.6.ipynb) · [附录](book/chapter01/附录.ipynb) |
| [第 2 章　计算模型基础](book/chapter02/) | [前言](book/chapter02/前言.ipynb) · [2.1 什么是计算模型？](book/chapter02/2.1.ipynb) · [2.2 模型选择](book/chapter02/2.2.ipynb) · [2.3 模型拟合](book/chapter02/2.3.ipynb) · [2.4 模型准确度](book/chapter02/2.4.ipynb) · [2.5 模型可信度](book/chapter02/2.5.ipynb) · [附录](book/chapter02/附录.ipynb) |
| [第 3 章　概率推断和贝叶斯理论](book/chapter03/) | [前言](book/chapter03/前言.ipynb) · [3.1 概率论基础](book/chapter03/3.1.ipynb) · [3.2 似然函数](book/chapter03/3.2.ipynb) · [3.3 最大似然估计](book/chapter03/3.3.ipynb) · [3.4 贝叶斯理论](book/chapter03/3.4.ipynb) · [3.5 编程练习-最大似然估计](book/chapter03/3.5.ipynb) · [3.6 拓展阅读：p值的物理意义](book/chapter03/3.6.ipynb) · [附录](book/chapter03/附录.ipynb) |
| [第 4 章　心理物理学和信号检测论](book/chapter04/) | [前言](book/chapter04/前言.ipynb) · [4.1 心理物理学基础](book/chapter04/4.1.ipynb) · [4.2 心理物理曲线](book/chapter04/4.2.ipynb) · [4.3 信号检测论](book/chapter04/4.3.ipynb) · [附录](book/chapter04/附录.ipynb) |
| [第 5 章　近似推断](book/chapter05/) | [前言](book/chapter05/前言.ipynb) · [5.1 马尔可夫链蒙特卡洛采样](book/chapter05/5.1.ipynb) · [5.2 变分推断](book/chapter05/5.2.ipynb) · [附录](book/chapter05/附录.ipynb) |
| [第 6 章　知觉决策](book/chapter06/) | [前言](book/chapter06/前言.ipynb) · [6.1 模拟一个简单知觉决策](book/chapter06/6.1.ipynb) · [6.2 模拟决策和反应时](book/chapter06/6.2.ipynb) · [6.3 权衡反应时和正确率](book/chapter06/6.3.ipynb) · [6.4 经典漂移扩散模型](book/chapter06/6.4.ipynb) · [6.5 漂移扩散模型的应用](book/chapter06/6.5.ipynb) · [附录](book/chapter06/附录.ipynb) |
| [第 7 章　价值决策](book/chapter07/) | [前言](book/chapter07/前言.ipynb) · [7.1 前景理论](book/chapter07/7.1.ipynb) · [7.2 风险决策](book/chapter07/7.2.ipynb) · [7.3 跨期决策](book/chapter07/7.3.ipynb) · [展望](book/chapter07/展望.ipynb) · [附录](book/chapter07/附录.ipynb) |
| [第 8 章　强化学习](book/chapter08/) | [前言](book/chapter08/前言.ipynb) · [8.1 机器学习强化学习基础](book/chapter08/8.1.ipynb) · [8.2 心理学的强化学习](book/chapter08/8.2.ipynb) · [8.3 强化学习的交叉关系](book/chapter08/8.3.ipynb) · [8.4 强化学习模型和参数估计](book/chapter08/8.4.ipynb) · [8.5 强化学习变种和模型比较](book/chapter08/8.5.ipynb) · [8.6 二阶段任务](book/chapter08/8.6.ipynb) · [8.7 强化学习的神经机制](book/chapter08/8.7.ipynb) · [展望](book/chapter08/展望.ipynb) · [附录](book/chapter08/附录.ipynb) |
| [第 9 章　社会决策和社会学习](book/chapter09/) | [前言](book/chapter09/前言.ipynb) · [9.1 社会决策](book/chapter09/9.1.ipynb) · [9.2 社会学习](book/chapter09/9.2.ipynb) · [展望](book/chapter09/展望.ipynb) · [附录](book/chapter09/附录.ipynb) |
| [第 10 章　神经网络](book/chapter10/) | [前言](book/chapter10/前言.ipynb) · [10.1 神经网络基础](book/chapter10/10.1.ipynb) · [10.2 神经网络和人脑加工的关系](book/chapter10/10.2.ipynb) · [展望](book/chapter10/展望.ipynb) · [附录](book/chapter10/附录.ipynb) |

## 运行笔记

在解压后的仓库根目录打开终端，使用同一个 Python 环境安装基础依赖并启动 JupyterLab。

```bash
python -m pip install -r requirements.txt
python -m jupyter lab
```

打开笔记后从第一个代码单元开始依次运行。第 6 至 8 章会向上查找配套目录，请保留 `Supplementary Resources and Codes` 的名称和位置。

### 第 10 章

神经网络示例还需要安装以下依赖。绘制第 10.1.1 节的计算图时，系统中还需安装 [Graphviz](https://graphviz.org/download/)。

```bash
python -m pip install -r "Supplementary Resources and Codes/chapter10/requirements.txt"
```

- **10.1** 首次运行图像分类和放电计数示例时，笔记会从 Hugging Face 加载数据。
- **10.2** 从 `book/chapter10` 打开笔记后，在第一个代码单元前新建一个单元并执行下方命令，切换到[配套文件目录](Supplementary%20Resources%20and%20Codes/chapter10/)。若当前目录已经包含 `cnn_example.npz` 和 `mlp_example.json`，可直接运行。
- **10.2.4** 也可以直接打开[独立反转学习示例](Supplementary%20Resources%20and%20Codes/chapter10/reversal_learning.ipynb)，使用同目录下的行为数据。

```python
from pathlib import Path
import os

target = Path("Supplementary Resources and Codes") / "chapter10"
data_dir = next(p / target for p in (Path.cwd(), *Path.cwd().parents)
                if (p / target / "cnn_example.npz").is_file())
os.chdir(data_dir)
```

第 10.2.1 节首次加载预训练模型时需要联网下载 [AlexNet 权重](Supplementary%20Resources%20and%20Codes/chapter10/AlexNet/)。训练时间和数值结果可能随软硬件环境而异。

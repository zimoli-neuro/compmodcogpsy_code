# 10.2.4 反转学习配套文件

本目录提供 GitBook 第 10.2.4 节的可运行 Notebook、已经预处理好的猴子 V 行为数据，以及可选的数据整理脚本。Notebook 直接从 `data/monkey_V_blocks.csv` 读取数据；运行本例不需要访问原始 MAT 文件，也不需要调用附件中的辅助函数。

请使用已经配置好的 Python/Jupyter 环境打开 `reversal_learning.ipynb`，从上到下运行全部单元。图像会直接显示在 Notebook 中，不会写入额外的图片文件。Notebook 固定随机种子，并使用同一套训练、验证、测试划分，便于核对本次输出。

`prepare_data.py` 将原始 MAT 数据的筛选和 CSV 生成代码集中放在附件中，供需要重新整理原始数据的读者参考；正文和 Notebook 不依赖这些预处理函数。若要重新生成 CSV，可在原始数据目录执行：

```python
from prepare_data import prepare_preprocessed_csv
prepare_preprocessed_csv("data", "data/monkey_V_blocks.csv", animal_name="V")
```

CSV 每行对应一个试次。每个 block 有 60 行，`session_name` 与 `block_order` 联合标识 block；动作和奖励均为 0/1。

数据来源：Bartolo 与 Averbeck 的公开 Mendeley Data 数据集（版本 1），DOI: `10.17632/p7ft2bvphx.1`。

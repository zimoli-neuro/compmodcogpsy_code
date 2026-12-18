# AlexNet 预训练权重

[第 10.2.1 节](../../../book/chapter10/10.2.ipynb) 使用 torchvision 提供的 `AlexNet_Weights.IMAGENET1K_V1`。联网运行时，torchvision 会下载并缓存权重。

如需提前下载，可使用 [PyTorch 官方权重文件](https://download.pytorch.org/models/alexnet-owt-7be5be79.pth)。请保留文件名 `alexnet-owt-7be5be79.pth`，放入以下代码显示的缓存目录。

```python
from pathlib import Path
import torch

cache_dir = Path(torch.hub.get_dir()) / "checkpoints"
cache_dir.mkdir(parents=True, exist_ok=True)
print(cache_dir)
```

文件大小为 244,408,911 字节。下载后可以比对 SHA-256 校验值。

```text
7be5be791159472b1fbf3c69796f7cb30dca7ad8466c2df70058c37116cdee02
```

# 量化研究手册

[English](README.md) · [阅读首章](https://runchengxie.com/quant-research-handbook/index.zh-CN.html) · [搜索术语](https://runchengxie.com/quant-research-handbook/glossary.zh-CN.html)

同样五只模拟股票，顺序全排对，Qlib 的普通 IC 是 0.724820，Rank IC 和 Alphalens Reloaded 的 IC 都是 1。只把一只股票的收益留空，连两列秩相关也会出现不同结果。首章比较指标函数，不评价整套回测流程或策略收益。

## 复现

在 Linux 上使用 CPython 3.11，从仓库根目录运行：

```sh
python3 -B build.py
python3 -B -m unittest
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B compare.py
```

前两条命令只需标准库。离线阅读直接打开 `docs/index.zh-CN.html`。后三条用于复现实验，核对五种输入，绝对容差为 1e-12，缺失值的位置也要一致。固定了直接依赖及部分兼容版本，未锁定所有间接依赖。

修改[双语词条](terms/)或页面生成器后请重新构建，并同步提交 `docs/`。另见[资料索引](https://runchengxie.com/quant-research-handbook/resources.zh-CN.html)和[网页设计规范](https://github.com/runchengxie/personal-webpage-design-guidelines)。

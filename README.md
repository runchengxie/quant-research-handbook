# Quant Research Handbook

[简体中文](README.zh-CN.md) · [Read the handbook](https://runchengxie.com/quant-research-handbook/) · [Search the glossary](https://runchengxie.com/quant-research-handbook/glossary.html)

Five synthetic stocks rank perfectly, yet Qlib reports an IC of 0.724820. Its Rank IC and Alphalens Reloaded’s IC are both 1. Change just one return to missing and even the rank columns diverge. Chapter one compares the direct functions, not entire pipelines or investment strategies.

## Reproduce

On Linux with CPython 3.11, run from the repository root:

```sh
python3 -B build.py
python3 -B -m unittest
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -B compare.py
```

The first two commands use only the standard library. Open `docs/index.html` locally for offline reading. The optional experiment checks five cases to absolute tolerance 1e-12 with matching NaNs. Direct packages and compatibility constraints are pinned, not every transitive dependency.

Edit the [bilingual entries](terms/) or page generators, rebuild, then commit the matching `docs/` output. See the [source notes](https://runchengxie.com/quant-research-handbook/resources.html) and [editorial guide](https://github.com/runchengxie/personal-webpage-design-guidelines).

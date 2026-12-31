"""Build the six offline pages. No network or analytics dependencies."""
from pathlib import Path
from html import escape
from shutil import copyfile

import glossary
import home

ROOT = Path(__file__).resolve().parent

# Title, upstream, English and Chinese reading notes. No vendored code or text.
READING = [
    ('Qlib 0.9.7 · calc_ic', 'https://github.com/microsoft/qlib/blob/v0.9.7/qlib/contrib/eva/alpha.py#L160-L180',
     'Tested. Compare both columns, not just the one named IC. The two pandas calls handle incomplete pairs alike.',
     '已实测。先看返回的两列，普通相关和秩相关都由 pandas 计算，都会排除不完整的配对。'),
    ('Alphalens Reloaded 0.4.6', 'https://pypi.org/project/alphalens-reloaded/0.4.6/',
     'Tested. In this release, factor_information_coefficient calls Spearman. Use the release rather than assuming the current development branch is identical.',
     '已实测。这个发行版的 factor_information_coefficient 调用 Spearman。复现时请用发行版，开发分支可能已经改变。'),
    ('SciPy 1.14.1 · spearmanr', 'https://docs.scipy.org/doc/scipy-1.14.1/reference/generated/scipy.stats.spearmanr.html',
     'Tested. Check nan_policy before comparing the result. Alphalens also calls SciPy, so matching values are not independent evidence.',
     '已实测。比较前先看 nan_policy。Alphalens 也调用 SciPy，两者算出相同数字不能算作两份独立证据。'),
    ('Quant Wiki', 'https://github.com/LLMQuant/quant-wiki', 'For broader terminology and related finance concepts in Chinese.', '按主题延伸阅读金融与交易术语。'),
    ('QUANTAXIS', 'https://github.com/yutiansut/QUANTAXIS/blob/master/doc/appendix/glossary.md', 'A Chinese reference for order and trading vocabulary.', '查交易指令、交易规则和技术指标。'),
    ('scikit-learn', 'https://scikit-learn.org/stable/modules/model_evaluation.html', 'Check the label, positive class and averaging convention before comparing classifiers.', '查分类、排序和回归指标，尤其注意正类和平均方式。'),
    ('ML4T Diagnostic', 'https://github.com/ml4t/diagnostic', 'A starting point for investigating selection bias across trials.', '要比较多次试验后的赢家，可以从这里查选择偏差检验。'),
    ('skfolio · CPCV', 'https://skfolio.org/generated/skfolio.model_selection.CombinatorialPurgedCV.html', 'Compare the gap in rows with the actual label interval before applying a split.', '先核对按行数设置的隔离长度能否覆盖标签的实际时间区间。'),
    ('Micro Alphas', 'https://microalphas.com/tools/backtest-overfitting-simulator/', 'Try selecting the best Sharpe from pure noise. Public demo, not a code dependency.', '试试从随机策略里挑最高夏普。这里只链接公开演示，不引入代码。'),
    ('QuantStats', 'https://github.com/ranaroussi/quantstats', 'Compare annualization and risk-free rate settings when reading a report.', '用来对照组合报告。先核对年化频率和无风险利率。'),
    ('Profit ranks · 盈利排名', 'https://runchengxie.com/quant-alternative-data/profit-ranks.html', 'A real example of better average prediction but a worse shortlist. The outcome is profitability, not stock returns.', '实际案例。平均预测误差下降，入选名单却可能变差。这里检验的是公司盈利排名，不是股价收益。'),
]


def resources(zh):
    lang, other = ('zh-CN', 'en') if zh else ('en', 'zh-CN')
    suffix, alternate = ('.zh-CN', '') if zh else ('', '.zh-CN')
    title = '复现与延伸阅读' if zh else 'Sources and further reading'
    brand = '量化研究手册' if zh else 'Quant Research Handbook'
    rows = ''.join(f'<div class="entry"><dt><a href="{url}">{escape(name)}</a></dt>'
                   f'<dd>{escape(cn if zh else en)}</dd></div>' for name, url, en, cn in READING)
    return f'''<!doctype html><html lang="{lang}"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · {brand}</title><script src="theme.js"></script><link rel="stylesheet" href="glossary.css"><link rel="stylesheet" href="theme.css">
<header><a href="index{suffix}.html">{brand}</a>
<span class="header-tools"><button id="theme-toggle" type="button" title="{'主题：跟随系统。点击切换到浅色' if zh else 'Theme: System. Switch to Light'}" aria-label="{'主题：跟随系统。点击切换到浅色' if zh else 'Theme: System. Switch to Light'}">{'跟随系统' if zh else 'System'}</button>
<a href="glossary{suffix}.html">{'术语表' if zh else 'Glossary'}</a>
<a lang="{other}" href="resources{alternate}.html">{'English' if zh else '简体中文'}</a></span></header>
<main><h1>{title}</h1><p>{'2026 年 12 月 31 日整理。首章只运行了前三项，其余供延伸阅读。' if zh else 'Reviewed 31 December 2026. Only the first three libraries were run for chapter one.'}
<a href="https://github.com/runchengxie/quant-research-handbook#reproduce">{'复现步骤' if zh else 'Reproduce'}</a></p>
<dl>{rows}</dl></main></html>'''


def build(out):
    out.mkdir(exist_ok=True)
    for name, render in [('index', home.render), ('glossary', glossary.render), ('resources', resources)]:
        for zh, ext in [(False, '.html'), (True, '.zh-CN.html')]:
            (out / (name + ext)).write_text(render(zh).rstrip() + '\n', encoding='utf-8')
    for file in ('home.css', 'glossary.css', 'search.js', 'theme.js', 'theme.css'):
        copyfile(ROOT / file, out / file)
    (out / '.nojekyll').touch()


if __name__ == '__main__':
    build(ROOT / 'docs')

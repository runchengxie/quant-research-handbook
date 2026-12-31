"""Render the bilingual handbook home page as one self-contained HTML string.

Callers write the returned markup to docs/index.html (English) or
docs/index.zh-CN.html (Simplified Chinese) and copy home.css beside it.
No third-party imports, no build-time data files and no JavaScript.
"""


def render(zh: bool) -> str:
    """Return a complete HTML document for the requested language."""
    def tr(en: str, cn: str) -> str:
        return cn if zh else en

    home = "./index.zh-CN.html" if zh else "./index.html"
    other_home = "./index.html" if zh else "./index.zh-CN.html"
    glossary = "glossary.zh-CN.html" if zh else "glossary.html"
    resources = "resources.zh-CN.html" if zh else "resources.html"
    code_url = (
        "https://github.com/runchengxie/quant-research-handbook/"
        "blob/main/compare.py"
    )
    lang = "zh-CN" if zh else "en"
    other_lang = "en" if zh else "zh-CN"

    bars = [
        ("Qlib IC", "0.724820", "72.482%", "pearson"),
        ("Qlib Rank IC", "1.000000", "100%", "rank"),
        ("Alphalens", "1.000000", "100%", "rank"),
        ("SciPy Pearson", "0.724820", "72.482%", "pearson"),
        ("SciPy Spearman", "1.000000", "100%", "rank"),
    ]
    tied_bars = [
        ("Qlib IC", "0.842277", "84.2277%", "pearson"),
        ("Qlib Rank IC", "0.974679", "97.4679%", "rank"),
        ("Alphalens", "0.974679", "97.4679%", "rank"),
        ("SciPy Pearson", "0.842277", "84.2277%", "pearson"),
        ("SciPy Spearman", "0.974679", "97.4679%", "rank"),
    ]

    def bar_list(rows):
        return "".join(
            f'<li class="bar-row is-{kind}">'
            f'<span class="bar-name">{name}</span>'
            f'<span class="bar-track" aria-hidden="true">'
            f'<span class="bar-fill" style="--v:{width}"></span></span>'
            f'<span class="bar-value">{value}</span></li>'
            for name, value, width, kind in rows
        )

    title = tr(
        "Why is IC only 0.725 when all five stocks are ranked correctly?",
        "五只股票全排对了，为什么 IC 只有 0.725？",
    )
    site = tr("Quant Research Handbook", "量化研究手册")
    description = tr(
        "A reproducible comparison of Qlib, Alphalens Reloaded and SciPy "
        "IC calculations on five synthetic stocks, showing Pearson versus "
        "rank IC, ties, missing values and constant scores.",
        "用五只合成股票复现 Qlib、Alphalens Reloaded 与 SciPy 的 IC 计算，"
        "说明普通 IC 与 Rank IC、并列、缺失值和常数分数的差异。",
    )

    sidebar_terms = [
        (
            "ic",
            tr("Information coefficient (IC)", "信息系数（普通 IC）"),
            tr(
                "Pearson correlation of scores and forward returns across "
                "stocks on one date.",
                "同一天各股分数与未来收益的 Pearson 相关。",
            ),
        ),
        (
            "rank-ic",
            tr("Rank information coefficient", "秩信息系数（Rank IC）"),
            tr(
                "Spearman correlation after average ranks; a perfect order "
                "gives 1.",
                "并列取平均名次后的 Spearman 相关；排序全对得 1。",
            ),
        ),
        (
            "forward-return",
            tr("Forward return", "未来收益率"),
            tr(
                "Outcome from entry to exit; decimals here, not percent.",
                "从入场到退出的结果；本页用小数，不用百分数。",
            ),
        ),
        (
            "factor-dispersion",
            tr("Factor dispersion", "因子离散度"),
            tr(
                "Cross-sectional spread of scores; constant scores leave IC "
                "undefined.",
                "分数在股票间的分散程度；全部分数相同则 IC 无定义。",
            ),
        ),
        (
            "missing-rate",
            tr("Missing rate", "缺失率"),
            tr(
                "Missing observations over expected observations; check which "
                "pairs survive.",
                "缺失观测占应有观测的比例；同时核对还剩多少配对。",
            ),
        ),
        (
            "monotonicity",
            tr("Monotonicity", "分层单调性"),
            tr(
                "Whether returns rise across ordered score buckets; rank IC "
                "alone does not test bucket-by-bucket reversals.",
                "按分数排序分组后收益是否逐级上升；只看 Rank IC 不足以判断相邻组倒挂。",
            ),
        ),
    ]
    sidebar_items = "".join(
        f'<li><a href="./{glossary}#{anchor}">{name}</a>'
        f'<span>{definition}</span></li>'
        for anchor, name, definition in sidebar_terms
    )

    return f'''<!doctype html>
<html lang="{lang}"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{description}">
<meta name="color-scheme" content="light dark">
<title>{title} · {site}</title>
<link rel="stylesheet" href="home.css">
</head>
<body>
<a class="skip" href="#main">{tr('Skip to content', '跳到正文')}</a>
<header class="masthead">
<a class="brand" href="{home}">
<span class="brand-title">{site}</span>
<span class="brand-sub">{tr('Field notes · Synthetic examples', '研究笔记 · 合成示例')}</span>
</a>
<nav class="topnav" aria-label="{tr('Site navigation', '站点导航')}">
<a href="./{glossary}">{tr('Glossary', '术语表')}</a>
<a href="./{resources}">{tr('Resources', '资源')}</a>
<a href="{code_url}">{tr('Code', '代码')}</a>
<a class="switch" href="{other_home}" lang="{other_lang}" hreflang="{other_lang}">{tr('简体中文', 'English')}</a>
</nav>
</header>

<main id="main" class="layout">
<article class="article">
<p class="kicker">{tr('Field note 01 · Synthetic cross-section', '研究笔记 01 · 合成截面')}</p>
<h1>{title.replace('，为什么', '，<br>为什么') if zh else title}</h1>
<p class="answer">{tr(
    "Because ordinary IC measures linear association, not rank order: A's 10% return stretches the value gaps and leaves Pearson correlation at 0.724820, while rank IC is 1.000000 in all three implementations.",
    "模型每档差 20 分，收益却从 0.3% 一下跳到 10%。普通 IC 衡量线性关系，算出来是 0.724820。只看先后顺序，三个工具算出的 Rank IC 都是 1。",
)}</p>

<figure class="figure" id="figure-1">
<figcaption><span class="figlabel">{tr('Figure 1', '图 1')}</span>{tr(
    "Same five stocks on one synthetic date: ordinary IC depends on the spacing of values, while rank IC only sees order. The B/C tie shows how equal scores cost a little rank accuracy.",
    "保持五只股票的收益不变，只把 B 的分数从 80 调到 60，与 C 并列。普通 IC 上升，Rank IC 反而下降。",
)}</figcaption>
<div class="chart">
<div class="panel">
<h3>{tr('Original scores · A +10%, E flat', '原始打分 · A 涨 10%，E 持平')}</h3>
<ul class="bars">{bar_list(bars)}</ul>
</div>
<div class="panel">
<h3>{tr('Ties: B and C both score 60', '并列：B、C 分数同为 60')}</h3>
<ul class="bars">{bar_list(tied_bars)}</ul>
</div>
</div>
<p class="legend"><span><span class="swatch pearson" aria-hidden="true"></span>{tr('Rust bars = ordinary Pearson IC', '砖红柱＝普通 Pearson IC')}</span><span><span class="swatch rank" aria-hidden="true"></span>{tr('Ink bars = rank (Spearman) IC', '墨色柱＝秩（Spearman）IC')}</span><span>{tr('Bar length uses a 0–1 scale; labels are exact six-decimal outputs.', '柱长按 0–1 标度；标注为六位小数原始输出。')}</span></p>
<p class="fig-note">{tr(
    "Base and ties share the same forward returns. The two ordinary IC bars agree exactly, and all three rank bars agree exactly. The complete five-case output appears in Table 2.",
    "基线与并列使用同一组未来收益。两根普通 IC 柱完全一致，三根秩相关柱也完全一致。五种情形的完整输出见表 2。",
)}</p>
</figure>

<p class="limits"><strong>{tr('Limits.', '局限。')}</strong> {tr(
    "Five synthetic stocks on one day illustrate function behavior. We did not estimate long-run predictive skill or test trading returns.",
    "这五只股票和一天的收益都是模拟数据。实验只核对指标函数，没有估计长期预测能力，也没有测试交易收益。",
)}</p>

<section aria-labelledby="inputs-heading">
<h2 id="inputs-heading">{tr('Five stocks, three changes', '五只股票的输入与三种变化')}</h2>
<p>{tr(
    "All rows share the date 2024-01-02 in a date × asset MultiIndex. Scores descend from A to E; forward returns are decimals. Each variant changes one thing: ties sets B's factor to 60, missing blanks A's 1D return, and constant sets every score to 60. The paired row is the missing case after dropping incomplete rows, leaving B–E only.",
    "所有记录都属同一天 2024-01-02，索引是 date × asset 的 MultiIndex。分数从 A 到 E 递减，前向收益用小数。每个变体只改一处：并列把 B 的因子分数改为 60；缺失把 A 的 1D 收益留空；常数把所有分数改为 60。paired 是缺失情形删去不完整记录后的结果，只剩 B–E。",
)}</p>
<div class="table-wrap" role="region" aria-label="{tr('Input table', '输入表')}" tabindex="0">
<table class="input-table">
<caption>{tr('Table 1. The five synthetic stocks and the three variants. Pairs in Table 2 counts rows where both score and return are present.', '表 1. 五只合成股票及三种变体。表 2 的配对数列统计分数与收益都有效的记录数。')}</caption>
<thead><tr><th scope="col">{tr('Asset', '股票')}</th><th scope="col" class="num">{tr('Base factor', '基线分数')}</th><th scope="col" class="num">{tr('Base 1D', '基线 1D')}</th><th scope="col" class="num">{tr('Ties factor', '并列分数')}</th><th scope="col" class="num">{tr('Missing 1D', '缺失 1D')}</th><th scope="col" class="num">{tr('Constant factor', '常数分数')}</th></tr></thead>
<tbody>
<tr><th scope="row">A</th><td class="num">100</td><td class="num">0.100</td><td class="num">100</td><td class="num">NaN</td><td class="num">60</td></tr>
<tr><th scope="row">B</th><td class="num">80</td><td class="num">0.003</td><td class="num">60</td><td class="num">0.003</td><td class="num">60</td></tr>
<tr><th scope="row">C</th><td class="num">60</td><td class="num">0.002</td><td class="num">60</td><td class="num">0.002</td><td class="num">60</td></tr>
<tr><th scope="row">D</th><td class="num">40</td><td class="num">0.001</td><td class="num">40</td><td class="num">0.001</td><td class="num">60</td></tr>
<tr><th scope="row">E</th><td class="num">20</td><td class="num">0.000</td><td class="num">20</td><td class="num">0.000</td><td class="num">60</td></tr>
</tbody>
</table>
</div>
</section>

<section aria-labelledby="results-heading">
<h2 id="results-heading">{tr('The complete result table', '完整结果表')}</h2>
<p>{tr(
    "Running .venv/bin/python -B compare.py asserts every cell against the expected values at 1e-12 and then prints the table below. NaN means undefined or missing input propagated; it never means zero.",
    "运行 .venv/bin/python -B compare.py，脚本先按 1e-12 精度断言每个单元格，再打印下表。NaN 表示相关系数无定义，或计算保留了输入中的缺失值，绝不等同于 0。",
)}</p>
<div class="table-wrap" role="region" aria-label="{tr('Complete result table', '完整结果表')}" tabindex="0">
<table class="result-table">
<caption>{tr('Table 2. Complete output for base, ties, missing, paired and constant inputs. Rows counts input records; pairs counts rows with both score and return present.', '表 2. 基线、并列、缺失、配对与常数输入的完整输出。记录数是输入行数；配对数是分数与收益都非缺失的行数。')}</caption>
<thead><tr><th scope="col">{tr('Case', '情形')}</th><th scope="col" class="num">{tr('Rows', '记录')}</th><th scope="col" class="num">{tr('Pairs', '配对')}</th><th scope="col" class="num">Qlib IC</th><th scope="col" class="num">Qlib Rank IC</th><th scope="col" class="num">Alphalens</th><th scope="col" class="num">SciPy Pearson</th><th scope="col" class="num">SciPy Spearman</th></tr></thead>
<tbody>
<tr><th scope="row">base</th><td class="num">5</td><td class="num">5</td><td class="num">0.724820</td><td class="num">1.000000</td><td class="num">1.000000</td><td class="num">0.724820</td><td class="num">1.000000</td></tr>
<tr><th scope="row">ties</th><td class="num">5</td><td class="num">5</td><td class="num">0.842277</td><td class="num">0.974679</td><td class="num">0.974679</td><td class="num">0.842277</td><td class="num">0.974679</td></tr>
<tr><th scope="row">missing</th><td class="num">5</td><td class="num">4</td><td class="num">1.000000</td><td class="num">1.000000</td><td class="num">NaN</td><td class="num">NaN</td><td class="num">NaN</td></tr>
<tr><th scope="row">paired</th><td class="num">4</td><td class="num">4</td><td class="num">1.000000</td><td class="num">1.000000</td><td class="num">1.000000</td><td class="num">1.000000</td><td class="num">1.000000</td></tr>
<tr><th scope="row">constant</th><td class="num">5</td><td class="num">5</td><td class="num">NaN</td><td class="num">NaN</td><td class="num">NaN</td><td class="num">NaN</td><td class="num">NaN</td></tr>
</tbody>
</table>
</div>
<h3>{tr('What each row shows', '逐行看什么')}</h3>
<ul class="findings">
<li><strong>base (5 rows, 5 pairs):</strong> {tr(
    "rank order is perfect, so all three rank measures give 1.000000. Pearson stays at 0.724820 because A's 0.100 return is far above the next return, 0.003. A perfect ranking does not imply a linear relation.",
    "排序完全正确，所以三种秩相关都给出 1.000000。Pearson 仍为 0.724820，因为 A 的 0.100 收益远高于第二名的 0.003。排序完美不代表数值线性。",
)}</li>
<li><strong>ties (5 rows, 5 pairs):</strong> {tr(
    "B and C both score 60, so rank methods assign the average rank 3.5 in ascending order. Their returns differ (B 0.003, C 0.002), so rank IC falls to 0.974679. Pearson rises to 0.842277 because moving B's raw score from 80 to 60 changes the gaps between scores.",
    "B、C 分数同为 60，从低到高排，二者都取第 3 和第 4 名的平均值 3.5。两者收益仍不同（B 为 0.003，C 为 0.002），所以 Rank IC 降到 0.974679。Pearson 升到 0.842277，是因为 B 的原始分数从 80 改成 60 改变了数值间距，并未改变排序规则。",
)}</li>
<li><strong>missing (5 rows, 4 pairs):</strong> {tr(
    "A's 1D return is NaN. Qlib's pandas correlation drops that pair and reports 1.000000 for both IC and rank IC on B–E. Alphalens and SciPy propagate the NaN and return NaN.",
    "A 的 1D 收益是 NaN。Qlib 通过 pandas 相关函数跳过这一对，在 B–E 上给出 1.000000 的 IC 与 Rank IC。Alphalens 与 SciPy 把 NaN 传递出去，返回 NaN。",
)}</li>
<li><strong>paired (4 rows, 4 pairs):</strong> {tr(
    "dropping A before the call leaves B–E, which are perfectly linear in both raw values and ranks, so all five columns give 1.000000. The number is clean, but the universe changed: keep rows and pairs beside every result.",
    "调用前删去 A，只剩 B–E；其原始数值与名次都完全线性，所以五列全为 1.000000。结果虽然干净，股票池却变了：报告结果时要同时写明记录数与有效配对数。",
)}</li>
<li><strong>constant (5 rows, 5 pairs):</strong> {tr(
    "all scores are 60, so score variance is zero. Pearson and Spearman are undefined; every implementation returns NaN, not 0. The script suppresses the expected warnings for this case only.",
    "所有分数都是 60，分数方差为零。Pearson 与 Spearman 均无定义；所有实现都返回 NaN，而不是 0。脚本只对这个情形屏蔽了预期警告。",
)}</li>
</ul>
</section>

<section aria-labelledby="libraries-heading">
<h2 id="libraries-heading">{tr('Qlib, Alphalens Reloaded and SciPy: which call is which', 'Qlib、Alphalens Reloaded 与 SciPy：各算哪一列')}</h2>
<p>{tr(
    "The column names matter as much as the numbers. This is what each call does on the frame passed by compare.py.",
    "列名和数值一样重要。以下是 compare.py 把数据框传入各调用时，它们各自执行的计算。",
)}</p>
<ul class="findings">
<li><strong>Qlib calc_ic (qlib.contrib.eva.alpha):</strong> {tr(
    "groups by date and returns two values per date. The first uses pandas Series.corr, which is Pearson IC; the second uses corr(method=\"spearman\"), which is Rank IC. Pandas correlation keeps pairwise-complete observations, so the missing case drops A and still returns 1.000000 instead of NaN.",
    "按日期分组，每个日期返回两个值。第一个用 pandas 的 Series.corr，即 Pearson IC；第二个用 corr(method=\"spearman\")，即 Rank IC。pandas 相关函数按有效配对计算，所以缺失情形会跳过 A，仍返回 1.000000，而不是 NaN。",
)}</li>
<li><strong>Alphalens Reloaded factor_information_coefficient:</strong> {tr(
    "computes Spearman rank correlation per date, despite the generic function name IC. It expects a MultiIndex and forward-return columns, calls SciPy spearmanr, and does not drop NaN first. On the base and ties cases it matches Qlib Rank IC and SciPy Spearman.",
    "虽然函数名只写 IC，实际按日期计算 Spearman 秩相关。它要求 MultiIndex 与前向收益列，内部调用 SciPy 的 spearmanr，不会预先删除 NaN。在基线与并列情形，它与 Qlib Rank IC、SciPy Spearman 一致。",
)}</li>
<li><strong>SciPy pearsonr and spearmanr:</strong> {tr(
    "run directly on the five score and return values. pearsonr uses raw values; spearmanr ranks both series and assigns average ranks to ties. Neither drops NaN, and both return NaN for a missing value or a constant input; compare.py takes .statistic, not p-values.",
    "直接作用于五个分数与收益值。pearsonr 使用原始数值；spearmanr 对两组值分别排秩，并列取平均名次。两者都不删除 NaN；遇到缺失值或常数输入返回 NaN。compare.py 只取 .statistic，不使用 p 值。",
)}</li>
<li><strong>compare.py as a regression check:</strong> {tr(
    "uses np.testing.assert_allclose with atol=1e-12, rtol=0 and equal_nan=True to verify every expected cell, suppressing warnings only when the constant case intentionally triggers zero-variance warnings. It checks software semantics, not investment performance.",
    "用 np.testing.assert_allclose（atol=1e-12、rtol=0、equal_nan=True）核对每个期望值，只在常数情形有意触发零方差警告时屏蔽提示。它检验的是软件口径，不是投资表现。",
)}</li>
</ul>
</section>

<section aria-labelledby="evidence-heading">
<h2 id="evidence-heading">{tr('Which IC should I report?', '读到报告里的 IC，先问什么？')}</h2>
<p>{tr(
    'Ask which correlation was used and how many stocks contributed. If you buy only the top 50, also compare their net return with the benchmark. Correctly ordering the rest of the universe may never change a single trade.',
    '先问用的是原始分数还是排名，再问当天有多少只股票参与计算。如果你只买前 50 只，还要单独看这 50 只扣费后能否跑赢基准。即使剩下几千只股票的排名都改善了，你的持仓也可能一只都没换。',
)}</p>
</section>

<section aria-labelledby="reproduce-heading">
<h2 id="reproduce-heading">{tr('Reproduce and tested versions', '复现与测试版本')}</h2>
<p>{tr(
    "From the repository root on Linux with CPython 3.11:",
    "在 Linux 上用 CPython 3.11，从仓库根目录运行：",
)}</p>
<pre tabindex="0"><code>.venv/bin/python -B compare.py</code></pre>
<p>{tr(
    "Tested stack (requirements.txt pins): pyqlib 0.9.7 · alphalens-reloaded 0.4.6 · scipy 1.14.1 · pandas 2.2.3 · numpy 1.26.4.",
    "测试版本（requirements.txt 锁定）：pyqlib 0.9.7 · alphalens-reloaded 0.4.6 · scipy 1.14.1 · pandas 2.2.3 · numpy 1.26.4。",
)}</p>
<p>{tr(
    'Source and assertions: ', '源码与断言：',
)}<a href="{code_url}">compare.py {tr('on GitHub', '（GitHub）')}</a>. {tr(
    "The script uses one synthetic date, checks all five cases and prints the values shown above. See the repository README for installation steps.",
    "脚本只使用一个合成交易日，校验五种情形并打印上面的数值。安装步骤见仓库首页。",
)}</p>
</section>
</article>

<aside class="sidebar" aria-labelledby="terms-heading">
<h2 id="terms-heading">{tr('Glossary entry points', '本章术语入口')}</h2>
<ul class="terms">{sidebar_items}</ul>
<p class="more"><a href="./{glossary}">{tr('All glossary terms →', '查看全部术语 →')}</a></p>
</aside>
</main>

<footer class="colophon">
<p>{site} · {tr('Teaching notes with synthetic inputs only.', '仅使用合成输入的教学笔记。')}</p>
<p>{tr('Not live trading or investment advice.', '非实盘，不构成投资建议。')}</p>
</footer>
</body></html>'''

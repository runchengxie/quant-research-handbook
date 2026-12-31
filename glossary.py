"""Build both editions from the same UTF-8 glossary. No browser fetch required."""

from html import escape
from pathlib import Path


SUBJECTS = (
    ("Factor analysis", "因子分析"),
    ("Machine learning", "机器学习"),
    ("Statistics", "统计推断"),
    ("Validation and overfitting", "验证与防过拟合"),
    ("Portfolio returns", "组合与收益"),
    ("Risk", "风险"),
    ("Execution and capacity", "交易与容量"),
    ("Alternative data", "另类数据"),
    ("Fundamentals", "基本面"),
)


def render(zh: bool) -> str:
    """Return a complete page. Keep term anchors identical in either language."""
    def tr(en, cn):
        return cn if zh else en

    root = Path(__file__).resolve().parent / "terms"
    subjects, options, sections = [], [], []
    ids = {"query", "category", "clear", "count", "switch", "empty", "lookup"}
    total = 0
    for index, names in enumerate(SUBJECTS, 1):
        key = f"{index:02d}"
        title = tr(*names)
        path = root / f"{key}.tsv"
        terms = []
        ids.add(f"subject-{key}")
        for line_no, row in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not row.strip():
                continue
            fields = [part.strip() for part in row.split("\t")]
            if len(fields) != 5 or not all(fields):
                raise ValueError(f"{path.name}:{line_no}: expected five populated fields")
            slug, en, cn, en_def, cn_def = map(escape, fields)
            if slug in ids or any(c.isspace() for c in slug):
                raise ValueError(f"{path.name}:{line_no}: invalid or duplicate id {slug!r}")
            ids.add(slug)
            terms.append(f'''<div id="{slug}" class="entry">
<dt><a href="#{slug}">{tr(en, cn)}</a><span lang="{tr('zh-CN', 'en')}">{tr(cn, en)}</span></dt>
<dd>{tr(en_def, cn_def)}</dd></div>''')
        if not terms:
            raise ValueError(f"{path.name}: empty subject")
        total += len(terms)
        subjects.append(f'<a href="#subject-{key}">{title}</a>')
        options.append(f'<option value="{key}">{title} ({len(terms)})</option>')
        sections.append(f'''<section id="subject-{key}" data-category="{key}">
<h2><small>{key}</small> {title}</h2><dl>{''.join(terms)}</dl>
<a class="top" href="#lookup">↑ {tr('Back to search', '回到检索')}</a></section>''')

    name = tr("Quant Research Handbook", "量化研究手册")
    heading = tr("Glossary", "量化术语表")
    home = tr("./index.html", "./index.zh-CN.html")
    other = tr("en", "zh-CN")
    target = tr("zh-CN", "en")
    return f'''<!doctype html>
<html lang="{other}"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{heading} · {name}</title>
<script src="theme.js"></script>
<link rel="stylesheet" href="glossary.css"><link rel="stylesheet" href="theme.css"><script defer src="search.js"></script></head>
<body><header><a href="{home}">{name}</a>
<span class="header-tools"><button id="theme-toggle" type="button" title="{tr('Theme: System. Switch to Light', '主题：跟随系统。点击切换到浅色')}" aria-label="{tr('Theme: System. Switch to Light', '主题：跟随系统。点击切换到浅色')}">{tr('System', '跟随系统')}</button>
<a id="switch" lang="{target}" hreflang="{target}" href="{tr('glossary.zh-CN.html', 'glossary.html')}">{tr('简体中文', 'English')}</a></span></header>
<main><div id="lookup" class="intro"><h1>{heading}</h1>
<p>{tr(f'{total} terms in {len(sections)} subjects. Select a term to link to its definition.', f'共 {len(sections)} 类，{total} 个词条。点击术语名称即可定位并收藏。')}</p>
<noscript><nav>{' · '.join(subjects)}</nav></noscript></div>
<div role="search" hidden aria-label="{tr('Glossary search', '术语检索')}">
<label><span class="field-label">{tr('English, Chinese or abbreviation', '中文、英文或缩写')}</span><input type="search" id="query" placeholder="{tr('e.g. Rank IC, DSR, 回撤', '例如 回撤、Rank IC、DSR')}" autocomplete="off"></label>
<label><span class="field-label">{tr('Subject', '分类')}</span><select id="category"><option value="">{tr('All subjects', '全部分类')}</option>{''.join(options)}</select></label>
<button id="clear" type="button">{tr('Reset', '清空')}</button>
<output id="count" aria-live="polite"></output></div>
<p id="empty" hidden>{tr('No matches. Try a shorter term or reset the subject.', '未找到匹配项。请缩短关键词或清空分类。')}</p>
{''.join(sections)}</main></body></html>'''

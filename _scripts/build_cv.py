"""Rebuild both CV downloads with Python 3.10+ and pip install reportlab fonttools brotli PyYAML.

The one-page selection is editorial. The full CV reads the Markdown lists in
_pages/cv-full.md and the six Jekyll collections. Both use the site's fonts.
"""
import re
from datetime import date
from functools import lru_cache
from io import BytesIO
from pathlib import Path
from urllib.parse import urljoin
from xml.sax.saxutils import escape

import yaml
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont as ReportFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import Paragraph

ROOT = Path(__file__).resolve().parents[1]
CONFIG = yaml.safe_load((ROOT / '_config.yml').read_text())
SITE, AUTHOR = CONFIG['url'], CONFIG['author']
INK, SLATE, STEEL, ORANGE = map(HexColor, ['#111218', '#4F5D75', '#7888A5', '#EF8354'])
WIDTH, HEIGHT = A4
LEFT, RIGHT = 42, WIDTH - 42
BODY = LEFT + 92

def register_fonts():
    for key, name, weight in [('Heading', 'Montserrat', 700), ('Text', 'IBMPlexSans', 400),
                              ('Strong', 'IBMPlexSans', 600)]:
        font = TTFont(ROOT / 'assets/fonts' / f'{name}.woff2', recalcTimestamp=False)
        font.flavor = None
        axes = {a.axisTag: a.defaultValue for a in font['fvar'].axes}
        buf = BytesIO()
        instantiateVariableFont(font, dict(axes, wght=weight), updateFontNames=True).save(buf)
        buf.seek(0)
        pdfmetrics.registerFont(ReportFont(key, buf))

def records(group):
    items = []
    for path in sorted((ROOT / f'_{group}').glob('*.md')):
        _, metadata, body = path.read_text().split('---\n', 2)
        item = yaml.safe_load(metadata)
        item.setdefault('permalink', f'/{group}/{path.stem}/')
        for field in ('date', 'end_date'):
            if isinstance(item.get(field), str):
                item[field] = date.fromisoformat(item[field])
        if group == 'teaching':
            role = re.search(r'\*\*Role\*\*: (.+)', body)
            if role:
                item['teaching_role'] = role.group(1).removesuffix('<br>').strip().replace('Teaching Assistant', 'Teaching assistant')
        items.append(item)
    return sorted(items, key=lambda x: str(x.get('date', '')), reverse=True)

@lru_cache
def cv_sections():
    md = (ROOT / '_pages/cv-full.md').read_text()
    return dict(part.split('\n', 1) for part in re.split(r'^## ', md, flags=re.M)[1:])

def entries(section):
    """Read top-level bullets and their continuation lines from the full CV."""
    for item in re.findall(r'^- (.*(?:\n  .*)*)', cv_sections()[section], flags=re.M):
        item = re.sub(r'\[([^]]+)\]\([^)]+\)', r'\1', item).replace(' Event page', '')
        item = re.sub(r'[*_]', '', item.replace('<br>', '')).replace('–', '-').replace('—', '-')
        yield [s.strip().removeprefix('- ') for s in item.splitlines() if s.strip()]

def paper(item, role=None):
    year = str(item.get('publication_year', item['date'].year))
    authors = item['authors']
    venue = item.get('venue') or ('arXiv' if 'arxiv' in item['paperurl'] else 'Preprint')
    details = f'{venue}\n{authors}'
    if role:
        venue = venue.replace('Learning Meaningful Representations of Life (LMRL) Workshop at ICLR 2026',
                              'ICLR, LMRL Workshop')
        details = f'{venue} · {role}'
    elif item['category'] == 'Preprints' and venue != 'Preprint':
        details = f'{venue} preprint\n{authors}'
    return year, item['title'], details, item['paperurl']

def activity(item):
    start = item['date']
    where = ' · '.join(v for v in [item.get('venue'), item.get('location')] if v and v != item['title'])
    kind = {'Master course': "Master’s course", 'Master Thesis': "Master’s thesis",
            'Bachelor Thesis': "Bachelor’s thesis"}.get(item['type'], item['type'])
    if item['collection'] == 'events':
        detail = f"{item.get('role', kind)} · {item['location']}"
    else:
        detail = ' · '.join(v for v in [kind, item.get('teaching_role'), where] if v)
    when = start.strftime('%d %b %Y').lstrip('0')
    if item.get('end_date'):
        end = item['end_date']
        when = f"{start.day}-{end.day} {end:%b %Y}" if start.month == end.month else f"{start:%b} - {end:%b %Y}"
    return when, item['title'], detail, item['permalink']

def short_cv(papers):
    by_url = {item['permalink']: item for item in papers}
    selected = [('2026-vfms-electron-microscopy', 'First author'),
                ('2026-globias-reproducibility', 'Last author'), ('2023-deepimagej', 'First author')]
    return [[
        ('Research appointments', [
            ('2025 - present', 'Postdoctoral researcher, University of Zurich',
             'Uhlmann Lab, Department of Molecular Life Sciences', 'https://www.mls.uzh.ch/en/research/uhlmann.html'),
            ('2023 - 2025', 'Postdoctoral researcher, Universidad Carlos III de Madrid and IISGM',
             'Bioengineering Department · AI4Life, BioImage Model Zoo, deepImageJ and SAMJ'),
            ('2023', 'Visiting researcher, KTH and SciLifeLab, Stockholm', 'AICell Lab, hosted by Wei Ouyang'),
        ]),
        ('Education', [
            ('2022', 'PhD in Computer Science and Technology, cum laude', 'Universidad Carlos III de Madrid'),
            ('2020', 'MSc in Cybersecurity, Universidad Carlos III de Madrid'),
            ('2019', 'BSc in Telematics Engineering, Universitat de les Illes Balears'),
        ]),
        ('Selected publications', [paper(by_url[f'/publication/{slug}'], role) for slug, role in selected]),
        ('Software, teaching and leadership', [
            ('Software', 'Co-developer of SAMJ for interactive image annotation in Fiji',
             'Contributor to deepImageJ, BioImage Model Zoo and BioImage.IO Chatbot.', '/software/'),
            ('Teaching', 'Teaching assistant at HHMI Janelia and ZIDAS, EPFL',
             'Mentored undergraduate researchers and co-supervised a bachelor’s thesis at UC3M.', '/teaching/'),
            ('Open science', 'Led a reproducibility study group at the GloBIAS workshop',
             'Co-organised the AI4Life workshop and hackathon in Madrid.', '/events/'),
        ]),
        ('Selected distinctions', [
            ('2026', 'Selected to represent the University of Zurich at GYSS 2027, Singapore',
             '', '/events/2027-gyss-singapore'),
            ('2025', 'MSCA Postdoctoral Fellowship Seal of Excellence, European Commission'),
            ('2023', 'UC3M Mobility Grant for a research stay at KTH and SciLifeLab'),
        ]),
    ]]

def full_cv(papers):
    jobs, awards, degrees = [], [], []
    for first, *rest in entries('Professional History'):
        job, when = first.split(': ', 1)
        details = [re.sub(r'^(Where|Field|Focus|Projects?): ', '', line)
                   .replace('PI: ', 'With ').replace('Supervisor: ', 'Supervised by ')
                   .replace('Supervisors: ', 'Supervised by ') for line in rest]
        when = when.replace('Sept ', 'Sep ').replace(' - ', ' -\n')
        jobs.append((when, job, '\n'.join([details[0].replace('; and', ' and'), ' · '.join(details[1:])])))
    for first, *rest in entries('Awards, Fellowships & Grants'):
        title, sponsor = first.rsplit(' - ', 1)
        year, funder = sponsor.split(', ', 1)
        awards.append((year, title, ' · '.join([funder, *rest])))
    for line, in entries('Academic Background'):
        degree, institution, year = line.rsplit(', ', 2)
        degrees.append((year, degree, institution))
    papers_by_type = {}
    for item in papers:
        papers_by_type.setdefault(item['category'], []).append(paper(item))
    journals = sorted(papers_by_type.pop('Peer-review Journals'), key=lambda p: p[0], reverse=True)
    talks = [activity(item) for item in records('talks')]
    midpoint = len(talks) // 2
    software = [(item['role'], item['title'], item['excerpt'], item['permalink'])
                for item in sorted(records('software'), key=lambda x: x['order'])]
    writing = [(item['category'], item['title'], item['excerpt'], item['permalink']) for item in records('portfolio')]
    theses = [(line[1].rsplit(', ', 1)[-1], line[0], line[1].rsplit(', ', 1)[0] + ' · ' + line[2])
              for line in entries('Dissertations')]
    journals_reviewed = ', '.join(line[0] for line in entries('Academic Service'))
    training = []
    for label in ('Courses', 'Languages'):
        values = [line for line, in entries('Training & Certifications')
                  if (' Level ' in line) == (label == 'Languages')]
        training.extend((label if not idx else '', '', value) for idx, value in enumerate(values))
    other = []
    for section in ['Other Recognition', 'Other Experience']:
        rows = []
        for line, in entries(section):
            year = re.search(r'\b((?:[A-Za-z]+-[A-Za-z]+ )?\d{4}(?:-\d{4})?)', line)
            label = year.group(1) if year else ''
            rows.append((label, '', line.removesuffix(', ' + label).removesuffix(', video')))
        other.append((section.capitalize(), rows))
    return [
        [('Professional experience', jobs), ('Education', degrees), ('Distinctions and grants', awards)],
        [('Journal articles', journals)],
        [(key.capitalize(), rows) for key, rows in papers_by_type.items()],
        [('Software and resources', software), ('Teaching and mentoring', [activity(i) for i in records('teaching')])],
        [('Talks, lectures and posters', talks[:midpoint])],
        [('Talks, lectures and posters', talks[midpoint:])],
        [('Scientific meetings and events', [activity(i) for i in records('events')]), ('Writing and outreach', writing)],
        [('Peer review', [('Journals', '', journals_reviewed)]), ('Dissertations', theses),
         ('Training and certifications', training), *other],
    ]

def para(text, font, size, colour, width):
    content = escape(text).replace('\n', '<br/>')
    if font == 'Text':
        content = content.replace(AUTHOR['name'], f'<font name="Strong">{AUTHOR["name"]}</font>')
    p = Paragraph(content, ParagraphStyle('p', fontName=font, fontSize=size, leading=size * 1.26,
                                         textColor=colour))
    p.wrap(width, HEIGHT)
    return p

def link(c, url, x, y, w, h):
    c.linkURL(urljoin(SITE, url), (x, y, x + w, y + h), relative=0, thickness=0)

def frame(c, mode, page, total):
    name = AUTHOR['name']
    c.setFillColor(INK)
    if page == 1:
        c.setFont('Heading', 24)
        c.drawString(LEFT, HEIGHT - 59, name + ', PhD')
        c.setFont('Strong', 12)
        c.setFillColor(SLATE)
        c.drawString(LEFT, HEIGHT - 80, 'Postdoctoral researcher in computational bioimage analysis · University of Zurich')
        x = LEFT
        c.setFont('Text', 10)
        for label, url in [(AUTHOR['email'], 'mailto:' + AUTHOR['email']), ('Google Scholar', AUTHOR['googlescholar']),
                           ('ORCID', AUTHOR['orcid']), ('GitHub', 'https://github.com/' + AUTHOR['github'])]:
            w = c.stringWidth(label)
            c.drawString(x, HEIGHT - 99, label)
            link(c, url, x, HEIGHT - 102, w, 14)
            x += w + 23
        y = HEIGHT - 114
        intro = para('I study how well vision foundation models transfer across microscopy datasets and '
                     'develop open-source tools for reproducible image analysis.', 'Text', 10.8, INK, RIGHT - LEFT)
        intro.drawOn(c, LEFT, y - intro.height)
        y -= intro.height + 15
    else:
        c.setFont('Heading', 11)
        c.drawString(LEFT, HEIGHT - 42, name)
        c.setFont('Strong', 10)
        c.setFillColor(SLATE)
        c.drawRightString(RIGHT, HEIGHT - 42, 'University of Zurich')
        y = HEIGHT - 60
    c.setStrokeColor(STEEL)
    c.setLineWidth(0.5)
    c.line(LEFT, 50, RIGHT, 50)
    c.setFillColor(SLATE)
    c.setFont('Strong', 9)
    c.drawString(LEFT, 33, SITE.removeprefix('https://') + '/cv/')
    link(c, '/cv/', LEFT, 30, 150, 15)
    c.drawRightString(RIGHT, 33, f'{mode.capitalize()} CV   /   {page} of {total}')
    return y

def row(label, title, details='', url=''):
    left = para(label, 'Strong', 9.5, SLATE, BODY - LEFT - 10)
    right = []
    if title:
        right.append(para(title, 'Strong', 10.7, INK, RIGHT - BODY))
    if details:
        right.append(para(details, 'Text', 9.9, SLATE if title else INK, RIGHT - BODY))
    height = max(left.height, sum(p.height for p in right))
    return height, left, right, url

def paginate(sections, capacity):
    """Keep complete entries together as the archive grows."""
    used, page = 0, []
    for title, items in sections:
        rows = [row(*item) for item in items]
        while rows:
            count, height = 0, 32
            for h, *_ in rows:
                if used + height + h + 4 > capacity:
                    break
                count += 1
                height += h + 4
            if not count and not page:
                raise ValueError(f'CV entry too long in {title}')
            if count:
                page.append((title, rows[:count]))
                used += height
                rows = rows[count:]
            if rows:
                yield page
                used, page, capacity = 0, [], HEIGHT - 111
    if page:
        yield page

def render(mode, pages):
    path = ROOT / 'files' / f'Caterina-Fuster-Barcelo-CV-{mode}.pdf'
    c = Canvas(str(path), pagesize=A4, invariant=True, initialFontName='Text')
    c.setTitle(f"{AUTHOR['name']} | {mode.capitalize()} CV")
    c.setAuthor(AUTHOR['name'])
    pages = [sheet for i, sections in enumerate(pages)
             for sheet in paginate(sections, HEIGHT - (208 if i == 0 else 111))]
    if mode == 'short' and len(pages) > 1:
        raise ValueError('Reduce the selection to keep the short CV on one page.')
    for page, blocks in enumerate(pages, 1):
        y = frame(c, mode, page, len(pages))
        heights = [r[0] for title, rows in blocks for r in rows]
        gap = (y - 59 - sum(heights) - len(blocks) * 32 + 8) / len(heights)
        print(f'{mode} {page}: {len(heights)} entries, {gap:.1f} pt spacing')
        gap = min(gap, 18)
        for index, (title, rows) in enumerate(blocks):
            if index:
                y -= 8
            key = f'{page}.{index}'
            c.bookmarkHorizontalAbsolute(key, y + 6)
            c.addOutlineEntry(title, key)
            c.setFillColor(ORANGE)
            c.rect(LEFT, y - 10, 15, 2.8, stroke=0, fill=1)
            c.setFillColor(SLATE)
            c.setFont('Heading', 13.8)
            c.drawString(LEFT + 22, y - 14, title)
            y -= 24
            for height, label, content, url in rows:
                label.drawOn(c, LEFT, y - label.height)
                top = y
                for p in content:
                    top -= p.height
                    p.drawOn(c, BODY, top)
                if url:
                    link(c, url, BODY, y - height, RIGHT - BODY, height)
                y -= height + gap
        c.showPage()
    c.save()

if __name__ == '__main__':
    register_fonts()
    publications = records('publications')
    render('short', short_cv(publications))
    render('full', full_cv(publications))

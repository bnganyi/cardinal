"""Editable Word and PowerPoint templates. Built with python-docx / python-pptx from the same artwork PNGs the release ships."""
import re, copy
from assets import *
import assets as A
from docx import Document
from docx.shared import Pt, Mm, RGBColor, Emu
from docx.enum.text import WD_COLOR_INDEX, WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pptx import Presentation
from pptx.util import Inches, Pt as PPt, Emu as PEmu
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.opc.constants import RELATIONSHIP_TYPE as RT
from lxml import etree

HEAD = 'Sora Medium'; BODY = 'Inter'; BODYB = 'Inter SemiBold'
def rgb(h): return RGBColor.from_string(h.lstrip('#').upper())
def prgb(h): return PRGB.from_string(h.lstrip('#').upper())
MUT = '#475467'; RULE = '#D0D5DD'
IMG = lambda name: os.path.join(R, 'wordmark', 'png', name)

# ------------------------------------------------------------------ DOCX helpers
def set_font(style_or_run, name, size=None, color=None, bold=None):
    f = style_or_run.font; f.name = name
    rpr = style_or_run.element.get_or_add_rPr() if hasattr(style_or_run.element, 'get_or_add_rPr') else style_or_run.element.rPr
    rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.insert(0, rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), name)
    if size: f.size = Pt(size)
    if color: f.color.rgb = rgb(color)
    if bold is not None: f.bold = bold

def tracking(run, twips):   # character spacing in 1/20 pt
    sp = OxmlElement('w:spacing'); sp.set(qn('w:val'), str(twips)); run._r.get_or_add_rPr().append(sp)

def add_text(p, text, **kw):
    """Add text; any [bracketed placeholder] is highlighted yellow so it cannot be missed."""
    for part in re.split(r'(\[[^\]]+\])', text):
        if not part: continue
        r = p.add_run(part)
        if kw.get('font'): set_font(r, kw['font'], kw.get('size'), kw.get('color'), kw.get('bold'))
        if part.startswith('[') and part.endswith(']'): r.font.highlight_color = WD_COLOR_INDEX.YELLOW
    return p

def shade(cell, hexv):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), hexv.lstrip('#')); tcPr.append(sh)

def cell_borders(table, color=RULE):
    tbl = table._tbl; tblPr = tbl.tblPr; b = OxmlElement('w:tblBorders')
    for e in ('top', 'bottom', 'insideH'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'single'); x.set(qn('w:sz'), '4'); x.set(qn('w:color'), color.lstrip('#')); b.append(x)
    for e in ('left', 'right', 'insideV'):
        x = OxmlElement(f'w:{e}'); x.set(qn('w:val'), 'nil'); b.append(x)
    tblPr.append(b)

def page_field(p, size=7.5):
    for t, txt in (('begin', None), (None, ' PAGE '), ('end', None)):
        r = p.add_run(); set_font(r, BODY, size, MUT)
        if t: fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), t); r._r.append(fc)
        else: it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = txt; r._r.append(it)

def base_doc():
    d = Document(); s = d.sections[0]
    s.page_width, s.page_height = Mm(210), Mm(297); s.left_margin = s.right_margin = Mm(25); s.top_margin = Mm(30); s.bottom_margin = Mm(24); s.header_distance = Mm(14); s.footer_distance = Mm(12)
    st = d.styles
    set_font(st['Normal'], BODY, 10, MID); st['Normal'].paragraph_format.space_after = Pt(6); st['Normal'].paragraph_format.line_spacing = 1.25
    for name, size, before, after in (('Title', 30, 0, 8), ('Heading 1', 18, 18, 6), ('Heading 2', 13, 14, 4), ('Heading 3', 11, 10, 3)):
        set_font(st[name], HEAD, size, MID, False); st[name].paragraph_format.space_before = Pt(before); st[name].paragraph_format.space_after = Pt(after); st[name].paragraph_format.keep_with_next = True
    # remove the default Word Title bottom border
    pPr = st['Title'].element.get_or_add_pPr()
    for b in pPr.findall(qn('w:pBdr')): pPr.remove(b)
    for nm in ('List Bullet', 'List Number'): set_font(st[nm], BODY, 10, MID)
    for nm in ('Header', 'Footer'): st[nm].paragraph_format.tab_stops.clear_all()
    return d

def logo_header(section, first=True, doc_title='[Document title]'):
    section.different_first_page_header_footer = True
    h = section.header; p = h.paragraphs[0]; p.text = ''
    p.add_run().add_picture(IMG('cardinal-wordmark-full-colour-960w.png'), width=Mm(34))
    p.paragraph_format.tab_stops.add_tab_stop(Mm(160), WD_TAB_ALIGNMENT.RIGHT)
    r = p.add_run('\t'); add_text(p, doc_title, font=BODY, size=8, color=MUT)
    for ftr, show_page in ((section.footer, True), (section.first_page_footer, False)):
        fp = ftr.paragraphs[0]; fp.text = ''
        add_text(fp, '[Registered legal name \u2013 confirm before use] \u00b7 [Registration number] \u00b7 [website]', font=BODY, size=7.5, color=MUT)
        if show_page:
            fp.paragraph_format.tab_stops.add_tab_stop(Mm(160), WD_TAB_ALIGNMENT.RIGHT); fp.add_run('\t'); page_field(fp)

def build_proposal(path):
    d = base_doc(); s = d.sections[0]; logo_header(s)
    # first-page header: larger wordmark
    fh = s.first_page_header.paragraphs[0]; fh.text = ''; fh.add_run().add_picture(IMG('cardinal-wordmark-full-colour-960w.png'), width=Mm(52))
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(120)
    p = d.add_paragraph(); r = p.add_run('PROPOSAL'); set_font(r, 'Sora', 8, MID); tracking(r, 40)
    p = d.add_paragraph(style='Title'); add_text(p, '[Proposal title]', font=HEAD, size=30, color=MID)
    p = d.add_paragraph(); add_text(p, '[Client name] \u00b7 [Month Year]', font=BODY, size=12, color=MUT)
    p = d.add_paragraph(); p.paragraph_format.space_before = Pt(180); add_text(p, 'Confidential. Prepared for [recipient]. Not for onward distribution.', font=BODY, size=8.5, color=MUT)
    d.add_page_break()
    d.add_heading('1  Summary', 1); add_text(d.add_paragraph(), '[One paragraph: what we propose, for whom, and the outcome the client can expect. Inter Regular 10 pt on 12.5 pt, Midnight on white.]')
    d.add_heading('2  Scope', 1); d.add_heading('2.1  What is included', 2)
    for t in ('[Deliverable one]', '[Deliverable two]', '[Deliverable three]'): add_text(d.add_paragraph(style='List Bullet'), t)
    d.add_heading('2.2  Timeline and investment', 2)
    t = d.add_table(rows=4, cols=3); cell_borders(t)
    for j, hd in enumerate(('Phase', 'Period', 'Fee')):
        c = t.rows[0].cells[j]; shade(c, MID); c.paragraphs[0].text = ''; r = c.paragraphs[0].add_run(hd); set_font(r, BODYB, 8.5, '#FFFFFF')
    for i in range(1, 4):
        for j, v in enumerate((f'[Phase {i}]', '[Dates]', '[Amount]')):
            c = t.rows[i].cells[j]; c.paragraphs[0].text = ''; add_text(c.paragraphs[0], v, font=BODY, size=9, color=MID)
    d.add_paragraph()
    d.add_heading('3  Approach', 1); add_text(d.add_paragraph(), '[Describe the approach. Use Heading 2 for sub-sections. Use bullet lists for no more than six items.]')
    d.add_heading('4  Next steps', 1); add_text(d.add_paragraph(style='List Number'), '[First step]'); add_text(d.add_paragraph(style='List Number'), '[Second step]')
    d.core_properties.title = 'Cardinal proposal template (release candidate)'; d.core_properties.author = 'Cardinal'
    d.save(path)

def build_letterhead(path):
    d = base_doc(); s = d.sections[0]; logo_header(s, doc_title='')
    fh = s.first_page_header.paragraphs[0]; fh.text = ''; fh.add_run().add_picture(IMG('cardinal-wordmark-full-colour-960w.png'), width=Mm(44))
    for t in ('[Date]', '', '[Recipient name]\n[Recipient organisation]\n[Address]', '', '[Subject line]', '', 'Dear [name],', '[Body text. Inter Regular, 10 pt, Midnight on white.]', 'Yours sincerely,', '', '[Signatory]\n[Title]'):
        p = d.add_paragraph(); add_text(p, t, font=(BODYB if t == '[Subject line]' else BODY), size=10, color=MID)
    d.core_properties.title = 'Cardinal letterhead template (release candidate)'; d.core_properties.author = 'Cardinal'
    d.save(path)

# ------------------------------------------------------------------ PPTX
NS = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main', 'p': 'http://schemas.openxmlformats.org/presentationml/2006/main', 'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def q(tag): p, t = tag.split(':'); return '{%s}%s' % (NS[p], t)

def set_theme(prs):
    part = prs.slide_master.part.part_related_by(RT.THEME); root = etree.fromstring(part.blob)
    cs = root.find('.//a:clrScheme', NS); cs.set('name', 'Cardinal')
    vals = dict(dk1=MID, lt1='FFFFFF', dk2=MID, lt2=MIST.lstrip('#'), accent1=MID, accent2=PCOL['people'], accent3=PCOL['accord'], accent4=PCOL['connect'], accent5=PCOL['trade'], accent6=PCOL['procurement'], hlink='175CD3', folHlink='5925DC')
    for k, v in vals.items():
        el = cs.find(f'a:{k}', NS)
        for ch in list(el): el.remove(ch)
        etree.SubElement(el, q('a:srgbClr')).set('val', v.lstrip('#').upper())
    fs = root.find('.//a:fontScheme', NS); fs.set('name', 'Cardinal')
    fs.find('a:majorFont/a:latin', NS).set('typeface', HEAD); fs.find('a:minorFont/a:latin', NS).set('typeface', BODY)
    root.find('.//a:themeElements', NS).getparent().set('name', 'Cardinal')
    part._blob = etree.tostring(root, xml_declaration=True, encoding='UTF-8', standalone=True)

def ph_style(shape, size=None, color=None, font=None, bold=None, caps=False):
    tx = shape._element.find(q('p:txBody')); ls = tx.find(q('a:lstStyle'))
    for ch in list(ls): ls.remove(ch)
    l1 = etree.SubElement(ls, q('a:lvl1pPr')); l1.set('marL', '0'); l1.set('indent', '0'); l1.set('algn', 'l'); etree.SubElement(l1, q('a:buNone'))
    d = etree.SubElement(l1, q('a:defRPr'))
    if size: d.set('sz', str(int(size * 100)))
    if bold is not None: d.set('b', '1' if bold else '0')
    if color: sf = etree.SubElement(d, q('a:solidFill')); etree.SubElement(sf, q('a:srgbClr')).set('val', color.lstrip('#').upper())
    if font: etree.SubElement(d, q('a:latin')).set('typeface', font)

def pic_xml(part_owner, path, x, y, w, name):
    img, rid = part_owner.part.get_or_add_image_part(path); from PIL import Image; iw, ih = Image.open(path).size
    h = int(w * ih / iw)
    xml = (f'<p:pic xmlns:p="{NS["p"]}" xmlns:a="{NS["a"]}" xmlns:r="{NS["r"]}"><p:nvPicPr><p:cNvPr id="{900 + abs(hash(name)) % 90}" name="{name}" descr="Cardinal"/><p:cNvPicPr><a:picLocks noChangeAspect="1"/></p:cNvPicPr><p:nvPr userDrawn="1"/></p:nvPicPr>'
           f'<p:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></p:blipFill><p:spPr><a:xfrm><a:off x="{x}" y="{y}"/><a:ext cx="{w}" cy="{h}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></p:spPr></p:pic>')
    return etree.fromstring(xml)

def layout_bg(layout, hexv):
    layout.background.fill.solid(); layout.background.fill.fore_color.rgb = prgb(hexv)

def place(ph, l, t, w, h): ph.left, ph.top, ph.width, ph.height = PEmu(l), PEmu(t), PEmu(w), PEmu(h)
IN = 914400

def build_deck(path):
    prs = Presentation(); prs.slide_width = PEmu(int(13.333 * IN)); prs.slide_height = PEmu(int(7.5 * IN)); set_theme(prs)
    keep = ('Title Slide', 'Title and Content', 'Section Header', 'Two Content', 'Title Only', 'Blank')
    for lay in list(prs.slide_layouts):
        if lay.name not in keep: prs.slide_layouts.remove(lay)
    L = {l.name: l for l in prs.slide_layouts}; M = prs.slide_master
    LOGO_L = IMG('cardinal-wordmark-full-colour-960w.png'); LOGO_D = IMG('cardinal-wordmark-reversed-960w.png')
    # master: title, body positions and sizes; logo bottom-left
    for sh in M.placeholders:
        t = sh.placeholder_format.type
        n = str(t)
        if 'TITLE' in n: place(sh, .8 * IN, .55 * IN, 11.7 * IN, 1.0 * IN)
        elif 'BODY' in n: place(sh, .8 * IN, 1.85 * IN, 11.7 * IN, 4.5 * IN)
        elif 'DATE' in n: place(sh, 7.4 * IN, 6.95 * IN, 2.0 * IN, .3 * IN)
        elif 'FOOTER' in n: place(sh, 3.4 * IN, 6.95 * IN, 3.8 * IN, .3 * IN)
        elif 'SLIDE_NUMBER' in n: place(sh, 11.6 * IN, 6.95 * IN, .93 * IN, .3 * IN)
    ph_t = [s for s in M.placeholders if 'TITLE' in str(s.placeholder_format.type)][0]; ph_style(ph_t, 30, MID, HEAD, False)
    ph_b = [s for s in M.placeholders if 'BODY' in str(s.placeholder_format.type)][0]
    # body: Inter 18pt, bullets kept
    tx = ph_b._element.find(q('p:txBody')); ls = tx.find(q('a:lstStyle'))
    bs = M._element.find('.//' + q('p:bodyStyle'))
    for i, lv in enumerate(bs):
        d = lv.find(q('a:defRPr'))
        if d is not None:
            d.set('sz', str([1800, 1600, 1400, 1400, 1400, 1400, 1400, 1400, 1400][i % 9]))
            for ch in list(d): 
                if ch.tag in (q('a:solidFill'), q('a:latin')): d.remove(ch)
    ts = M._element.find('.//' + q('p:titleStyle')); ts.find(q('a:lvl1pPr')).set('algn', 'l'); d = ts.find(q('a:lvl1pPr')).find(q('a:defRPr')); d.set('sz', '3000')
    M.shapes._spTree.append(pic_xml(M, LOGO_L, int(.8 * IN), int(6.97 * IN), int(1.55 * IN), 'Cardinal wordmark'))
    # layouts
    for nm, lay in L.items():
        for sh in lay.placeholders:
            n = str(sh.placeholder_format.type)
            if 'DATE' in n or 'FOOTER' in n or 'SLIDE_NUMBER' in n: continue
    # Title Slide: Midnight, white reversed wordmark, white title
    ts_ = L['Title Slide']; layout_bg(ts_, MID); ts_._element.set('showMasterSp', '0')
    for sh in ts_.placeholders:
        n = str(sh.placeholder_format.type)
        if 'CENTER_TITLE' in n or n.startswith('TITLE'): place(sh, .8 * IN, 2.6 * IN, 11.0 * IN, 1.6 * IN); ph_style(sh, 40, '#FFFFFF', HEAD, False); sh.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
        elif 'SUBTITLE' in n: place(sh, .8 * IN, 4.4 * IN, 11.0 * IN, 1.0 * IN); ph_style(sh, 18, '#C7D0DD', BODY)
    ts_.shapes._spTree.append(pic_xml(ts_, LOGO_D, int(.8 * IN), int(.8 * IN), int(2.6 * IN), 'Cardinal wordmark reversed'))
    # Section Header: Midnight
    sh_ = L['Section Header']; layout_bg(sh_, MID); sh_._element.set('showMasterSp', '0')
    for sh in sh_.placeholders:
        n = str(sh.placeholder_format.type)
        if n.startswith('TITLE'): place(sh, .8 * IN, 2.7 * IN, 11.0 * IN, 1.4 * IN); ph_style(sh, 36, '#FFFFFF', HEAD, False); sh.text_frame.vertical_anchor = MSO_ANCHOR.BOTTOM
        elif 'BODY' in n: place(sh, .8 * IN, 4.2 * IN, 11.0 * IN, 1.0 * IN); ph_style(sh, 16, '#C7D0DD', BODY)
    sh_.shapes._spTree.append(pic_xml(sh_, LOGO_D, int(.8 * IN), int(6.97 * IN), int(1.55 * IN), 'Cardinal wordmark reversed'))
    # content layouts: inherit master geometry; two content columns
    tc = L['Two Content']; k = 0
    for sh in tc.placeholders:
        n = str(sh.placeholder_format.type)
        if n.startswith('TITLE'): place(sh, .8 * IN, .55 * IN, 11.7 * IN, 1.0 * IN)
        elif 'OBJECT' in n or 'BODY' in n:
            place(sh, (.8 + k * 6.0) * IN, 1.85 * IN, 5.6 * IN, 4.5 * IN); k += 1
    for nm in ('Title and Content', 'Title Only'):
        for sh in L[nm].placeholders:
            n = str(sh.placeholder_format.type)
            if n.startswith('TITLE'): place(sh, .8 * IN, .55 * IN, 11.7 * IN, 1.0 * IN)
            elif 'OBJECT' in n or 'BODY' in n: place(sh, .8 * IN, 1.85 * IN, 11.7 * IN, 4.5 * IN)
    # sample slides
    def sl(name): return prs.slides.add_slide(L[name])
    s = sl('Title Slide'); s.shapes.title.text = '[Presentation title]'; s.placeholders[1].text = '[Subtitle \u00b7 Presenter \u00b7 Month Year]'
    s = sl('Title and Content'); s.shapes.title.text = '[Slide title states the point]'
    tf = s.placeholders[1].text_frame; tf.text = '[First point, in one line]'
    for t in ('[Second point]', '[Third point]'): tf.add_paragraph().text = t
    s = sl('Section Header'); s.shapes.title.text = '[Section title]'; s.placeholders[1].text = '[One line to frame the section]'
    s = sl('Two Content'); s.shapes.title.text = '[Two columns]'
    for i, idx in enumerate([x.placeholder_format.idx for x in s.placeholders if x.placeholder_format.idx != 0]): s.placeholders[idx].text = f'[Column {i+1} text]'
    s = sl('Title Only'); s.shapes.title.text = 'The Cardinal family'
    x = .8
    for k, label, cat, c in PRODUCTS:
        b = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, PEmu(int(x * IN)), PEmu(int(2.4 * IN)), PEmu(int(2.2 * IN)), PEmu(int(2.2 * IN))); b.adjustments[0] = 0.224
        b.fill.solid(); b.fill.fore_color.rgb = prgb(c); b.line.fill.background(); b.shadow.inherit = False
        tf = b.text_frame; tf.text = label.title(); p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.runs[0]; r.font.size = PPt(16); r.font.color.rgb = prgb('#FFFFFF'); r.font.name = HEAD
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        x += 2.4
    tb = s.shapes.add_textbox(PEmu(int(.8 * IN)), PEmu(int(5.0 * IN)), PEmu(int(11.7 * IN)), PEmu(int(.8 * IN))); tb.text_frame.text = 'Illustrative layout. Product accents appear on brand surfaces only; ordinary emphasis stays Midnight. Trade and Procurement are provisional.'
    for r in tb.text_frame.paragraphs[0].runs: r.font.size = PPt(12); r.font.color.rgb = prgb(MUT)
    s = sl('Title Slide'); s.shapes.title.text = 'Thank you'; s.placeholders[1].text = '[Contact name \u00b7 name@your-domain]'
    prs.core_properties.title = 'Cardinal presentation template (release candidate)'; prs.core_properties.author = 'Cardinal'
    prs.save(path)

def build_templates():
    G = 'templates'; os.makedirs(os.path.join(R, G), exist_ok=True)
    wm_ready = IMG('cardinal-wordmark-full-colour-960w.png')
    assert os.path.exists(wm_ready) and os.path.exists(IMG('cardinal-wordmark-reversed-960w.png')), 'render the PNGs first'
    note = 'Install the fonts in fonts/static first (Sora Medium, Inter, Inter SemiBold). Every [bracketed] item is a highlighted placeholder. Registered legal name must be verified before use.'
    for fn, nm, purpose, size in ((build_proposal, 'Cardinal_Proposal_Template_v1.0-rc1.docx', 'Editable proposal template (Word): cover, headings, bullets, table, header and footer with the wordmark.', 'A4'),
                                  (build_letterhead, 'Cardinal_Letterhead_Template_v1.0-rc1.docx', 'Editable letterhead (Word), A4: wordmark in the header, legal line in the footer.', 'A4'),
                                  (build_deck, 'Cardinal_Presentation_Template_v1.0-rc1.pptx', 'Editable presentation template (PowerPoint), 16:9: title, content, section, two-column, title-only layouts; Cardinal theme colours and fonts.', '16:9')):
        fn(os.path.join(R, G, nm)); reg(f'{G}/{nm}', purpose, 'White or Midnight', size, 'Placeholder content', 'templates.py', note, G)

if __name__ == '__main__':
    build_templates(); print('templates built')

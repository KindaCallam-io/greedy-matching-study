"""Optional typesetting. Requires Pandoc, pypdf, Python Playwright and a headless Chromium."""
import os, subprocess, re, html
from io import BytesIO
from pypdf import PdfWriter
from pathlib import Path
from playwright.sync_api import sync_playwright

styles = """
@page {size: A4; margin: 21mm 20mm 22mm}
body {font: 11pt/1.4 Georgia,serif;color:#1b293b;margin:0}
h1,h2,h3,th,.top,.by {font-family:Arial,sans-serif}
.top {letter-spacing:1.5px;text-transform:uppercase;color:#136957;font-size:9pt;border-top:3pt solid;padding-top:12pt;font-weight:bold}
h1 {font-size:25pt;line-height:1.11;margin:15pt 0 9pt;letter-spacing:-.55pt}
.by {font-size:10pt;color:#485968;margin:0 0 5pt}
h2,h3 {font-size:14pt;color:#105d57;margin:16pt 0 5pt;line-height:1.25;break-after:avoid}
h3 {font-size:12pt}
h2.part {border-top:2px solid;padding-top:9pt;break-before:page;font-size:19pt}
p,li {orphans:3;widows:3;margin:6pt 0}
h2+p {break-before:avoid} h2.part:first-of-type, h2.part.start {break-before:auto} h2.evidence {break-before:auto;break-after:avoid}
ul,ol{padding-left:19pt}
a {color:#125d70;text-decoration:none;border-bottom:.5pt solid #a1c7c5}
math {font-family:"STIX Two Math","Times New Roman",serif}
code {font-size:9pt;overflow-wrap:anywhere}
table {break-inside:avoid;width:100%;border-collapse:collapse;margin:10pt 0;font-size:9.8pt}
td,th {padding:4pt 6pt;border-bottom:1px solid #bacfcb;text-align:left}
tr {break-inside:avoid} th {background:#e6f1ef}
blockquote {border-left:3px solid #378b7c;margin:9pt 0;padding-left:12pt}
"""
with sync_playwright() as pw:
    browser=pw.chromium.launch(headless=True,executable_path=os.getenv("CHROMIUM"))
    page=browser.new_page(offline=True)
    for folder in sorted(Path('papers').glob('[0-9]*')):
        src=(folder/'README.md').read_text(encoding='utf8')
        title=html.escape(src.splitlines()[0][2:])
        num=folder.name[:2]
        match=re.search(r'\[ORCID ([0-9X-]+)\]\((https://orcid\.org/\1)\)', src.splitlines()[2])
        if not match:
            raise ValueError(f'Missing or inconsistent ORCID in {folder}')
        orcid_id, orcid_url=match.groups()
        body=src[src.index('## Abstract'):]
        body=re.sub(r'\[([^\]]+)\]\((?!https?:)[^)]*\)',r'\1',body)
        fragment=subprocess.check_output(['pandoc','-f','markdown+tex_math_dollars-simple_tables-multiline_tables','-t','html5','--mathml','--wrap=none'],input=body,text=True)
        fragment=re.sub(r'<h2 [^>]*>Part ', '<h2 class="part">Part ',fragment)
        doc=f"""<!doctype html><html lang="en"><meta charset="utf-8"><title>{title}</title><style>{styles}</style>
        <div class="top">Discrete mathematics &nbsp; / &nbsp; Research draft &nbsp; {num}</div>
        <h1>{title}</h1><div class="by">Callam Ingram &nbsp; · &nbsp; <a href="{orcid_url}">ORCID {orcid_id}</a><br>December 2026 &nbsp; · &nbsp; v0.3.0-draft.1 &nbsp; · &nbsp; AI-assisted, pre-review</div>
        {fragment}</html>"""
        doc=doc.replace('class="part">Part A','class="part start">Part A')
        if num=='04':
            doc=doc.replace('font: 11pt/1.4','font: 10.8pt/1.34')
        page.set_content(doc)
        if page.locator('math').count()==0:
            raise ValueError('Missing mathematics')
        assert not page.locator('[href^="file:"]').count()
        pdf=page.pdf(prefer_css_page_size=True,print_background=True,
                 display_header_footer=True,header_template='<span></span>',
                 footer_template=f'<div style="margin:0 20mm 5mm;width:100%;color:#506574;font:10px Arial;display:flex;justify-content:space-between"><span>CALLAM INGRAM &nbsp; / &nbsp; PAPER {num} &nbsp; / &nbsp; RESEARCH DRAFT</span><span><span class="pageNumber"></span> &nbsp; / &nbsp; <span class="totalPages"></span></span></div>')
        writer=PdfWriter(clone_from=BytesIO(pdf))
        writer.add_metadata({'/Author':'Callam Ingram', '/ORCID':orcid_url})
        writer.write(folder/'paper.pdf')
        print(folder,page.locator('math').count())
    browser.close()

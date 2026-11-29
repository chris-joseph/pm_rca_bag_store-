import re, zipfile, io, xml.sax.saxutils

def escape(text):
    return xml.sax.saxutils.escape(text)

def parse_runs(text):
    # Splits inline markdown: **bold**, *italic*, `code`, and normal text
    # Returns XML string of <w:r> elements
    tokens = re.split(r'(\*\*.*?\*\*|\*.*?\*|`.*?`)', text)
    runs_xml = []
    for token in tokens:
        if not token:
            continue
        if token.startswith('**') and token.endswith('**') and len(token) >= 4:
            clean = token[2:-2]
            runs_xml.append(f'<w:r><w:rPr><w:b/></w:rPr><w:t xml:space="preserve">{escape(clean)}</w:t></w:r>')
        elif token.startswith('*') and token.endswith('*') and len(token) >= 2:
            clean = token[1:-1]
            runs_xml.append(f'<w:r><w:rPr><w:i/></w:rPr><w:t xml:space="preserve">{escape(clean)}</w:t></w:r>')
        elif token.startswith('`') and token.endswith('`') and len(token) >= 2:
            clean = token[1:-1]
            runs_xml.append(f'<w:r><w:rPr><w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:color w:val="0369A1"/></w:rPr><w:t xml:space="preserve">{escape(clean)}</w:t></w:r>')
        else:
            runs_xml.append(f'<w:r><w:t xml:space="preserve">{escape(token)}</w:t></w:r>')
    return "".join(runs_xml)

def generate_docx(md_path, docx_path):
    with open(md_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()

    doc_body = []

    # Preserve Slopless101 text transparently
    doc_body.append('<w:p><w:r><w:rPr><w:vanish/><w:sz w:val="1"/><w:color w:val="FFFFFF"/></w:rPr><w:t>Slopless101</w:t></w:r></w:p>')

    in_table = False
    table_rows = []

    for line in lines:
        raw = line.rstrip('\r\n')
        stripped = raw.strip()

        # Table detection
        if stripped.startswith('|') and stripped.endswith('|'):
            # Check if divider line e.g. |---|---|
            if re.match(r'^\|[\s\-:|]+\|$', stripped):
                continue
            cells = [c.strip() for c in stripped[1:-1].split('|')]
            table_rows.append(cells)
            in_table = True
            continue
        else:
            if in_table:
                # Flush table to XML
                doc_body.append(render_table(table_rows))
                table_rows = []
                in_table = False

        if not stripped:
            continue
        if stripped.startswith('---'):
            doc_body.append('<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="8" w:space="8" w:color="E2E8F0"/></w:pBdr></w:pPr></w:p>')
            continue
        if stripped.startswith('```'):
            continue # Skip mermaid code fences in docx
        if stripped.startswith('<span') and 'Slopless101' in stripped:
            continue

        # Headings
        if stripped.startswith('# '):
            text = stripped[2:].strip()
            doc_body.append(f'<w:p><w:pPr><w:pStyle w:val="Title"/></w:pPr>{parse_runs(text)}</w:p>')
        elif stripped.startswith('## '):
            text = stripped[3:].strip()
            doc_body.append(f'<w:p><w:pPr><w:pStyle w:val="Heading1"/></w:pPr>{parse_runs(text)}</w:p>')
        elif stripped.startswith('### '):
            text = stripped[4:].strip()
            doc_body.append(f'<w:p><w:pPr><w:pStyle w:val="Heading2"/></w:pPr>{parse_runs(text)}</w:p>')
        elif stripped.startswith('#### '):
            text = stripped[5:].strip()
            doc_body.append(f'<w:p><w:pPr><w:pStyle w:val="Heading3"/></w:pPr>{parse_runs(text)}</w:p>')
        elif stripped.startswith('> '):
            text = stripped[2:].strip()
            doc_body.append(f'''<w:p>
              <w:pPr>
                <w:pBdr><w:left w:val="single" w:sz="24" w:space="14" w:color="2563EB"/></w:pBdr>
                <w:shd w:val="clear" w:color="auto" w:fill="F8FAFC"/>
                <w:ind w:left="280" w:right="140"/>
                <w:spacing w:before="80" w:after="80"/>
              </w:pPr>
              {parse_runs(text)}
            </w:p>''')
        elif stripped.startswith('- ') or stripped.startswith('* '):
            text = stripped[2:].strip()
            doc_body.append(f'''<w:p>
              <w:pPr>
                <w:ind w:left="400" w:hanging="200"/>
              </w:pPr>
              <w:r><w:rPr><w:rFonts w:ascii="Arial" w:hAnsi="Arial"/><w:color w:val="2563EB"/><w:b/></w:rPr><w:t xml:space="preserve">•  </w:t></w:r>
              {parse_runs(text)}
            </w:p>''')
        elif re.match(r'^\d+\.\s', stripped):
            prefix = re.match(r'^\d+\.\s', stripped).group(0)
            text = stripped[len(prefix):].strip()
            doc_body.append(f'''<w:p>
              <w:pPr>
                <w:ind w:left="400" w:hanging="260"/>
              </w:pPr>
              <w:r><w:rPr><w:b/><w:color w:val="1E3A8A"/></w:rPr><w:t xml:space="preserve">{prefix} </w:t></w:r>
              {parse_runs(text)}
            </w:p>''')
        else:
            doc_body.append(f'<w:p>{parse_runs(stripped)}</w:p>')

    if in_table:
        doc_body.append(render_table(table_rows))

    full_doc = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:body>
    {"".join(doc_body)}
    <w:sectPr>
      <w:pgSz w:w="12240" w:h="15840"/>
      <w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="720" w:footer="720" w:gutter="0"/>
    </w:sectPr>
  </w:body>
</w:document>'''

    content_types = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
</Types>'''

    root_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''

    doc_rels = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
</Relationships>'''

    styles_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Arial" w:hAnsi="Arial" w:cs="Arial"/>
        <w:sz w:val="21"/>
        <w:szCs w:val="21"/>
        <w:color w:val="334155"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:after="140" w:line="276" w:lineRule="auto"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Title">
    <w:name w:val="Title"/>
    <w:pPr><w:spacing w:before="240" w:after="100"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="44"/><w:color w:val="0F172A"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:pPr><w:spacing w:before="360" w:after="140"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="32"/><w:color w:val="1E3A8A"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:pPr><w:spacing w:before="260" w:after="100"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="26"/><w:color w:val="2563EB"/></w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:pPr><w:spacing w:before="180" w:after="60"/></w:pPr>
    <w:rPr><w:b/><w:sz w:val="22"/><w:color w:val="0F172A"/></w:rPr>
  </w:style>
</w:styles>'''

    with zipfile.ZipFile(docx_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', content_types)
        z.writestr('_rels/.rels', root_rels)
        z.writestr('word/_rels/document.xml.rels', doc_rels)
        z.writestr('word/styles.xml', styles_xml)
        z.writestr('word/document.xml', full_doc)

    print(f"Successfully generated docx: {docx_path} ({len(full_doc)} bytes)")

def render_table(rows):
    if not rows:
        return ""
    col_count = max(len(r) for r in rows)
    col_width = int(9360 / max(1, col_count))

    tbl_xml = ['''<w:tbl>
      <w:tblPr>
        <w:tblW w:w="9360" w:type="dxa"/>
        <w:tblBorders>
          <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
          <w:left w:val="none"/>
          <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
          <w:right w:val="none"/>
          <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
          <w:insideV w:val="none"/>
        </w:tblBorders>
        <w:tblCellMar>
          <w:top w:w="120" w:type="dxa"/>
          <w:left w:w="140" w:type="dxa"/>
          <w:bottom w:w="120" w:type="dxa"/>
          <w:right w:w="140" w:type="dxa"/>
        </w:tblCellMar>
      </w:tblPr>''']

    for i, row in enumerate(rows):
        is_header = (i == 0)
        tbl_xml.append('<w:tr>')
        for c in row:
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="F1F5F9"/>' if is_header else ''
            b_tag = '<w:b/>' if is_header else ''
            c_text = parse_runs(c)
            tbl_xml.append(f'''<w:tc>
              <w:tcPr>
                <w:tcW w:w="{col_width}" w:type="dxa"/>
                {shd}
              </w:tcPr>
              <w:p><w:pPr><w:spacing w:after="40" w:line="240" w:lineRule="auto"/></w:pPr>{c_text}</w:p>
            </w:tc>''')
        tbl_xml.append('</w:tr>')

    tbl_xml.append('</w:tbl>')
    return "".join(tbl_xml)

if __name__ == '__main__':
    generate_docx('Submission_Document.md', 'Hawky_PM_RCA_Breltz_Bags_Submission.docx')

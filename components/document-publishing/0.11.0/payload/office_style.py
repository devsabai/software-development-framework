"""Consistent Office theme application and read-back for all tables and worksheets."""
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.section import WD_ORIENT
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from model import require


def rgb(p,k):
    return p["colors"][k][1:].upper()


def doc_styles(d,p):
    t=p["typography"]; c=p["colors"]
    for name,size,color in [
        ("Normal",t["bodySizePt"],c["text"]),("Title",t["headingSizesPt"][0],c["heading"]),
        ("Heading 1",t["headingSizesPt"][1],c["heading"]),("Heading 2",t["headingSizesPt"][2],c["heading"]),
        ("Header",t["bodySizePt"],c["muted"]),("Footer",t["bodySizePt"],c["muted"])]:
        style=d.styles[name]; style.font.name=t["fontFamily"]; style.font.size=Pt(size)
        style.font.color.rgb=RGBColor.from_string(color[1:]); style.paragraph_format.line_spacing=t["lineSpacing"]
        fonts=style.element.get_or_add_rPr().rFonts
        for attr in ("ascii","hAnsi","eastAsia","cs"):
            fonts.set(qn("w:"+attr),t["fontFamily"])
        for attr in ("asciiTheme","hAnsiTheme","eastAsiaTheme","cstheme","csTheme"):
            fonts.attrib.pop(qn("w:"+attr),None)
        pr=style.element.get_or_add_rPr()
        sz=pr.find(qn("w:szCs"))
        if sz is None: sz=OxmlElement("w:szCs"); pr.append(sz)
        sz.set(qn("w:val"),str(round(size*2)))


def shade(cell,color):
    pr=cell._tc.get_or_add_tcPr()
    for old in pr.findall(qn("w:shd")): pr.remove(old)
    el=OxmlElement("w:shd"); el.set(qn("w:fill"),color); el.set(qn("w:val"),"clear"); pr.append(el)


def doc_table(table,p):
    """Apply to canonical tables AND rich narrative tables."""
    tab=p["table"]; t=p["typography"]
    for i,row in enumerate(table.rows):
        pr=row._tr.get_or_add_trPr()
        for old in pr.findall(qn("w:tblHeader")): pr.remove(old)
        if i==0 and tab["headerRepeat"]: pr.append(OxmlElement("w:tblHeader"))
        for cell in row.cells:
            shade(cell,rgb(p,"tableHeader" if i==0 else "alternateRow" if tab["alternateRows"] and i%2==0 else "surface"))
            for para in cell.paragraphs:
                para.paragraph_format.space_after=Pt(3)
                para.paragraph_format.line_spacing=t["lineSpacing"]
                for run in para.runs:
                    run.bold=i==0
                    run.font.name=t["fontFamily"]; run.font.size=Pt(t["bodySizePt"])
                    run.font.color.rgb=RGBColor.from_string(rgb(p,"tableHeaderText" if i==0 else "text"))
                    fonts=run._r.get_or_add_rPr().rFonts
                    for attr in ("ascii","hAnsi","eastAsia","cs"): fonts.set(qn("w:"+attr),t["fontFamily"])
    pr=table._tbl.tblPr
    for old in pr.findall(qn("w:tblBorders")): pr.remove(old)
    borders=OxmlElement("w:tblBorders")
    for edge in ("top","left","bottom","right","insideH","insideV"):
        e=OxmlElement("w:"+edge); e.set(qn("w:val"),"single" if tab["borderWidthPt"] else "nil")
        e.set(qn("w:sz"),str(round(tab["borderWidthPt"]*8))); e.set(qn("w:color"),rgb(p,"border")); borders.append(e)
    pr.append(borders)


def sheet_cell(cell,p,header=False,alternate=False,link=False):
    t=p["typography"]; tab=p["table"]
    cell.font=Font(name=t["fontFamily"],size=t["bodySizePt"],bold=header,
                   color=rgb(p,"link" if link else "tableHeaderText" if header else "text"),
                   underline="single" if link else None)
    cell.fill=PatternFill("solid",fgColor=rgb(p,"tableHeader" if header else "alternateRow" if alternate and tab["alternateRows"] else "surface"))
    if tab["borderWidthPt"]>0:
        side=Side(style="thin" if tab["borderWidthPt"]<=1 else "medium",color=rgb(p,"border"))
        cell.border=Border(bottom=side)
    cell.alignment=Alignment(vertical="top",wrap_text=True)


def sheet_page(ws,p,title):
    pg=p["page"]; b=p["branding"]; t=p["typography"]
    ws.sheet_view.showGridLines=False
    ws.sheet_properties.tabColor=rgb(p,"heading")
    ws.page_setup.orientation=pg["orientation"]
    ws.page_setup.paperSize=ws.PAPERSIZE_A4 if pg["size"]=="A4" else ws.PAPERSIZE_LETTER
    for k,v in pg["marginsMm"].items(): setattr(ws.page_margins,k,v/25.4)
    ws.oddHeader.center.text=(b["organization"]+" · "+b["header"]+" · "+title).replace("&","&&")
    ws.oddHeader.right.text="DRAFT"
    ws.oddFooter.center.text=b["footer"].replace("&","&&")
    for part in (ws.oddHeader.center,ws.oddHeader.right,ws.oddFooter.center):
        part.font=t["fontFamily"]; part.size=round(t["bodySizePt"]); part.color=rgb(p,"muted")


def verify_doc_style(d,p):
    t=p["typography"]; pg=p["page"]; tab=p["table"]
    for name,size,col in [("Normal",t["bodySizePt"],"text"),("Title",t["headingSizesPt"][0],"heading"),
                          ("Heading 1",t["headingSizesPt"][1],"heading"),("Heading 2",t["headingSizesPt"][2],"heading"),
                          ("Header",t["bodySizePt"],"muted"),("Footer",t["bodySizePt"],"muted")]:
        s=d.styles[name]
        require(s.font.name==t["fontFamily"] and abs(s.font.size.pt-size)<.26 and str(s.font.color.rgb)==rgb(p,col),
                "DOCX style mismatch: "+name)
    for s in d.sections:
        w,h=(210,297) if pg["size"]=="A4" else (215.9,279.4)
        if pg["orientation"]=="landscape": w,h=h,w
        require(s.orientation==(WD_ORIENT.LANDSCAPE if pg["orientation"]=="landscape" else WD_ORIENT.PORTRAIT) and abs(s.page_width.mm-w)<.03 and abs(s.page_height.mm-h)<.03,"DOCX page size/orientation mismatch")
        require(s.header.paragraphs[0].style.name=="Header" and s.header.paragraphs[0].text==p["branding"]["organization"]+" · "+p["branding"]["header"],"DOCX header mismatch")
        require(s.footer.paragraphs[0].style.name=="Footer" and s.footer.paragraphs[0].text.startswith(p["branding"]["footer"]),"DOCX footer mismatch")
        for k,v in pg["marginsMm"].items():
            require(abs(getattr(s,k+"_margin").mm-v)<.03,"DOCX margin mismatch")
    for table in d.tables:
        borders=table._tbl.tblPr.find(qn("w:tblBorders"))
        require(borders is not None and all(edge.get(qn("w:color"))==rgb(p,"border") for edge in borders),"DOCX table border mismatch")
        for i,row in enumerate(table.rows):
            repeat=row._tr.get_or_add_trPr().find(qn("w:tblHeader")) is not None
            require(repeat==(i==0 and tab["headerRepeat"]),"DOCX header repeat mismatch")
            for cell in row.cells:
                sh=cell._tc.get_or_add_tcPr().find(qn("w:shd"))
                color=rgb(p,"tableHeader" if i==0 else "alternateRow" if tab["alternateRows"] and i%2==0 else "surface")
                require(sh is not None and sh.get(qn("w:fill"))==color,"DOCX cell fill mismatch")
                for para in cell.paragraphs:
                    for run in para.runs:
                        require(run.font.name==t["fontFamily"] and abs(run.font.size.pt-t["bodySizePt"])<.26 and
                                str(run.font.color.rgb)==rgb(p,"tableHeaderText" if i==0 else "text"),"DOCX table font mismatch")


def verify_sheet_style(wb,p):
    t=p["typography"]; pg=p["page"]; tab=p["table"]
    for ws in wb:
        require(ws.sheet_properties.tabColor.rgb[-6:]==rgb(p,"heading"),"XLSX tab style mismatch")
        require(ws.page_setup.orientation==pg["orientation"] and not ws.sheet_view.showGridLines and str(ws.page_setup.paperSize)==str(ws.PAPERSIZE_A4 if pg["size"]=="A4" else ws.PAPERSIZE_LETTER),"XLSX page style mismatch")
        for part in (ws.oddHeader.center,ws.oddHeader.right,ws.oddFooter.center):
            require(part.font==t["fontFamily"] and part.size==round(t["bodySizePt"]) and part.color==rgb(p,"muted"),"XLSX print header/footer style mismatch")
        if ws.title!="Diagrams":
            require((ws.freeze_panes=="A2")==p["formats"]["xlsx"]["freezeHeader"],"XLSX freeze mismatch")
            require(bool(ws.print_title_rows)==tab["headerRepeat"],"XLSX print header repeat mismatch")
        for k,v in pg["marginsMm"].items():
            require(abs(getattr(ws.page_margins,k)-v/25.4)<.00001,"XLSX margin mismatch")
        for row in ws.iter_rows():
            for cell in row:
                if cell.value is None: continue
                header=ws.title=="Diagrams" or cell.row==1
                link=cell.hyperlink is not None
                require(cell.font.name==t["fontFamily"] and cell.font.sz==t["bodySizePt"] and
                        cell.font.color.type=="rgb" and cell.font.color.rgb[-6:]==rgb(p,"link" if link else "tableHeaderText" if header else "text"),"XLSX cell font mismatch")
                expected=rgb(p,"tableHeader" if header else "alternateRow" if tab["alternateRows"] and cell.row%2==1 else "surface")
                require(cell.fill.fgColor.type=="rgb" and cell.fill.fgColor.rgb[-6:]==expected,"XLSX cell fill mismatch")
                if tab["borderWidthPt"]>0:
                    require(cell.border.bottom.color.rgb[-6:]==rgb(p,"border"),"XLSX border mismatch")

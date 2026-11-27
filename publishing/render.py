"""Offline renderers and read-back checks. The same IR drives all three formats."""
from datetime import date, datetime
from html import escape
from html.parser import HTMLParser
import math
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from model import require
from rich_render import html_view, doc_view, xlsx_tables, xlsx_images, verify_html, verify_doc, verify_xlsx_images, rich_tables
from narrative import expected_images


def display(v):
    if v is None: return "Unknown (null)"
    if type(v) is bool: return str(v).lower()
    return str(v)


def matrices(ir, stamp, p):
    # Localized section labels, stable machine column labels.
    return [
        {"name":"Publication","headers":["Field","Value"],"rows":[
            ["Generation",stamp["generationId"]],["Source digest",ir["sourceDigest"]],
            ["State",stamp["state"]],["Profile",p["profileId"]],
            ["Profile version",p["profileVersion"]],
            ["Sources",", ".join(f"{s['id']} r{s['revision']}" for s in ir["sourceSelection"])]
        ]}, *ir["tables"]
    ]


def doc_matrices(tables):
    # Wide registers are vertical in Word, preserving every header/value.
    out=[]
    for t in tables:
        if t["name"]=="Register":
            for row in t["rows"]:
                out.append({"name":"Register — "+str(row[0]),"headers":["Field","Value"],
                            "rows":[[k,v] for k,v in zip(t["headers"],row)]})
            if not t["rows"]:
                out.append(t)
        else: out.append(t)
    return out


def matrix(t):
    return [t["headers"],*t["rows"]]


def html_render(path,tables,p,title,view):
    t=p["typography"]; c=p["colors"]; b=p["branding"]; page=p["page"]; m=page["marginsMm"]; tab=p["table"]
    labels={"Publication":"ข้อมูลการเผยแพร่","Summary":"สรุป","Register":"ทะเบียน","Details":"รายละเอียด"} if p["language"]=="th" else {}
    css=f"""body{{font-family:'{t['fontFamily']}',sans-serif;font-size:{t['bodySizePt']}pt;color:{c['text']};line-height:{t['lineSpacing']};max-width:1300px;margin:2rem auto;padding:0 1.25rem}}h1{{font-size:{t['headingSizesPt'][0]}pt}}h2{{font-size:{t['headingSizesPt'][1]}pt}}h3{{font-size:{t['headingSizesPt'][2]}pt}}h1,h2,h3,h4{{color:{c['heading']}}}table{{width:100%;border-collapse:collapse;table-layout:auto;margin:1rem 0}}th,td{{border:{tab['borderWidthPt']}pt solid {c['border']};padding:.45rem;text-align:left;vertical-align:top;white-space:pre-wrap;overflow-wrap:anywhere}}th{{background:{c['tableHeader']};color:{c['tableHeaderText']}}}footer{{border-top:1px solid {c['border']};padding-top:1rem}}.scroll{{overflow-x:auto}}"""
    if tab["alternateRows"]: css+=f"tbody tr:nth-child(even){{background:{c['alternateRow']}}}"
    if p["formats"]["html"]["print"]:
        css+=f"@page{{size:{page['size']} {page['orientation']};margin:{m['top']}mm {m['right']}mm {m['bottom']}mm {m['left']}mm}} @media print{{body{{max-width:none;margin:0;padding:0}}nav{{display:none}}thead{{display:{'table-header-group' if tab['headerRepeat'] else 'table-row-group'}}}}}"
    parts=["<!doctype html>",f'<html lang="{p["language"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; script-src \'none\'; img-src data:;"><title>{escape(p["formats"]["html"]["title"])}</title><style>{css}</style></head><body>',
           f"<header><p>{escape(b['organization'])} · {escape(b['header'])}</p><h1>{escape(title)}</h1></header>"]
    if p["formats"]["html"]["navigation"]:
        parts.append("<nav>"+ " | ".join(f'<a href="#s{i}">{escape(labels.get(x["name"],x["name"]))}</a>' for i,x in enumerate(tables))+"</nav>")
    parts.append(html_view(view))
    summary=next(x for x in tables if x["name"]=="Summary")
    for label,value in summary["rows"]:
        if label=="Task-count completion %" and value is not None:
            parts.append(f'<p>{escape(label)}: {value}% <progress max="100" value="{value}">{value}%</progress></p>')
    for i,x in enumerate(tables):
        if x["name"]=="Details": parts.append('<details><summary>Source details / ข้อมูลต้นฉบับ</summary>')
        parts.append(f'<section id="s{i}"><h2>{escape(labels.get(x["name"],x["name"]))}</h2><div class="scroll"><table><thead><tr>')
        parts.extend("<th scope=\"col\">"+escape(display(v))+"</th>" for v in x["headers"])
        parts.append("</tr></thead><tbody>")
        for row in x["rows"]:
            parts.append("<tr>"+"".join("<td>"+escape(display(v))+"</td>" for v in row)+"</tr>")
        parts.append("</tbody></table></div></section>")
        if x["name"]=="Details": parts.append("</details>")
    parts.append(f"<footer>{escape(b['footer'])}</footer></body></html>")
    path.write_text("".join(parts),encoding="utf-8")


class TableReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables=[]; self.row=None; self.cell=None
    def handle_starttag(self,tag,attrs):
        if tag=="table": self.tables.append([])
        elif tag=="tr": self.row=[]
        elif tag in ("td","th"): self.cell=[]
    def handle_data(self,data):
        if self.cell is not None: self.cell.append(data)
    def handle_endtag(self,tag):
        if tag in ("td","th") and self.cell is not None:
            self.row.append("".join(self.cell)); self.cell=None
        elif tag=="tr":
            self.tables[-1].append(self.row); self.row=None


def xlsx_render(path,tables,p,title,view):
    tables=xlsx_tables(tables,view)
    wb=Workbook(); wb.remove(wb.active)
    t=p["typography"]; c=p["colors"]; tab=p["table"]; b=p["branding"]; pg=p["page"]
    for x in tables:
        ws=wb.create_sheet(x["name"])
        ws.sheet_view.showGridLines=False
        for rownum,row in enumerate(matrix(x),1):
            for col,v in enumerate(row,1):
                cell=ws.cell(rownum,col)
                value=display(v) if v is None or isinstance(v,str) or type(v) is bool else v
                if isinstance(value,str):
                    require(len(value)<=32767,"Excel cell exceeds 32767 characters")
                    if rownum>1 and x["name"]=="Register" and x["headers"][col-1] in ("Planned start","Planned finish / target") and v is not None:
                        cell.value=date.fromisoformat(value); cell.number_format=tab["dateFormat"]
                    else:
                        cell.value=value; cell.data_type="s" # never interpret source strings as formulas
                else:
                    cell.value=value; cell.number_format=tab["numberFormat"]
                cell.font=Font(name=t["fontFamily"],size=t["bodySizePt"],bold=rownum==1,
                               color=(c["tableHeaderText"] if rownum==1 else c["text"])[1:])
                if rownum==1 or (tab["alternateRows"] and rownum%2==1):
                    cell.fill=PatternFill("solid",fgColor=(c["tableHeader"] if rownum==1 else c["alternateRow"])[1:])
                if tab["borderWidthPt"]>0:
                    side=Side(style="thin" if tab["borderWidthPt"]<=1 else "medium",color=c["border"][1:])
                    cell.border=Border(bottom=side)
                cell.alignment=Alignment(vertical="top",wrap_text=True)
            # Approximate height with explicit cap; extremely long details remain accessible in formula bar.
            ws.row_dimensions[rownum].height=min(150,max(22,14*max(math.ceil(len(display(v))/55) for v in row)))
        for j,h in enumerate(x["headers"],1):
            width= min(65,max(15,len(h)+3,max((min(65,len(display(r[j-1]))+2) for r in x["rows"]),default=15)))
            ws.column_dimensions[get_column_letter(j)].width=width
        if p["formats"]["xlsx"]["freezeHeader"]: ws.freeze_panes="A2"
        if p["formats"]["xlsx"]["filter"] and x["rows"]: ws.auto_filter.ref=ws.dimensions
        if tab["headerRepeat"]: ws.print_title_rows="1:1"
        ws.page_setup.orientation=pg["orientation"]
        ws.page_setup.paperSize=ws.PAPERSIZE_A4 if pg["size"]=="A4" else ws.PAPERSIZE_LETTER
        for k,v in pg["marginsMm"].items(): setattr(ws.page_margins,k,v/25.4)
        # Excel header formatting codes must be escaped.
        ws.oddHeader.center.text=(b["organization"]+" · "+b["header"]).replace("&","&&")
        ws.oddFooter.center.text=b["footer"].replace("&","&&")
    xlsx_images(wb,view)
    wb.save(path)


def docx_render(path,tables,p,title,view):
    d=Document(); t=p["typography"]; c=p["colors"]; b=p["branding"]; pg=p["page"]; tab=p["table"]
    s=d.sections[0]
    w,h=(210,297) if pg["size"]=="A4" else (215.9,279.4)
    if pg["orientation"]=="landscape": w,h=h,w
    s.page_width=Mm(w); s.page_height=Mm(h)
    for k,v in pg["marginsMm"].items(): setattr(s,k+"_margin",Mm(v))
    for name,size,color in [("Normal",t["bodySizePt"],c["text"]),("Title",t["headingSizesPt"][0],c["heading"]),
                            ("Heading 1",t["headingSizesPt"][1],c["heading"]),("Heading 2",t["headingSizesPt"][2],c["heading"])]:
        style=d.styles[name]; style.font.name=t["fontFamily"]; style.font.size=Pt(size)
        style.font.color.rgb=RGBColor.from_string(color[1:]); style.paragraph_format.line_spacing=t["lineSpacing"]
        fonts=style.element.get_or_add_rPr().rFonts
        if fonts is not None:
            for attr in ("ascii","hAnsi","eastAsia","cs"): fonts.set(qn("w:"+attr),t["fontFamily"])
    s.header.paragraphs[0].text=b["organization"]+" · "+b["header"]
    footer=s.footer.paragraphs[0]; footer.text=b["footer"]
    if p["formats"]["docx"]["pageNumbering"]:
        footer.add_run(" · "); fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE"); footer._p.append(fld)
    d.add_heading(title,0)
    doc_view(d,view,w-pg['marginsMm']['left']-pg['marginsMm']['right'])
    labels={"Publication":"ข้อมูลการเผยแพร่","Summary":"สรุป","Register":"ทะเบียน","Details":"รายละเอียด"} if p["language"]=="th" else {}
    for x in doc_matrices(tables):
        d.add_heading(labels.get(x["name"],x["name"]),level=1)
        table=d.add_table(rows=0,cols=len(x["headers"])); table.style="Table Grid"; table.autofit=False
        widths=([.32,.68] if len(x["headers"])==2 else [.16,.29,.55] if len(x["headers"])==3 else [1/len(x["headers"])]*len(x["headers"]))
        available=w-pg["marginsMm"]["left"]-pg["marginsMm"]["right"]
        for col,f in zip(table.columns,widths): col.width=Mm(available*f)
        for i,row in enumerate(matrix(x)):
            r=table.add_row()
            if i==0 and tab["headerRepeat"]: r._tr.get_or_add_trPr().append(OxmlElement("w:tblHeader"))
            for j,v in enumerate(row):
                cell=r.cells[j]; cell.width=Mm(available*widths[j]); cell.text=display(v)
                for para in cell.paragraphs:
                    para.paragraph_format.space_after=Pt(3)
                    for run in para.runs:
                        run.bold=i==0
                        run.font.color.rgb=RGBColor.from_string((c["tableHeaderText"] if i==0 else c["text"])[1:])
                if i==0 or tab["alternateRows"] and i%2==0:
                    shade=OxmlElement("w:shd"); shade.set(qn("w:fill"),(c["tableHeader"] if i==0 else c["alternateRow"])[1:]); cell._tc.get_or_add_tcPr().append(shade)
        borders=OxmlElement("w:tblBorders")
        for edge in ("top","left","bottom","right","insideH","insideV"):
            e=OxmlElement("w:"+edge); e.set(qn("w:val"),"single" if tab["borderWidthPt"] else "nil")
            e.set(qn("w:sz"),str(round(tab["borderWidthPt"]*8))); e.set(qn("w:color"),c["border"][1:]); borders.append(e)
        table._tbl.tblPr.append(borders)
    d.save(path)


def verify(path,fmt,tables,view):
    if fmt=="xlsx": tables=xlsx_tables(tables,view)
    expected=[[list(map(display,row)) for row in matrix(t)] for t in (doc_matrices(tables) if fmt=="docx" else tables)]
    if fmt in ("html","docx"): expected=rich_tables(view)+expected
    if fmt=="html":
        verify_html(path,view)
        r=TableReader(); r.feed(path.read_text(encoding="utf-8")); actual=r.tables
    elif fmt=="docx":
        d=Document(path); verify_doc(d,view); actual=[[[c.text for c in row.cells] for row in t.rows] for t in d.tables]
    else:
        wb=load_workbook(path,data_only=False)
        try:
            require(wb.sheetnames==[x["name"] for x in tables]+(["Diagrams"] if expected_images(view) else []),"Workbook sheet mismatch")
            verify_xlsx_images(wb,view)
            actual=[]
            for ws, t in zip(wb.worksheets,tables):
                raw=matrix(t)
                require(ws.max_row==len(raw) and ws.max_column==len(t["headers"]),"Workbook dimensions mismatch")
                rendered=[]
                for rownum,row in enumerate(ws.iter_rows()):
                    values=[]
                    for i,c in enumerate(row):
                        v=raw[rownum][i]
                        require(c.data_type!="f","Unexpected formula")
                        date_column=rownum>0 and t["name"]=="Register" and t["headers"][i] in ("Planned start","Planned finish / target")
                        if date_column and v is not None:
                            require(isinstance(c.value,(datetime,date)) and c.value.strftime("%Y-%m-%d")==v,"Excel date mismatch")
                        elif type(v) in (int,float):
                            require(type(c.value) in (int,float) and c.value==v,"Excel numeric mismatch")
                        else:
                            require(c.data_type=="s" and c.value==display(v),"Excel text mismatch")
                        values.append(display(v))
                    rendered.append(values)
                actual.append(rendered)
        finally: wb.close()
    require(actual==expected,f"{fmt} semantic read-back mismatch")
    return sum(len(row) for t in expected for row in t)

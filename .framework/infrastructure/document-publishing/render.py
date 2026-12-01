"""Offline renderers and read-back checks. The same IR drives all three formats."""
from datetime import date, datetime
from html import escape
from html.parser import HTMLParser
import math
from base64 import b64encode
from hashlib import sha256
from projections import FILTERABLE, DATE_HEADERS, timeline
from document_views import FILTER_SCRIPT, controls, timeline_svg
from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from docx import Document
from docx.shared import Mm, Pt, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from model import require
from portal import BACK_LINK, BACK_LABEL
from theme import css as theme_css, header, footer
from office_style import doc_styles, doc_table, sheet_cell, sheet_page, verify_doc_style, verify_sheet_style, rgb
from docx.opc.constants import RELATIONSHIP_TYPE as RT

def portal_link(paragraph,p):
    hyperlink=OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"),paragraph.part.relate_to(BACK_LINK,RT.HYPERLINK,is_external=True))
    run=OxmlElement("w:r")
    props=OxmlElement("w:rPr")
    style=OxmlElement("w:rStyle"); style.set(qn("w:val"),"Hyperlink"); props.append(style)
    color=OxmlElement("w:color"); color.set(qn("w:val"),rgb(p,"link")); props.append(color)
    underline=OxmlElement("w:u"); underline.set(qn("w:val"),"single"); props.append(underline)
    run.append(props)
    text=OxmlElement("w:t"); text.text=BACK_LABEL; run.append(text)
    hyperlink.append(run); paragraph._p.append(hyperlink)

from rich_render import html_view, doc_view, xlsx_tables, xlsx_images, verify_html, verify_doc, verify_xlsx_images, rich_tables
from narrative import expected_images


def display(v):
    if v is None: return "Unknown (null)"
    if type(v) is bool: return str(v).lower()
    return str(v)


def matrices(ir, stamp, p):
    # Localized section labels, stable machine column labels.
    publication={"name":"Publication","headers":["Field","Value"],"rows":[
            ["Document",ir["title"]],["Root ID",ir["rootId"]],["Generation",stamp["generationId"]],["Source digest",ir["sourceDigest"]],
            ["State",stamp["state"]],["Profile",p["profileId"]],
            ["Profile version",p["profileVersion"]],["Document portal",BACK_LABEL],
            ["Sources",", ".join(f"{s['id']} r{s['revision']}" for s in ir["sourceSelection"])]
        ]}
    return [*ir["tables"][:-1], publication, ir["tables"][-1]]


def doc_matrices(tables):
    # Wide registers are vertical in Word, preserving every header/value.
    out=[]
    for t in tables:
        if len(t["headers"])>5:
            for row in t["rows"]:
                out.append({"name":t["name"]+" — "+str(row[0]),"headers":["Field","Value"],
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
    css=theme_css(p)
    if p["formats"]["html"]["print"]:
        css+=f"@page{{size:{page['size']} {page['orientation']};margin:{m['top']}mm {m['right']}mm {m['bottom']}mm {m['left']}mm}} @media print{{body{{background:white}}main{{max-width:none;margin:0;padding:0}}header,section,details,footer{{border:0;padding:0}}nav{{display:none}}thead{{display:{'table-header-group' if tab['headerRepeat'] else 'table-row-group'}}}}}"
    publication=dict(next(x for x in tables if x["name"]=="Publication")["rows"])
    filterable=any(x["name"] in FILTERABLE for x in tables)
    script_hash=b64encode(sha256(FILTER_SCRIPT.encode("utf-8")).digest()).decode("ascii")
    script_policy="'sha256-"+script_hash+"'" if filterable else "'none'"
    css+="@media print{.filter-controls{display:none} tr[hidden]{display:table-row}}"
    parts=["<!doctype html>",f'<html lang="{p["language"]}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; script-src {script_policy}; img-src data:;"><title>{escape(p["formats"]["html"]["title"])}</title><style>{css}</style></head><body><main>',
           header(p,title,publication["State"])]
    parts.append(f'<p><a class="back-link" href="{BACK_LINK}">← {BACK_LABEL}</a></p>')
    if p["formats"]["html"]["navigation"]:
        parts.append("<nav>"+ " | ".join(f'<a href="#s{i}">{escape(labels.get(x["name"],x["name"]))}</a>' for i,x in enumerate(tables))+"</nav>")
    summary=next(x for x in tables if x["name"]=="Summary")
    for label,value in summary["rows"]:
        if label=="Task-count completion %" and value is not None:
            parts.append(f'<p>{escape(label)}: {value}% <progress max="100" value="{value}">{value}%</progress></p>')
    for i,x in enumerate(tables):
        if x["name"]=="Details":
            if view["blocks"]: parts.append(html_view(view))
            parts.append('<details><summary>Source audit appendix / ข้อมูลต้นฉบับ</summary>')
        flag=" data-filterable" if x["name"] in FILTERABLE else ""
        parts.append(f'<section id="s{i}"{flag}><h2>{escape(labels.get(x["name"],x["name"]))}</h2>')
        if x["name"]=="Schedule": parts.append(timeline_svg(x,c))
        parts.append(controls(x["name"])+"<div class=\"scroll\"><table><thead><tr>")
        parts.extend("<th scope=\"col\">"+escape(display(v))+"</th>" for v in x["headers"])
        parts.append("</tr></thead><tbody>")
        for row in x["rows"]:
            parts.append("<tr>"+"".join("<td>"+escape(display(v))+"</td>" for v in row)+"</tr>")
        parts.append("</tbody></table></div></section>")
        if x["name"]=="Details": parts.append("</details>")
    if filterable: parts.append("<script>"+FILTER_SCRIPT+"</script>")
    parts.append(footer(p,f' · <a href="{BACK_LINK}">{BACK_LABEL}</a>')+"</main></body></html>")
    path.write_text("".join(parts),encoding="utf-8")


class TableReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.tables=[]; self.row=None; self.cell=None; self.timeline=[]; self.timeline_state=None; self.portal_links=0
    def handle_starttag(self,tag,attrs):
        attrs=dict(attrs)
        if tag=="a" and attrs.get("href")==BACK_LINK: self.portal_links+=1
        if "data-timeline" in attrs: self.timeline_state=attrs["data-timeline"]
        if tag=="g" and "data-id" in attrs: self.timeline.append((attrs["data-id"],attrs["data-start"],attrs["data-end"]))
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
                    if rownum>1 and x["headers"][col-1] in DATE_HEADERS and v is not None:
                        cell.value=date.fromisoformat(value); cell.number_format=tab["dateFormat"]
                    else:
                        cell.value=value; cell.data_type="s" # never interpret source strings as formulas
                else:
                    cell.value=value; cell.number_format=tab["numberFormat"]
                link=x["name"]=="Publication" and col==2 and row[0]=="Document portal"
                if link: cell.hyperlink=BACK_LINK
                sheet_cell(cell,p,header=rownum==1,alternate=rownum%2==1,link=link)
            # Approximate height with explicit cap; extremely long details remain accessible in formula bar.
            ws.row_dimensions[rownum].height=min(150,max(22,14*max(math.ceil(len(display(v))/55) for v in row)))
        for j,h in enumerate(x["headers"],1):
            width= min(65,max(15,len(h)+3,max((min(65,len(display(r[j-1]))+2) for r in x["rows"]),default=15)))
            ws.column_dimensions[get_column_letter(j)].width=width
        if p["formats"]["xlsx"]["freezeHeader"]: ws.freeze_panes="A2"
        if p["formats"]["xlsx"]["filter"] and x["rows"]: ws.auto_filter.ref=ws.dimensions
        if tab["headerRepeat"]: ws.print_title_rows="1:1"
        sheet_page(ws,p,title)
    xlsx_images(wb,view)
    if "Diagrams" in wb.sheetnames:
        ws=wb["Diagrams"]; sheet_page(ws,p,title)
        for row in ws.iter_rows():
            for cell in row:
                if cell.value is not None: sheet_cell(cell,p,header=True)
        ws.column_dimensions["A"].width=22
        ws.column_dimensions["B"].width=70
    wb.save(path)


def docx_render(path,tables,p,title,view):
    d=Document(); t=p["typography"]; c=p["colors"]; b=p["branding"]; pg=p["page"]; tab=p["table"]
    s=d.sections[0]
    w,h=(210,297) if pg["size"]=="A4" else (215.9,279.4)
    if pg["orientation"]=="landscape": w,h=h,w
    s.orientation=WD_ORIENT.LANDSCAPE if pg["orientation"]=="landscape" else WD_ORIENT.PORTRAIT
    s.page_width=Mm(w); s.page_height=Mm(h)
    for k,v in pg["marginsMm"].items(): setattr(s,k+"_margin",Mm(v))
    doc_styles(d,p)
    s.header.paragraphs[0].style="Header"
    s.header.paragraphs[0].text=b["organization"]+" · "+b["header"]
    footer=s.footer.paragraphs[0]; footer.style="Footer"; footer.text=b["footer"]
    if p["formats"]["docx"]["pageNumbering"]:
        footer.add_run(" · "); fld=OxmlElement("w:fldSimple"); fld.set(qn("w:instr"),"PAGE"); footer._p.append(fld)
    d.add_heading(title,0)
    portal_link(d.add_paragraph(),p)
    d.add_paragraph(dict(next(x for x in tables if x["name"]=="Publication")["rows"])["State"])

    labels={"Publication":"ข้อมูลการเผยแพร่","Summary":"สรุป","Register":"ทะเบียน","Details":"รายละเอียด"} if p["language"]=="th" else {}
    for x in doc_matrices(tables):
        if x["name"]=="Details":
            if view["blocks"]: doc_view(d,view,w-pg['marginsMm']['left']-pg['marginsMm']['right'])
            d.add_page_break()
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
    for table in d.tables: doc_table(table,p)
    d.save(path)


def verify(path,fmt,tables,view,p=None):
    if fmt=="xlsx": tables=xlsx_tables(tables,view)
    expected=[[list(map(display,row)) for row in matrix(t)] for t in (doc_matrices(tables) if fmt=="docx" else tables)]
    if fmt in ("html","docx"): expected=expected[:-1]+rich_tables(view)+expected[-1:]
    if fmt=="html":
        verify_html(path,view)
        if p is not None: require(theme_css(p) in path.read_text(encoding="utf-8"),"HTML theme mismatch")
        r=TableReader(); r.feed(path.read_text(encoding="utf-8")); actual=r.tables
        require(r.portal_links==2,"HTML portal link mismatch")
        schedule=next((t for t in tables if t["name"]=="Schedule"),None)
        facts=timeline(schedule) if schedule else []
        require(r.timeline==[(key,str(start),str(end)) for key,_,_,start,end,_ in facts],"Timeline facts mismatch")
        require(r.timeline_state==("schedule" if facts else "empty" if schedule else None),"Timeline state mismatch")
    elif fmt=="docx":
        d=Document(path); verify_doc(d,view)
        if p is not None: verify_doc_style(d,p)
        require(any(rel.reltype==RT.HYPERLINK and rel.is_external and rel.target_ref==BACK_LINK for rel in d.part.rels.values()),"DOCX portal link mismatch")
        actual=[[[c.text for c in row.cells] for row in t.rows] for t in d.tables]
    else:
        wb=load_workbook(path,data_only=False)
        try:
            require(wb.sheetnames==[x["name"] for x in tables]+(["Diagrams"] if expected_images(view) else []),"Workbook sheet mismatch")
            verify_xlsx_images(wb,view)
            if p is not None: verify_sheet_style(wb,p)
            links=[row[1].hyperlink for row in wb["Publication"].iter_rows() if row[0].value=="Document portal"]
            require(len(links)==1 and links[0] is not None and links[0].target==BACK_LINK,"XLSX portal link mismatch")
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
                        date_column=rownum>0 and t["headers"][i] in DATE_HEADERS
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

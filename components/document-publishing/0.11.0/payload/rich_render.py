"""Render and check the narrative view, including embedded static PNGs."""
from base64 import b64encode, b64decode
from html import escape
from html.parser import HTMLParser
from io import BytesIO
from docx.shared import Mm
from docx.oxml.ns import qn
from openpyxl.drawing.image import Image as XLImage
from model import require, sha
from narrative import rows, caption, expected_images


def states(view):
    return {d["id"]:d for d in view["diagrams"]}


def visible(b,view):
    return caption(states(view)[b["id"]]) if b["kind"]=="diagram" else b["text"]


def rich_tables(view):
    return [b["rows"] for b in view["blocks"] if b["kind"]=="table"]


def html_view(view):
    parts=['<section aria-label="Narrative"><h2>Narrative</h2>']
    for b in view["blocks"]:
        k=b["kind"]; key=b["id"]
        if k=="table":
            parts.append("<table><thead><tr>"+ "".join("<th scope=\"col\">"+escape(x)+"</th>" for x in b["rows"][0])+"</tr></thead><tbody>")
            for row in b["rows"][1:]: parts.append("<tr>"+"".join("<td>"+escape(x)+"</td>" for x in row)+"</tr>")
            parts.append("</tbody></table>")
            continue
        tag={"artifact":"h3","heading":"h4","code":"pre","quote":"blockquote"}.get(k,"p")
        if k=="diagram":
            parts.append(f'<figure><figcaption data-block="{key}">{escape(visible(b,view))}</figcaption>')
            if key in view["images"]:
                image=b64encode(view["images"][key]).decode("ascii")
                parts.append(f'<img data-diagram="{key}" alt="Mermaid diagram {key}" src="data:image/png;base64,{image}" style="max-width:100%;height:auto">')
            else: parts.append("<pre>"+escape(b["source"])+"</pre>")
            parts.append("</figure>"); continue
        rendered=[]
        for run in b.get("runs",[{"text":b["text"],"marks":[]}]):
            s=escape(run["text"])
            for m in run["marks"]:
                t={"strong":"strong","em":"em","code":"code"}[m]; s=f"<{t}>{s}</{t}>"
            rendered.append(s)
        parts.append(f'<{tag} data-block="{key}" style="white-space:pre-wrap">'+"".join(rendered)+f"</{tag}>")
    parts.append("</section>")
    return "".join(parts)


class RichReader(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.texts=[]; self.images=[]; self.active=None; self.tag=None; self.buf=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if "data-block" in a:
            require(self.active is None,"Nested narrative marker")
            self.active=a["data-block"]; self.tag=tag; self.buf=[]
        if tag=="img":
            src=a.get("src","")
            require(src.startswith("data:image/png;base64,") and "data-diagram" in a,"Unexpected image")
            self.images.append((a["data-diagram"],sha(b64decode(src.split(",",1)[1],validate=True))))
    def handle_data(self,data):
        if self.active is not None: self.buf.append(data)
    def handle_endtag(self,tag):
        if self.active is not None and tag==self.tag:
            self.texts.append((self.active,"".join(self.buf))); self.active=None


def verify_html(path,view):
    reader=RichReader(); reader.feed(path.read_text(encoding="utf-8"))
    require(reader.texts==[(b["id"],visible(b,view)) for b in view["blocks"] if b["kind"]!="table"],
            "HTML narrative mismatch")
    require(reader.images==expected_images(view),"HTML diagram mismatch")


def doc_view(doc,view,width):
    doc.add_heading("Narrative",level=1)
    for b in view["blocks"]:
        k=b["kind"]; key=b["id"]
        if k=="table":
            t=doc.add_table(rows=0,cols=len(b["rows"][0])); t.style="Table Grid"
            for row in b["rows"]:
                for cell,value in zip(t.add_row().cells,row): cell.text=value
            continue
        p=doc.add_paragraph(style={"artifact":"Heading 2","heading":"Heading 2"}.get(k,"Normal"))
        if k=="diagram":
            p.add_run(visible(b,view))
            if key in view["images"]:
                d=states(view)[key]
                # Preserve aspect ratio; limit height to fit typical portrait page.
                w=min(width,150,185*d["width"]/d["height"])
                p.add_run().add_break()
                p.add_run().add_picture(BytesIO(view["images"][key]),width=Mm(w))
            continue
        for run in b.get("runs",[{"text":b["text"],"marks":[]}]):
            r=p.add_run(run["text"]); r.bold="strong" in run["marks"]; r.italic="em" in run["marks"] or k=="quote"
            if "code" in run["marks"] or k=="code": r.font.name="Consolas"
    doc.add_heading("Record tables",level=1)


def verify_doc(doc,view):
    texts=[p.text for p in doc.paragraphs]
    start=texts.index("Narrative")+1 if view["blocks"] else 0
    expected=[visible(b,view)+("\n" if b["kind"]=="diagram" and b["id"] in dict(expected_images(view)) else "")
              for b in view["blocks"] if b["kind"]!="table"]
    end=start+len(expected)
    if view["blocks"]: require(texts[start:end]==expected and texts[end:end+1]==["Record tables"],"DOCX narrative mismatch")
    hashes=[]
    for shape in doc.inline_shapes:
        blip=shape._inline.xpath(".//a:blip")
        require(len(blip)==1,"Unexpected Word image")
        hashes.append(sha(doc.part.related_parts[blip[0].get(qn("r:embed"))].blob))
    require(hashes==[h for _,h in expected_images(view)],"DOCX diagram mismatch")


def xlsx_tables(tables,view):
    return [*tables[:-1],{"name":"Narrative","headers":["Block","Kind","Content"],"rows":rows(view)},tables[-1]] if view["blocks"] else tables


def xlsx_images(wb,view):
    if not view["images"]: return
    ws=wb.create_sheet("Diagrams"); ws.sheet_view.showGridLines=False
    row=1
    for key,data in view["images"].items():
        d=states(view)[key]; ws.cell(row,1,key).data_type="s"
        ws.cell(row,2,caption(d)).data_type="s"
        im=XLImage(BytesIO(data)); factor=min(1,700/im.width,900/im.height)
        im.width=int(im.width*factor); im.height=int(im.height*factor)
        ws.add_image(im,f"A{row+1}"); row+=int(im.height/19)+4


def verify_xlsx_images(wb,view):
    expected=expected_images(view)
    if not expected:
        require("Diagrams" not in wb.sheetnames,"Unexpected diagram sheet"); return
    ws=wb["Diagrams"]; actual=[]
    for im in ws._images:
        row=im.anchor._from.row # anchor at row after the caption, 0-based
        key=ws.cell(row,1).value
        require(ws.cell(row,2).value==caption(states(view)[key]),"XLSX diagram caption mismatch")
        actual.append((key,sha(im._data())))
    require(actual==expected,"XLSX diagram mismatch")

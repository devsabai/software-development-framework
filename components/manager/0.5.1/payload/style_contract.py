"""Pure verifier for the recognized two-level-v1 Publishing profile contract.

Do not import or execute candidate Publisher code during Manager preflight.
"""
import copy
import math
import re

def verify(api,default,override=None):
    require=api["require"]; keys=api["keys"]
    p=copy.deepcopy(default)
    if override is not None:
        require(isinstance(override,dict) and {"profileId","profileVersion"}<=set(override),"Override identity/version required")
        require(override["profileId"]!=p["profileId"],"Override ID equals default")
        def merge(b,patch):
            require(isinstance(patch,dict) and set(patch)<=set(b),"Unknown override key")
            for k,v in patch.items():
                if isinstance(b[k],dict): merge(b[k],v)
                else:
                    require(not isinstance(v,dict),"Unexpected override object")
                    b[k]=v
        merge(p,override)
    keys(p,("profileId","profileVersion","language","branding","page","typography","colors","table","formats"))
    require(isinstance(p["profileId"],str) and re.fullmatch(r"[a-z][a-z0-9]*(?:-[a-z0-9]+)*",p["profileId"]) and p["language"] in ("th","en"),"Invalid profile identity")
    api["stable"](p["profileVersion"])
    keys(p["branding"],("organization","header","footer"))
    require(all(isinstance(x,str) for x in p["branding"].values()),"Invalid branding")
    pg=p["page"]; keys(pg,("size","orientation","marginsMm"))
    require(pg["size"] in ("A4","Letter") and pg["orientation"] in ("portrait","landscape"),"Invalid page")
    keys(pg["marginsMm"],("top","bottom","left","right"))
    def number(v,lo,hi): return type(v) in (int,float) and math.isfinite(v) and lo<=v<=hi
    require(all(number(v,0,40) for v in pg["marginsMm"].values()),"Invalid margins")
    t=p["typography"]; keys(t,("fontFamily","bodySizePt","headingSizesPt","lineSpacing"))
    require(isinstance(t["fontFamily"],str) and re.fullmatch(r"[\w -]{1,80}",t["fontFamily"]),"Unsafe font")
    require(isinstance(t["headingSizesPt"],list) and len(t["headingSizesPt"])==3 and
            all(number(v,6,48) for v in [t["bodySizePt"],*t["headingSizesPt"]]) and number(t["lineSpacing"],1,3),"Invalid typography")
    keys(p["colors"],("heading","tableHeader","tableHeaderText","text","alternateRow","border","background","surface","muted","link"))
    require(all(isinstance(v,str) and re.fullmatch(r"#[0-9a-fA-F]{6}",v) for v in p["colors"].values()),"Invalid color")
    tb=p["table"]; keys(tb,("borderWidthPt","headerRepeat","alternateRows","dateFormat","numberFormat"))
    require(number(tb["borderWidthPt"],0,3) and type(tb["headerRepeat"]) is bool and type(tb["alternateRows"]) is bool and
            tb["dateFormat"]=="yyyy-mm-dd" and tb["numberFormat"] in ("0.##","0.00","0"),"Invalid table style")
    keys(p["formats"],("html","xlsx","docx"))
    for fmt,fields in {"html":("title","navigation","print"),"xlsx":("freezeHeader","filter"),"docx":("pageNumbering",)}.items():
        keys(p["formats"][fmt],fields)
        require(all(isinstance(v,str) if k=="title" else type(v) is bool for k,v in p["formats"][fmt].items()),"Invalid format style")
    return p

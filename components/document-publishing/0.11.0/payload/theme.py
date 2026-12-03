"""Shared, offline design system for portal and generated HTML."""
from html import escape
from model import digest

def css(p):
    t=p["typography"]; c=p["colors"]; tab=p["table"]
    return f"""/* effective-profile:{digest(p)} */
:root{{--background:{c['background']};--surface:{c['surface']};--text:{c['text']};--heading:{c['heading']};--muted:{c['muted']};--link:{c['link']};--border:{c['border']};--alternate:{c['alternateRow']};--table-header:{c['tableHeader']};--table-header-text:{c['tableHeaderText']};--font:'{t['fontFamily']}',system-ui,sans-serif}}
*{{box-sizing:border-box}}body{{font-family:var(--font);font-size:{t['bodySizePt']}pt;line-height:{t['lineSpacing']};background:var(--background);color:var(--text);margin:0}}
main{{max-width:1100px;margin:auto;padding:28px 20px}}h1,h2,h3,h4{{color:var(--heading);line-height:1.3;overflow-wrap:anywhere}}h1{{font-size:{t['headingSizesPt'][0]}pt;margin:0 0 8px}}h2{{font-size:{t['headingSizesPt'][1]}pt;margin-top:0}}h3,h4{{font-size:{t['headingSizesPt'][2]}pt;margin:0 0 8px}}
header,section,.card,.note,details,footer{{background:var(--surface);border:1px solid var(--border);border-radius:10px;padding:18px;margin:12px 0;min-width:0}}header{{border-top:4px solid var(--heading)}}.note{{border-left:4px solid var(--heading)}}.meta,small,figcaption{{color:var(--muted);font-size:.9em;overflow-wrap:anywhere}}.warning{{font-weight:600}}.brand{{color:var(--muted);margin:0 0 8px}}a{{color:var(--link)}}.links,nav,.filter-controls{{display:flex;gap:12px;flex-wrap:wrap;margin:12px 0;align-items:center}}.links a,nav a,.back-link{{color:var(--link);border:1px solid var(--border);border-radius:5px;padding:7px 14px;text-decoration:none;font-weight:600;display:inline-block;background:var(--surface)}}.links a:hover,nav a:hover,.back-link:hover,a:focus-visible{{background:var(--alternate);text-decoration:underline}}.scroll{{overflow-x:auto;max-width:100%}}table{{width:100%;border-collapse:collapse;margin:1rem 0}}th,td{{border:{tab['borderWidthPt']}pt solid var(--border);padding:.5rem;text-align:left;vertical-align:top;white-space:pre-wrap;overflow-wrap:anywhere}}th{{background:var(--table-header);color:var(--table-header-text)}}{('tbody tr:nth-child(even){background:var(--alternate)}' if tab['alternateRows'] else '')}
summary{{cursor:pointer;font-weight:600;color:var(--heading)}}details section{{border:0;padding:0;margin:10px 0}}figure{{margin:1rem 0}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;background:var(--alternate);padding:12px}}blockquote{{border-left:3px solid var(--border);margin:12px 0;padding-left:16px}}.filter-controls input,.filter-controls select{{padding:.35rem;font:inherit;color:var(--text);background:var(--surface);border:1px solid var(--border);border-radius:4px}}progress{{accent-color:var(--heading)}}@media(max-width:600px){{main{{padding:12px}}header,section,.card,details,footer{{padding:12px}}}}"""


def header(p,title,subtitle):
    b=p["branding"]
    return f'<header><p class="brand">{escape(b["organization"])} · {escape(b["header"])}</p><h1>{escape(title)}</h1><p class="meta">{escape(subtitle)}</p></header>'


def footer(p,extra=""):
    return f'<footer><p class="meta">{escape(p["branding"]["footer"])}{extra}</p></footer>'

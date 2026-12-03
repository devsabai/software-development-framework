"""Trusted static document widgets. No project-supplied executable code."""
from datetime import date
from html import escape
from projections import timeline, FILTERABLE

# Only this fixed script is allowed by the HTML CSP. It never inserts HTML.
FILTER_SCRIPT = """(()=>{for(const section of document.querySelectorAll('[data-filterable]')){
const table=section.querySelector('table'), body=table.tBodies[0], input=section.querySelector('input'), status=section.querySelector('select'), count=section.querySelector('output'), sort=section.querySelector('[data-sort]');
const original=Array.from(body.rows), headers=Array.from(table.tHead.rows[0].cells).map(x=>x.textContent), col=headers.indexOf('Status');
for(const value of [...new Set(original.map(r=>r.cells[col].textContent))].sort()){const o=document.createElement('option');o.value=value;o.textContent=value;status.append(o);}
function apply(){const q=input.value.toLocaleLowerCase(), s=status.value;let n=0;for(const r of original){const show=(!s||r.cells[col].textContent===s)&&r.textContent.toLocaleLowerCase().includes(q);r.hidden=!show;if(show)n++;}count.textContent=n+' / '+original.length+' rows';}
function order(){const index=Number(sort.value);const list=[...original];if(index>=0)list.sort((a,b)=>a.cells[index].textContent.localeCompare(b.cells[index].textContent,undefined,{numeric:true,sensitivity:'base'}));for(const row of list)body.append(row);apply();}
for(const [i,name] of headers.entries()){const o=document.createElement('option');o.value=String(i);o.textContent=name;sort.append(o);}
input.addEventListener('input',apply);status.addEventListener('change',apply);sort.addEventListener('change',order);apply();
}})();"""


def controls(name):
    return ('<div class="filter-controls"><label>Search <input type="search" placeholder="Search records"></label> '
            '<label>Status <select><option value="">All</option></select></label> '
            '<label>Sort by <select data-sort><option value="-1">Source order</option></select></label> '
            '<output aria-live="polite"></output></div>') if name in FILTERABLE else ""


def timeline_svg(schedule, colors):
    facts=timeline(schedule)
    if not facts:
        return '<p data-timeline="empty">No complete planned dates available. See schedule for unknown dates.</p>'
    low=min(x[3] for x in facts); high=max(x[4] for x in facts)
    span=max(1,(high-low).days)
    left=205; width=690; top=55; step=35
    def x(d): return left+round((d-low).days/span*width,2)
    parts=[f'<svg data-timeline="schedule" role="img" aria-label="Planned dates timeline; accessible schedule table below" viewBox="0 0 930 {top+len(facts)*step+20}" width="100%" xmlns="http://www.w3.org/2000/svg">',
           f'<text x="{left}" y="20" font-size="12" fill="currentColor">{low.isoformat()}</text>',
           f'<text x="{left+width}" y="20" text-anchor="end" font-size="12" fill="currentColor">{high.isoformat()}</text>',
           f'<line x1="{left}" y1="31" x2="{left+width}" y2="31" stroke="{colors["border"]}"/>']
    for i,(key,title,kind,start,end,status) in enumerate(facts):
        y=top+i*step; a=x(start); b=x(end)
        parts.append(f'<g data-id="{escape(key)}" data-start="{start}" data-end="{end}"><title>{escape(key+" "+title+" | "+status+" | "+str(start)+" to "+str(end))}</title>')
        parts.append(f'<text x="4" y="{y+4}" font-size="12" fill="currentColor">{escape(key+" · "+title[:24])}</text>')
        parts.append(f'<line x1="{left}" y1="{y+14}" x2="{left+width}" y2="{y+14}" stroke="{colors["border"]}" stroke-opacity=".5"/>')
        if kind=="Milestone":
            parts.append(f'<path d="M{a} {y-8} L{a+8} {y} L{a} {y+8} L{a-8} {y} Z" fill="{colors["heading"]}"/>')
        else:
            parts.append(f'<rect x="{a}" y="{y-7}" width="{max(5,b-a)}" height="14" rx="3" fill="{colors["tableHeader"]}"/>')
        parts.append("</g>")
    parts.append("</svg><p>Milestones: diamonds · Tasks: bars · Only known planned dates plotted; all rows and actual dates in schedule below.</p>")
    return "".join(parts)

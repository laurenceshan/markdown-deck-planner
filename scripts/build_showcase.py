"""Build the README showcase from the included fictional fixtures (stdlib only)."""

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "assets" / "showcase"

HTML = r'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Markdown Deck Planner — example showcase</title>
  <link rel="stylesheet" href="general-template.css">
</head>
<body>
<main id="showcase"></main>
<script id="example-data" type="application/json">__DATA__</script>
<script>
const {source, plan} = JSON.parse(document.querySelector('#example-data').textContent);
const esc = value => String(value ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const section = id => plan.narrative.sections.find(s => s.id === id)?.label || id;
const kinds = {architecture:'Architecture', process:'Flowchart', comparison:'Comparison', metrics:'Metric', timeline:'Timeline', gantt:'Gantt'};
const svg = body => `<svg viewBox="0 0 1120 370" role="img" xmlns="http://www.w3.org/2000/svg"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10Z" fill="currentColor"/></marker></defs>${body}</svg>`;
const text = (x,y,t,cls='') => `<text x="${x}" y="${y}" class="${cls}">${esc(t)}</text>`;
const box = (x,y,w,h,label,cls='') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="6" class="node ${cls}"/>${text(x+w/2,y+h/2+9,label,'center')}`;
const edge = (d,label,x,y) => `<path d="${d}" class="edge" marker-end="url(#arrow)"/>${label ? text(x,y,label,'edge-label center') : ''}`;

// The adapter below deliberately supports the bundled example's diagrams only.
// It is a documentation preview, not a general deck-plan renderer.
function visual(v) {
  if(v.type === 'architecture') {
    const components = v.nodes.filter(n => n.kind === 'component');
    const container = v.nodes.find(n => n.kind === 'container');
    return svg(`<rect x="20" y="10" width="1080" height="345" rx="8" class="container"/>${text(60,58,container.label,'muted')}` +
      box(70,130,310,120,components[0].label) + box(740,130,310,120,components[1].label,'accent') +
      edge('M380 165 H740',v.edges[0].label,560,140) + edge('M740 220 H380',v.edges[1].label,560,265));
  }
  if(v.type === 'process') {
    const n = Object.fromEntries(v.nodes.map(n => [n.id,n]));
    const conditions = v.edges.filter(e => e.condition);
    return svg(box(10,110,245,90,n.submit.label) +
      `<polygon points="535,65 655,155 535,245 415,155" class="node accent"/>${text(535,165,n.review.label,'center')}` +
      box(850,110,250,90,n.deliver.label) + box(410,285,250,75,n.revise.label) +
      edge('M255 155 H415','',0,0) + edge('M655 155 H850',conditions[0].condition,752,130) +
      edge('M535 245 V285',conditions[1].condition,700,270) +
      edge('M410 325 H330 V50 H535 V65',v.edges[3].label,420,32) +
      text(132,240,n.submit.lane,'small center') + text(535,195,n.review.lane,'small center'));
  }
  if(v.type === 'comparison') {
    return `<table class="comparison"><thead><tr><th></th>${v.columns.map(c => `<th>${esc(c.label)}</th>`).join('')}</tr></thead><tbody>${v.rows.map(r => `<tr><th>${esc(r.label)}</th>${v.columns.map(c => `<td>${esc(r.cells.find(cell => cell.column_id === c.id).text)}</td>`).join('')}</tr>`).join('')}</tbody></table>`;
  }
  if(v.type === 'metrics') {
    const m = v.metrics[0];
    return `<div class="metric"><div class="metric-value">${esc(m.value)}<span>${esc(m.unit)}</span></div><div class="metric-copy"><h3>${esc(m.label)}</h3><p>${esc(m.period)}</p><p class="qualification">${esc(m.comparison)}</p></div></div>`;
  }
  if(v.type === 'timeline') {
    return `<div class="timeline">${v.events.map(e => `<div class="event"><div class="when">${esc(e.when)}</div><div class="dot"></div><h3>${esc(e.label)}</h3></div>`).join('')}</div><p class="exhibit-note">Planned events</p>`;
  }
  if(v.type === 'gantt') {
    const day = date => Number(date.slice(-2));
    const x = date => 405 + (day(date) - 4) * 44;
    const inclusive = date => day(date) - 1;
    return svg(text(12,28,'Task / owner','small') + [4,8,11,15,18].map(d => text(405+(d-4)*44,28,`Jan ${d}`,'small center')).join('') +
      [4,8,11,15,18].map(d => `<path d="M${405+(d-4)*44} 45 V330" class="gridline"/>`).join('') +
      v.tasks.map((t,i) => {
        const y = 85 + i*110;
        return text(12,y+10,t.name) + text(12,y+44,t.owner,'small') +
          `<rect x="${x(t.start)}" y="${y-15}" width="${(day(t.end)-day(t.start))*44}" height="42" rx="3" class="bar"/>` +
          text(x(t.start),y+62,`Jan ${day(t.start)}–${inclusive(t.end)}`,'small');
      }).join('') + edge('M625 91 H650 V201 H713','',0,0) +
      v.milestones.map(m => `<path d="M${x(m.at)} 285 l12 12 -12 12 -12 -12Z" class="bar"/>${text(12,306,m.name)}${text(x(m.at),347,'Jan 18','small center')}`).join(''));
  }
  throw new Error(`Unsupported visual: ${v.type}`);
}

function slide(s,i) {
  const refs = s.source_refs.map(id => {
    const r = plan.sources.find(r => r.id === id);
    return `${r.file}:${r.start_line}${r.end_line !== r.start_line ? '–'+r.end_line : ''}`;
  }).join(', ');
  let body;
  if(s.role === 'cover') {
    body = `<div class="cover-body"><p class="cover-kicker">Fictional project brief</p><h2>${esc(s.title)}</h2><p class="cover-objective">${esc(plan.deck.objective)}</p><p class="cover-audience">${esc(plan.deck.audience)}</p></div><div class="cover-stripe"></div>`;
  } else {
    body = `<header class="slide-header"><p class="slide-section">${esc(section(s.section_id))}</p><h2>${esc(s.title)}</h2></header><div class="slide-body">${s.visual ? visual(s.visual) : s.blocks.map(b => b.items.map(item => `<p class="reading-copy">${esc(item)}</p>`).join('')).join('')}</div>`;
  }
  return `<article class="slide-shell"><div class="slide ${s.role === 'cover' ? 'cover' : ''}" id="${esc(s.id)}">${body}<footer class="slide-footer"><span>${esc(refs)}</span><span>${String(i+1).padStart(2,'0')} / ${String(plan.slides.length).padStart(2,'0')}</span></footer></div></article>`;
}

const view = new URLSearchParams(location.search).get('view') || 'after';
document.body.dataset.view = view;
const masthead = (number,tag,title,description) => `<header class="masthead"><div class="eyebrow">MARKDOWN DECK PLANNER <span>EXAMPLE SHOWCASE</span></div><div class="stage">${number} / ${tag}</div><h1>${title}</h1><p>${description}</p></header>`;
let content;
if(view === 'before') {
  content = masthead('01','BEFORE','Start with a Markdown brief','The included fictional source. Scope, service interactions, targets and dates are still in prose.') +
    `<section class="source-window"><div class="file-bar"><span>example-input.md</span><span>Markdown / ${source.split('\n').length} lines</span></div><div class="source-code">${source.split('\n').map((line,i) => `<div class="code-line"><span class="line-number">${i+1}</span><code class="${line.startsWith('#') ? 'md-heading' : ''}">${esc(line) || ' '}</code></div>`).join('')}</div></section><div class="page-note">Source: assets/example-input.md. All project details are fictional.</div>`;
} else if(view === 'plan') {
  content = masthead('02','SKILL OUTPUT','A traceable, eight-slide plan','The included fixtures illustrate the outline review and detailed content contract.') +
    `<section class="plan-sheet"><div class="plan-summary"><div><b>${plan.slides.length}</b><span>slides in this example</span></div><div><b>${plan.sources.length}</b><span>registered source passages</span></div><div><b>${plan.slides.filter(s => s.visual).length}</b><span>visual types demonstrated</span></div></div><div class="plan-table"><div class="plan-row table-heading"><span>SLIDE</span><span>TITLE</span><span>VISUAL</span><span>SOURCE</span></div>${plan.slides.map((s,i) => `<div class="plan-row"><span class="plan-number">${String(i+1).padStart(2,'0')}</span><span>${esc(s.title)}</span><span>${esc(s.visual ? kinds[s.visual.type] : s.role === 'cover' ? 'Cover' : 'Text')}</span><span>${esc(s.source_refs.join(', '))}</span></div>`).join('')}</div><div class="plan-detail"><div><h3>Evidence stays attached</h3><p>Claims, source excerpts and line ranges accompany each slide.</p></div><div><h3>Targets keep their meaning</h3><p>100% status-query coverage remains an acceptance target.</p></div></div><div class="approval-note">Workflow: review the proposed count and outline, confirm both, then generate the detailed plan. These fictional fixtures do not record user approval.</div></section><div class="page-note">Example allocation: 1 cover + 7 content slides. The skill has no default slide count.</div>`;
} else if(view === 'after') {
  content = masthead('03','AFTER + TEMPLATE','The same brief, ready to read visually','An illustrative downstream HTML rendering of the existing plan, using a general business template.') +
    `<div class="gallery">${plan.slides.map(slide).join('')}</div><div class="page-note">Fictional example. The skill produces the plan; this separate preview supplies typography, colors and layout.</div>`;
} else {
  throw new Error('Unknown showcase view');
}
document.querySelector('#showcase').innerHTML = content;
// Fixed 16:9 slide coordinates scale into the responsive contact sheet.
function fitSlides() {
  document.querySelectorAll('.slide-shell').forEach(shell => {
    shell.querySelector('.slide').style.transform = `scale(${shell.clientWidth/1280})`;
  });
}
new ResizeObserver(fitSlides).observe(document.querySelector('#showcase'));
fitSlides();
window.showcaseReady = true;
</script>
</body>
</html>
'''


def main():
    source = (ROOT / "assets/example-input.md").read_text(encoding="utf-8").rstrip("\n")
    plan = json.loads((ROOT / "assets/example-deck-plan.json").read_text(encoding="utf-8"))
    data = json.dumps({"source": source, "plan": plan}, ensure_ascii=False).replace("<", "\\u003c")
    DEST.mkdir(parents=True, exist_ok=True)
    (DEST / "index.html").write_text(HTML.replace("__DATA__", data), encoding="utf-8")
    print("Built assets/showcase/index.html from the included example fixtures.")


if __name__ == "__main__":
    main()

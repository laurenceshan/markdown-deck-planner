# SPDX-License-Identifier: MIT
"""Derive review Markdown from deck-plan 1.0; localized labels via --labels."""
import argparse
import json
from pathlib import Path
import re
import sys
from validate_plan import load_plan, validate

# Keys are stable; translate values for other languages using --labels.
ZH = json.loads((Path(__file__).resolve().parents[1] / 'assets/locales/zh.json').read_text(encoding='utf-8-sig'))
EN = {'status':'Status','version':'Version','slides':'Slides','language':'Language','audience':'Audience','objective':'Objective','reading_mode':'Reading mode','policy':'Page policy (all roles included)','notice':'Derived from JSON; edit JSON and regenerate this review. Visual specifications have not been rendered as PPT.','narrative':'Narrative and key points','sections':'Sections','attention':'Items to review','no_questions':'No unresolved questions.','blocking':'Blocking','open':'Open','affects':'Affects','all':'Whole deck','source':'Source','none':'None','note':'Note','warning':'Validation warning','role':'Role','section':'Section','purpose':'Purpose','title_kind':'Title kind','evidence':'Evidence','layout':'Layout hint','renderer':'Renderer decides','takeaway':'Takeaway','visual':'Visual semantics','slide_claims':'Slide claims','refs':'Source references','speaker':'Speaker notes','sources':'Source excerpts','lines':'lines','coverage':'Source coverage','omitted':'Omitted','claims':'Claim ledger','fact':'Source fact','proposal':'Proposal','assumption':'Assumption','not_applicable':'Not applicable','requested':'Requested','pending':'Pending','confirmed':'Confirmed','default':'Planning default'}


def codeblock(text, language=''):
    fence='`'*max(3,max((len(part) for part in re.findall(r'`+',text)),default=0)+1)
    return f'{fence}{language}\n{text}\n{fence}'


def render(plan, report, labels=None):
    deck=plan['deck']; claims={c['id']:c for c in plan['claims']}
    words=dict(ZH if deck['language'].lower().startswith('zh') else EN)
    if labels: words.update(labels)
    def L(key): return words[key]
    lines=[f'# {deck["title"]}', '',f'{L("status")}: **{plan["status"]}** | {L("version")}: {plan["schema_version"]} | {L("slides")}: {len(plan["slides"])}','']
    for key in ('language','audience','objective','reading_mode'):
        lines.append(f'- {L(key)}: {deck[key]}')
    lines += [f'- {L("policy")}: {json.dumps(deck["page_policy"],ensure_ascii=False)}','',L('notice'),'',f'## {L("narrative")}','',plan['narrative']['thesis'],'']
    for cid in plan['narrative']['key_claim_ids']:
        c=claims[cid]; lines.append(f'- [{L(c["kind"])}] {c["text"]} ({cid})')
    lines+=['',f'## {L("sections")}','']
    for section in plan['narrative']['sections']:
        lines.append(f'- {section["label"]}: {", ".join(section["slide_ids"])}')
    lines+=['',f'## {L("attention")}','']
    if not plan['open_questions']: lines.append(L('no_questions'))
    for q in plan['open_questions']:
        lines.append(f'- {q["id"]} [{L("blocking" if q["blocking"] else "open")}] {q["question"]}; {L("affects")}: {", ".join(q["affects"]) or L("all")}; {L("source")}: {", ".join(q["source_refs"]) or L("none")}')
    for c in plan['claims']:
        if c['kind']!='fact': lines.append(f'- {c["id"]} [{L(c["kind"])} / {L(c["approval"])}] {c["text"]}; {L("note")}: {c["note"]}')
    for warning in report['warnings']: lines.append(f'- {L("warning")}: {warning}')
    for number,slide in enumerate(plan['slides'],1):
        lines+=['',f'## {number:02d}. {slide["title"]}','',f'- ID: {slide["id"]}; {L("role")}: {slide["role"]}; {L("section")}: {slide["section_id"]}',
                f'- {L("purpose")}: {slide["purpose"]}',f'- {L("title_kind")}: {slide["title_kind"]}; {L("evidence")}: {", ".join(slide["title_claim_ids"]) or L("none")}',
                f'- {L("layout")}: {slide["layout_hint"] or L("renderer")}']
        if slide['takeaway']: lines+=['',f'**{L("takeaway")}:** {slide["takeaway"]}']
        for block in slide['blocks']:
            lines+=['']
            if block['heading']: lines.append(f'**{block["heading"]}**')
            if block['kind']=='bullets': lines += ['- '+item for item in block['items']]
            else: lines += [item+'\n' for item in block['items']]
            lines.append(f'{L("evidence")}: {", ".join(block["claim_ids"])}')
        if slide['visual']:
            lines+=['',f'### {L("visual")}','',codeblock(json.dumps(slide['visual'],ensure_ascii=False,indent=2),'json')]
        lines+=['',f'### {L("slide_claims")}','']
        for cid in slide['claim_ids']:
            c=claims[cid]
            lines.append(f'- {cid} [{L(c["kind"])} / {L(c["approval"])}] {c["text"]}; {L("source")}: {", ".join(c["source_refs"]) or L("none")}')
        lines+=['',f'{L("refs")}: {", ".join(slide["source_refs"])}','',f'### {L("speaker")}','']
        lines+=['- '+n for n in slide['speaker_notes']] or [L('none')]
    lines+=['',f'## {L("sources")}','']
    for source in plan['sources']:
        lines += [f'### {source["id"]}','',f'{source["file"]}, {L("lines")} {source["start_line"]}–{source["end_line"]}','',codeblock(source['excerpt'],'text'),'']
    lines+=[f'## {L("coverage")}','']
    for item in plan['coverage']:
        lines.append(f'- {item["source_ref"]}: {item["disposition"]} -> {", ".join(item["slide_ids"]) or L("omitted")}; {item["reason"]}')
    lines+=['',f'## {L("claims")}','']
    for c in plan['claims']:
        lines += [f'- {c["id"]} [{L(c["kind"])} / {L(c["approval"])}] {c["text"]}; {L("source")}: {", ".join(c["source_refs"]) or L("none")}; {L("note")}: {c["note"] or L("none")}']
    return '\n'.join(lines).rstrip()+'\n'


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan'); parser.add_argument('--output',required=True)
    parser.add_argument('--source-root'); parser.add_argument('--labels',help='JSON object mapping stable EN/ZH keys to translated label values')
    args=parser.parse_args()
    try:
        if Path(args.plan).resolve()==Path(args.output).resolve(): raise ValueError('output must differ from input')
        plan=load_plan(args.plan); report=validate(plan,args.source_root)
        if report['errors']:
            print(json.dumps(report,ensure_ascii=False,indent=2),file=sys.stderr); return 1
        labels=load_plan(args.labels) if args.labels else None
        if labels is not None and (not isinstance(labels,dict) or set(labels)-set(EN) or not all(isinstance(v,str) and v for v in labels.values())):
            raise ValueError('labels must map known keys to nonempty strings')
        language=plan['deck']['language'].lower()
        if not language.startswith(('zh','en')) and (labels is None or set(labels)!=set(EN)):
            raise ValueError('provide all label translations via --labels for a language other than zh/en')
        Path(args.output).write_text(render(plan,report,labels),encoding='utf-8')
        print(f'Wrote {args.output}'); return 0
    except (OSError,ValueError,RecursionError) as exc:
        print(f'Input/runtime error: {exc}',file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())

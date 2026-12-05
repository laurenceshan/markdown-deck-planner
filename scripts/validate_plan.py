# SPDX-License-Identifier: MIT
"""Validate deck-plan 1.0. Python 3.10+, standard library only.
Schema engine implements only the keywords used by the bundled schema.
"""
import argparse
import datetime as dt
import json
import math
from pathlib import Path
import re
import sys

SCHEMA = Path(__file__).resolve().parents[1] / 'references/deck-plan.schema.json'


def schema_errors(value, schema, root=None, path='$'):
    root = root or schema
    errors = []
    if '$ref' in schema:
        target = root
        for part in schema['$ref'].split('/')[1:]:
            target = target[part]
        return schema_errors(value, target, root, path)
    if 'oneOf' in schema:
        matches = sum(not schema_errors(value, sub, root, path) for sub in schema['oneOf'])
        if matches != 1:
            return [f'{path}: must match exactly one visual variant (matched {matches})']
    if 'const' in schema and value != schema['const']:
        errors.append(f'{path}: expected constant {schema["const"]!r}')
    if 'enum' in schema and value not in schema['enum']:
        errors.append(f'{path}: expected one of {schema["enum"]}')
    kinds = {'null':lambda v:v is None, 'boolean':lambda v:isinstance(v,bool),
             'string':lambda v:isinstance(v,str), 'integer':lambda v:type(v) is int,
             'number':lambda v:type(v) in (int,float) and math.isfinite(v),
             'array':lambda v:isinstance(v,list), 'object':lambda v:isinstance(v,dict)}
    expected = schema.get('type')
    if expected and not any(kinds[k](value) for k in ([expected] if isinstance(expected,str) else expected)):
        return errors+[f'{path}: wrong type, expected {expected}']
    if isinstance(value,str):
        if len(value)<schema.get('minLength',0): errors.append(f'{path}: empty text')
        if 'pattern' in schema and not re.search(schema['pattern'],value): errors.append(f'{path}: invalid identifier')
    if type(value) in (int,float) and 'minimum' in schema and value < schema['minimum']:
        errors.append(f'{path}: must be >= {schema["minimum"]}')
    if isinstance(value,list):
        if len(value)<schema.get('minItems',0): errors.append(f'{path}: too few items')
        if schema.get('uniqueItems') and len({json.dumps(v,sort_keys=True) for v in value}) != len(value): errors.append(f'{path}: duplicate items')
        for i,v in enumerate(value): errors += schema_errors(v,schema['items'],root,f'{path}[{i}]')
    if isinstance(value,dict):
        for key in schema.get('required',[]):
            if key not in value: errors.append(f'{path}: missing {key}')
        props=schema.get('properties',{})
        for key,v in value.items():
            if key in props: errors += schema_errors(v,props[key],root,f'{path}.{key}')
            elif schema.get('additionalProperties') is False: errors.append(f'{path}: unknown field {key}')
    return errors


def validate(plan, source_root=None):
    errors=schema_errors(plan,json.loads(SCHEMA.read_text(encoding='utf-8-sig')))
    warnings=[]
    if errors: return {'errors':errors,'warnings':warnings}
    def error(message): errors.append(message)
    def warn(message): warnings.append(message)
    def index(items, label):
        result={}
        for item in items:
            if item['id'] in result: error(f'{label}: duplicate id {item["id"]}')
            result[item['id']]=item
        return result
    sources=index(plan['sources'],'sources')
    claims=index(plan['claims'],'claims')
    slides=index(plan['slides'],'slides')
    index(plan['open_questions'],'open_questions')
    def check_refs(values, allowed, label):
        for value in values:
            if value not in allowed: error(f'{label}: unknown reference {value}')
    def cycle(graph,label):
        active=set(); done=set()
        def walk(node):
            if node in active:
                error(f'{label}: cycle involving {node}'); return
            if node in done: return
            active.add(node)
            for child in graph.get(node,[]): walk(child)
            active.remove(node); done.add(node)
        for node in graph: walk(node)
    for source in sources.values():
        sid=source['id']
        path=Path(source['file'])
        if path.is_absolute() or re.match(r'^[A-Za-z]:',source['file']) or '..' in re.split(r'[\\/]',source['file']): error(f'{sid}: source file must be a relative path without parent traversal')
        if source['end_line']<source['start_line']: error(f'{sid}: end_line before start_line')
        if source_root:
            try:
                base=Path(source_root).resolve()
                file=(base/path).resolve()
                if not file.is_relative_to(base): raise ValueError('source path leaves root')
                lines=file.read_text(encoding='utf-8-sig').splitlines()
                if source['end_line']>len(lines): error(f'{sid}: source line range exceeds file')
                excerpt='\n'.join(lines[source['start_line']-1:source['end_line']])
                if source['excerpt'].replace('\r\n','\n').rstrip('\n')!=excerpt: error(f'{sid}: excerpt does not match source line range')
            except (OSError,ValueError) as exc: error(f'{sid}: cannot read source: {exc}')
    if not source_root: warn('Source text was not verified; provide --source-root to check line ranges and excerpts.')
    for c in claims.values():
        check_refs(c['source_refs'],sources,c['id'])
        if c['kind']=='fact':
            if not c['source_refs']: error(f'{c["id"]}: fact requires sources')
            if c['approval']!='not_applicable': error(f'{c["id"]}: fact approval must be not_applicable')
        else:
            if c['approval']=='not_applicable': error(f'{c["id"]}: non-fact requires an approval state')
            if c['approval']=='default' and c['kind']!='assumption': error(f'{c["id"]}: default is only for planning assumptions')
            if not c['note']: error(f'{c["id"]}: non-fact requires an explanatory note')
        if c['approval']=='pending': warn(f'{c["id"]}: pending {c["kind"]}')
    p=plan['deck']['page_policy']; count=len(plan['slides'])
    if p['target_min']>p['target_max']: error('page_policy: target_min exceeds target_max')
    if p['exact'] is not None and count!=p['exact']: error(f'Hard page count: expected {p["exact"]}, got {count}')
    if p['maximum'] is not None and count>p['maximum']: error(f'Hard page cap: {count} exceeds {p["maximum"]}')
    if p['exact'] is not None and p['maximum'] is not None and p['exact']>p['maximum']: error('page_policy: exact exceeds maximum')
    if not p['target_min']<=count<=p['target_max']: warn(f'{count} slides outside soft target {p["target_min"]}-{p["target_max"]}')
    check_refs(plan['narrative']['key_claim_ids'],claims,'narrative')
    sections=index(plan['narrative']['sections'],'sections')
    assigned=[]
    for section in sections.values():
        check_refs(section['slide_ids'],slides,section['id']); assigned+=section['slide_ids']
        for sid in section['slide_ids']:
            if sid in slides and slides[sid]['section_id']!=section['id']: error(f'{sid}: inconsistent section_id')
    if assigned!=list(slides): error('sections: slide_ids must partition slides in exact presentation order')
    all_used=set()
    def unresolved(sid, label):
        warn(f'{label}: unresolved value')
        if not any(not q['affects'] or sid in q['affects'] for q in plan['open_questions']):
            error(f'{label}: missing value requires an open_question affecting {sid}')
    for slide in slides.values():
        sid=slide['id']; used=set(slide['claim_ids']); all_used |= used
        check_refs(used,claims,sid); check_refs(slide['source_refs'],sources,sid)
        check_refs([slide['section_id']],sections,sid)
        check_refs(slide['title_claim_ids'],used,f'{sid}.title')
        if slide['title_kind']=='finding' and not slide['title_claim_ids']: error(f'{sid}: finding title requires title_claim_ids')
        for cid in used:
            if cid in claims:
                missing=set(claims[cid]['source_refs'])-set(slide['source_refs'])
                if missing: error(f'{sid}: source_refs missing sources for {cid}: {sorted(missing)}')
        def visit(value,label):
            if isinstance(value,dict):
                if 'claim_ids' in value: check_refs(value['claim_ids'],used,label)
                for key,item in value.items(): visit(item,label+'.'+key)
            elif isinstance(value,list):
                for i,item in enumerate(value): visit(item,f'{label}[{i}]')
        visit(slide['blocks'],sid+'.blocks'); visual=slide['visual']
        if visual is None: continue
        visit(visual,sid+'.visual'); kind=visual['type']
        if kind in ('architecture','process'):
            nodes=index(visual['nodes'],sid+'.nodes'); index(visual['edges'],sid+'.edges')
            for edge in visual['edges']: check_refs([edge['from'],edge['to']],nodes,f'{sid}.{edge["id"]}')
            if kind=='architecture':
                parents={}
                for node in nodes.values():
                    parent=node['parent_id']; parents[node['id']]=[parent] if parent in nodes else []
                    if parent is not None:
                        check_refs([parent],nodes,f'{sid}.{node["id"]}')
                        if parent in nodes and nodes[parent]['kind']!='container': error(f'{sid}: parent {parent} must be a container')
                cycle(parents,sid+'.containment')
            else:
                for node in nodes.values():
                    outgoing=[e for e in visual['edges'] if e['from']==node['id']]
                    if node['kind']=='decision':
                        conditions=[e['condition'] for e in outgoing]
                        if len(outgoing)<2 or None in conditions or len(set(conditions))!=len(conditions): warn(f'{sid}.{node["id"]}: incomplete or ambiguous decision branches')
        elif kind=='timeline':
            index(visual['events'],sid+'.events')
            for event in visual['events']:
                if event['when'] is None: unresolved(sid,f'{sid}.{event["id"]}.when')
        elif kind=='comparison':
            columns=index(visual['columns'],sid+'.columns'); index(visual['rows'],sid+'.rows')
            for row in visual['rows']:
                ids=[c['column_id'] for c in row['cells']]
                if len(ids)!=len(set(ids)) or set(ids)!=set(columns): error(f'{sid}.{row["id"]}: cells must cover each column exactly once')
        elif kind=='metrics':
            index(visual['metrics'],sid+'.metrics')
            for metric in visual['metrics']:
                if metric['value'] is None: unresolved(sid,f'{sid}.{metric["id"]}.value')
        elif kind=='gantt':
            tasks=index(visual['tasks'],sid+'.tasks'); milestones=index(visual['milestones'],sid+'.milestones')
            if set(tasks)&set(milestones): error(f'{sid}: task and milestone ids collide')
            axis=visual['time_axis']; mode=axis['mode']
            if mode=='calendar' and (axis['unit']!='day' or axis['origin'] is not None): error(f'{sid}: calendar axis needs unit=day, origin=null')
            if mode=='relative' and not axis['origin']: error(f'{sid}: relative axis needs origin label')
            if mode=='unscheduled' and axis['origin'] is not None: error(f'{sid}: unscheduled axis origin must be null')
            def point(value,label):
                if value is None:
                    unresolved(sid,label); return None
                if mode=='unscheduled': error(f'{label}: unscheduled mode requires null'); return None
                if mode=='calendar':
                    try:
                        if not isinstance(value,str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}',value): raise ValueError()
                        return dt.date.fromisoformat(value)
                    except ValueError: error(f'{label}: invalid ISO date'); return None
                if type(value) not in (int,float) or value<0: error(f'{label}: relative time requires nonnegative number'); return None
                return value
            bounds={}; graph={}
            for task in tasks.values():
                tid=task['id']; start=point(task['start'],sid+'.'+tid+'.start'); end=point(task['end'],sid+'.'+tid+'.end')
                bounds[tid]=(start,end)
                if start is not None and end is not None and end<=start: error(f'{sid}.{tid}: task end must be after start; use milestone for zero duration')
                deps=[d['task_id'] for d in task['depends_on']]
                if len(deps)!=len(set(deps)): error(f'{sid}.{tid}: duplicate dependencies')
                check_refs(deps,tasks,f'{sid}.{tid}.depends_on'); graph[tid]=[d for d in deps if d in tasks]
            cycle(graph,sid+'.dependencies')
            for tid,deps in graph.items():
                start=bounds[tid][0]
                for dep in deps:
                    end=bounds[dep][1]
                    if start is not None and end is not None and start<end: error(f'{sid}.{tid}: FS dependency on {dep} overlaps predecessor')
            for m in milestones.values(): point(m['at'],sid+'.'+m['id']+'.at')
    covered={}
    for item in plan['coverage']:
        source=item['source_ref']; check_refs([source],sources,'coverage'); check_refs(item['slide_ids'],slides,'coverage')
        if source in covered: error(f'coverage: duplicate {source}')
        covered[source]=item
        if item['disposition']=='omitted' and item['slide_ids']: error(f'coverage: omitted source {source} cannot list slides')
        if item['disposition']!='omitted' and not item['slide_ids']: error(f'coverage: used source {source} needs slides')
        actual={s['id'] for s in slides.values() if source in s['source_refs']}
        if set(item['slide_ids'])!=actual: error(f'coverage: {source} slide_ids do not match actual source_refs')
        if item['disposition']=='appendix' and any(slides[s]['role']!='appendix' for s in item['slide_ids'] if s in slides): error(f'coverage: {source} marked appendix but used in other slide roles')
    if set(covered)!=set(sources): error('coverage must account for every registered source exactly once')
    for q in plan['open_questions']:
        check_refs(q['affects'],slides,q['id']); check_refs(q['source_refs'],sources,q['id'])
        warn(f'{q["id"]}: {"blocking" if q["blocking"] else "open"} question: {q["question"]}')
    pending=any(c['approval']=='pending' for c in claims.values())
    if plan['status']=='ready' and (pending or plan['open_questions']): error('ready plan cannot contain pending claims or open_questions')
    for cid in set(claims)-all_used-set(plan['narrative']['key_claim_ids']):
        if claims[cid]['approval']!='default': warn(f'{cid}: claim is not used in slides or key takeaways')
    return {'errors':errors,'warnings':warnings}


def load_plan(path):
    def reject_constant(value): raise ValueError(f'Non-finite JSON number: {value}')
    def pairs(items):
        result={}
        for key,value in items:
            if key in result: raise ValueError(f'Duplicate JSON key: {key}')
            result[key]=value
        return result
    return json.loads(Path(path).read_text(encoding='utf-8-sig'),parse_constant=reject_constant,object_pairs_hook=pairs)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan'); parser.add_argument('--source-root'); parser.add_argument('--report')
    args=parser.parse_args()
    try:
        report=validate(load_plan(args.plan),args.source_root)
        if args.report: Path(args.report).write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
        print(json.dumps(report,ensure_ascii=False,indent=2))
        return 1 if report['errors'] else 0
    except (OSError,ValueError,RecursionError) as exc:
        print(f'Input/runtime error: {exc}',file=sys.stderr); return 2

if __name__=='__main__': sys.exit(main())

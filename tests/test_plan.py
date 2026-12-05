# SPDX-License-Identifier: MIT
"""Portable regression tests for the contract and review renderer."""
import copy
import json
from pathlib import Path
import sys
import unittest
import subprocess
import tempfile

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'scripts'))
from validate_plan import load_plan,validate
from render_review import render,EN,ZH
base=load_plan(root/'assets/example-deck-plan.json')

class ContractBehavior(unittest.TestCase):
    def check_bad(self,edit,contains):
        p=copy.deepcopy(base); edit(p)
        result=validate(p,root/'assets')
        self.assertTrue(any(contains in e for e in result['errors']),result)
    def test_complete_example_and_explicit_process_loop(self):
        self.assertEqual(validate(base,root/'assets'),{'errors':[],'warnings':[]})
    def test_source_mismatch(self):
        self.check_bad(lambda p:p['sources'][0].update(excerpt='Incorrect excerpt'), 'excerpt does not match')
    def test_source_path_escape(self):
        self.check_bad(lambda p:p['sources'][0].update(file='../other.md'), 'relative path')
    def test_duplicate_ids(self):
        self.check_bad(lambda p:p['claims'].append(copy.deepcopy(p['claims'][0])), 'duplicate id')
    def test_missing_claim(self):
        self.check_bad(lambda p:p['slides'][2]['visual']['edges'][0].update(claim_ids=['nonexistent']), 'unknown reference')
    def test_lost_coverage(self):
        self.check_bad(lambda p:p['coverage'].pop(), 'every registered source')
    def test_incorrect_coverage_assignment(self):
        self.check_bad(lambda p:p['coverage'][0].update(slide_ids=['s02']), 'actual source_refs')
    def test_parent_cycle(self):
        self.check_bad(lambda p:p['slides'][2]['visual']['nodes'][0].update(parent_id='business'), 'cycle')
    def test_dependency_cycle(self):
        self.check_bad(lambda p:p['slides'][7]['visual']['tasks'][0].update(depends_on=[{'task_id':'t2','claim_ids':['c8']}]), 'cycle')
    def test_invalid_calendar_date(self):
        self.check_bad(lambda p:p['slides'][7]['visual']['tasks'][0].update(start='2027-02-30'), 'invalid ISO date')
    def test_fs_overlap(self):
        self.check_bad(lambda p:p['slides'][7]['visual']['tasks'][1].update(start='2027-01-08'), 'overlaps predecessor')
    def test_hard_page_count(self):
        self.check_bad(lambda p:p['deck']['page_policy'].update(exact=10), 'Hard page count')
    def test_pending_is_not_ready(self):
        self.check_bad(lambda p:p['claims'][0].update(kind='proposal',approval='pending',note='Proposal'), 'ready plan cannot')
    def test_missing_date_needs_question(self):
        self.check_bad(lambda p:p['slides'][7]['visual']['tasks'][0].update(start=None), 'missing value requires')
    def test_unscheduled_draft_remains_usable(self):
        p=copy.deepcopy(base); p['status']='draft'; v=p['slides'][7]['visual'];v['time_axis']['mode']='unscheduled'
        for t in v['tasks']: t['start']=t['end']=None
        v['milestones'][0]['at']=None
        p['open_questions']=[{'id':'q1','question':'Please confirm the schedule','affects':['s08'],'blocking':False,'source_refs':['src8']}]
        r=validate(p,root/'assets');self.assertFalse(r['errors'],r);self.assertTrue(r['warnings'])
    def test_relative_schedule(self):
        p=copy.deepcopy(base);v=p['slides'][7]['visual'];v['time_axis']={'mode':'relative','unit':'week','origin':'Project kickoff'}
        v['tasks'][0].update(start=0,end=1);v['tasks'][1].update(start=1,end=2);v['milestones'][0]['at']=2
        self.assertFalse(validate(p,root/'assets')['errors'])
    def test_comparison_column_gap(self):
        self.check_bad(lambda p:p['slides'][4]['visual']['rows'][0]['cells'][0].update(column_id='pilot'), 'cover each column')
    def test_missing_fact_source(self):
        self.check_bad(lambda p:p['claims'][0].update(source_refs=[]), 'fact requires sources')
    def test_unknown_fields(self):
        self.check_bad(lambda p:p.update(layout_pixels={}), 'unknown field')
    def test_deterministic_review_preserves_all_visuals_and_sources(self):
        md=render(base,validate(base,root/'assets'))
        self.assertEqual(md,render(base,validate(base,root/'assets')))
        for s in base['slides']:
            self.assertIn(s['title'],md)
            if s['visual']:self.assertIn(json.dumps(s['visual'],ensure_ascii=False,indent=2),md)
        for s in base['sources']:self.assertIn(s['excerpt'],md)
    def test_english_labels_do_not_translate_original_content(self):
        p=copy.deepcopy(base);p['deck']['language']='en-US';md=render(p,validate(p,root/'assets'))
        self.assertIn('## Source excerpts',md);self.assertIn(base['sources'][0]['excerpt'],md)
    def test_nonfinite_and_duplicate_json_keys_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path=Path(directory)/'invalid-plan.json'
            for text in ['{"x":NaN}','{"x":1,"x":2}']:
                path.write_text(text,encoding='utf-8')
                with self.assertRaises(ValueError):load_plan(path)

    def test_optional_chinese_locale_preserves_content(self):
        self.assertEqual(set(EN),set(ZH))
        p=copy.deepcopy(base);p['deck']['language']='zh-CN'
        md=render(p,validate(p,root/'assets'))
        self.assertIn('## '+ZH['sources'],md)
        self.assertIn(base['sources'][0]['excerpt'],md)

    def test_cli_runs_outside_repository_root(self):
        with tempfile.TemporaryDirectory() as directory:
            output=Path(directory)/'review.md'
            command=[sys.executable,'-X','utf8',str(root/'scripts/render_review.py'),str(root/'assets/example-deck-plan.json'),'--output',str(output),'--source-root',str(root/'assets')]
            result=subprocess.run(command,cwd=directory,capture_output=True,text=True,encoding='utf-8')
            self.assertEqual(result.returncode,0,result.stderr)
            md=output.read_text(encoding='utf-8')
            self.assertIn('## Source excerpts',md)
            self.assertIn(base['deck']['title'],md)

if __name__=='__main__':unittest.main(verbosity=2)

import importlib.util
from pathlib import Path
import unittest
spec=importlib.util.spec_from_file_location('workflow',Path(__file__).with_name('check_work_items.py'))
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
class Tests(unittest.TestCase):
 def item(self):
  return {'items':[{'id':'T','owner':'worker','input_ref':'commit','source_message_id':'M','events':[{'state':'ACKNOWLEDGED','actor':'worker','evidence':['dispatch']},{'state':'IN_PROGRESS','actor':'worker','evidence':['checkpoint']}]}]}
 def test_valid_active(self):self.assertEqual(m.validate(self.item()),[])
 def test_duplicate(self):
  d=self.item();d['items']*=2;self.assertTrue(m.validate(d))
 def test_no_close_without_acceptance(self):
  d=self.item();d['items'][0]['events'].append({'state':'CLOSED','actor':'worker','evidence':['x'],'decision_ref':'x'});self.assertTrue(m.validate(d))
 def test_no_result_without_artifact(self):
  d=self.item();d['items'][0]['events'].append({'state':'RESULT_SUBMITTED','actor':'worker','evidence':['x']});self.assertTrue(m.validate(d))
 def test_handover_requires_ack(self):
  d=self.item();i=d['items'][0];i['successor_ids']=['S'];i['events'] += [{'state':'HANDOFF_PENDING','actor':'worker','evidence':['x']},{'state':'CLOSED_HANDOVER','actor':'worker','evidence':['x']}];self.assertTrue(m.validate(d))
 def test_handover_ack(self):
  d=self.item();i=d['items'][0];i['successor_ids']=['S'];i['events'] += [{'state':'HANDOFF_PENDING','actor':'worker','evidence':['x']},{'state':'CLOSED_HANDOVER','actor':'worker','evidence':['x'],'receiver_ack_ref':'actual-reply'}];self.assertEqual(m.validate(d),[])
 def test_no_self_acceptance(self):
  d=self.item();d['items'][0]['events'] += [{'state':'RESULT_SUBMITTED','actor':'worker','evidence':['x'],'artifacts':['report']},{'state':'ACCEPTED','actor':'worker','evidence':['x'],'decision_ref':'x'}];self.assertTrue(m.validate(d))
 def test_unknown_state(self):
  d=self.item();d['items'][0]['events'][1]['state']='DONE';self.assertTrue(m.validate(d))
if __name__=='__main__':unittest.main()

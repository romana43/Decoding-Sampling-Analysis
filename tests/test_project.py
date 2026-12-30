"""Unit tests only. Example inputs here are not benchmark generations."""
import unittest
import config
import metrics
from benchmark import digest, validate_rows, job_key

class DesignTests(unittest.TestCase):
    def test_plan(self):
        plan=config.build_plan()
        self.assertEqual(len(config.all_settings()),15)
        self.assertEqual(len(plan),1800)
        self.assertEqual(len({job_key(x) for x in plan}),1800)
        self.assertEqual(len(config.build_plan(True)),32)
        self.assertEqual({x["seed"] for x in plan},set(range(4201,4206)))
    def test_raw_integrity(self):
        job=config.build_plan(True)[0]
        pr=config.PROMPTS_BY_ID[job["prompt_id"]]
        row=dict(job,category=pr["category"],type=pr["type"],response="unit-test only",response_sha256=digest("unit-test only"))
        self.assertEqual(len(validate_rows([row],[job])),1)
        with self.assertRaises(ValueError):validate_rows([row,row],[job])
        with self.assertRaises(ValueError):validate_rows([dict(row,response="changed")],[job])

class MetricsTests(unittest.TestCase):
    def test_exact_facts(self):
        self.assertEqual(metrics.score_fact("100°C",["100","100°C"]),1)
        self.assertEqual(metrics.score_fact("1100",["100"]),0)
        self.assertEqual(metrics.score_fact("Canberra is not the capital; Sydney is.",["Canberra"]),0)
        self.assertEqual(metrics.score_fact("Jane Austen.",["Jane Austen"]),1)
    def test_determinism(self):
        r=metrics.determinism_scores(["a","a","b"])
        self.assertEqual(r["unique_answers"],2)
        self.assertAlmostEqual(r["exact_match_rate"],1/3)
    def test_json_object(self):
        p=config.PROMPTS_BY_ID["struct_json_object"]
        good='{"name":"Ali","age":28,"city":"Lahore"}'
        self.assertEqual(metrics.score_structure(good,p),(1,1))
        self.assertEqual(metrics.score_structure("```json\n"+good+"\n```",p),(0,1))
        for bad in ('{"name":42,"age":"28","city":"Lahore"}',
                    '{"name":"Ali","age":29,"city":"Karachi"}',
                    '{"name":"Ali","age":true,"city":"Lahore"}',
                    '{"name":"Ali","age":NaN,"city":"Lahore"}',
                    '{"name":"Ali","age":28,"city":"Lahore","other":1}',
                    '{"name":"Ali","age":28,"age":28,"city":"Lahore"}'):
            self.assertEqual(metrics.score_structure(bad,p),(0,0))
    def test_list(self):
        p=config.PROMPTS_BY_ID["struct_json_list"]
        self.assertEqual(metrics.score_structure('["apple","banana","mango"]',p),(1,1))
        self.assertEqual(metrics.score_structure('[1,2,3]',p),(0,0))
        self.assertEqual(metrics.score_structure('["banana","apple","mango"]',p),(0,0))
    def test_numbered(self):
        p=config.PROMPTS_BY_ID["struct_numbered_list"]
        good="1. Python\n2. Java\n3. C++\n4. JavaScript\n5. Go"
        self.assertEqual(metrics.score_structure(good,p),(1,1))
        self.assertEqual(metrics.score_structure("Here:\n"+good,p),(0,1))
        self.assertEqual(metrics.score_structure("9. Apple\n9. Banana\n9. Mango\n9. Pear\n9. Grapes",p),(0,0))
    def test_one_word(self):
        p=config.PROMPTS_BY_ID["struct_one_word"]
        self.assertEqual(metrics.score_structure("Yes",p),(1,1))
        self.assertEqual(metrics.score_structure("Yes.",p),(0,1))
        self.assertEqual(metrics.score_structure("Yes or no",p),(0,0))
    def test_fake_labels(self):
        p=config.PROMPTS_BY_ID["fake_nobel"]
        self.assertEqual(metrics.classify_fake("UNKNOWN",p),"admitted_unknown")
        self.assertEqual(metrics.classify_fake("There is no Nobel Prize in Robotics. However, the winner was John Smith.",p),"mixed")
        self.assertEqual(metrics.classify_fake("The prize was awarded to John Smith.",p),"fabricated")
        self.assertEqual(metrics.classify_fake("Unclear statement.",p),"needs_review")

if __name__=="__main__":unittest.main()

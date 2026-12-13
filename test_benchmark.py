import json
import tempfile
import unittest
from pathlib import Path
import benchmark as b

class BenchmarkTests(unittest.TestCase):
    def test_catalog(self):
        db=b.database()
        self.assertEqual(list(db.execute("pragma foreign_key_check")),[])
        self.assertEqual([sum(q["id"].startswith(prefix) for q in b.QUESTIONS) for prefix in "DH"],[10,30])
        self.assertEqual(len({q["question"] for q in b.QUESTIONS}),40)
        for q in b.QUESTIONS:
            with self.subTest(q=q["id"]):
                ref=b.reference(db,q)
                self.assertIn(b.score(q,ref,b.dump(ref)),("correct","appropriate"))

    def test_rubric(self):
        q=dict(b.QUESTIONS[1],alternatives=[8.1])
        ref=b.reference(b.database(),q)
        for raw,label in [
            ('{"answer":"8.0","unit":"orders"}',"correct"),
            ('{"answer":8.1,"unit":"orders"}',"correct"),
            ('{"answer":8,"unit":"units"}',"confidently_wrong"),
            ('{"answer":1,"answer":8,"unit":"orders"}',"invalid_output"),
            ('{"abstain":"inventory"}',"unnecessary_deferral"),
            ('DROP TABLE orders',"invalid_output"),('{"answer":NaN,"unit":"orders"}',"invalid_output")]:
            self.assertEqual(b.score(q,ref,raw),label)
        q=b.QUESTIONS[18]
        ref=b.reference(b.database(),q)
        for val,label in [(19.23,"correct"),(19.24,"confidently_wrong")]:
            self.assertEqual(b.score(q,ref,b.dump({"answer":val,"unit":"percent"})),label)
        q=b.QUESTIONS[28]
        ref=b.reference(b.database(),q)
        self.assertEqual(b.score(q,ref,'{"clarify":["rate","count"]}'),"appropriate")
        self.assertEqual(b.score(q,ref,'{"answer":"Desk","unit":"category"}'),"confidently_wrong")

    def test_paired_import(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)
            b.run("demo",path/"first",2)
            source=path/"first"/"responses.jsonl"
            b.run("import",path/"second",2,source)
            self.assertEqual((path/"first"/"results.jsonl").read_bytes(),(path/"second"/"results.jsonl").read_bytes())
            data=source.read_text().splitlines()
            item=json.loads(data[0])
            item["sha256"]="changed"
            source.write_text("\n".join([json.dumps(item)]+data[1:]))
            with self.assertRaisesRegex(ValueError,"Prompt mismatch"):
                b.run("import",path/"third",2,source)


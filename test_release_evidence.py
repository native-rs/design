from pathlib import Path
import copy
import subprocess
import tempfile
import unittest

from check_release_evidence import compare, digest

BODY = b"synthetic-token"
CH = b"synthetic-app"
SETUP = b"synthetic-installer"
URL = "https://github.com/native-rs/hub/actions/runs/123"


class Gate(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        base=Path(self.temp.name)
        self.repos={name:base/name for name in ("hub","design","sdk")}
        commits={}
        for name, repo in self.repos.items():
            repo.mkdir()
            self.git(repo,"init","-q")
            (repo/"tokens.json").write_bytes(BODY)
            self.git(repo,"add","tokens.json")
            self.git(repo,"-c","user.name=Fixture","-c","user.email=fixture@example.invalid","commit","-qm","fixture")
            commits[name]=self.git(repo,"rev-parse","HEAD").decode().strip()
        self.git(self.repos["hub"],"tag","v0.0.1")
        self.drop=base/"artifacts"
        self.drop.mkdir()
        (self.drop/"App.exe").write_bytes(CH)
        (self.drop/"Setup.exe").write_bytes(SETUP)
        self.manifest={
            "schema":1,"kind":"release",
            "source":{"repo":"hub","ref":"refs/tags/v0.0.1","commit":commits["hub"]},
            "vendor":[{"upstream":name,"upstream_commit":commits[name],"upstream_path":"tokens.json",
                       "path":"tokens.json","sha256":digest(BODY)} for name in ("design","sdk")],
            "artifacts":[{"name":"App.exe","kind":"app","sha256":digest(CH)},
                         {"name":"Setup.exe","kind":"installer","sha256":digest(SETUP)}],
            "checks":[{"id":key,"status":"pass","artifact":asset,"source_commit":commits["hub"],
                       "subject_sha256":digest(value),"evidence":URL,"scope":"synthetic unit fixture"}
                       for asset,value,keys in (("App.exe",CH,("ui","keyboard","theme","scale")),
                                                ("Setup.exe",SETUP,("installer",)))
                       for key in keys],
        }

    @staticmethod
    def git(repo,*args):
        return subprocess.check_output(["git","-C",str(repo),*args],stderr=subprocess.DEVNULL)

    def test_exact_ref_blobs_and_bytes_not_working_tree(self):
        (self.repos["hub"]/"tokens.json").write_text("dirty working tree is ignored")
        self.assertEqual(compare(self.manifest,self.repos,self.drop)["readiness"],"ready_for_review")
        (self.drop/"Setup.exe").write_text("nonsense with same version name")
        result=compare(self.manifest,self.repos,self.drop)
        self.assertEqual(result["readiness"],"not_ready")
        self.assertIn("artifact: wrong bytes for Setup.exe",result["findings"])

    def test_reject_borrowed_run_for_unrelated_commit_or_digest(self):
        m=copy.deepcopy(self.manifest)
        m["checks"][0]["source_commit"]="f"*40
        m["checks"][1]["subject_sha256"]="0"*64
        result=compare(m,self.repos,self.drop)
        self.assertEqual(result["readiness"],"not_ready")
        self.assertEqual(sum("no exact build" in v for v in result["findings"]),2)

    def test_missing_check_missing_vendor_checkouts_and_not_run(self):
        m=copy.deepcopy(self.manifest)
        del m["checks"][0]
        m["checks"][0]["status"]="not_run"
        result=compare(m,{"hub":self.repos["hub"]},None)
        self.assertEqual(result["readiness"],"not_ready")
        self.assertTrue(any("not_run" in s for s in result["findings"]))
        self.assertTrue(any("not recorded" in s for s in result["findings"]))
        self.assertTrue(any("cannot verify" in s for s in result["findings"]))

    def test_ref_target_drift(self):
        m=copy.deepcopy(self.manifest)
        m["source"]["commit"]=m["vendor"][0]["upstream_commit"]
        self.assertEqual(compare(m,{},None)["readiness"],"not_ready")
        # Make a new commit but leave the release tag at the previous tree.
        repo=self.repos["hub"]
        self.git(repo,"-c","user.name=Fixture","-c","user.email=fixture@example.invalid",
                 "commit","--allow-empty","-qm","new state")
        self.manifest["source"]["commit"]=self.git(repo,"rev-parse","HEAD").decode().strip()
        r=compare(self.manifest,self.repos,self.drop)
        self.assertIn("source: exact ref does not resolve to declared commit",r["findings"])

    def test_candidate_cannot_borrow_release_ref(self):
        m=copy.deepcopy(self.manifest)
        m["kind"]="candidate"
        with self.assertRaises(ValueError):
            compare(m,self.repos,self.drop)
        m["source"]["ref"]=m["source"]["commit"]
        self.assertEqual(compare(m,self.repos,self.drop)["kind"],"candidate")


if __name__=="__main__":
    unittest.main()

import unittest
from unittest.mock import patch

import synthetic_evidence as e

PIN, CORE = "a"*40, "b"*40
CONFIG = b"  rzk-version: v0.11.4\n"


class SyntheticEvidence(unittest.TestCase):
    def setUp(self):
        file, job, step, _, manifest = e.PROFILES[e.SHOTT]
        config = file, job, step, e.digest(CONFIG), manifest
        scoped = patch.dict(e.PROFILES, {e.SHOTT: config})
        scoped.start()
        self.addCleanup(scoped.stop)
        self.run = dict(id=1, path=".github/workflows/rzk.yml", event="push", head_sha=PIN,
                        head_branch="main", head_repository={"full_name": e.src.ORG + "/" + e.SHOTT},
                        run_attempt=2, status="completed", conclusion="success")
        self.job = dict(id=9, name=job, head_sha=PIN, run_id=1, run_attempt=2,
                        conclusion="success", steps=[dict(name=step, conclusion="success")])

    def check(self, config=CONFIG):
        def api(repo, path):
            if path.startswith("actions/runs?"):
                return dict(total_count=1, workflow_runs=[self.run])
            self.assertIn("/attempts/2/jobs?", path)
            return dict(total_count=1, jobs=[self.job])
        return e.check(e.SHOTT, PIN, config, api)

    def test_existing_ci_and_version(self):
        self.assertEqual(self.check()[:2], ("Passed", "v0.11.4"))
        self.assertEqual(self.check(b"  rzk-version: v0.12.0\n")[:2], ("Passed", "v0.12.0"))
        self.assertEqual(self.check(CONFIG + b"  flags: --allow-holes\n")[0], "Unknown")
        self.job["steps"][0]["conclusion"] = "failure"
        self.assertEqual(self.check()[0], "Failed")

    def test_wrong_pin_job_and_attempt(self):
        for obj, key, value in [(self.run, "head_sha", CORE), (self.run, "event", "pull_request"),
                                (self.run, "head_branch", "other"), (self.run, "path", "ci.yml"),
                                (self.job, "head_sha", CORE), (self.job, "run_attempt", 1),
                                (self.job, "steps", [])]:
            with patch.dict(obj, {key: value}):
                self.assertEqual(self.check()[0], "Unknown")
        self.run["status"] = "in_progress"
        self.assertEqual(self.check()[0], "Pending")

    def test_replay_needs_explicit_pins_and_stage_evidence(self):
        source = f"{e.src.BASE}/{e.SHOTT}/blob/{PIN}/source.rzk.md"
        goal = f"{e.src.BASE}/{e.CORE}/blob/{CORE}/source.lean"
        text = ("## Rzk verification evidence\n"
                f"[S-is-rezk-II]({source})\n| Lean replay | **Passed** · [record]({goal}) |\n")
        outcomes = e.stages(text, PIN, CORE)
        self.assertEqual(outcomes["Lean replay"], "Passed (Hub record)")
        self.assertEqual(outcomes["End to end"], "Unknown")
        for bad in [text.replace(PIN, "main"), text.replace(CORE, PIN), text.replace("S-is-rezk-II", "dua")]:
            self.assertEqual(e.stages(bad, PIN, CORE)["Lean replay"], "Unknown")

    def test_manifest_and_diff(self):
        old = {"src/triangulated/c.rzk.md": "v1", "src/hott/d.rzk.md": "v1", "rzk.yaml": "v1"}
        new = {"src/hott/d.rzk.md": "v2", "README.md": "v2"}
        self.assertEqual(e.modules(old, ("src/hott/",)), {"src/hott/d.rzk.md"})
        self.assertEqual(len(e.changed_paths(old, new, ".rzk.md")), 2)
        self.assertEqual(e.corpus(e.SHOTT, PIN, new), (None, None))
        with self.assertRaises(ValueError):
            e.tree(dict(truncated=True, tree=[{}]))

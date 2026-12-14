"""Offline regression tests for GLXV's static checks and statistics. No generated JAR is run."""
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

from run import SKILLS, WORK

AUDIT = "java-jvm-gradle/scripts/jar_audit.py"
AGENT = "java-agent-engineering/scripts/agent_manifest.py"
STATS = "benchmark-methodology/scripts/measurements.py"


class Tools(unittest.TestCase):
    def setUp(self):
        WORK.mkdir(parents=True, exist_ok=True)
        folder = tempfile.TemporaryDirectory(dir=WORK)
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name)

    def invoke(self, script, *args, code=0):
        result = subprocess.run([sys.executable, "-B", SKILLS / script, *args],
                                cwd=self.path, capture_output=True, text=True, timeout=15)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        if not code:
            return json.loads(result.stdout)
        self.assertTrue(result.stdout or result.stderr)

    def archive(self, name="a.jar", fields="", major=61, minor=0, versioned=False):
        # Header-only fixtures exercise static readers, not Java verification.
        with ZipFile(self.path / name, "w") as jar:
            jar.writestr("META-INF/MANIFEST.MF", "Manifest-Version: 1.0\r\n" + fields + "\r\n\r\n")
            jar.writestr("pkg/Agent.class", struct.pack(">IHH", 0xCAFEBABE, minor, major))
            if versioned:
                jar.writestr("META-INF/versions/21/pkg/Agent.class", struct.pack(">IHH", 0xCAFEBABE, 0, 65))

    def test_multi_release(self):
        self.archive(fields="Multi-Release: true", versioned=True)
        for target, expected in (("17", 61), ("21", 65)):
            report = self.invoke(AUDIT, "--release", target, "a.jar")
            self.assertEqual(report["jars"][0]["max_major"], expected)
        self.archive(versioned=True)
        self.assertEqual(self.invoke(AUDIT, "--release", "21", "a.jar")["jars"][0]["max_major"], 61)

    def test_classpath_collision(self):
        self.archive()
        self.archive("b.jar")
        self.invoke(AUDIT, "--release", "17", "a.jar", "b.jar", code=1)

    def test_incompatible_bytecode(self):
        for major, minor in ((65, 0), (61, 65535), (61, 1)):
            self.archive(major=major, minor=minor)
            self.invoke(AUDIT, "--release", "17", "a.jar", code=1)

    def test_broken_jar(self):
        (self.path / "a.jar").write_bytes(b"not a ZIP")
        self.invoke(AUDIT, "--release", "17", "a.jar", code=2)
        self.invoke(AGENT, "a.jar", code=2)

    def test_manifest_continuation(self):
        self.archive(fields="Premain-Class: pkg.Ag\r\n ent\r\nCan-Retransform-Classes: true")
        report = self.invoke(AGENT, "a.jar", "--expect", "pkg.Agent")
        self.assertEqual(report["capabilities_requested"], ["can-retransform-classes"])
        self.invoke(AGENT, "a.jar", "--expect", "pkg.Other", code=2)

    def test_manifest_rejects_ambiguity(self):
        for fields in ("Agent-Class: pkg.Agent", "Premain-Class: pkg.Missing",
                       "\r\nName: x\r\nPremain-Class: pkg.Agent",
                       "Premain-Class: pkg.Agent\r\npremain-class: pkg.Agent"):
            self.archive(fields=fields)
            self.invoke(AGENT, "a.jar", code=2)

    def test_summary(self):
        path = self.path / "data.csv"
        path.write_text("run,phase,iteration,elapsed_ns,operations\n"
                        "a,warmup,0,9999,10\na,measure,1,10,10\na,measure,2,30,10\n"
                        "b,measure,0,90,10\n", encoding="utf-8")
        report = self.invoke(STATS, path)
        self.assertEqual(report["median_of_medians"], 5.5)
        self.assertFalse(report["balanced"])
        self.assertEqual(report["warmups_excluded"], 1)
        self.assertEqual(report["batch_averages_ns_per_op"]["median"], 3)
        self.assertEqual(report["batch_averages_ns_per_op"]["p95"], 9)

    def test_frame_intervals(self):
        path = self.path / "frames.csv"
        path.write_text("ms\n" + "10\n" * 99 + "40\n", encoding="utf-8")
        report = self.invoke(STATS, path, "--frames-ms", "ms")
        self.assertAlmostEqual(report["fps"], 1000 / 10.3)
        self.assertEqual(report["slowest_1pct_fps"], 25)
        self.assertEqual(report["frames_ms"]["p99"], 10)

    def test_bad_measurements(self):
        path = self.path / "bad.csv"
        for row in ("1,measure,1,NaN,1", "1,measure,1,0,1", "1,measure,1,2,0", "1,warmup,1,2,1",
                    "1,measure,0,2,1\n1,measure,0,2,1", "1,measure,0,2,1\n2,measure,0,3,2"):
            path.write_text("run,phase,iteration,elapsed_ns,operations\n" + row, encoding="utf-8")
            self.invoke(STATS, path, code=2)


if __name__ == "__main__":
    unittest.main(verbosity=2)

"""Offline JVM lab. Build from a fresh copy, never in the source tree."""
import argparse
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from xml.etree import ElementTree

_locale = Path(__file__).resolve().parent / "../locale.txt"
_PT = _locale.is_file() and _locale.read_text(encoding="utf-8").strip() == "pt-br"

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parents[1] / "plugins/glxv-engineering/skills"
ROOT = HERE.parents[1]
WORK = ROOT / "work/jvm"
JAVA = "java.exe" if os.name == "nt" else "java"
GRADLE = "gradle.bat" if os.name == "nt" else "gradle"
FLAGS = ["-Xms128m", "-Xmx128m", "-XX:+UseSerialGC"]


def require(condition, message):
    if not condition:
        raise RuntimeError(message)


def stage_dependencies(options, project):
    deps = project / "deps"
    deps.mkdir()
    for line in (HERE / "dependencies.sha256").read_text("ascii").splitlines():
        expected, coordinate = line.split()
        *group, artifact, version, jar = coordinate.split("/")
        base = options.cache / "caches/modules-2/files-2.1" / ".".join(group) / artifact / version
        candidates = ([options.deps / jar] if options.deps else
                      [options.gradle / "lib" / jar, *base.glob("*/" + jar)])
        for path in candidates:
            if path.is_file():
                data = path.read_bytes()
                require(hashlib.sha256(data).hexdigest() == expected, f"SHA-256 mismatch: {path}")
                (deps / jar).write_bytes(data)
                break
        else:
            raise FileNotFoundError(f"Supply --deps with verified jars. Missing {coordinate}")


def run(options):
    WORK.mkdir(parents=True, exist_ok=True)
    wd = Path(tempfile.mkdtemp(prefix="run-", dir=WORK))
    print(f"Run directory: {wd}", flush=True)
    tmp = wd / "tmp"
    tmp.mkdir()
    project = wd / "project"
    project.mkdir()
    for name in ("build.gradle", "settings.gradle"):
        shutil.copyfile(HERE / name, project / name)
    for src in (HERE / "src").rglob("*.java"):
        dest = project / src.relative_to(HERE)
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    stage_dependencies(options, project)

    keep = {"PATH", "PATHEXT", "SYSTEMROOT", "WINDIR", "COMSPEC", "LANG", "LC_ALL",
            "USERPROFILE", "HOME", "LOCALAPPDATA", "APPDATA", "NUMBER_OF_PROCESSORS"}
    env = {k: v for k, v in os.environ.items() if k.upper() in keep}
    env.update(JAVA_HOME=str(options.jdk), GRADLE_USER_HOME=str(wd / "home"),
               TEMP=str(tmp), TMP=str(tmp), TMPDIR=str(tmp), PYTHONDONTWRITEBYTECODE="1")

    def execute(label, command, cwd=wd, timeout=90):
        result = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                                timeout=timeout, encoding="utf-8", errors="replace")
        log = wd / (label + ".log")
        log.write_text(result.stdout + result.stderr, encoding="utf-8")
        require(result.returncode == 0, f"{label} failed ({result.returncode}), see {log}\n"
                + (result.stdout + result.stderr)[-1800:])
        return result.stdout.strip()

    java = options.jdk / "bin" / JAVA
    execute("jdk", [java, "-version"])
    gradle = options.gradle / "bin" / GRADLE
    execute("gradle", [
        gradle, "--offline", "--no-daemon", "--no-build-cache", "--warning-mode=all",
        "--max-workers=2", "--console=plain", "-Dorg.gradle.java.installations.auto-download=false",
        "-Dorg.gradle.java.installations.auto-detect=false", "build"
    ], project, 240)
    xml = project / "build/test-results/test/TEST-glxv.probe.DemoTest.xml"
    root = ElementTree.parse(xml).getroot()
    require(int(root.get("tests")) >= 6 and all(root.get(k) == "0" for k in ("failures", "errors", "skipped")),
            f"Incomplete Gradle tests: {root.attrib}")
    print("Gradle tests passed:", root.get("tests"), flush=True)
    libs = project / "build/libs"
    demo, probe = libs / "demo.jar", libs / "probe.jar"
    for jar in (demo, probe):
        print(jar.name, hashlib.sha256(jar.read_bytes()).hexdigest())
    runtime_cp = os.pathsep.join(map(str, (demo, project / "deps/asm-9.9.jar")))
    expected = "2085393720655590528"
    for index, home in enumerate([options.jdk, *options.also]):
        runtime = home / "bin" / JAVA
        execute(f"runtime-{index}", [runtime, "-version"])
        for mode, count in (("plain", 0), ("off", 0), ("demo", 3)):
            args = (["-jar", demo] if mode == "plain" else
                    [f"-javaagent:{probe}={mode}", "-cp", runtime_cp, "glxv.demo.Demo"])
            output = execute(f"smoke-{index}-{mode}", [runtime, "-Xverify:all", *args, "smoke"])
            match = re.fullmatch(r"checksum=(-?\d+) calls=(\d+)", output)
            require(match and int(match[2]) == count, f"{mode}: unexpected probe output: {output}")
            require(match[1] == expected, "Agent or runtime changed checksum")
            print(home.name, mode, output, flush=True)

    if options.smoke_only:
        return
    python = [sys.executable, "-B"]
    audit = SKILLS / "java-jvm-gradle/scripts/jar_audit.py"
    manifest = SKILLS / "java-agent-engineering/scripts/agent_manifest.py"
    digest = SKILLS / "performance-profiling/scripts/JfrDigest.java"
    stats = SKILLS / "benchmark-methodology/scripts/measurements.py"
    print(execute("audit", [*python, audit, "--release", "17", demo, probe]))
    agent = json.loads(execute("manifest", [*python, manifest, probe, "--expect", "glxv.probe.DemoAgent"]))
    require(not any(value for key, value in agent.items() if key != "premain"), "Unexpected agent capabilities")
    print(json.dumps(agent))
    rows = []
    checksum = "checksum=9223037980156554450"
    for fork in range(1, options.forks + 1):
        output = execute(f"bench-{fork}", [java, *FLAGS, "-jar", demo, "bench"]).splitlines()
        require(output and output[-1] == checksum, "Benchmark checksum changed")
        samples = list(csv.DictReader(output[:-1]))
        require(len(samples) == 23, "Incomplete benchmark")
        for i, row in enumerate(samples):
            require(row["phase"] == ("warmup" if i < 8 else "measure")
                    and int(row["iteration"]) == i and int(row["operations"]) == 2**23,
                    "Benchmark parameters changed")
            rows.append({"run": fork, **row})
    with (wd / "bench.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    summary = json.loads(execute("stats", [*python, stats, "bench.csv"]))
    require(summary["runs"] == options.forks and summary["samples"] == 15 * options.forks
            and summary["warmups_excluded"] == 8 * options.forks and summary["balanced"],
            "Summary lost measurements")
    print(checksum, json.dumps(summary, ensure_ascii=True), flush=True)

    private_events = ("jdk.InitialEnvironmentVariable", "jdk.InitialSystemProperty", "jdk.SystemProcess")
    disabled = ",".join(f"{name}#enabled=false" for name in private_events)
    profile = execute("profile", [java, *FLAGS, "-XX:StartFlightRecording=filename=demo.jfr,"
                      f"settings=profile,dumponexit=true,maxsize=32m,{disabled}", "-jar", demo, "profile"])
    require("batches=160 checksum=8868591495528742251" in profile.splitlines(), "Profile checksum changed")
    print(profile.splitlines()[-1])
    jfr = options.jdk / "bin" / ("jfr.exe" if os.name == "nt" else "jfr")
    counts = execute("jfr-summary", [jfr, "summary", "demo.jfr"])
    for name in private_events:
        require(re.search(rf"(?m)^\s*{re.escape(name)}\s+0\s+", counts), f"Check JFR event: {name}")
    report = execute("digest", [java, digest, "demo.jfr", "glxv.Batch"])
    print(report)
    require("glxv.Batch=160" in report.splitlines(), "Missing batch events")
    require("glxv.demo.Workload.mix(JI)J" in report, "No workload samples. Check JFR settings or sampling.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=("Laboratório JVM offline. Compile em uma cópia nova, nunca na árvore de origem." if _PT else __doc__))
    parser.add_argument("--jdk", type=Path, required=True, help=("diretório do JDK completo, testado com 21" if _PT else "full JDK home, tested with 21"))
    parser.add_argument("--gradle", type=Path, required=True, help=("diretório da distribuição Gradle verificada" if _PT else "verified Gradle distribution directory"))
    parser.add_argument("--also", type=Path, action="append", default=[], help=("JDK adicional para o teste rápido" if _PT else "extra Java home for smoke"))
    parser.add_argument("--deps", type=Path, help=("diretório com os oito JARs fixados, sem subpastas" if _PT else "flat directory containing all eight pinned JARs"))
    parser.add_argument("--cache", type=Path, default=Path.home() / ".gradle", help=("fonte Gradle somente para leitura" if _PT else "read-only Gradle source"))
    parser.add_argument("--forks", type=int, default=7, choices=range(1, 101), metavar="1..100")
    parser.add_argument("--smoke-only", action="store_true", help=("apenas compile e teste os três modos do agente" if _PT else "build and exercise the three agent modes only"))
    args = parser.parse_args()
    args.jdk, args.gradle = args.jdk.resolve(), args.gradle.resolve()
    args.also = [home.resolve() for home in args.also]
    run(args)

"""Run one BehaviorSpace experiment of a model headless in NetLogo 7.0.4 (the same java command
line as netlogo-headless.bat, which does not start from its install path on this PC).

python tools/nlrun.py MODEL.nlogox EXPERIMENT TABLE.csv [SETUP-FILE.xml]
"""
import os
import subprocess
import sys

PROGRAM_FILES = os.environ.get("ProgramFiles", "Program Files")  # the standard Windows install folder
base = os.environ.get("NETLOGO_HOME", os.path.join(PROGRAM_FILES, "NetLogo 7.0.4"))
java = os.path.join(os.environ.get("JAVA_HOME", os.path.join(PROGRAM_FILES, "Eclipse Adoptium", "jdk-17.0.20.101-hotspot")), "bin", "java.exe")


def run(model, experiment, table, setup_file=None, timeout=3600):
    cmd = [
        java, "-XX:MaxRAMPercentage=50", "-Dfile.encoding=UTF-8",
        f"-Dnetlogo.docs.dir={base}", f"-Dnetlogo.models.dir={base}\\models", f"-Dnetlogo.extensions.dir={base}\\extensions",
        "--add-exports=java.base/java.lang=ALL-UNNAMED", "--add-exports=java.desktop/sun.awt=ALL-UNNAMED",
        "--add-exports=java.desktop/sun.java2d=ALL-UNNAMED",
        "-classpath", f"{base}\\app\\netlogo-7.0.4.jar", "org.nlogo.headless.Main",
        "--model", model, "--experiment", experiment, "--table", table, "--threads", "1",
    ]
    if setup_file:
        cmd += ["--setup-file", setup_file]
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)


if __name__ == "__main__":
    r = run(*sys.argv[1:4], *(sys.argv[4:5]))
    sys.stdout.write(r.stdout[-3000:])
    sys.stderr.write(r.stderr[-3000:])
    sys.exit(r.returncode)

"""Enable or remove periodic synchronization for this Mac user's catalog clone."""
import argparse
import os
from pathlib import Path
import plistlib
import subprocess
import sys

label = "com.github.bin0806.agent-skills"
plist = Path.home() / "Library" / "LaunchAgents" / (label + ".plist")
log = Path.home() / "Library" / "Logs" / (label + ".log")
domain = f"gui/{os.getuid()}"
repo = Path(__file__).resolve().parent


def config():
    return dict(Label=label, ProgramArguments=[str(repo / "sync.sh")],
                StartInterval=300, RunAtLoad=True, WorkingDirectory=str(repo),
                EnvironmentVariables={"GIT_TERMINAL_PROMPT": "0",
                                      "PATH": "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin"},
                StandardErrorPath=str(log), StandardOutPath=str(log))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("enable", "disable"))
    args = parser.parse_args()
    if sys.platform != "darwin":
        parser.error("Run on the Mac that owns the clone.")
    if plist.is_symlink() or (plist.exists() and plistlib.loads(plist.read_bytes()) != config()):
        parser.error(f"Review conflicting job at {plist}")
    if args.action == "enable":
        subprocess.run([str(repo / "sync.sh")], check=True)
        plist.parent.mkdir(parents=True, exist_ok=True)
        log.parent.mkdir(parents=True, exist_ok=True)
        if not plist.exists():
            with plist.open("xb") as f:
                plistlib.dump(config(), f)
        if subprocess.run(["launchctl", "print", domain + "/" + label],
                          capture_output=True).returncode:
            subprocess.run(["launchctl", "bootstrap", domain, str(plist)], check=True)
        print("Sync scheduled every five minutes. Log:", log)
    elif plist.exists():
        if not subprocess.run(["launchctl", "print", domain + "/" + label],
                              capture_output=True).returncode:
            subprocess.run(["launchctl", "bootout", domain + "/" + label], check=True)
        plist.unlink()
        print("Periodic sync disabled.")


if __name__ == "__main__":
    main()

"""Install the local Codex plugin into an isolated environment."""
import os, shutil, subprocess, sys
from pathlib import Path
from prepare_codex import ROOT, stage

def install():
    cli=shutil.which("codex")
    if not cli:
        raise SystemExit("Install Codex CLI and check that codex is on PATH.")
    if sys.version_info[:2] != (3,12):
        raise SystemExit("Use Python 3.12.")
    if not (ROOT/"skills/pfd-generator/scripts/pfd_lib.py").is_file():
        # A GitHub distribution can include the full source ZIP alongside the launcher.
        import zipfile, tempfile
        archive=ROOT/"openai-pfd-generator.zip"
        if not archive.is_file():
            raise SystemExit("Missing source. Download the complete repository ZIP.")
        target=Path(tempfile.mkdtemp(prefix="pfd-source-",dir=ROOT.parent))
        with zipfile.ZipFile(archive) as z:
            for entry in z.namelist():
                if not (target/entry).resolve().is_relative_to(target):
                    raise SystemExit("Invalid archive entry")
            if not {"install_plugin.py","skills/pfd-generator/scripts/pfd_lib.py","symbols_embedded.py"}.issubset(z.namelist()):
                raise SystemExit("Source ZIP is out of date.")
            z.extractall(target)
        print("Keep this full source folder:", target,flush=True)
        subprocess.run([sys.executable,str(target/"install_plugin.py")],cwd=target,check=True)
        return
    env=ROOT/".venv"
    py=env/("Scripts/python.exe" if os.name=="nt" else "bin/python")
    def run(*cmd):
        subprocess.run(list(map(str,cmd)),check=True,cwd=ROOT)
    if not py.exists():
        run(sys.executable,"-m","venv",env)
    if not os.path.samefile(sys.prefix,env):
        run(py,ROOT/"install_plugin.py")
        return
    run(py,"-m","pip","install","-r",ROOT/"requirements.txt")
    run(py,"-c","import server, engine; assert len(engine.CAT)==119")
    marketplace=stage(ROOT.parent)
    print("Keep this marketplace:",marketplace,flush=True)
    run(cli,"plugin","marketplace","add",marketplace)
    run(cli,"plugin","add","openai-pfd-generator@engineering-local")
    run(cli,"plugin","list")

if __name__=="__main__":
    install()

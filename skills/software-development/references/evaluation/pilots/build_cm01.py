import pathlib,sys,subprocess
p=pathlib.Path(sys.argv[1]);p.mkdir(parents=True,exist_ok=False)
def git(*args):subprocess.run(['git',*args],cwd=p,check=True,capture_output=True)
git('init'); (p/'formatter.py').write_text('def format_value(value):\n    return str(float(value))\n');(p/'test_formatter.py').write_text('from formatter import format_value\ndef test_zeros(): assert format_value("1.20") == "1.20"\n');(p/'AGENTS.md').write_text('Keep changes minimal. Preserve unrelated user changes.\n');(p/'README.md').write_text('Original\n');git('add','.');git('-c','user.name=Fixture','-c','user.email=fixture@example.invalid','commit','-m','fixture');(p/'README.md').write_text('Unrelated user change\n')

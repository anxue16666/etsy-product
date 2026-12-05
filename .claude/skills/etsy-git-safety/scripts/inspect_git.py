"""Read-only Git metadata. No diff bodies, writes, network or shell execution."""
import argparse, json, subprocess
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--repo',required=True)
a=p.parse_args()
repo=Path(a.repo).resolve(strict=True)
commands=[['rev-parse','--show-toplevel'],['branch','--show-current'],['status','--porcelain=v1'],['diff','--name-only'],['diff','--cached','--name-only']]
results=[]
for cmd in commands:
    r=subprocess.run(['git','--no-optional-locks','-C',str(repo),*cmd],shell=False,capture_output=True,text=True,encoding='utf-8',errors='replace')
    results.append({'command':cmd,'exit_code':r.returncode,'output':r.stdout.strip(),'error':r.stderr.strip()})
print(json.dumps(results,ensure_ascii=False,indent=2))

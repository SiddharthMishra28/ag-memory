#!/usr/bin/env python3
import argparse,json,sys
sys.path.insert(0,"python-client")
from agent_memory import MemoryClient
p=argparse.ArgumentParser();p.add_argument("--url",default="http://localhost:8080");p.add_argument("--tenant",default="default");p.add_argument("command",choices=["remember","search","context","lesson","feedback"]);p.add_argument("args",nargs="+");a=p.parse_args();c=MemoryClient(a.url,a.tenant)
if a.command=="remember": out=c.remember(" ".join(a.args))
elif a.command=="search": out=c.search(" ".join(a.args))
elif a.command=="context": out=c.context(" ".join(a.args))
elif a.command=="lesson": out=c.feedback("cli", "", " ".join(a.args))
else: out=c.feedback(a.args[0]," ".join(a.args[1:]))
print(json.dumps(out,indent=2))

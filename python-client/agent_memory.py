"""Tiny dependency-free client for Agent Memory."""
import json
from urllib.request import Request, urlopen
class MemoryClient:
    def __init__(self, base_url="http://localhost:8080", tenant_id="default"): self.base_url,self.tenant_id=base_url.rstrip("/"),tenant_id
    def _post(self,path,payload):
        payload.setdefault("tenantId",self.tenant_id); req=Request(self.base_url+path,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"},method="POST")
        with urlopen(req) as r: return json.load(r)
    def remember(self, content, type="SEMANTIC", **kwargs): return self._post("/api/memory/remember",dict(content=content,type=type,**kwargs))
    def search(self, query, top_k=8): return self._post("/api/memory/search",{"query":query,"topK":top_k})
    def context(self, task, top_k=8): return self._post("/api/memory/context",{"task":task,"topK":top_k})["prompt"]
    def record_action(self, task_id, tool, action, success=None): return self._post("/api/memory/action",{"taskId":task_id,"toolName":tool,"argumentsJson":action,"success":success})
    def feedback(self, task_id, value, lesson=None): return self._post("/api/memory/feedback",{"taskId":task_id,"value":value,"lesson":lesson})

"""Optional stdio MCP adapter. Install `mcp` then run: python mcp/server.py."""
import os, urllib.request, json
from mcp.server.fastmcp import FastMCP
mcp=FastMCP("agent-memory"); BASE=os.getenv("MEMORY_URL","http://localhost:8080")
def post(path,payload):
 req=urllib.request.Request(BASE+path,data=json.dumps(payload).encode(),headers={"Content-Type":"application/json"},method="POST")
 return json.load(urllib.request.urlopen(req))
@mcp.tool()
def memory_search(tenant_id:str,query:str,top_k:int=8): return post("/api/memory/search",{"tenantId":tenant_id,"query":query,"topK":top_k})
@mcp.tool()
def memory_remember(tenant_id:str,content:str,type:str="SEMANTIC"): return post("/api/memory/remember",{"tenantId":tenant_id,"content":content,"type":type})
@mcp.tool()
def memory_context(tenant_id:str,task:str): return post("/api/memory/context",{"tenantId":tenant_id,"task":task})
@mcp.tool()
def memory_record_action(tenant_id:str,task_id:str,tool_name:str,success:bool): return post("/api/memory/action",{"tenantId":tenant_id,"taskId":task_id,"toolName":tool_name,"success":success})
@mcp.tool()
def memory_record_feedback(tenant_id:str,task_id:str,value:str): return post("/api/memory/feedback",{"tenantId":tenant_id,"taskId":task_id,"value":value})
@mcp.tool()
def memory_record_lesson(tenant_id:str,situation:str,lesson:str): return post("/api/memory/lesson",{"tenantId":tenant_id,"situation":situation,"lesson":lesson})
if __name__=="__main__": mcp.run()

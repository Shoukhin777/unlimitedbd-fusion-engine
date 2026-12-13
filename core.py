# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def integer(x,lo=0,hi=10**9):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("integer outside bounds")
    return x
def text(x,n=200):
    if not isinstance(x,str) or not x.strip() or len(x)>n or any(ord(c)<32 for c in x):raise ValueError("invalid text")
    return x
def rows(x,n=256):
    if not isinstance(x,list) or len(x)>n:raise ValueError("invalid array")
    return x
def resolve_app():
    import DaVinciResolveScript as sdk
    app=sdk.scriptapp("Resolve")
    if not app:raise RuntimeError("Resolve scripting unavailable")
    return app
def current_project(app):
    pm=app.GetProjectManager()
    p=pm.GetCurrentProject() if pm else None
    if not p:raise RuntimeError("no project")
    return p
def scalar(x,lo,hi):
    if type(x) not in (int,float) or not math.isfinite(x) or not lo<=x<=hi:raise ValueError("invalid scalar")
    return float(x)
def run(d):
    title=text(d["title"],160);rgb=d["rgb"]
    if not isinstance(rgb,list) or len(rgb)!=3:raise ValueError("RGB required")
    rgb=[scalar(x,0,1) for x in rgb];size=scalar(d["size"],0.01,0.5);n=integer(d["frames"],4,12000);fade=integer(d["fade_frames"],1,(n-2)//2)
    return {"title":title,"rgb":rgb,"size":size,"frames":n,"opacity_keys":[{"frame":0,"value":0},{"frame":fade,"value":1},{"frame":n-1-fade,"value":1},{"frame":n-1,"value":0}]}
def create_title(d,comp):
    p=run(d);tools=comp.GetToolList(False)
    if not isinstance(tools,dict) or len(tools)!=1:raise ValueError("fresh MediaOut-only composition required")
    out=next(iter(tools.values()))
    if out.GetAttrs().get("TOOLS_RegID")!="MediaOut":raise ValueError("MediaOut required")
    comp.Lock()
    try:
        node=comp.AddTool("TextPlus")
        if not node:raise RuntimeError("title creation failed")
        for k,v in (("StyledText",p["title"]),("Size",p["size"]),("Red1",p["rgb"][0]),("Green1",p["rgb"][1]),("Blue1",p["rgb"][2])):
            node.SetInput(k,v)
            if node.GetInput(k)!=v:raise RuntimeError("input verification failed")
        out.ConnectInput("Input",node)
        return {"created":True,"static_title_only":True,"opacity_keys":p["opacity_keys"]}
    finally:comp.Unlock()

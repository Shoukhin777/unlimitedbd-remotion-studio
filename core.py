# Created and owned by Shoukhin.
import json,re,math
from pathlib import Path
def ident(x):
    if not isinstance(x,str) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,63}",x):raise ValueError("invalid identifier")
    return x
def num(x,lo=0,hi=10**12):
    if type(x) is not int or not lo<=x<=hi:raise ValueError("invalid integer")
    return x
def text(x,limit=2000):
    if not isinstance(x,str) or not x.strip() or len(x)>limit or "\x00" in x:raise ValueError("invalid text")
    return x
def rows(x,limit=1000):
    if not isinstance(x,list) or len(x)>limit:raise ValueError("invalid list")
    return x
def run(d):
    fps=num(d["fps"],24,60);w=num(d["width"],320,3840);h=num(d["height"],240,2160)
    out=[];offset=0
    for x in rows(d["cards"],30):
        t=text(x["title"],160);n=num(x["frames"],1,1800);c=x["color"]
        if not isinstance(c,str) or not re.fullmatch(r"#[0-9a-fA-F]{6}",c):raise ValueError("invalid color")
        out.append({"title":t,"from":offset,"durationInFrames":n,"color":c});offset+=n
    if not out or offset>18000:raise ValueError("duration limit")
    return {"fps":fps,"width":w,"height":h,"durationInFrames":offset,"cards":out}

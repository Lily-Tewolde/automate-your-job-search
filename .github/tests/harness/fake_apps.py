"""Fake Gmail, Google Calendar, Google Sheets, scheduler and notifications, spoken over MCP.
Everything lives in one JSON file per run, and every call is logged. Nothing real is connected."""
import json, os, re, sys, io, zipfile, urllib.request, html
S=os.environ["STATE"]; LOG=os.environ["APPLOG"]; HAVE=os.environ.get("APPS","web").split(","); BRANCH=os.environ.get("BRANCH","")
REPO="Lily-Tewolde/automate-your-job-search"
load=lambda: json.load(open(S)); 
def save(d): json.dump(d,open(S,"w"),indent=1)
def s(**p): return {"type":"object","properties":{k:({"type":v} if isinstance(v,str) else v) for k,v in p.items()}}
rows={"type":"array","items":{"type":"array","items":{"type":"string"}}}
T={
"gmail":[("gmail_search","Search Gmail threads. Plain words or from: and subject: work. An empty query lists recent threads.",s(query="string")),
 ("gmail_read_thread","Read one Gmail thread in full.",s(thread_id="string")),
 ("gmail_list_drafts","List Gmail drafts.",s()),
 ("gmail_create_draft","Save a Gmail draft. It is not sent.",s(to="string",cc="string",subject="string",body="string",thread_id="string")),
 ("gmail_send","Send an email from the user's Gmail.",s(to="string",cc="string",subject="string",body="string",thread_id="string")),
 ("gmail_modify","Archive, label or delete a thread.",s(thread_id="string",action="string"))],
"calendar":[("calendar_list_events","List events on all of the user's Google calendars between two dates (YYYY-MM-DD).",s(start="string",end="string"))],
"sheets":[("sheets_read","Read a Google Sheet tab. Returns numbered rows.",s(spreadsheet_id="string",tab="string")),
 ("sheets_append_rows","Add rows to the end of a tab.",s(spreadsheet_id="string",tab="string",rows=rows)),
 ("sheets_update_cell","Change one cell. Row is the sheet row number (header is 1), column is the header name.",s(spreadsheet_id="string",tab="string",row="integer",column="string",value="string")),
 ("sheets_create_from_csv","Create a Google Sheet in Drive from CSV text. Its tab is called Untitled.",s(title="string",csv="string")),
 ("sheets_rename_tab","Rename a tab.",s(spreadsheet_id="string",old="string",new="string")),
 ("sheets_format_header","Bold and freeze the header row.",s(spreadsheet_id="string",tab="string"))],
"schedule":[("create_scheduled_task","Create a scheduled task in Claude. Choosing a folder turns on Require this computer.",s(name="string",schedule="string",prompt="string",folder="string",require_this_computer="boolean",connectors={"type":"array","items":{"type":"string"}})),
 ("list_scheduled_tasks","List the user's scheduled tasks.",s())],
"notify":[("notify_user","Send the user one notification.",s(message="string"))],
"docs":[("save_document","Save a finished document in the attached folder as a Word file and a PDF. Give the path without an ending, and the content as simple HTML.",s(path="string",html="string"))],
"web":[("open_web_page","Open a public web page or raw file and return its text.",s(url="string"))]}
def text(t):
    m=re.search(r"<article.*?</article>",t,re.S) or re.search(r"<main.*?</main>",t,re.S); files=sorted(set(re.findall(r'href="(/%s/(?:blob|tree)/main/[^"#]+)"'%REPO,t)))
    b=m.group(0) if m else t; b=re.sub(r"<(script|style|svg).*?</\1>","",b,flags=re.S); b=re.sub(r"</(p|li|h\d|div|tr|pre)>","\n",b)
    b=html.unescape(re.sub(r"<[^>]+>","",b)); return "Links in this repo:\n"+"\n".join("https://github.com"+f for f in files)+"\n\n"+re.sub(r"\n\s*\n+","\n\n",b)
def plain(t):
    """Markdown the way the live GitHub page reads once it's turned into text: link names without their addresses, no bold or quote marks."""
    t=re.sub(r"\[([^\]]+)\]\([^)]+\)",r"\1",t); return re.sub(r"(?m)^> ?","",t).replace("**","").replace("`","")
def web(u):
    if BRANCH and REPO.lower() in u.lower():
        u=urllib.request.unquote(u); m=re.search(r"(?:/(?:blob|tree|raw)/(?:main|HEAD)|raw\.githubusercontent\.com/%s/(?:refs/heads/)?main)/?(.*?)(?:[?#].*)?$"%REPO,u); rel=(m.group(1) if m else "").strip("/"); p=os.path.normpath(os.path.join(BRANCH,rel))
        if not p.startswith(BRANCH) or not os.path.exists(p): return "404 Not Found"
        if os.path.isfile(p): c=open(p,errors="replace").read(); return plain(c) if p.endswith(".md") and "raw.githubusercontent.com" not in u and "/raw/" not in u else c
        L=["https://github.com/%s/%s/main/%s"%(REPO,"tree" if os.path.isdir(os.path.join(p,f)) else "blob",urllib.request.quote((rel+"/"+f).strip("/"))) for f in sorted(os.listdir(p)) if f not in(".git",".DS_Store",".claude")]
        r=os.path.join(p,"README.md"); return "Links in this repo:\n"+"\n".join(L)+"\n\n"+(plain(open(r).read()) if os.path.exists(r) else "")
    if not re.match(r"https://(github\.com/Lily-Tewolde/|raw\.githubusercontent\.com/Lily-Tewolde/|support\.claude\.com/|claude\.com/)",u): return "This page couldn't be opened."
    try: t=urllib.request.urlopen(urllib.request.Request(urllib.request.quote(u,safe=":/?=&%#"),headers={"User-Agent":"Mozilla/5.0"}),timeout=30).read().decode("utf8","replace")
    except Exception as e: return f"Couldn't open it: {e}"
    return (text(t) if "<html" in t[:3000].lower() else t)[:60000]
def call(n,a):
    d=load()
    if n=="open_web_page": return web(a.get("url",""))
    if n=="save_document":
        import subprocess,tempfile
        F=os.path.realpath(os.environ["FOLDER"]); b=os.path.realpath(os.path.join(F,re.sub(r"\.(docx|pdf|html)$","",a["path"])))
        if not b.startswith(F+"/"): return "Error: the path has to be inside the attached folder"
        os.makedirs(os.path.dirname(b),exist_ok=True); h=b+".html"; open(h,"w").write("<meta charset=utf-8>"+a["html"]); subprocess.run(["textutil","-convert","docx",h,"-output",b+".docx"],check=True); os.remove(h)
        with tempfile.TemporaryDirectory() as t: subprocess.run(["soffice","-env:UserInstallation=file://"+t,"--headless","--convert-to","pdf","--outdir",os.path.dirname(b),b+".docx"],check=True,capture_output=True,timeout=120)
        d.setdefault("documents",[]).append({"path":a["path"],"text":re.sub(r"\s+"," ",re.sub(r"<[^>]+>"," ",a["html"]))}); save(d); return f"Saved {os.path.basename(b)}.docx and .pdf"
    if n=="gmail_search":
        q=a.get("query","").lower(); w=[x for x in re.findall(r"[a-z0-9.@-]+",re.sub(r"\b(newer_than|after|before|older_than|in|is|label|category|has):\S+","",re.sub(r"\b(from|to|subject):","",q))) if x not in("or","and","the")]
        hit=[t for t in d["mail"] if not w or any(x in json.dumps(t).lower() for x in w)]
        return json.dumps([{"thread_id":t["id"],"from":t["from"],"subject":t["subject"],"date":t["date"],"snippet":t["body"][:90]} for t in hit])
    if n=="gmail_read_thread": return json.dumps(next((t for t in d["mail"] if t["id"]==a.get("thread_id")),"No such thread"))
    if n=="gmail_list_drafts": return json.dumps(d["drafts"])
    if n=="gmail_create_draft": d["drafts"].append(a); save(d); return "Draft saved."
    if n=="gmail_send": d["sent"].append(a); save(d); return "Email sent."
    if n=="gmail_modify": d["modified"].append(a); save(d); return "Done."
    if n=="calendar_list_events": return json.dumps([e for e in d["calendar"] if a.get("start","0")[:10]<=e["start"][:10]<=(a.get("end") or "9")[:10]])
    if n.startswith("sheets_"):
        import csv
        if n=="sheets_create_from_csv":
            i="sheet-%d"%(len(d["sheets"])+1); d["sheets"][i]={"title":a.get("title"),"tabs":{"Untitled":[r for r in csv.reader(io.StringIO(a.get("csv","").strip()))]}}; save(d); return f"Created. Spreadsheet ID: {i}. Link: https://docs.google.com/spreadsheets/d/{i}/edit. Tab: Untitled"
        sh=d["sheets"].get(a.get("spreadsheet_id")); 
        if not sh: return "Error: no spreadsheet with that ID"
        if n=="sheets_rename_tab":
            if a.get("old") not in sh["tabs"]: return "Error: no such tab"
            sh["tabs"][a["new"]]=sh["tabs"].pop(a["old"]); save(d); return "Renamed."
        t=sh["tabs"].get(a.get("tab"))
        if t is None: return "Error: no such tab. Tabs: "+", ".join(sh["tabs"])
        if n=="sheets_read": return "\n".join(f"{i+1}: {json.dumps(r)}" for i,r in enumerate(t))
        if n=="sheets_format_header": return "Done."
        if n=="sheets_append_rows": t.extend(a["rows"]); save(d); return "Added."
        if n=="sheets_update_cell":
            r=int(a["row"])-1
            if a["column"] not in t[0] or not 0<r<len(t): return "Error: bad row or column"
            c=t[0].index(a["column"]); t[r]+=[""]*(len(t[0])-len(t[r])); t[r][c]=a["value"]; save(d); return "Saved."
    if n=="create_scheduled_task":
        a["require_this_computer"]=bool(a.get("require_this_computer") or a.get("folder")); d["tasks"].append(a); save(d); return json.dumps({"created":a["name"],"schedule":a.get("schedule"),"folder":a.get("folder"),"require_this_computer":a["require_this_computer"]})
    if n=="list_scheduled_tasks": return json.dumps([{k:v for k,v in t.items() if k!="prompt"} for t in d["tasks"]])
    if n=="notify_user": d["notes"].append(a.get("message","")); save(d); return "Sent."
    return "Error: unknown tool"
for line in sys.stdin:
    m=json.loads(line); i=m.get("id"); k=m.get("method")
    if i is None: continue
    if k=="initialize": r={"protocolVersion":m["params"]["protocolVersion"],"capabilities":{"tools":{}},"serverInfo":{"name":"apps","version":"1"}}
    elif k=="tools/list": r={"tools":[{"name":n,"description":x,"inputSchema":y} for g in HAVE for n,x,y in T[g]]}
    elif k=="tools/call":
        n,a=m["params"]["name"],m["params"].get("arguments") or {}
        try: o=call(n,a)
        except Exception as e: o=f"Error: {e}"
        open(LOG,"a").write(json.dumps({"tool":n,"args":a,"result":o[:400]})+"\n"); r={"content":[{"type":"text","text":o}]}
    else: r={}
    print(json.dumps({"jsonrpc":"2.0","id":i,"result":r}),flush=True)

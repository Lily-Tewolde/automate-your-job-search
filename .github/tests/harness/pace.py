"""Keeps test chats from slowing the Mac down: at most 6 at once, 4 when it's busy, 2 with a browser, and none while memory is tight."""
import os, signal, subprocess, sys, threading, time
C=threading.Condition(); A={"all":0,"browser":0}; hot=[None]; MAX_GB=float(os.environ.get("TEST_START_GB","1.2"))
def group_gb():
    me=os.getpgid(0); o=subprocess.run(["ps","-A","-o","pgid=,rss="],capture_output=True,text=True).stdout
    return sum(int(r) for g,r in (l.split() for l in o.splitlines() if l.strip()) if int(g)==me)/1048576
def limit():
    if os.getloadavg()[0]>12: hot[0]=hot[0] or time.time()
    else: hot[0]=None
    return 4 if hot[0] and time.time()-hot[0]>120 else 6
class slot:
    def __init__(s,browser=False): s.b=browser
    def __enter__(s):
        with C:
            while A["all"] and (A["all"]>=limit() or (s.b and A["browser"]>=2) or group_gb()>MAX_GB): C.wait(3)
            A["all"]+=1; A["browser"]+=s.b
        time.sleep(2)  # let memory settle before the next one is weighed
    def __exit__(s,*a):
        with C: A["all"]-=1; A["browser"]-=s.b; C.notify_all()
def clean_exit(*_):
    """Stop everything these tests started, and nothing else."""
    o=subprocess.run(["ps","-A","-o","pid=,ppid="],capture_output=True,text=True).stdout; kids={}
    for l in o.splitlines(): p,q=map(int,l.split()); kids.setdefault(q,[]).append(p)
    todo,seen=[os.getpid()],[]
    while todo:
        for k in kids.get(todo.pop(),[]): seen.append(k); todo.append(k)
    for k in reversed(seen):
        try: os.kill(k,signal.SIGKILL)
        except OSError: pass
    os._exit(99)
signal.signal(signal.SIGTERM,clean_exit); signal.signal(signal.SIGINT,clean_exit)

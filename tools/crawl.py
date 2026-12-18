import re, json, sys, os, time, hashlib, urllib.parse as up
from concurrent.futures import ThreadPoolExecutor
import requests, trafilatura
UA={"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 Chrome/120 Safari/537.36"}
OUT="/tmp/rk/kb"; RAW="/tmp/rk/raw/pages"; os.makedirs(RAW,exist_ok=True)
VID=re.compile(r'(youtube(?:-nocookie)?\.com/(?:embed/|watch\?v=)[A-Za-z0-9_-]{11}|youtu\.be/[A-Za-z0-9_-]{11}|fast\.wistia\.(?:net|com)/embed/(?:iframe|medias)/[a-z0-9]+|wistia_async_[a-z0-9]+|player\.vimeo\.com/video/\d+|vimeo\.com/\d{6,}|loom\.com/(?:share|embed)/[a-f0-9]+|[^"\'\s()]+\.(?:mp4|m3u8|mp3)\b)')
def get(u):
    for i in range(3):
        try:
            r=requests.get(u,headers=UA,timeout=40)
            if r.status_code==200: return r.text
            if r.status_code in (404,410): return None
        except Exception: pass
        time.sleep(2*(i+1))
    return None
def slug(u):
    p=up.urlparse(u); s=(p.netloc.split('.')[0]+p.path).strip('/').replace('/','__') or 'root'
    return re.sub(r'[^A-Za-z0-9_.-]','-',s)[:150]
def section(u):
    p=up.urlparse(u)
    if p.netloc.startswith('help.'): return 'help-center'
    if p.netloc.startswith('academy.'): return 'academy'
    seg=p.path.strip('/').split('/')[0] or 'home'
    return seg
def save(u):
    h=get(u)
    if h is None: return {"url":u,"ok":False}
    open(f"{RAW}/{slug(u)}.html","w").write(h)
    md=trafilatura.extract(h,output_format="markdown",include_links=False,include_tables=True,favor_recall=True) or ""
    t=re.search(r'<title[^>]*>(.*?)</title>',h,re.S); title=(t.group(1).strip() if t else u)
    vids=sorted(set(VID.findall(h)))
    d=f"{OUT}/{section(u)}"; os.makedirs(d,exist_ok=True)
    with open(f"{d}/{slug(u)}.md","w") as f:
        f.write(f"# {title}\n\nSource: {u}\nFetched: {time.strftime('%Y-%m-%d')}\n")
        if vids: f.write("Videos: "+", ".join(vids)+"\n")
        f.write("\n"+md+"\n")
    return {"url":u,"ok":True,"title":title,"section":section(u),"videos":vids,"words":len(md.split())}
if __name__=="__main__":
    urls=[l.strip() for l in open(sys.argv[1]) if l.strip()]
    with ThreadPoolExecutor(6) as ex: res=list(ex.map(save,urls))
    with open(sys.argv[2],"w") as f: json.dump(res,f,indent=1)
    print(sum(r["ok"] for r in res),"of",len(res),"saved")

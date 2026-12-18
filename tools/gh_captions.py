"""Pull YouTube captions for ids in tools/need_captions.txt into captions/ID.txt (used by the captions workflow).
Tries yt-dlp subtitles first, then youtube-transcript-api; logs full errors to captions/failed.txt."""
import os, re, glob, subprocess, time
ids=[l.strip() for l in open('tools/need_captions.txt') if l.strip()]
lim=int(os.environ.get('LIMIT','0') or 0)
if lim: ids=ids[:lim]
os.makedirs('captions/raw',exist_ok=True)
def vtt_text(p):
    out=[];prev=None
    for l in open(p,encoding='utf-8',errors='ignore'):
        l=l.strip()
        if not l or '-->' in l or l.startswith(('WEBVTT','Kind:','Language:')) or l.isdigit(): continue
        l=re.sub(r'<[^>]+>','',l)
        if l!=prev: out.append(l); prev=l
    return ' '.join(out)
ok=0; failed=[]
for i in ids:
    dst=f'captions/{i}.txt'
    if os.path.exists(dst): ok+=1; continue
    r=subprocess.run(['yt-dlp','--skip-download','--write-subs','--write-auto-subs','--sub-langs','en.*,en','--sub-format','vtt',
        '--print','%(title)s','--no-simulate','-o',f'captions/raw/%(id)s.%(ext)s',f'https://www.youtube.com/watch?v={i}'],capture_output=True,text=True)
    vtts=sorted(glob.glob(f'captions/raw/{i}*.vtt'))
    if vtts:
        title=(r.stdout.strip().splitlines() or [''])[0]
        open(dst,'w').write(f'Title: {title}\nURL: https://www.youtube.com/watch?v={i}\n\n{vtt_text(vtts[0])}\n'); ok+=1
    else:
        failed.append(f'{i}\t'+(r.stderr.strip().replace("\n"," | ")[-400:]))
    time.sleep(2)
open('captions/failed.txt','w').write('\n'.join(failed)+'\n')
print(f'ok {ok} failed {len(failed)} of {len(ids)}')

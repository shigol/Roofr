"""Pull YouTube captions for ids in tools/need_captions.txt into captions/ID.txt (used by the captions workflow)."""
import os, time
from youtube_transcript_api import YouTubeTranscriptApi
ids=[l.strip() for l in open('tools/need_captions.txt') if l.strip()]
lim=int(os.environ.get('LIMIT','0') or 0)
if lim: ids=ids[:lim]
os.makedirs('captions',exist_ok=True)
api=YouTubeTranscriptApi()
ok=0; failed=[]
for i in ids:
    if os.path.exists(f'captions/{i}.txt'): ok+=1; continue
    try:
        t=api.fetch(i, languages=['en','en-US','en-GB'])
        text=' '.join(s.text.replace('\n',' ') for s in t)
        open(f'captions/{i}.txt','w').write(f'URL: https://www.youtube.com/watch?v={i}\n\n{text}\n'); ok+=1
    except Exception as e:
        failed.append(f'{i}\t{type(e).__name__}: {str(e)[:150]}')
    time.sleep(1.5)
open('captions/failed.txt','w').write('\n'.join(failed)+'\n')
print(f'ok {ok} failed {len(failed)} of {len(ids)}')

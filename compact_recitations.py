"""Pinned original -> AAC mono derivative, with duration/acoustic checks.
Run manually on a standard public runner. No Actions artifact storage.
"""
import concurrent.futures, hashlib, json, os, pathlib, subprocess, time, urllib.request, sys
import numpy as np
import av
from imageio_ffmpeg import get_ffmpeg_exe
FFMPEG=get_ffmpeg_exe()
ROOT=pathlib.Path(__file__).resolve().parent
MANIFEST=json.loads((ROOT/'downloads-v1.json').read_text())
CATALOG=json.loads((ROOT/'catalog.json').read_text())
RID=os.environ['RECITER']; REPO='Sabrov900/muslim-companion-content'; TAG='content-v2'
release=json.loads(subprocess.check_output(['gh','release','view',TAG,'--repo',REPO,'--json','isDraft,assets']))
assert release['isDraft']
if any(a['name']==RID+'.manifest.json' for a in release['assets']):
    print('Already verified complete:',RID);sys.exit(0)
OUT=ROOT/'compact'; OUT.mkdir(exist_ok=True)

def run(*args):return subprocess.check_output(args)
def digest(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def probe(p):
    with av.open(str(p)) as media:
        assert media.duration is not None, 'Missing duration'
        return media.duration / av.time_base
def samples(p,t):
    return np.frombuffer(run(FFMPEG,'-v','error','-ss',str(t),'-i',str(p),'-t','8','-ac','1','-ar','8000','-f','f32le','-'),dtype=np.float32)
def compare(a,b,t):
    x=samples(a,t);y=samples(b,t);n=min(len(x),len(y));x=x[:n];y=y[:n]
    # Compare short-time energy envelopes: insensitive to lossy codec phase.
    n=n//40*40
    x=np.sqrt(np.mean(x[:n].reshape(-1,40)**2,axis=1));y=np.sqrt(np.mean(y[:n].reshape(-1,40)**2,axis=1))
    if max(x.max(initial=0),y.max(initial=0))<0.0001:return {'at':t,'silence':True}
    def corr(lag):
        a=x[max(0,lag):len(x)+min(0,lag)];b=y[max(0,-lag):len(y)-max(0,lag)]
        return float(np.corrcoef(a,b)[0,1]) if min(a.std(),b.std())>1e-8 else 0
    lags=list(range(-20,21));scores=[corr(k) for k in lags];i=int(np.argmax(scores))
    assert abs(lags[i])<=5 and scores[i]>.94, (str(a),t,lags[i],scores[i])
    return {'at':round(t,3),'lagMs':lags[i]*5,'envelopeCorrelation':round(scores[i],5)}
def upload(p):
    for attempt in range(4):
        try:subprocess.run(['gh','release','upload',TAG,str(p),'--repo',REPO,'--clobber'],check=True);return
        except subprocess.CalledProcessError:
            if attempt==3:raise
            time.sleep(2**attempt)
def prepare(entry):
    source=OUT/entry['file']
    if not source.exists() or digest(source)!=entry['sha256']:
        for attempt in range(4):
            try:
                url=MANIFEST['baseUrl']+entry['file']+'?sha256='+entry['sha256']
                with urllib.request.urlopen(url,timeout=120) as r,source.open('wb') as f:
                    while chunk:=r.read(1024*1024):f.write(chunk)
                assert digest(source)==entry['sha256'] and source.stat().st_size==entry['bytes'];break
            except Exception:
                if attempt==3:raise
                time.sleep(2**attempt)
    duration=probe(source)
    if RID.startswith('bilal-'):
        target=source;checks=[]
    else:
        target=OUT/(source.stem+'-compact.m4a')
        try:
            subprocess.run([FFMPEG,'-v','error','-y','-i',str(source),'-map','0:a:0','-vn','-c:a','aac','-b:a','64k','-ac','1','-movflags','+faststart',str(target)],check=True)
            assert abs(probe(target)-duration)<=.06, 'Duration changed'
            assert target.stat().st_size < entry['bytes'], 'Encoding did not save space'
            checks=[compare(source,target,t) for t in [0,max(0,duration/2-4),max(0,duration-12)]]
        except AssertionError as error:
            # Never relax acceptance thresholds to force a smaller collection.
            # Keep the pinned original for this surah when a derivative fails.
            print('Preserving original after failed derivative check:',entry['file'],str(error),flush=True)
            if target.exists():target.unlink()
            target=source;checks=[]
    result={**entry,'file':target.name,'bytes':target.stat().st_size,'sha256':digest(target),'originalSha256':entry['sha256'],'originalBytes':entry['bytes'],'encoding':'original' if target==source else 'AAC-LC 64 kbps mono','durationSeconds':duration,'timingChecks':checks}
    upload(target);print('Verified',target.name,flush=True)
    source.unlink()
    if target!=source:target.unlink()
    return result
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
    entries=list(pool.map(prepare,MANIFEST['reciters'][RID]))
receipt=OUT/(RID+'.manifest.json');receipt.write_text(json.dumps({'files':entries},indent=2)+'\n');upload(receipt)
print('COMPLETE',RID,sum(f['bytes'] for f in entries),flush=True)

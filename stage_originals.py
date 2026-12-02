"""Manual public-runner job: source -> validated draft Release, no Actions artifacts."""
import concurrent.futures, hashlib, json, os, pathlib, subprocess, time, urllib.request
ROOT=pathlib.Path(__file__).resolve().parent
CATALOG=json.loads((ROOT/'catalog.json').read_text())
RECITER=next(r for r in CATALOG['reciters'] if r['id']==os.environ['RECITER'])
assert RECITER['serverUrl'].startswith('https://cdn.mp3quran.net/audio/')
REPO='Sabrov900/muslim-companion-content'
OUT=ROOT/'staging';OUT.mkdir(exist_ok=True)
release=json.loads(subprocess.check_output(['gh','release','view','content-v1','--repo',REPO,'--json','isDraft']))
assert release['isDraft'], 'Published versions are immutable; create a new version instead.'

def upload(path):
    subprocess.run(['gh','release','upload','content-v1',str(path),'--repo',REPO,'--clobber'],check=True)

def prepare(surah):
    name=f"{RECITER['id']}-{surah['id']:03d}.mp3"
    source=RECITER['serverUrl']+surah['file']+'.mp3'
    target=OUT/name
    for attempt in range(4):
        try:
            with urllib.request.urlopen(source,timeout=120) as response,target.open('wb') as output:
                while chunk:=response.read(1024*1024):output.write(chunk)
            digest=hashlib.file_digest(target.open('rb'),'sha256').hexdigest()
            duration=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=nw=1:nk=1',str(target)]))
            if duration*1000+500<surah['segments'][-1][1]:raise ValueError('Timing exceeds file')
            basmala=RECITER['basmala']
            if surah['id']==basmala['sourceSurah'] and digest!=basmala['audioSha256']:raise ValueError('Source changed')
            entry={'surah':surah['id'],'file':name,'bytes':target.stat().st_size,'sha256':digest,'source':source}
            upload(target)
            target.unlink()
            print('Verified and staged',name,flush=True)
            return entry
        except Exception:
            if attempt==3:raise
            time.sleep(2**attempt)

with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
    entries=list(pool.map(prepare,RECITER['surahs']))
assert len(entries)==114
manifest=OUT/(RECITER['id']+'.manifest.json')
manifest.write_text(json.dumps({'catalogVersion':CATALOG['version'],'files':entries},indent=2)+'\n')
upload(manifest)

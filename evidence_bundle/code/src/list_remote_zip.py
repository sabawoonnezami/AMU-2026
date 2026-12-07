"""List members of remote Zenodo zips via HTTP Range (central directory only; no bulk download)."""
import sys, collections
from remotezip import RemoteZip
url=sys.argv[1]
try:
    with RemoteZip(url, timeout=60) as z:
        infos=z.infolist()
        print('members',len(infos),'total uncompressed bytes',sum(i.file_size for i in infos),'total compressed',sum(i.compress_size for i in infos))
        top=collections.defaultdict(lambda:[0,0])
        for i in infos:
            parts=i.filename.split('/'); k='/'.join(parts[:3]) if len(parts)>2 else '/'.join(parts[:2])
            top[k][0]+=1; top[k][1]+=i.file_size
        for k,(n,s) in sorted(top.items(), key=lambda x:-x[1][1])[:60]: print(f'{s:>14,}  {n:>6} files  {k}')
except Exception as e:
    print('FAILED',type(e).__name__,e)

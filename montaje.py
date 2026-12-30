from pathlib import Path
import av,cv2 as c,numpy as np,json,sys
root=Path('medios')
ref=root/'audio.mp4'
rows=json.loads(Path('timeline.json').read_text(encoding='utf8'))['planos']
def encode(out,s,a,k):
 f=av.VideoFrame.from_ndarray(a,format='bgr24').reformat(format='yuv420p')
 f.pts=k;f.time_base=Fraction(1,24)
 for pkt in s.encode(f):out.mux(pkt)
def end(o,s):
 for p in s.encode():o.mux(p)
 o.close()

def pos(r,u):
 q=r['centroX']
 return np.interp(u,np.linspace(0,1,len(q)),q)
import hashlib
from fractions import Fraction
c.setNumThreads(2)
folder=Path('Vertical')
folder.mkdir(exist_ok=True)
cache=folder/'clips'
cache.mkdir(exist_ok=True)
def writer(p,w,h):
 o=av.open(str(p),'w',options={'movflags':'+faststart'})
 s=o.add_stream('libx264',rate=24);s.cctx.width=w;s.cctx.height=h;s.cctx.pix_fmt='yuv420p'
 s.cctx.options={'crf':'15','preset':'veryfast','threads':'4','bf':'0','g':'48'}
 return o,s
def render(r):
 from color import grade
 name=cache/(hashlib.sha256((json.dumps(r)+Path('color.py').read_text()).encode()).hexdigest()[:18]+'.mp4')
 if name.exists():return name
 temp=cache/'temp.mp4'
 o,st=writer(temp,1080,1920)
 with av.open(str(root/r['archivo'])) as v:
  s=v.streams.video[0];s.cctx.thread_count=4;s.cctx.thread_type='AUTO'
  v.seek(int(r['entrada']/s.time_base),stream=s)
  frames=v.decode(s);f=next(frames)
  dur=1/float(s.average_rate)
  n=r['hasta']-r['desde']
  h=round(1080/r['zoom'])*2;w=round(h*9/32)*2
  y=int(np.clip(2160*r['centroY']-h/2,0,2160-h))
  for k in range(n):
   t=r['entrada']+k*r['velocidad']/24
   while f.time<t-dur*.501:f=next(frames)
   x=round(3840*pos(r,k/(n-1))-w/2)
   a=f.to_ndarray(format='bgr24')[y:y+h,x:x+w]
   a=c.resize(a,(1080,1920),interpolation=c.INTER_LINEAR)
   a=grade(a,r['luz'])
   if r['desde']+k>=894:a=c.convertScaleAbs(a,alpha=(906-r['desde']-k)/13)
   encode(o,st,a,k)
   if k in (0,n//4,n//2,3*n//4,n-1) or (False and k%10==0):
    c.imwrite(str(folder/('f%03d.jpg'%(k+r['desde']))),c.resize(a,(180,320),interpolation=c.INTER_AREA))
 end(o,st);temp.rename(name)
 return name
def mux(paths,out):
 with av.open(str(ref)) as music,av.open(str(paths[0])) as probe,av.open(str(out),'w',options={'movflags':'+faststart'}) as o:
  a=music.streams.audio[0]
  vs=o.add_stream_from_template(probe.streams.video[0]);aus=o.add_stream_from_template(a)
  k=0
  for p in paths:
   with av.open(str(p)) as src:
    for pkt in src.demux(video=0):
     if pkt.pts is None:continue
     pkt.stream=vs;pkt.time_base=Fraction(1,24);pkt.pts=pkt.dts=k;pkt.duration=1;o.mux(pkt);k+=1
  assert k==907
  for pkt in music.demux(a):
   if pkt.pts is not None:pkt.stream=aus;o.mux(pkt)
if __name__=='__main__':
 paths=[]
 for r in rows:
  print(r['desde'],r['archivo'],flush=True)
  paths.append(render(r))
 mux(paths,'exportacion.mp4')

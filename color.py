import cv2 as c,numpy as np
Y,X=np.mgrid[-1:1:180j,-1:1:320j].astype('float32')
window=np.exp(-1.25*(X**2+(Y+.08)**2))
curve=np.array([np.interp(np.arange(256),[0,18,58,106,157,202,235,255],v) for v in [
 [10,19,54,103,152,197,229,249],
 [7,17,55,107,157,201,233,250],
 [6,16,57,112,163,207,237,252]]]).T.copy().astype('uint8').reshape(256,1,3)
def sat(x):return np.clip(x,0,1)
def grade(a,light=0):
 small=c.resize(a,(320,180),interpolation=c.INTER_AREA)
 h,s,v=c.split(c.cvtColor(small,c.COLOR_BGR2HSV).astype('float32'))
 lum=c.cvtColor(small,c.COLOR_BGR2GRAY).astype('float32')
 foliage=sat((h-19)/9)*sat((90-h)/16)*sat((s-14)/52)
 skin=sat((24-h)/10)*sat((s-12)/25)*sat((176-s)/65)*sat((v-35)/55)
 blue=sat((h-84)/12)*sat((133-h)/14)*sat((s-25)/65)
 white=sat((lum-175)/55)*sat((65-s)/40)
 mids=sat(lum/52)*sat((254-lum)/76)
 shadow=sat((138-c.GaussianBlur(lum,(0,0),6))/70)
 lift=(light+15*window-9+shadow*8+skin*7-foliage*6)*mids
 corr=np.stack([lift+foliage*3+blue*12+white*3-skin*2,lift-foliage*5+blue*4+skin,lift+foliage*1-blue*12-white*3+skin*2],axis=2)
 corr=c.GaussianBlur(corr,(3,3),.65)
 fine=c.resize(np.rint(corr+128).astype('uint8'),(a.shape[1],a.shape[0]))
 return c.addWeighted(c.LUT(a,curve),1,fine,1,-128)

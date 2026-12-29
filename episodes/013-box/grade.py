"""Lifts the dark earth a little. Same curve for every picture, so the pieces still match. Run once after art.sh"""
import cv2,numpy as np
for n,(y0,y1) in dict(old=(250,2700),oldA=(400,1700),oldB=(700,1500),oldC=(430,1560),pit=(1360,1700),sewer=(1770,2260)).items():
    a=cv2.imread(f'art/{n}.jpg').astype(np.float32)/255;Y=np.linspace(y0,y1,a.shape[0]);k=np.clip((Y-1196)/26,0,1);g=(1.08+.62*k)[:,None,None]*(1+k[:,None,None]*np.float32([-.10,0,.08]));a=1-np.exp(-(a*g)*(1+.35*a));a=a/(1-np.exp(-1.35*1.08));cv2.imwrite(f'art/{n}.jpg',(a*255).round().astype(np.uint8),[1,93])

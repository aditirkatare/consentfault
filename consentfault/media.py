"""Actual inexpensive pixel transforms; similarity is never authorization evidence."""
import io, hashlib, random
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance

def synthetic(seed, size=96):
    rng=random.Random(seed)
    im=Image.new('RGB',(size,size),tuple(rng.randrange(256) for _ in range(3)))
    d=ImageDraw.Draw(im)
    for _ in range(18):
        x,y=rng.randrange(size),rng.randrange(size)
        d.rectangle((x,y,min(size-1,x+rng.randrange(3,30)),min(size-1,y+rng.randrange(3,30))),fill=tuple(rng.randrange(256) for _ in range(3)))
    return im

def transform(im, severity, operations=('crop','resize','jpeg')):
    if not 0 <= severity <= 1: raise ValueError('severity outside [0,1]')
    for op in operations:
        if op=='crop':
            w,h=im.size; c=int(min(w,h)*.3*severity)
            im=im.crop((c,c,w-c,h-c)).resize((w,h))
        elif op=='resize':
            size=max(8,int(96*(1-.8*severity)))
            im=im.resize((size,size)).resize((96,96))
        elif op=='jpeg':
            b=io.BytesIO(); im.save(b,format='JPEG',quality=max(5,int(95-85*severity)))
            b.seek(0); im=Image.open(b).convert('RGB').copy()
        elif op=='contrast': im=ImageEnhance.Contrast(im).enhance(1+severity)
        else: raise ValueError(op)
    return im

def digest(im): return hashlib.sha256(im.tobytes()).hexdigest()
def ahash(im):
    a=np.asarray(im.convert('L').resize((8,8)),dtype=float)
    return (a>=a.mean()).flatten()
def distance(a,b): return int(np.count_nonzero(ahash(a)!=ahash(b)))

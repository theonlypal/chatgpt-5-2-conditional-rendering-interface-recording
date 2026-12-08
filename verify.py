"""Check the original QuickTime bytes and track metadata without a media dependency."""
import hashlib,json,struct
from pathlib import Path
def boxes(b):
 i=0
 while i+8<=len(b):
  length,kind=struct.unpack_from('>I4s',b,i);head=8
  if length==1:length=struct.unpack_from('>Q',b,i+8)[0];head=16
  if length==0:length=len(b)-i
  if length<head or i+length>len(b):raise ValueError('invalid box length')
  yield kind,b[i+head:i+length];i+=length
 if i!=len(b):raise ValueError('short box')
def parse_recording(p):
 b=p.read_bytes();children=list(boxes(b));moov,=[data for k,data in children if k==b'moov']
 assert any(k==b'mdat' and len(v)>1000 for k,v in children)
 tracks=[]
 for k,tr in boxes(moov):
  if k!=b'trak':continue
  mdia,=[v for k,v in boxes(tr) if k==b'mdia'];md=dict(boxes(mdia));v=md[b'mdhd']
  p0=20 if v[0]==1 else 12
  scale=struct.unpack_from('>I',v,p0)[0];dur=struct.unpack_from('>Q' if v[0]==1 else '>I',v,p0+4)[0]
  tracks.append(dict(handler=md[b'hdlr'][8:12].decode('ascii'),timescale=scale,duration_ticks=dur))
 return dict(bytes=len(b),md5=hashlib.md5(b).hexdigest(),sha256=hashlib.sha256(b).hexdigest(),tracks=tracks)
if __name__=='__main__':
 root=Path(__file__).parent
 expected=json.loads((root/'results.json').read_bytes());recording,=(root/'original').glob('*.mov')
 assert parse_recording(recording)==expected['original_file'] and any(t['handler']=='vide' for t in expected['original_file']['tracks'])
 print('Verified original deposited recording and QuickTime track durations. Display observations can be checked at the annotated times in results.json.')

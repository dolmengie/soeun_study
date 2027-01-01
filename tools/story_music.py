"""Original 12-bar postman's stroll. Ring tails wrap onto the first beat."""
import numpy as np
import subprocess
rate=32000
beat=.56
audio=np.zeros((round(48*beat*rate),2))
def pluck(start,note,level,tail,pan,reed=False):
    t=np.arange(round(rate*tail*7))/rate
    phase=2*np.pi*440*2**((note-69)/12)*t
    if reed:
        phase+=.057*np.sin(30*t)
        y=np.sin(phase)+.095*np.sin(3*phase)
    else:
        y=np.sin(phase)+(.32*np.sin(2.003*phase)+.14*np.sin(3*phase))*np.exp(-11*t)
    y*=level*(1-np.exp(-t/(.038 if reed else .009)))*np.exp(-t/tail)
    audio[(round(start*beat*rate)+np.arange(len(y)))%len(audio)]+=y[:,None]*np.sqrt([1-pan,pan])
walk=[(38,57,61,66),(42,57,62,66),(43,59,62,66),(45,55,61,64),
      (47,57,62,66),(40,55,59,62),(43,59,62,66),(45,55,61,64),
      (38,57,62,66),(35,57,62,66),(40,55,59,62),(45,55,61,64)]
melody=[(69,74,73,69),(66,69,71,None),(71,76,74,69),(73,None,69,None),
        (66,71,74,78),(76,71,67,None),(69,67,71,74),(73,None,76,None),
        (78,76,74,69),(71,None,66,69),(67,71,76,74),(73,None,69,None)]
for i,(bass,*chord) in enumerate(walk):
    pluck(i*4,bass,.14,.52,.5)
    pluck(i*4+2,bass+7,.088,.4,.5)
    for j,key in enumerate(chord):
        pluck(i*4+1+j*.061,key,.06,.32,.25+.23*j)
        pluck(i*4+3.3+j*.04,key,.04,.26,.67-.18*j)
    for dt,key in zip((0,.72,1.56,2.81),melody[i]):
        if key:pluck(i*4+dt,key,.105,.38,.59 if i%2 else .41,True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(rate),'-ac','2','-i','-','-b:a','88k','assets/music/story.mp3'],input=audio.astype('<f4').tobytes(),check=True)

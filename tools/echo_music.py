"""Original 16-bar night waltz. Run from repo root with numpy and ffmpeg."""
import numpy as np
import subprocess

sr=32000
beat=.6
mix=np.zeros((int(48*beat*sr),2))
def note(at,midi,vol,decay,pan,bell=False):
    t=np.arange(int(sr*decay*6))/sr
    phase=2*np.pi*t*440*2**((midi-69)/12)
    y=np.sin(phase)+.25*np.sin(phase*2.002)+(.16*np.sin(phase*3.99) if bell else .08*np.sin(phase*3))
    y*=vol*np.exp(-t/decay)*(1-np.exp(-t/(.008 if bell else .035)))
    mix[(round(at*beat*sr)+np.arange(len(t)))%len(mix)]+=y[:,None]*np.sqrt([1-pan,pan])

chords=[(41,57,60,64),(48,55,59,64),(45,55,60,64),(43,53,59,62),
        (41,57,60,64),(40,55,60,64),(38,53,57,60),(43,53,57,62)]
tune=[(72,76,79),(74,None,71),(69,72,76),(74,None,None),
      (69,72,79),(76,None,72),(65,69,74),(71,None,67),
      (69,76,81),(79,None,76),(72,76,79),(74,71,None),
      (72,69,65),(67,None,72),(74,69,65),(67,71,None)]
for bar,line in enumerate(tune):
    bass,*triad=chords[bar%8]
    note(3*bar,bass,.15,.6,.5)
    for j,m in enumerate(triad):
        note(3*bar+1+j*.082,m,.061,.62,.25+.20*j)
    for dt,m in zip([0,1.5,2],line):
        if m:note(3*bar+dt,m,.107,.42,.6 if bar%2 else .4,True)
subprocess.run(['ffmpeg','-loglevel','error','-y','-f','f32le','-ar',str(sr),'-ac','2','-i','-','-b:a','88k','assets/music/echo.mp3'],input=mix.astype('<f4').tobytes(),check=True)

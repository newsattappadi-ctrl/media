import subprocess,shutil
def dur(f): return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
shutil.copy(T+'ov.mp4',T+'video.mp4')
AUD=A; secs=[f'e2v_b{i}' for i in range(8)]
inp=[]; fc=''
for i,s in enumerate(secs): inp+=['-i',AUD+s+'.wav']; fc+=f'[{i}:a]aresample=48000,aformat=channel_layouts=mono,apad=pad_dur={GAP}[a{i}];'
fc+=''.join(f'[a{i}]' for i in range(8))+'concat=n=8:v=0:a=1[vo]'
subprocess.run(['ffmpeg','-y','-v','error']+inp+['-filter_complex',fc,'-map','[vo]',T+'vo.wav'],check=True)
tv=dur(T+'video.mp4')
A0,A1,A2,A3,A4,A5,A6,A7=SS
# (video start, video end, music start, lowpass)
P=[(0,A1,0,0),(A1,A2,15,0),(A2,A3,41,0),(A3,A4,52.8,0),(A4,A5,20,2200),(A5,A6,60,0),(A6,A7,70.2,900),(A7,tv,71.5,0)]
MUS=AUD+'adi1_music.mp3'
env=[(0,A1,0.22),(A1,A2,0.6),(A2,A3,0.2),(A3,A3+8.1,0.2),(A3+8.1,A3+12.9,0.32),(A3+12.9,A4,0.2),(A4,A4+6.6,0.16),(A4+6.6,A5,0.2),
     (A5,A6,0.2),(A6,A7,0.3),(A7,NX,0.22),(NX,tv,0.45)]
ex='0'
for a,b,v in reversed(env): ex=f'if(between(t,{a:.2f},{b:.2f}),{v},{ex})'
inp=['-i',T+'vo.wav']; fc='[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.6[v];'; mix=['[v]']; k=1
for a,b,m,lp in P:
    L_=b-a+0.3; inp+=['-i',MUS]
    f=f'[{k}:a]atrim={m}:{m+L_},asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,'
    if lp: f+=f'lowpass=f={lp},'
    f+=f'afade=t=in:d=0.3,afade=t=out:st={L_-0.35:.2f}:d=0.35,adelay={int(a*1000)}|{int(a*1000)}[p{k}];'; fc+=f; k+=1
fc+=''.join(f'[p{i}]' for i in range(1,k))+f"amix=inputs={k-1}:normalize=0,volume='{ex}':eval=frame,afade=t=out:st={tv-2.5:.2f}:d=2.5[m];"; mix.append('[m]')
SFX=[(A0+1.25,'sfx_boom.mp3',0.6),(A0+13.6,'sfx_stone.mp3',0.5),(A1,'sfx_boom.mp3',1.0),(A2,'sfx_rewind.mp3',0.8),(A2+9.4,'sfx_river.mp3',0.25),
     (A3+8.1,'sfx_boom.mp3',0.5),(A3+10.9,'sfx_stone.mp3',0.6),(A4+5.4,'sfx_boom.mp3',0.6),(A4+11.95,'sfx_stone.mp3',0.8),(A4+13.85,'sfx_boom.mp3',0.7),
     (A5+4.2,'sfx_river.mp3',0.3),(A6+7.9,'sfx_stone.mp3',0.6),(A7+9.4,'sfx_boom.mp3',0.5),(NX,'sfx_boom.mp3',0.8)]
for a,f,vol in SFX:
    inp+=['-i',AUD+f]; fc+=f'[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol},adelay={int(a*1000)}|{int(a*1000)}[s{k}];'; mix.append(f'[s{k}]'); k+=1
fc+=''.join(mix)+f'amix=inputs={len(mix)}:normalize=0:duration=longest,atrim=0:{tv},alimiter=limit=0.95[a]'
subprocess.run(['ffmpeg','-y','-v','error']+inp+['-i',T+'video.mp4','-filter_complex',fc,'-map',f'{k}:v','-map','[a]','-c:v','copy','-c:a','aac','-b:a','192k','-t',str(tv),OUT],check=True)
print('done',OUT,tv)

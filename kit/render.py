"""python3 kit/render.py EP still 1.2 5 ...   -> work/sheet.jpg     python3 kit/render.py EP video OUT.mp4"""
import sys,os,json,base64,subprocess
from playwright.sync_api import sync_playwright
ep,mode=sys.argv[1:3];W=ep+'/work';J=json.load(open(W+'/t.json'))
open(W+'/page.html','w').write('<canvas id=c width=1080 height=1920></canvas><script>'+open('kit/engine.js').read()+(open('kit/real.js').read() if json.load(open(ep+'/ep.json')).get('look')=='real' else '')+(open('kit/house.js').read() if json.load(open(ep+'/ep.json')).get('set')=='house' else '')+(open('kit/people.js').read() if json.load(open(ep+'/ep.json')).get('people') else '')+open(ep+'/scenes.js').read()+'</script>')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None,args=['--no-sandbox']);g=b.new_page();g.on('pageerror',lambda e:print('ERR',e))
    g.goto('file://'+os.path.abspath(W+'/page.html'));g.evaluate("document.fonts.load('700 40px Poppins')");g.evaluate(f"ENV={open(W+'/env.json').read()};S={J['S']};C={J['C']};CD={J['D']};CT={json.dumps(J.get('T',[]))};WT={json.dumps(J.get('WT',[]))}")
    import glob
    for q in sorted(glob.glob(W+'/f3/*_[0-9][0-9][0-9].jpg')):  # 3D frames made by kit/shot3d.py
        g.evaluate("async([k,u])=>{const i=new Image();i.src=u;await i.decode();(window.F3I??={})[k]=i}",[os.path.basename(q)[:-4],'data:image/jpeg;base64,'+base64.b64encode(open(q,'rb').read()).decode()])
    for q in sorted(glob.glob(ep+'/art/*.*')):  # still pictures (3D renders) -> window.ART.name
        g.evaluate("async([k,u])=>{const i=new Image();i.src=u;await i.decode();(window.ART??={})[k]=await createImageBitmap(i)}",[os.path.basename(q).rsplit('.',1)[0],f"data:image/{'png' if q.endswith('png') else 'jpeg'};base64,"+base64.b64encode(open(q,'rb').read()).decode()])
    BD=W+'/b'  # finished picture frames at 30 per second (3D film, made by the episode's post.py) -> window.BASE
    def base(t):
        q=f'{BD}/{int(round(t*30)):05d}.jpg'
        if os.path.exists(q):g.evaluate("async u=>{const i=new Image();i.src=u;await i.decode();window.BASE=i}",'data:image/jpeg;base64,'+base64.b64encode(open(q,'rb').read()).decode())
        elif os.path.isdir(BD):g.evaluate("window.BASE=null")
        return ''
    fr=lambda t:base(t) or base64.b64decode(g.evaluate(f"(draw({t}),c.toDataURL('image/jpeg',.92))").split(',')[1])
    if mode=='still':
        T=sys.argv[3:]
        for i,t in enumerate(T):open(f'{W}/s{i}.jpg','wb').write(fr(float(t)))
        subprocess.run(['ffmpeg','-y','-v','error','-framerate','1','-i',W+'/s%d.jpg','-frames:v','1','-vf',f'trim=end_frame={len(T)},scale=280:-1,tile={len(T)}x1',W+'/sheet.jpg'])
    else:
        f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf {23 if json.load(open(ep+"/ep.json")).get("look")=="real" else 20} -preset veryfast -pix_fmt yuv420p {W}/v.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(int(J['S'][-1]*30)):f.stdin.write(fr(n/30))
        f.stdin.close();assert f.wait()==0
        subprocess.run(['ffmpeg','-y','-v','error','-i',W+'/v.mp4','-i',W+'/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-15:TP=-1.5','-ar','44100','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',sys.argv[3]],check=True)

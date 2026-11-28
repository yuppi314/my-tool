# 9つの星「クリスマス・冬のイベントあるある」リール(1080x1920)。星ごとに「あるある」を1つずつ表示していく
import os, random, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W,H=1080,1920
F8='/root/.cache/night-reel-fonts/ShipporiMinchoB1-800.ttf'; F5='/root/.cache/night-reel-fonts/ShipporiMinchoB1-500.ttf'
GOLD,WHITE,SOFT=(232,200,114),(245,240,230),(200,204,222)
C, OUT, COVER, FF = sys.argv[1:5]
f=lambda s,b=True: ImageFont.truetype(F8 if b else F5,s)
STARS=[
 ('一白水星','水','イルミネーションは\n人の少ない日に','クリスマスは\nお家でしっとり派','冬はこたつから\n出られない'),
 ('二黒土星','土','クリスマスの\nごちそうは手作り','ケーキの予約は\n早めにすませる','家族の予定を\n一番に考える'),
 ('三碧木星','木','クリスマスソングで\nテンションが上がる','イベントは\n思い立ったら即参加','プレゼントを\nすぐ渡したくなる'),
 ('四緑木星','木','クリスマスカードや\nLINEはまめに送る','冬のお出かけの\nお誘いが多い','プレゼント選びに\n時間をかける'),
 ('五黄土星','土','ホームパーティーで\nつい仕切ってしまう','ごちそうは\n多めに用意しがち','寒くても\nパワー全開'),
 ('六白金星','金','ツリーの飾りつけは\n毎年きっちり','ちょっといい\nレストランを予約','冬のイベントも\n計画どおりに'),
 ('七赤金星','金','クリスマス会が\nとにかく楽しみ','スイーツは\nつい食べすぎる','冬のおしゃべり会で\n盛り上がる'),
 ('八白土星','土','クリスマスも\nコスパ重視','冬のボーナスの\n使い道を計画','大掃除も\n冬のイベント'),
 ('九紫火星','火','クリスマスの\nおしゃれは本気','イルミネーションで\n写真を撮りまくる','冬のイベントは\n全部チェック'),
]
POSES=['pose-mug','pose-cheer','pose-point-up','pose-idea','pose-compass','pose-wave','pose-cheer','pose-compass','pose-point-up']
def bg(seed):
    im=Image.new('RGB',(W,H)); d=ImageDraw.Draw(im)
    for y in range(H):
        t=y/H; d.line([(0,y),(W,y)],fill=tuple(int(a+(b-a)*t) for a,b in zip((22,34,92),(9,14,44))))
    r=random.Random(seed)
    for _ in range(260):
        x,y,s,a=r.randrange(W),r.randrange(H),r.choice([1,1,2,2,3]),r.randint(110,255); d.ellipse([x-s/2,y-s/2,x+s/2,y+s/2],fill=(a,a,int(a*.9)))
    for x,y,s in [(110,260,20),(980,200,14),(1000,1150,16),(90,1300,12)]:
        d.polygon([(x,y-s),(x+s*.25,y),(x,y+s),(x-s*.25,y)],fill=GOLD); d.polygon([(x-s,y),(x,y-s*.25),(x+s,y),(x,y+s*.25)],fill=GOLD)
    return im,d
def ctr(d,y,t,size,col=WHITE,b=True):
    ft=f(size,b)
    for i,line in enumerate(t.split('\n')):
        d.text(((W-d.textlength(line,font=ft))/2,y+i*size*1.35),line,font=ft,fill=col)
def kicker(d,y,t):
    ft=f(40,False); w=d.textlength(t,font=ft)
    d.line([(W/2-w/2-30,y-10),(W/2+w/2+30,y-10)],fill=GOLD,width=2); d.text(((W-w)/2,y),t,font=ft,fill=GOLD); d.line([(W/2-w/2-30,y+60),(W/2+w/2+30,y+60)],fill=GOLD,width=2)
def chara(im,pose,wd):
    c=Image.open(os.path.join(C,pose+'.png')).convert('RGBA'); c=c.resize((wd,round(c.height*wd/c.width)))
    a=c.getchannel('A'); fade=Image.new('L',c.size,255); fd=ImageDraw.Draw(fade)
    for y in range(int(c.height*.8),c.height): fd.line([(0,y),(c.width,y)],fill=int(255*(c.height-y)/(c.height*.2)))
    c.putalpha(Image.composite(a,Image.new('L',c.size,0),fade)); im.paste(c,(W-wd-10,H-c.height-60),c)
def handle(d): d.text((60,H-130),'@secondlife_50s',font=f(34,False),fill=SOFT)
scenes=[]
im,d=bg(1); kicker(d,330,'九星気学')
ctr(d,450,'9つの星',120,GOLD); ctr(d,600,'クリスマス・',100); ctr(d,730,'冬のあるある',110)
ctr(d,940,'あなたの星は、\nいくつ当てはまる？',62,WHITE,False)
chara(im,'pose-point-you',420); handle(d); scenes.append((im,2.0)); im.convert('RGB').save(COVER,quality=92)
for i,(nm,el,*items) in enumerate(STARS):
    for n in range(1,4):
        im,d=bg(10+i); kicker(d,250,f'{i+1} / 9　{el}の星')
        ctr(d,360,nm+'さん',110,GOLD); ctr(d,520,'冬のあるある',60,WHITE,False)
        y=650
        for k,t in enumerate(items[:n]):
            d.rounded_rectangle([70,y,W-70,y+210],radius=28,outline=GOLD,width=3,fill=(28,40,100))
            cy=y+105; d.line([(108,cy),(130,cy+24),(172,cy-26)],fill=GOLD,width=10,joint='curve')
            ft=f(54); lines=t.split('\n')
            for j,line in enumerate(lines):
                d.text((210,y+(210-len(lines)*72)/2+j*72),line,font=ft,fill=WHITE)
            y+=235
        chara(im,POSES[i],300); handle(d); scenes.append((im,1.15 if n<3 else 1.5))
im,d=bg(99); kicker(d,330,'いくつ当てはまった？')
ctr(d,480,'コメントで\n教えてね',120,GOLD)
ctr(d,850,'例）「九紫火星 3つ全部！」',54,WHITE,False)
ctr(d,1010,'自分の星がわからない方は\nプロフィールのリンクの\n無料診断でチェックしてね',48,SOFT,False)
chara(im,'pose-cheer',380); handle(d); scenes.append((im,3.0))
work=tempfile.mkdtemp(); files=[]; durs=[]
for k,(im,sec) in enumerate(scenes):
    p=os.path.join(work,f's{k:02d}.png'); im.save(p); files.append(p); durs.append(sec)
x=0.2; args=[FF,'-loglevel','error','-y']
for p,dd in zip(files,durs): args+=['-loop','1','-t',str(dd),'-i',p]
args+=['-f','lavfi','-i','anullsrc=r=44100:cl=stereo']
fc=[f'[{i}:v]scale={W}:{H},setsar=1,fps=30,format=yuv420p[v{i}]' for i in range(len(files))]
prev,off='v0',0.0
for i in range(1,len(files)):
    off+=durs[i-1]-x; fc.append(f'[{prev}][v{i}]xfade=transition=fade:duration={x}:offset={off:.2f}[x{i}]'); prev=f'x{i}'
args+=['-filter_complex',';'.join(fc),'-map',f'[{prev}]','-map',f'{len(files)}:a','-c:v','libx264','-profile:v','high','-pix_fmt','yuv420p','-crf','20','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',OUT]
subprocess.run(args,check=True); print(OUT, round(sum(durs)-x*(len(files)-1),1),'秒', len(files),'画面')

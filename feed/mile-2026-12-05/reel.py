# 「次の吉方位旅はいつ？ 星別カレンダー(2027年)」リール(1080x1920)。昼の空テーマ(マイル・旅シリーズ)
# 使い方: python3 reel.py <character/v2> <backgrounds> <出力フォルダ> <ffmpeg>
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
W,H=1080,1920
F8='/root/.cache/night-reel-fonts/ShipporiMinchoB1-800.ttf'; F5='/root/.cache/night-reel-fonts/ShipporiMinchoB1-500.ttf'
NAVY=(27,42,90); ORG=(232,108,52); SOFT=(70,90,125); LINE=(150,195,230); WHT=(255,255,255)
C,BG,OUT,FF=sys.argv[1:5]
f=lambda s,b=True: ImageFont.truetype(F8 if b else F5,s)
def sky():
    s=Image.open(os.path.join(BG,'day-sky-src.png')).convert('RGB'); s=s.resize((W,round(s.height*W/s.width)),Image.LANCZOS)
    # 下の雲を含む下側 1920 を土台にし、飛行機のある上側をなじませて重ねる
    im=s.crop((0,s.height-H,W,s.height)); top=s.crop((0,0,W,700))
    m=Image.new('L',(W,700),255); md=ImageDraw.Draw(m)
    for y in range(400,700): md.line([(0,y),(W,y)],fill=int(255*(700-y)/300))
    im.paste(top,(0,0),m); return im
SKY=sky()
def bg(y0,y1):
    im=SKY.copy(); m=Image.new('L',(W,H),0); ImageDraw.Draw(m).rounded_rectangle([50,y0,W-50,y1],radius=40,fill=228)
    im.paste(Image.new('RGB',(W,H),WHT),(0,0),m); return im,ImageDraw.Draw(im)
def ctr(d,y,t,size,col=NAVY,b=True,gap=1.38):
    ft=f(size,b)
    for i,line in enumerate(t.split('\n')): d.text(((W-d.textlength(line,font=ft))/2,y+i*size*gap),line,font=ft,fill=col)
def kicker(d,y,t,size=40):
    ft=f(size,False); w=d.textlength(t,font=ft)
    d.rounded_rectangle([W/2-w/2-36,y-10,W/2+w/2+36,y+size+22],radius=34,fill=ORG); d.text(((W-w)/2,y),t,font=ft,fill=WHT)
def chara(im,pose,wd=300,bottom=0):
    c=Image.open(os.path.join(C,pose+'.png')).convert('RGBA'); c=c.resize((wd,round(c.height*wd/c.width)))
    a=c.getchannel('A'); fade=Image.new('L',c.size,255); fd=ImageDraw.Draw(fade)
    for y in range(int(c.height*.8),c.height): fd.line([(0,y),(c.width,y)],fill=int(255*(c.height-y)/(c.height*.2)))
    c.putalpha(Image.composite(a,Image.new('L',c.size,0),fade)); im.paste(c,(W-wd-10,H-c.height-bottom),c)
def foot(d,t=None):
    d.text((60,H-90),'@secondlife_50s',font=f(32,False),fill=SOFT)
    if t:
        for j,line in enumerate(t.split('\n')): d.text((60,H-200+j*46),line,font=f(32,False),fill=SOFT)
def card(d,y,h,title,body,ts=48,bs=44):
    d.rounded_rectangle([90,y,W-90,y+h],radius=26,outline=LINE,width=3,fill=WHT)
    d.text((130,y+28),title,font=f(ts),fill=ORG)
    for j,line in enumerate(body.split('\n')): d.text((130,y+44+ts+j*bs*1.45),line,font=f(bs,False),fill=NAVY)
scenes=[]
def save(im,sec):
    p=f'{OUT}/s{len(scenes)+1:02d}.png'; im.save(p); scenes.append((p,sec))
# 1 表紙。方角は載せない
im=Image.open(os.path.join(BG,'season-winter.png')).convert('RGB'); sc=max(H/im.height,W/im.width)
im=im.resize((round(im.width*sc),round(im.height*sc)),Image.LANCZOS); x=(im.width-W)//2; y=(im.height-H)//2; im=im.crop((x,y,x+W,y+H)); d=ImageDraw.Draw(im)
def sctr(y,t,size,col,sc_,sw):
    ft=f(size); d.text(((W-d.textlength(t,font=ft))/2,y),t,font=ft,fill=col,stroke_width=sw,stroke_fill=sc_)
kicker(d,300,'九星気学 × マイル旅')
sctr(430,'次の吉方位旅は',84,WHT,NAVY,6); sctr(560,'いつ？',150,ORG,WHT,9)
sctr(780,'星別カレンダー',96,WHT,NAVY,6); sctr(910,'2027年版',70,WHT,NAVY,5)
d.rounded_rectangle([190,1060,890,1150],radius=45,fill=NAVY); ctr(d,1073,'保存して旅の計画に',48,WHT)
cover=im.copy(); save(im,3.0)
# 2 フック
im,d=bg(380,1300); kicker(d,450,'ちょっと聞いて')
ctr(d,590,'12月は9つの星のうち',58,NAVY); ctr(d,690,'7つの星が',90,ORG); ctr(d,830,'最大吉方お休み',74,NAVY)
ctr(d,1000,'じゃあ、次はいつ？\n星ごとに見てみよう',50,SOFT,False)
chara(im,'pose-idea',330); foot(d); save(im,3.4)
# 3・4 星別カレンダー
def cal(title,rows,pose):
    im,d=bg(250,380+150*len(rows)+120); kicker(d,310,title)
    y=430
    for nm,mo,per,dr in rows:
        d.rounded_rectangle([90,y,W-90,y+130],radius=22,fill=WHT,outline=LINE,width=3)
        d.text((125,y+14),nm,font=f(54),fill=NAVY); d.text((125,y+80),f'{mo}（{per}）',font=f(34,False),fill=SOFT)
        w=d.textlength(dr,font=f(64)); d.text((W-125-w,y+30),dr,font=f(64),fill=ORG); y+=150
    ctr(d,y+20,'あなたの星はどこ？',44,SOFT,False)
    chara(im,pose,250,0); foot(d,'※2027年で最初の最大吉方(年と月の両方で吉)'); save(im,4.6)
cal('冬に吉方位がくる星',[('九紫火星','1月','1/6〜2/3','東・西'),('一白水星','2月','2/4〜3/5','東'),('六白金星','2月','2/4〜3/5','西'),('七赤金星','2月','2/4〜3/5','北西'),('八白土星','2月','2/4〜3/5','西')],'pose-point-up')
cal('春・夏に吉方位がくる星',[('五黄土星','3月','3/6〜4/4','東'),('二黒土星','4月','4/5〜5/5','南西'),('三碧木星','7月','7/7〜8/7','北西'),('四緑木星','7月','7/7〜8/7','北西')],'pose-compass')
# 5 お休みの月の過ごし方
im,d=bg(300,1400); kicker(d,360,'お休みの月の過ごし方')
ctr(d,470,'待つ時間も、旅のうち',62,NAVY)
y=620
for t,b in [('近場の温泉や日帰りで','遠出はせず、心と体を整える時間に'),('お家を整える','片づけや模様替えで、運気の通り道を'),('マイルを貯めて計画','次の吉方位旅の行き先を決めておく')]:
    card(d,y,220,t,b,48,38); y+=245
chara(im,'pose-mug',260,40); foot(d); save(im,4.2)
# 6 マイル予約のコツ
im,d=bg(300,1400); kicker(d,360,'マイル旅のコツ')
ctr(d,470,'早めの計画が\nいちばんの近道',66,ORG)
y=700
for t,b in [('特典航空券は席数に限りあり','人気の時期ほど早めの予約がおすすめ'),('予約開始日をチェック','航空会社ごとに受付開始が決まっています'),('2月の旅なら今が計画どき','行き先と日程を先に決めておこう')]:
    card(d,y,200,t,b,44,36); y+=225
foot(d,'※必要マイル・予約開始日は航空会社・時期で変わります。\n　予約前に各社サイトでご確認ください'); save(im,4.2)
# 7 まとめ
im,d=bg(330,1250); kicker(d,400,'あなたの家から見ると？')
ctr(d,520,'方角は\nご自宅から見て\n決まります',76,ORG)
ctr(d,880,'プロフィールのリンクの無料診断で\n「行きたい場所」を入れると、\nいつ行くといいかがわかります',44,NAVY,False)
ctr(d,1120,'保存して、旅の計画に使ってね',46,ORG,False)
chara(im,'pose-wave',340); foot(d); save(im,3.8)
cover.convert('RGB').save(f'{OUT}/mile-reel-cover.jpg',quality=92)
# 動画: xfade でつなぎ、iPhone で再生できる yuv420p + 無音の音声にする
T=0.4; args=[FF,'-y','-loglevel','error']
for p,s in scenes: args+=['-loop','1','-t',str(s),'-i',p]
total=sum(s for _,s in scenes)-T*(len(scenes)-1)
args+=['-f','lavfi','-t',f'{total:.2f}','-i','anullsrc=r=44100:cl=stereo']
fc=[]; prev='[0:v]'; off=0
for i in range(1,len(scenes)):
    off+=scenes[i-1][1]-T; fc.append(f'{prev}[{i}:v]xfade=transition=fade:duration={T}:offset={off:.2f}[v{i}]'); prev=f'[v{i}]'
fc.append(f'{prev}format=yuv420p[vout]')
args+=['-filter_complex',';'.join(fc),'-map','[vout]','-map',f'{len(scenes)}:a','-c:v','libx264','-r','30','-pix_fmt','yuv420p','-c:a','aac','-shortest','-movflags','+faststart',f'{OUT}/mile-reel.mp4']
subprocess.run(args,check=True); print(f'{total:.1f}s', len(scenes),'scenes')

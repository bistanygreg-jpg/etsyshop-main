from figures import *
A,B,D,G='#f6cfae','#e0a878','#a86d42','#6f4427'   # skin tones
WH='#fffdf8'; NAVY='#27385a'; BLK='#2a2a31'
def sash(t,c='#e2517c'): return P('M-70 330 L-70 372 L70 540 L70 498Z',c)+f'<g transform="translate(2,440) rotate(50)">{T(0,9,t,23,"#fff")}</g>'
def whistle(): return P('M-24 304 Q-14 380 0 410 Q14 380 24 304',s='#f2c14e',w=4)+P('M-14 408 L18 408 L18 420 Q14 436 -2 434 Q-18 430 -14 408Z','#d7dbe0')
def lei(): return ''.join(C(x,y,11,f,K,2.5) for x,y,f in[(-42,312,'#e9798f'),(-34,340,'#f2c14e'),(-19,362,'#fff'),(0,371,'#e9798f'),(19,362,'#f2c14e'),(34,340,'#fff'),(42,312,'#e9798f')])
def bump(c): return E(0,520,54,62,dark(c,.95),K,3)+P('M-26 488 Q-12 474 6 474',s='#fff',w=5,x='opacity=".5"')
def halfhair(style,a,b):
    x,y=hair(style,a); p,q=hair(style,b)
    f=lambda m,n:f'<g clip-path="url(#L)">{m}</g><g clip-path="url(#Rr)">{n}</g>'
    return f(x,p),f(y,q)
def argyle(c,a): return ''.join(P(f'M{x} {y-34} L{x+22} {y} L{x} {y+34} L{x-22} {y}Z',a if (i%2) else WH,w=2.5) for i,(x,y) in enumerate((x,y) for y in(420,490,560) for x in(-44,0,44)))
def glove(): return ''
def partydress(c,t): return body(c)+P('M-70 300 L-40 300 Q0 356 40 300 L70 300 L70 290 L-70 290Z',A if 0 else dark(c,.85))+R(-70,540,140,18,t,K,3)
def dressskirt(c,skin,shoe,y=780): return R(-70,y,140,330,skin)+P(f'M-70 {y-10} L70 {y-10} L70 {y+14} q-12 14 -23 0 q-12 14 -23 0 q-12 14 -24 0 q-12 14 -23 0 q-12 14 -23 0 q-12 14 -24 0Z',c)+P(f'M0 {y+20} L0 1040',s=dark(skin,.6),w=4)+P('M-70 1050 L-4 1050 Q-4 1034 -30 1030 L-70 1030Z',shoe)+P('M70 1050 L4 1050 Q4 1034 30 1030 L70 1030Z',shoe)+R(-70,1048,140,60,shoe)

IDEAS=[
('wedding-couple','Wedding couple','Engagement parties, showers and receptions','#f7dfe0','#b5455c',[
 dict(outfit=gown(),face=face(B,'#4b6b3c','#4a2c1a','#c4405a',lash=True),hair='long #6b3f22',over=veil()+tiara(),arm=WH,hand=WH),
 dict(outfit=suit(BLK,bow='#b5455c',flower='#e9798f'),face=face(A,'#3d6d94','#3b2417',stubble='#5a4030'),hair='side #3b2417',arm=BLK,cuff=WH,hand=WH,pose=('wave','up'))]),
('anniversary-couple','Anniversary couple','Wedding day on one half, today on the other','#efe3c8','#8a6a1f',[
 dict(outfit=split(gown(bouquet=False),body('#7a3350')+P('M0 340 L30 298 L70 298',s='#f0d9a0',w=5)+legs('#4b4a57',660)),face=face(G,'#3a2413','#2a1a12','#a8323e',lash=True,old=True),hair=halfhair('bob','#2a1a12','#b9b4b0'),arm=(WH,'#7a3350')),
 dict(outfit=split(suit('#3b3f4c',bow='#c9a24a'),body('#4d7a72')+P('M0 372 L28 298 L70 298',s='#2f514b',w=6)+C(8,430,5,'#e9dcc0')+C(8,490,5,'#e9dcc0')+C(8,550,5,'#e9dcc0')+legs('#a98c63',650,'#5b3a21')),face=face(D,'#3a2413','#3a2a22',old=True,glasses='#5b3a21'),hair=halfhair('short','#221712','#c9c5c1'),arm=('#3b3f4c','#4d7a72'),pose=('wave','up'))]),
('parents-to-be','Parents-to-be','Baby showers and gender reveals','#dcecee','#2f7480',[
 dict(outfit=body('#f3b7c0')+bump('#f3b7c0')+R(-70,436,140,14,'#fff',K,3)+heart(0,520,1.1,'#fff')+dressskirt('#f3b7c0',D,'#fff',800),face=face(D,'#3a2413','#2a1a12','#b8334b',lash=True),hair='curly #2f1d14',hat='',arm='#f3b7c0'),
 dict(outfit=tee('#8cc3dc',T(0,420,'DAD',44,'#fff',K,5)+T(0,462,'TO BE',30,'#fff',K,5))+P('M-70 520 L70 520',s='#5d9ab8',w=4)+legs('#3e557c',650,'#fff'),face=face(A,'#4b6b3c','#8a4a22',beard='#a8592a'),hair='short #a8592a',arm='#8cc3dc',pose=('wave','up'))]),
('retiring-couple','Retiring couple','Retirement parties and send-offs','#d9eef0','#d0642f',[
 dict(outfit=hawaii('#e8705a','#fff','#3f8f6b')+lei()+dressskirt('#e8705a',A,'#f2c14e',780),face=face(A,lip='#cf3f52',lash=True,shades='#7b2d6b',old=True),hair='bob #d9d6d2',arm='#e8705a'),
 dict(outfit=hawaii('#2f8f9d','#f6d25c','#8fd0a0')+shorts('#dcc79c',B,'#8a5a32'),face=face(B,brow='#c9c5c1',shades='#20242e',old=True),hair='bald #d9d6d2',hat=P('M-64 152 Q0 124 64 152 L60 164 Q0 140 -60 164Z','#e3c787')+P('M-42 146 C-44 104 -26 96 0 96 C26 96 44 104 42 146 Q0 130 -42 146Z','#ecd49a')+P('M-43 144 Q0 128 43 144 L42 132 Q0 116 -42 132Z','#d0642f',w=2.5),arm='#2f8f9d',pose=('wave','up'))]),
('grandma-grandpa','Grandma and Grandpa','Big birthdays and family reunions','#e6ead6','#5d7434',[
 dict(outfit=body('#8f6bab')+P('M-22 298 L0 420 L22 298Z','#fff')+P('M0 420 L0 660',s='#5d4273',w=4)+buttons((450,500,550,600),'#f2d58a')+''.join(C(x,y,5.5,'#fff',K,2) for x,y in[(-22,318),(-14,334),(0,341),(14,334),(22,318)])+legs('#5a5468',660,'#8f6bab'),face=face(B,'#4b6b3c','#b9b4b0','#c4405a',lash=True,old=True,glasses='#8a3350'),hair='bun #e3e0dc',arm='#8f6bab'),
 dict(outfit=body('#f3efe4')+R(-70,300,140,0,'#000')+P('M-34 298 L-34 650 M34 298 L34 650',s='#7a4a2a',w=13)+''.join(P(f'M{x} 300 L{x} 650',s='#a9bfd6',w=2) for x in(-54,-16,16,54))+P('M0 322 L-22 310 L-22 336Z M0 322 L22 310 L22 336Z','#a83232')+C(0,323,6,'#a83232')+legs('#6d5a3e',640,'#3b2a1e'),face=face(B,'#3d6d94','#d9d6d2',old=True,beard='#eceae6',glasses='#444'),hair='bald #e3e0dc',arm='#f3efe4',pose=('wave','up'))]),
('twins-best-friends','Twins or best friends','A shared birthday, one outfit in two colors','#fdeec2','#c2447a',[
 dict(outfit=partydress('#e2517c','#f6d25c')+''.join(C(x,y,6,'#fbd5e2','none',0) for x,y in[(-40,380),(0,400),(40,380),(-20,450),(20,450),(-44,500),(44,500),(-34,610),(0,640),(36,610),(-20,700),(24,710)])+dressskirt('#e2517c',A,'#fff',770),face=face(A,'#4b8a5a','#8a4a22','#c4405a',lash=True),hair='long #b5602c',hat=P('M-26 128 L4 30 L30 126 Q2 114 -26 128Z','#2f8f9d')+P('M-16 98 L20 88 M-8 70 L12 64',s='#f6d25c',w=7),arm='#e2517c'),
 dict(outfit=partydress('#2f8f9d','#f6d25c')+''.join(C(x,y,6,'#c5e8ea','none',0) for x,y in[(-40,380),(0,400),(40,380),(-20,450),(20,450),(-44,500),(44,500),(-34,610),(0,640),(36,610),(-20,700),(24,710)])+dressskirt('#2f8f9d',A,'#fff',770),face=face(A,'#4b8a5a','#8a4a22','#c4405a',lash=True),hair='long #b5602c',hat=P('M-26 128 L4 30 L30 126 Q2 114 -26 128Z','#e2517c')+P('M-16 98 L20 88 M-8 70 L12 64',s='#f6d25c',w=7),arm='#2f8f9d',pose=('wave','up'))]),
('rival-fans','Rival fans','A house divided, in plain team colors','#e4e6ea','#2c3e63',[
 dict(outfit=jersey('#c23b34','#fff','1')+legs('#2f3a55',650,'#fff'),face=face(B,'#3a2413','#3b2417',stubble='#4a3020')+''.join(P(f'M{s*20} 211 L{s*36} 209 M{s*20} 217 L{s*36} 215',s='#c23b34',w=5) for s in(-1,1)),hair='short #2f1d14',hat=cap('#c23b34'),arm='#c23b34'),
 dict(outfit=jersey('#2c5aa0','#f6c945','2')+legs('#2f3a55',650,'#fff'),face=face(A,'#3d6d94','#a87a35','#c4405a',lash=True)+''.join(P(f'M{s*20} 211 L{s*36} 209 M{s*20} 217 L{s*36} 215',s='#2c5aa0',w=5) for s in(-1,1)),hair='pony #e0b45c',hat=cap('#2c5aa0'),arm='#2c5aa0',pose=('wave','up'))]),
('golf-buddies','Golf buddies','Golf trips, outings and league nights','#dcead2','#2f6b3f',[
 dict(outfit=body('#2f6b3f')+argyle('#2f6b3f','#f2c14e')+P('M-28 298 L-6 344 L-34 348Z M28 298 L6 344 L34 348Z','#fff')+belt(626)+legs('#e6d9bb',652,'#fff'),face=face(D,'#3a2413','#1e1410',beard='#1e1410'),hair='buzz #1e1410',hat=cap('#ffffff'),arm='#2f6b3f',hand=WH,cuff=WH),
 dict(outfit=body('#f0a3a0')+''.join(R(-70,y,140,13,'#fff') for y in range(380,620,42))+P('M-28 298 L-6 344 L-34 348Z M28 298 L6 344 L34 348Z','#fff')+P('M0 344 L0 378',s=K,w=3)+belt(626)+legs('#4a6fa0',652,'#fff')+''.join(P(f'M{x} 652 L{x} 1034',s='#6f92bf',w=3) for x in(-46,-22,22,46)),face=face(A,'#3d6d94','#a87a35'),hair='side #c99a4b',hat=P('M-54 158 Q-50 136 0 136 Q50 136 54 158 L62 172 Q0 150 -62 172Z','#4a6fa0'),arm='#f0a3a0',hand=WH,cuff=WH,pose=('wave','up'))]),
('coach-star-player','Coach and star player','Team banquets and senior night','#fbe0c4','#b5531c',[
 dict(outfit=body('#5b2f82')+P('M-26 298 L0 350 L26 298Z','#fff')+P('M-28 298 L-44 326 L-2 354Z M28 298 L44 326 L2 354Z','#4a2569')+R(-70,560,140,14,'#f2a13c')+T(0,510,'COACH',33,'#fff',K,5)+whistle()+legs('#c9b48a',640,'#fff'),face=face(A,'#4b6b3c','#6b6058',old=True,stubble='#777'),hair='short #8d857d',hat=cap('#5b2f82'),arm='#5b2f82'),
 dict(outfit=body('#5b2f82')+P('M-34 298 Q0 352 34 298',s='#f2a13c',w=8)+T(0,480,'23',84,'#fff',K,7)+R(-70,560,140,14,'#f2a13c')+shorts('#5b2f82',G,'#f2a13c',620)+P('M-70 760 L-8 760 M8 760 L70 760',s='#f2a13c',w=8)+R(-70,960,140,60,'#fff',K,3),face=face(G,'#3a2413','#1e1410','#a8323e',lash=True),hair='bun #1e1410',hat=P('M-50 164 Q0 136 50 164 L50 152 Q0 124 -50 152Z','#f2a13c'),arm=G,cuff='#f2a13c',pose=('wave','up'))]),
('bride-bridesmaids','Bride and her bridesmaids','Bachelorette parties','#f6d9e6','#a8386b',[
 dict(outfit=partydress('#e58aa8','#c9a24a')+dressskirt('#e58aa8',D,'#c9a24a',800),face=face(D,'#3a2413','#2a1a12','#b8334b',lash=True),hair='afro #2a1a12',arm='#e58aa8',pose=('tall','tall')),
 dict(outfit=gown(bouquet=False,sash='#e58aa8')+sash('BRIDE'),face=face(A,'#3d6d94','#a87a35','#c4405a',lash=True),hair='long #e0b45c',over=tiara()+'',behind=veil(),arm=WH,pose=('tall','tall')),
 dict(outfit=partydress('#e58aa8','#c9a24a')+dressskirt('#e58aa8',B,'#c9a24a',800),face=face(B,'#3a2413','#221712','#b8334b',lash=True),hair='bob #221712',arm='#e58aa8',pose=('tall','tall')),
 dict(outfit=partydress('#e58aa8','#c9a24a')+dressskirt('#e58aa8',A,'#c9a24a',800),face=face(A,'#4b8a5a','#8a4a22','#b8334b',lash=True,glasses='#5b2f3c'),hair='pony #b5602c',arm='#e58aa8',pose=('tall','tall'))]),
('whole-family','The whole family','Reunions and holiday yard displays','#dfe9d8','#8d1b1b',[
 dict(outfit=body('#8d1b1b')+T(0,440,'MOM',38,'#fff',K,5)+legs('#33475f',650,'#fff'),face=face(B,'#4b6b3c','#3b2417','#c4405a',lash=True),hair='bob #4a2c1a',arm='#8d1b1b'),
 dict(outfit=body('#204d39')+T(0,440,'DAD',40,'#fff',K,5)+legs('#33475f',650,'#6b4426'),face=face(D,'#3a2413','#1e1410',beard='#221712'),hair='curly #221712',arm='#204d39',pose=('wave','up')),
 dict(kid=1,outfit=body('#c9a24a')+T(0,430,'SIS',42,'#fff',K,5)+dressskirt('#c9a24a','#c98a5a','#8d1b1b',760),face=face('#c98a5a','#4b6b3c','#3b2417','#c4405a',lash=True,kid=True),hair='pig #3b2417',arm='#c9a24a'),
 dict(kid=1,outfit=body('#4a7fb0')+T(0,430,'BRO',38,'#fff',K,5)+legs('#33475f',650,'#c23b34'),face=face('#c98a5a','#3a2413','#221712',kid=True),hair='curly #2f1d14',arm='#4a7fb0',pose=('wave','up'))]),
]

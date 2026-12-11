# "Nothing to ship" series (Dec 21-24): writes ../<id>/video.tpl.html + vo.json from the salelaunch template.
import json,os
H=os.path.dirname(os.path.abspath(__file__)); T=open(H+'/../salelaunch/video.tpl.html').read()
V=[
 dict(id='nts-megabox',chip='christmas eve box',h1='Too late to ship?',stamp='NOTHING SHIPS',h1b='Good news.',s2='The Christmas Eve box<br><i style="font-style:italic;color:#FFD27A">prints tonight</i>',feed='mb-label.png',s3='Type. Print. <i style="font-style:italic;color:#FFD27A">Cut.</i>',fan1='mb-label.png',fan2='cookie-note.png',typed='For: Maddie + Leo',pname='Christmas Eve Mega Bundle',pimg='mega-bundle.png',old='$14.99',new='$11.99',sub='20% off printables · through Dec 23<br>13 pages · instant download',
  vo=[[0.1,"Too late to ship? Good news. Nothing ships."],[3.0,"The whole Christmas Eve box prints tonight."],[5.7,"Type their names. Print. Cut."],[8.2,"Twenty percent off till the twenty-third. Find us on Etsy!"]]),
 dict(id='nts-santaletter',chip='letter from santa printable',h1='Santa hasn\'t written back?',stamp='NO STAMP NEEDED',h1b='He prints.',s2='His letter prints<br><i style="font-style:italic;color:#FFD27A">with their name on it</i>',feed='nlk-letter.jpg',s3='Type. Print. <i style="font-style:italic;color:#FFD27A">By the tree.</i>',fan1='nlk-letter.jpg',fan2='nlk-cert.jpg',typed='Dear Maddie,',pname='The Nice List Kit',pimg='nice-list-kit.png',old='$6.99',new='$5.59',sub='20% off printables · through Dec 23<br>Santa letter + Nice List certificate',
  vo=[[0.1,"Santa hasn't written back yet? He doesn't need the mail."],[3.1,"His letter prints tonight, with their name on it."],[5.8,"Type. Print. Leave it by the tree."],[8.2,"Twenty percent off till the twenty-third. Find us on Etsy!"]]),
 dict(id='nts-lastday',chip='christmas printables',h1='Last day of 20% off.',stamp='ENDS TONIGHT',h1b='Then it\'s Christmas Eve.',s2='All of Christmas week<br><i style="font-style:italic;color:#FFD27A">in one download</i>',feed='cookie-note.png',s3='Type. Print. <i style="font-style:italic;color:#FFD27A">Done.</i>',fan1='mb-label.png',fan2='nlk-letter.jpg',typed='For: the whole crew',pname='Complete Christmas Printables Bundle',pimg='complete-bundle.jpg',old='$19.99',new='$15.99',sub='20% off ends tonight, Dec 23<br>Mega Bundle + elf letters + countdown + more',
  vo=[[0.1,"Last day of twenty percent off. Tomorrow's Christmas Eve."],[3.1,"Every printable for Christmas week, in one download."],[5.8,"Type. Print. Done before bedtime."],[8.2,"Fifteen ninety-nine, today only. Find us on Etsy!"]]),
 dict(id='nts-christmaseve',chip='christmas eve printable',h1='It\'s Christmas Eve.',stamp='STILL ON TIME',h1b='You have a printer.',s2='Box labels, Santa\'s key,<br><i style="font-style:italic;color:#FFD27A">reindeer food tags</i>',feed='mb-label.png',s3='Type. Print. <i style="font-style:italic;color:#FFD27A">You\'re fine.</i>',fan1='mb-label.png',fan2='cookie-note.png',typed='For: Maddie + Leo',pname='Christmas Eve Mega Bundle',pimg='mega-bundle.png',old='',new='$14.99',sub='13 pages · instant download<br>print it before bedtime',
  vo=[[0.1,"It's Christmas Eve morning. You have a printer. You're fine."],[3.1,"Box labels, Santa's key, the reindeer food tags."],[5.8,"Type their names. Print. Cut."],[8.2,"Instant download. Find us on Etsy!"]]),
]
def rep(s,a,b):
    assert a in s,a; return s.replace(a,b,1)
for v in V:
    s=T
    s=rep(s,'>christmas eve box</div>','>'+v['chip']+'</div>')
    s=rep(s,">Shipping's done.</div>",'>'+v['h1']+'</div>')
    s=rep(s,'>MISSED IT</div>','>'+v['stamp']+'</div>')
    s=rep(s,"font:800 96px Figtree;color:#E8566C","font:800 "+('96' if len(v['stamp'])<10 else '70')+"px Figtree;color:#E8566C")
    s=rep(s,"left:250px;top:1090px","left:"+('250' if len(v['stamp'])<10 else '130')+"px;top:1090px")
    s=rep(s,">Printing isn't.</div>",'>'+v['h1b']+'</div>')
    s=rep(s,'The whole box<br><i style="font-style:italic;color:#FFD27A">prints tonight</i>',v['s2'])
    s=rep(s,'<img src="../assets/cookie-note.png" style="width:100%;border-radius:8px','<img src="../assets/'+v['feed']+'" style="width:100%;border-radius:8px')
    s=rep(s,'Type. Print. <i style="font-style:italic;color:#FFD27A">Cut.</i>',v['s3'])
    s=rep(s,'<img src="../assets/mb-label.png" style="border-radius:10px">','<img src="../assets/'+v['fan1']+'" style="border-radius:10px;animation:drift 2400ms 6400ms ease-in-out infinite">')
    s=rep(s,'<img src="../assets/cookie-note.png" style="border-radius:10px">','<img src="../assets/'+v['fan2']+'" style="border-radius:10px;animation:drift 2000ms 6700ms ease-in-out infinite reverse">')
    n=len(v['typed']); s=rep(s,'--w:580px;animation:type 1100ms 6500ms steps(14)',f'--w:{round(n*41.5)}px;animation:type 1100ms 6500ms steps({n})')
    s=rep(s,'left:250px;top:1300px;font:800 76px',f'left:{max(60,round(540-n*41.5/2))}px;top:1300px;font:800 76px')
    s=rep(s,'>Christmas Eve Mega Bundle</div>','>'+v['pname']+'</div>')
    if len(v['pname'])>26: s=rep(s,'top:170px;left:40px;right:40px;font-size:78px','top:130px;left:40px;right:40px;font-size:68px')
    s=rep(s,'src="../assets/mega-bundle.png"','src="../assets/'+v['pimg']+'"')
    s=rep(s,'<span class="strike">$14.99</span> <span style="color:#FFD27A">$11.99</span>',(f'<span class="strike">{v["old"]}</span> ' if v['old'] else '')+f'<span style="color:#FFD27A">{v["new"]}</span>')
    s=rep(s,'20% off printables · through Dec 23<br>13 pages · instant download',v['sub'])
    os.makedirs(f"{H}/../{v['id']}",exist_ok=True)
    open(f"{H}/../{v['id']}/video.tpl.html",'w').write(s)
    json.dump({"length":12.0,"exaggeration":0.8,"cfg":0.35,"lines":v['vo']},open(f"{H}/../{v['id']}/vo.json",'w'))
    print('wrote',v['id'])

import json
T=open('tpl_crew.html').read()
items=[
 ("cd","6b0ad6d020b7c9f84d101750","POV: IT'S 1999.","YOU WROTE THE TRACKLIST BY HAND","THE MIX CD.<br><span style='color:var(--yel)'>BUT WARM.</span>","CAN'T TALK BURNING A CD","DO_NOT_TOUCH.JPG"),
 ("sleep","6b0ad6d5166244c57a05d535","2:13 AM.","\"PSST… YOU AWAKE?\"","SLEEPOVER SEASON<br><span style='color:var(--yel)'>NEVER ENDED.</span>","SLEEPOVER SEASON","LIGHTS_OUT.JPG"),
 ("analog","6b0ad6d313291a501407a268","THE TAPE GOT EATEN.","YOU GRABBED A PENCIL.","TOTALLY ANALOG.<br><span style='color:var(--yel)'>NOW IN FLEECE.</span>","TOTALLY ANALOG","STILL_REWINDING.JPG"),
]
for key,pid,h1,h2,end,name,backlbl in items:
    open(f'v-crew-{key}.html','w').write(T.replace('{PID}',pid).replace('{H1}',h1).replace('{H2}',h2).replace('{END}',end).replace('{NAME}',name).replace('{BACK}',backlbl))

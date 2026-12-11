// node render.js : backlog pins (1000x1500) for Jan-Feb 2027 launches
const {chromium}=require('playwright');const R=__dirname+'/';
const P=[
['01-pin-love-letter-pair','MATCHING VALENTINE\'S SHIRTS','One wrote the letters. One kept every single one.','pair.jpg','Comfort Colors · <b>front + back</b>','LOVE LETTER SOCIETY + KEEPER'],
['02-pin-love-letter-keeper','A VALENTINE\'S GIFT FOR HER','For the one with a shoebox full of every note you ever wrote','keeper.jpg','Garment-dyed · <b>4 soft colors</b>','LOVE LETTER KEEPER TEE'],
['03-pin-love-letter-society','A VALENTINE\'S GIFT FOR THE NOTE-WRITER','For the one who still leaves notes on the coffee maker','society.jpg','Garment-dyed · <b>4 soft colors</b>','LOVE LETTER SOCIETY TEE'],
['04-pin-tooth-fairy-late','WHEN THE TOOTH FAIRY FORGETS','A kind, believable note for the morning after a missed visit','tooth.jpg','Fillable · <b>print in 2 minutes</b>','TOOTH FAIRY ADD-ON PACK'],
['05-pin-egg-hunt-clues','EASTER MORNING, SORTED','12 clue cards that lead them all the way to the basket','egg.jpg','Fillable · <b>instant download</b>','EASTER EGG HUNT CLUES'],
['06-pin-first-communion','FIRST COMMUNION','A card, keepsake page, favor tags and sign with their name on each one','communion.jpg','Fillable · <b>print on cardstock</b>','FIRST COMMUNION PRINTABLES']];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:1500}});
for(const [o,k,h,i,c,r] of P){await p.goto('file://'+R+'pin.html?'+new URLSearchParams({k,h,i:'file://'+R+i,c,r}));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);await p.screenshot({path:R+o+'.jpg',type:'jpeg',quality:92});}
await b.close();})();

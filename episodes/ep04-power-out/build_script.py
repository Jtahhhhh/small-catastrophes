import json, os
M=lambda at=(760,985),acts=None,**k: dict(id='mortimer',who='mortimer',at=list(at),**({'actions':acts} if acts else {}),**k)
G=lambda acts=None: dict(id='gristle',who='gristle',at=[1690,880],layer='behind',**({'actions':acts} if acts else {}))
A=lambda do,at,dur: dict(do=do,at=at,dur=dur)
L=lambda text,**k: dict(text=text,**k)
ST=lambda **k: {**dict(sky='night',sign='OPEN',atm='CASH'),**k}
USDA='USDA / FoodSafety.gov'
S=[]
# Cold open
S.append(dict(set='street',stamp='HOUR 0',fadeIn=True,variant=ST(sky='dusk'),camera=dict(size='wide',move='push'),
  actors=[M(),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("At seven o'clock on a Monday evening, the power goes out. Everywhere. For one week.")]))
S.append(dict(set='home',dark=0.72,glow=[1450,700,520],variant=dict(sky='night'),camera=dict(size='wide',move='push'),
  actors=[M((1350,980),[A('shrug',1.2,1.6)],face='left')],
  lines=[L("You have four hours before the food in your fridge is unsafe.",source=USDA),L("After that, a week without power gets strange.")]))
S.append(dict(set='street',dark=0.6,glow=[760,700,560],variant=ST(sign='CLOSED',atm='OFF'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('raise',0.4,1.6)])],
  lines=[L("I'm Mortimer Penny, and this is a small catastrophe."),L("Let's watch it happen, hour by hour.")]))
S.append(dict(set='endcard',brand='intro',duration=3.4,transition='iris',tagline='everyday systems, breaking hour by hour'))
# So what
S.append(dict(set='hall',transition='tear',dark=0.45,variant=dict(sky='night',hallSign='CITY HALL'),camera=dict(size='medium',on='mortimer',move='push'),
  actors=[M((960,985),[A('point-right',2.5,2.5)])],
  lines=[L("Big blackouts are rare, and they're usually short."),L("In 2003, fifty million people across the U.S. and Canada lost power, and most had it back within two days.",card=dict(big='50 M',small='lost power in 2003'),source='Scientific American (2008)')]))
S.append(dict(set='street',transition='ink',variant=ST(sky='day'),camera=dict(size='medium',on='mortimer',move='pan-right'),actors=[M(acts=[A('shrug',1.5,2.0)])],
  lines=[L("A week is different. A week is long enough to find out what quietly runs on electricity."),L("Which, it turns out, is almost everything.")]))
# Hour 0-1
S.append(dict(set='busstop',transition='tear',stamp='HOUR 1',vo=True,dark=0.65,variant=dict(sky='night',busSign='BUS'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='w1',who='person:4111',at=[1250,930],actions=[A('shrug',2.5,1.8)]),dict(id='w2',who='person:4112',at=[1480,905],face='left',age='old')],
  lines=[L("The first hour is almost fun. Candles, torches, neighbours on doorsteps."),L("The traffic lights are out, so every junction becomes a polite, slow argument.")]))
S.append(dict(set='table',insert=dict(prop='phone',text=['No Service','Battery 38%','Searching...']),camera=dict(size='wide',move='push'),
  lines=[L("Your phone still works, for now. The mobile mast down the road is running on a backup battery.")]))
S.append(dict(set='busstop',vo=True,dark=0.65,variant=dict(sky='night',busSign='BUS'),camera=dict(size='wide',move='push'),
  actors=[dict(id='w1',who='person:4113',at=[1250,930],actions=[A('point-right',1.0,2.0)])],
  lines=[L("A typical mast battery is sized for a few hours.",source='CPUC; Inside Towers'),L("Some masts have generators. Many don't.")]))
# Hour 4
S.append(dict(set='home',transition='iris',stamp='HOUR 4',dark=0.66,glow=[1450,700,520],variant=dict(sky='night'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('point-left',2.5,2.5)],face='left')],
  lines=[L("Hour four. The fridge has been warming up all evening.",source=USDA),L("Milk, meat, leftovers: by official advice, they're now in the bin.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['FRIDGE: 4 hours','Milk: bin','Chicken: bin','Leftovers: bin','FREEZER (full): 48 h','FREEZER (half): 24 h','Ice cream: tonight']),camera=dict(size='wide',move='pan-right'),
  lines=[L("A full freezer holds out for about two days, if you stop opening it to check.",source=USDA)]))
S.append(dict(set='market',transition='tear',stamp='HOUR 8',vo=True,dark=0.45,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='c',crowd=dict(n=4,seed=4201,area=[-200,800,2100,1000],walk='both',speed=70))],
  lines=[L("By morning, the masts start going quiet, one by one."),L("No calls, no messages, no maps, no news. Most people now know only what their street knows.")]))
# Day 1
S.append(dict(set='street',transition='ink',stamp='DAY 1',vo=True,variant=ST(sky='day',sign='NO POWER, NO FUEL',atm='OFF'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='q',crowd=dict(n=6,seed=4301,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("Here's the first surprise: the petrol station has plenty of fuel, and can't sell you any."),L("Its pumps run on electricity. Without a generator, the fuel stays underground.",source='NPR (2017)')]))
S.append(dict(set='street',variant=ST(sky='day',sign='CLOSED',atm='OFF'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('raise',1.0,1.6)])],
  lines=[L("After Hurricane Irma in 2017, about forty percent of Florida's petrol stations stayed closed, many simply for lack of power.",card=dict(big='40%',small='of Florida stations closed'),source='GasBuddy via NPR (2017)')]))
S.append(dict(set='table',insert=dict(prop='atmScreen',text=['OUT OF SERVICE','no power']),camera=dict(size='wide',move='push'),
  lines=[L("Fans of episode one will know what comes next."),L("Card machines are down, cash machines are dark, and whatever is in your wallet is now all the money you have.")]))
S.append(dict(set='supermarket',transition='iris',vo=True,dark=0.4,variant=dict(shopSign='CASH ONLY'),camera=dict(size='medium',on='gristle',move='push'),actors=[G([A('nod',2.0,1.2)])],
  lines=[L("Mrs. Gristle opens anyway, by torchlight, cash only, with a notebook for the regulars."),L("Her freezer aisle is the problem. She has a day, maybe two, before it all goes.")]))
# Day 2: water
S.append(dict(set='hall',transition='tear',stamp='DAY 2',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',3.0,2.5)])],
  lines=[L("Now the slow one arrives. Water."),L("Treatment plants and pumping stations run on electricity. Many have generators, but they need fuel deliveries, and the pressure in the pipes still drops.")]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',2.0,2.0)],face='left')],
  lines=[L("When pressure falls, dirt can get into the pipes, so the town issues a boil-water notice."),L("Which is awkward advice, when the cooker is electric.")]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='q',crowd=dict(n=6,seed=4401,area=[-60,1000,1700,1040],queue=True,fidget=True))],
  lines=[L("The hospital is lit, because it has generators."),L("American hospitals have to plan to look after themselves for ninety-six hours without outside help.",card=dict(big='96 h',small='hospitals must plan for'),source='The Joint Commission'),L("On day four, that plan runs out.")]))
# Day 3
S.append(dict(set='market',transition='tear',stamp='DAY 3',vo=True,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='c',crowd=dict(n=6,seed=4501,area=[-200,760,2100,1000],walk='both',speed=90))],
  lines=[L("By day three, the town has quietly reorganised itself."),L("The man with a gas barbecue is everyone's best friend. So is anyone with a car battery and a phone charger.")]))
S.append(dict(set='street',transition='tear',reveal=True,panels=[
   dict(set='home',variant=dict(sky='day'),label='COOK',camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:4601',at=[760,985],age='old',actions=[A('point-right',1.0,2.0)]),dict(id='b',who='person:4602',at=[1000,985],face='left')]),
   dict(set='market',variant=dict(sky='day'),label='CHARGE',at=1.8,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:4603',at=[760,985]),dict(id='b',who='person:4604',at=[1000,985],face='left',age='young',actions=[A('shrug',2.6,1.6)])]),
   dict(set='busstop',variant=dict(sky='day'),label='WAIT',at=3.6,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:4605',at=[760,985],actions=[A('nod',4.6,1.0)]),dict(id='b',who='person:4606',at=[1000,985],face='left')])],
  camera=dict(size='wide',move='static'),
  lines=[L("Every street turns into three queues: one to cook, one to charge, and one just to wait for news.")]))
S.append(dict(set='home',dark=0.7,glow=[1450,700,500],variant=dict(sky='night',jarEmpty=True),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('nod',3.0,1.0)],face='left')],
  lines=[L("The nights are the hard part. In winter, a house without heating gets colder every single night."),L("In summer, it's the heat. Either way, the people most at risk are the old, and the ones who live alone.")]))
# Day 7
S.append(dict(set='street',transition='tear',stamp='DAY 7',dark=0.55,variant=ST(sign='CLOSED',atm='OFF'),camera=dict(size='wide',move='push'),
  actors=[M(),dict(id='c',crowd=dict(n=3,seed=4701,area=[-200,800,2100,1000],walk='both',speed=60))],
  lines=[L("Why would it take a whole week?"),L("Because a grid that goes completely dark can't just be switched back on.")]))
S.append(dict(set='hall',variant=dict(sky='day',hallSign='POWER STATION'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',3.0,2.5)])],
  lines=[L("Engineers have to do a 'black start': bring power stations up one at a time, and match each piece of the grid to the next.")]))
S.append(dict(set='desk',camera=dict(size='wide',move='push'),actors=[M((1680,1050),[A('nod',2.0,1.0)])],
  lines=[L("Texas's grid operator said that, after a full collapse, the system would be out for an indeterminate amount of time.",source='ERCOT CEO, Feb 2021 board meeting')]))
S.append(dict(set='street',transition='iris',stamp='DAY 8',variant=ST(sky='day',sign='OPEN',atm='CASH'),camera=dict(size='wide',move='push'),
  actors=[M(acts=[A('raise',2.0,1.6)]),dict(id='c',crowd=dict(n=5,seed=4801,area=[-200,800,2100,1000],walk='both',speed=120))],
  lines=[L("On day eight, the lights come back street by street, to cheering, and to a very bad smell from every freezer in town.")]))
# Already happened
S.append(dict(set='desk',transition='ink',camera=dict(size='wide',move='push'),
  map=dict(region='world',title='It has already happened',source='Natural Earth outlines',highlight=[dict(name='United States of America',label='Texas 2021',at=1.6,offset=[-200,-60]),dict(name='Spain',label='Spain & Portugal 2025',at=3.0,offset=[40,-140]),dict(name='Puerto Rico',label='Puerto Rico 2017',at=4.4,offset=[60,80])]),
  actors=[M((1680,1050),[A('point-left',2.0,3.0)])],
  lines=[L("Nobody has lost power everywhere at once. But smaller versions keep happening.")]))
S.append(dict(set='street',transition='tear',stamp='TEXAS, 2021',vo=True,dark=0.5,variant=ST(sky='night',sign='NO POWER',atm='OFF'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='c',crowd=dict(n=4,seed=4901,area=[-200,800,2100,1000],walk='both',speed=50))],
  lines=[L("In February 2021, a deep freeze knocked out about half of Texas's power generation.",source='ERCOT, via KUTV (2021): 48.6% of generation lost'),L("More than four million homes and businesses went dark, in sub-zero cold.",source='ABC News (2021)')]))
S.append(dict(set='hall',variant=dict(sky='night',hallSign='GRID CONTROL'),dark=0.35,camera=dict(size='medium',on='mortimer',move='push'),
  actors=[M((960,985),[A('raise',2.5,1.6)])],
  lines=[L("The grid operator later said it came four minutes and thirty-seven seconds from a collapse that could have lasted weeks.",card=dict(big='4:37',small='minutes from a full collapse'),source='ERCOT (2021), via Texas Public Radio'),L("It survived by cutting millions of customers off on purpose.")]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='wide',move='push'),
  headline=dict(paper='THE MORNING STANDARD',date='22 February 2021',text='BOIL YOUR WATER',sub='Millions still under notices after the freeze',source='Illustration · NPR reporting'),
  lines=[L("A week later, more than eight and a half million Texans were still being told to boil their water.",source='TCEQ via NPR (2021)'),L("The state later counted two hundred and forty-six deaths linked to the storm.",source='Texas DSHS (2021)')]))
S.append(dict(set='busstop',transition='tear',stamp='SPAIN, 2025',vo=True,variant=dict(sky='day',busSign='NO TRAINS'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='s1',who='person:5011',at=[1250,930],actions=[A('point-right',2.0,2.0)]),dict(id='s2',who='person:5012',at=[1480,905],face='left',age='old')],
  lines=[L("In April 2025, almost all of Spain and Portugal lost power at lunchtime, for about ten hours in most places.",source='REE; Wikipedia summary of REE/REN timeline'),L("Trains stopped, traffic lights died, and internet traffic in Portugal fell by ninety percent.",source='Cloudflare Radar, via Offshore Technology (2025)')]))
S.append(dict(set='street',transition='ink',stamp='PUERTO RICO, 2017',dark=0.55,variant=ST(sky='night',sign='NO POWER',atm='OFF'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M(acts=[A('shrug',2.5,2.0)])],
  lines=[L("And the longest one: after Hurricane Maria, it took about eleven months to restore power to everyone in Puerto Rico.",card=dict(big='11 mo.',small='to reconnect everyone'),source='U.S. GAO (2019)'),L("A week, it turns out, is not the worst case.")]))
# Fix
S.append(dict(set='hall',transition='tear',variant=dict(sky='day',hallSign='CITY HALL'),camera=dict(size='medium',on='mortimer',move='pan-right'),actors=[M((760,985),[A('point-right',3.0,2.5)])],
  lines=[L("So what actually helps?"),L("Grids built for the weather they'll really get. Texas's power plants failed because many weren't prepared for that kind of cold.")]))
S.append(dict(set='hall',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='wide',move='push'),vo=True,
  actors=[dict(id='w',who='person:5101',at=[1100,985],actions=[A('nod',2.5,1.0)])],
  lines=[L("Generators, with fuel, at the boring places: water pumps, phone masts, petrol stations."),L("Florida now requires stations on evacuation routes to be wired for a generator.",source='Florida law after 2004–05 hurricanes, via Simplemost')]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',4.0,2.0)],face='left')],
  lines=[L("And at home, the boring things win again."),L("Water. A torch. A battery radio. A power bank, charged. Some cash. And a neighbour you've met.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['Water: 3 days','Torch + batteries','Radio (battery)','Power bank: full','Cash: some','Tins, no cooking','Blankets','Check on Mrs. Gristle']),camera=dict(size='wide',move='pan-right'),
  lines=[L("Not a bunker. Just a drawer.")]))
S.append(dict(set='street',transition='iris',variant=ST(sky='night',sign='OPEN'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M(acts=[A('raise',3.0,1.6)]),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("We only notice electricity when it stops."),L("So, tonight, look around your home and count: how many things here would still work in the dark?")]))
S.append(dict(set='endcard',duration=15,transition='iris'))
plan=[
 dict(segment='Cold open, Hour 0',locations=['street dusk','street dark','street close','intro sting']),
 dict(segment='So what? (2003: 50M, ~2 days)',locations=['board: chart','street pan']),
 dict(segment='Hour 1: traffic lights, phone masts',locations=['busstop dark','insert: phone']),
 dict(segment='Hour 4–8: fridge, masts go quiet',locations=['home candle','street dark']),
 dict(segment='Day 1: fuel pumps, cash, shop',locations=['street NO FUEL queue','street close','insert: ATM','supermarket torchlight']),
 dict(segment='Day 2: water, hospital',locations=['hall WATER WORKS','home','hall HOSPITAL']),
 dict(segment='Day 3: neighbours, nights',locations=['market','panels: cook/charge/wait','home night']),
 dict(segment='Day 7–8: black start, restore',locations=['street dark','hall POWER STATION','street day']),
 dict(segment='Already happened: Texas 2021',locations=['board: map','street night','board: chart','hall + headline']),
 dict(segment='Already happened: Iberia 2025, Puerto Rico 2017',locations=['busstop','street night']),
 dict(segment='What helps, outro',locations=['hall','hall WATER WORKS','home','insert: list','street night','end screen 15 s']),
]
doc=dict(title='What If the Power Went Out for 7 Days?',voice='bm_george',speed=0.95,fps=24,size=[1920,1080],plan=plan,shots=S)
os.makedirs('episodes/ep04-power-out',exist_ok=True)
json.dump(doc,open('episodes/ep04-power-out/script.json','w'),indent=1,ensure_ascii=False)
w=sum(len(l['text'].split()) for s in S for l in s.get('lines',[]))
print(len(S),'shots',w,'words', round(w/140,1),'min')

import json, os
M=lambda at=(760,985),acts=None,**k: dict(id='mortimer',who='mortimer',at=list(at),**({'actions':acts} if acts else {}),**k)
G=lambda acts=None: dict(id='gristle',who='gristle',at=[1690,880],layer='behind',**({'actions':acts} if acts else {}))
A=lambda do,at,dur: dict(do=do,at=at,dur=dur)
L=lambda text,**k: dict(text=text,**k)
ST=lambda **k: {**dict(sky='day',sign='OPEN',atm='CASH'),**k}
EPA='U.S. EPA WaterSense'
S=[]
# Cold open
S.append(dict(set='home',stamp='HOUR 0',fadeIn=True,variant=dict(sky='dusk'),camera=dict(size='wide',move='push'),
  actors=[M((1350,980),[A('shrug',2.6,1.6)],face='left')],
  lines=[L("At seven o'clock on a Tuesday morning, you turn on the tap, and nothing comes out."),L("Not in your house. Not anywhere in town. For one week.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['TOILET TANK: 1 flush','Kettle: half full','Bath: empty','Bottled: 2 litres']),camera=dict(size='wide',move='push'),
  lines=[L("Right now, the most valuable water you own is sitting in the tank behind your toilet."),L("It's exactly one flush.",source='U.S. Energy Policy Act 1992: 1.6 gal per flush max')]))
S.append(dict(set='street',variant=ST(sky='dusk'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('raise',0.4,1.6)]),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("I'm Mortimer Penny, and this is a small catastrophe."),L("Let's watch it happen, hour by hour.")]))
S.append(dict(set='endcard',brand='intro',duration=3.4,transition='iris',tagline='everyday systems, breaking hour by hour'))
# So what
S.append(dict(set='hall',transition='tear',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='medium',on='mortimer',move='push'),
  actors=[M((960,985),[A('point-right',2.5,2.5)])],
  lines=[L("A typical American family uses more than three hundred gallons of water a day at home.",card=dict(big='300 gal',small='a day, per family'),source=EPA),L("Almost a third of what goes on indoors goes straight down the toilet.",source='U.S. EPA WaterSense: toilets nearly 30% of indoor use')]))
S.append(dict(set='busstop',transition='ink',vo=True,variant=dict(sky='day',busSign='BUS'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='w1',who='person:6111',at=[1250,930],actions=[A('shrug',2.0,1.8)]),dict(id='w2',who='person:6112',at=[1480,905],face='left',age='old')],
  lines=[L("We never see any of it arrive. It's just there, under pressure, every time we twist a handle."),L("So what happens when the pressure goes?")]))
# Hour 1
S.append(dict(set='street',transition='tear',stamp='HOUR 1',vo=True,variant=ST(sky='day'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='c',crowd=dict(n=4,seed=6201,area=[-200,800,2100,1000],walk='both',speed=80))],
  lines=[L("Nobody panics at first. People assume it's a burst pipe on their street, and go to work unwashed.")]))
S.append(dict(set='home',camera=dict(size='wide',move='pan-right'),variant=dict(sky='day'),actors=[M((1350,980),[A('point-left',1.5,2.0)],face='left')],
  lines=[L("There's still some water left in the pipes and the water tower, so houses at the bottom of the hill get a trickle."),L("The top floors of the tall buildings get nothing at all.")]))
S.append(dict(set='hall',variant=dict(sky='day',hallSign='APARTMENTS'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',1.5,2.5)])],
  lines=[L("Tall buildings use electric booster pumps to lift water to the upper floors.",source='Consulting-Specifying Engineer (2025)'),L("No pressure at the bottom, no water at the top.")]))
S.append(dict(set='table',insert=dict(prop='phone',text=['CITY ALERT','Water outage','Do not use','Updates to follow']),camera=dict(size='wide',move='push'),
  lines=[L("By nine o'clock, the city sends an alert. A pump station has failed, and nobody can say when it will be fixed.")]))
# Hour 3
S.append(dict(set='supermarket',transition='iris',stamp='HOUR 3',vo=True,variant=dict(shopSign='WATER: 2 PER PERSON'),camera=dict(size='medium',on='gristle',move='push'),actors=[G([A('nod',2.0,1.2)])],
  lines=[L("Mrs. Gristle's bottled water is gone before lunch."),L("She puts up a sign, two per person, about an hour too late.")]))
S.append(dict(set='market',transition='tear',stamp='HOUR 6',vo=True,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='c',crowd=dict(n=5,seed=6301,area=[-200,760,2100,1000],walk='both',speed=70))],
  lines=[L("By the afternoon, the cafés close. So do the schools."),L("It isn't about drinking. You can't run a kitchen, or a building full of children, without washing hands and flushing toilets.")]))
S.append(dict(set='busstop',transition='iris',stamp='HOUR 12',vo=True,dark=0.55,variant=dict(sky='night',busSign='BUS'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='w1',who='person:6211',at=[1250,930],actions=[A('point-right',1.5,2.0)]),dict(id='w2',who='person:6212',at=[1480,905],face='left')],
  lines=[L("By nightfall, the roads out of town are busy."),L("People drive to friends in the next town for a shower, and come back with every container they own, full.")]))
# Day 1
S.append(dict(set='home',transition='ink',stamp='DAY 1',variant=dict(sky='day'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('point-left',2.0,2.5)],face='left')],
  lines=[L("Day one, and that single flush has been used."),L("Every house learns the same trick: pour a bucket of water into the bowl, and it flushes. Then you need another bucket.")]))
S.append(dict(set='street',transition='tear',vo=True,variant=ST(sky='day',sign='WATER'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='q',crowd=dict(n=6,seed=6401,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("The city sets up water points in car parks. Trucks of bottles, and a long, polite queue."),L("Emergency advice says to store one gallon per person, per day, for at least three days.",card=dict(big='1 gal',small='per person, per day'),source='CDC; Ready.gov')]))
S.append(dict(set='street',camera=dict(size='close',on='mortimer',move='push'),variant=ST(sky='day',sign='WATER'),actors=[M(acts=[A('shrug',1.0,1.8)])],
  lines=[L("That's for drinking and washing. Not for flushing."),L("So, most people do the maths, and stop washing.")]))
# Day 2
S.append(dict(set='hall',transition='tear',stamp='DAY 2',variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',2.5,2.5)])],
  lines=[L("Day two, and the hospital has a problem you might not expect."),L("A single dialysis session uses roughly a hundred and twenty gallons of purified water.",card=dict(big='~120 gal',small='per dialysis session'),source='B. Braun, hemodialysis water consumption')]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='q',crowd=dict(n=5,seed=6501,area=[-60,1000,1700,1040],queue=True,fidget=True))],
  lines=[L("Tankers arrive at the back door. Planned operations are postponed. Patients who can travel are sent to the next town.")]))
S.append(dict(set='street',transition='iris',vo=True,variant=ST(sky='day',sign='FIRE'),camera=dict(size='wide',move='push'),
  actors=[dict(id='f',who='person:6601',at=[1100,985],actions=[A('nod',2.0,1.0)])],
  lines=[L("Then there's fire. Hydrants are fed by the same pipes."),L("Fire engines carry their own tank, but once it's empty, they have to drive somewhere else to refill.")]))
# Day 3
S.append(dict(set='laundromat',transition='tear',stamp='DAY 3',vo=True,variant=dict(sky='day',laundrySign='CLOSED: NO WATER'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='l',who='person:6701',at=[1250,960],actions=[A('shrug',2.0,1.8)])],
  lines=[L("By day three, the town smells different."),L("Bins fill with paper plates. Laundry piles up. Hand sanitiser becomes the most popular item in the shop.")]))
S.append(dict(set='street',transition='tear',reveal=True,panels=[
   dict(set='home',variant=dict(sky='day'),label='DRINK',camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6801',at=[760,985],age='old',actions=[A('point-right',1.0,2.0)]),dict(id='b',who='person:6802',at=[1000,985],face='left')]),
   dict(set='market',variant=dict(sky='day'),label='WASH',at=1.8,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6803',at=[760,985]),dict(id='b',who='person:6804',at=[1000,985],face='left',age='young',actions=[A('shrug',2.6,1.6)])]),
   dict(set='busstop',variant=dict(sky='day'),label='FLUSH',at=3.6,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6805',at=[760,985],actions=[A('nod',4.6,1.0)]),dict(id='b',who='person:6806',at=[1000,985],face='left')])],
  camera=dict(size='wide',move='static'),
  lines=[L("Every bottle now has a ranking: first drink, then wash, and only then, flush.")]))
S.append(dict(set='home',variant=dict(sky='night',jarEmpty=True),dark=0.5,glow=[1450,700,520],camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('nod',3.0,1.0)],face='left')],
  lines=[L("Nobody in town goes thirsty. The trucks see to that."),L("The danger is slower: dirty hands, dirty dishes, and the stomach bugs that spread when nobody can wash.")]))
S.append(dict(set='market',transition='tear',stamp='DAY 5',vo=True,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='c',crowd=dict(n=6,seed=6851,area=[-200,760,2100,1000],walk='both',speed=90))],
  lines=[L("By day five, the town has a routine."),L("Someone with a well becomes very popular. Rain barrels are suddenly interesting. And everyone knows exactly how many bottles are left under the sink.")]))
# Day 7
S.append(dict(set='hall',transition='tear',stamp='DAY 7',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',3.0,2.5)])],
  lines=[L("On day seven, the pump is fixed. And the taps still don't run clean."),L("Empty pipes can suck in dirt, so they have to be refilled slowly, flushed, and tested.")]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',2.0,2.0)],face='left')],
  lines=[L("So the water comes back brown, then cloudy, then clear, with a boil-water notice attached."),L("You can flush again. You just can't trust the glass yet.")]))
# Already happened
S.append(dict(set='desk',transition='ink',camera=dict(size='wide',move='push'),
  map=dict(region='world',title='It has already happened',source='Natural Earth outlines',highlight=[dict(name='United States of America',label='Jackson 2022 · Asheville 2024',at=1.6,offset=[-260,-60]),dict(name='South Africa',label='Cape Town 2018',at=3.4,offset=[60,60])]),
  actors=[M((1680,1050),[A('point-left',2.0,3.0)])],
  lines=[L("A whole week sounds extreme. Real cities have done worse.")]))
S.append(dict(set='street',transition='tear',stamp='JACKSON, 2022',vo=True,variant=ST(sky='day',sign='WATER'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='q',crowd=dict(n=6,seed=6901,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("In August 2022, flooding hit the main treatment plant in Jackson, Mississippi, whose pumps were already failing.",source='NPR (2022)'),L("More than a hundred and fifty thousand people lost safe drinking water.",card=dict(big='150,000',small='without safe water'),source='NPR (2022)')]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='wide',move='push'),
  headline=dict(paper='THE MORNING STANDARD',date='15 September 2022',text='BOIL NOTICE LIFTED',sub='After nearly seven weeks',source='Illustration · NPR reporting'),
  lines=[L("The boil-water notice lasted nearly seven weeks.",source='NPR; Mississippi Free Press (2022)')]))
S.append(dict(set='busstop',transition='tear',stamp='ASHEVILLE, 2024',vo=True,variant=dict(sky='day',busSign='NO WATER'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='s1',who='person:7011',at=[1250,930],actions=[A('point-right',2.0,2.0)]),dict(id='s2',who='person:7012',at=[1480,905],face='left',age='old')],
  lines=[L("In 2024, Hurricane Helene tore up the pipes that feed Asheville, North Carolina.",source='U.S. EPA (2024)'),L("The city-wide boil-water notice wasn't lifted until mid-November, almost eight weeks later.",card=dict(big='~8 weeks',small='to lift the notice'),source='U.S. EPA (2024)')]))
S.append(dict(set='street',transition='ink',stamp='CAPE TOWN, 2018',camera=dict(size='medium',on='mortimer',move='push'),variant=dict(sky='day',locale='us',sign='50 L',atm='OFF'),actors=[M(acts=[A('raise',2.5,1.6)])],
  lines=[L("And in 2018, Cape Town counted down to 'Day Zero', when the taps would be switched off for four million people.",source='City of Cape Town; Wikipedia: Cape Town water crisis'),L("Residents were limited to fifty litres a day each. It worked. Day Zero never came.",card=dict(big='50 L',small='per person, per day'),source='SAnews (2018); City of Cape Town')]))
# Fix
S.append(dict(set='hall',transition='tear',variant=dict(sky='day',hallSign='CITY HALL'),camera=dict(size='medium',on='mortimer',move='pan-right'),actors=[M((760,985),[A('point-right',3.0,2.5)])],
  lines=[L("So what actually helps?"),L("Mostly, boring maintenance. Spare pumps, backup power, and fixing old pipes before they break, not after.")]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',3.0,2.0)],face='left')],
  lines=[L("And at home, the boring things win again."),L("A few big bottles in a cupboard. Wipes. Bin bags. And knowing that a bucket can flush a toilet.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['Water: 1 gal x 3 days','x every person','Wipes, sanitiser','Bin bags','Paper plates','A bucket','Check on Mrs. Gristle']),camera=dict(size='wide',move='pan-right'),
  lines=[L("Not a bunker. Just a cupboard.")]))
S.append(dict(set='street',transition='iris',variant=ST(sky='dusk'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M(acts=[A('raise',3.0,1.6)]),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("We only notice water when it stops."),L("So, tonight, count how many times you turn on a tap without thinking about it.")]))
S.append(dict(set='endcard',duration=15,transition='iris'))
plan=[
 dict(segment='Cold open, Hour 0',locations=['home dusk','insert: ledger','street close','intro sting']),
 dict(segment='So what? (300 gal/day, toilets ~30%)',locations=['hall WATER WORKS','busstop']),
 dict(segment='Hour 1: pressure, high-rises, alert',locations=['street crowd','hall APARTMENTS','insert: phone']),
 dict(segment='Hour 3–6: bottled water, cafés, schools',locations=['supermarket','market']),
 dict(segment='Day 1: bucket flush, water points',locations=['home','street queue','street close']),
 dict(segment='Day 2: hospital, dialysis, fire',locations=['hall HOSPITAL','hall queue','hall FIRE STATION']),
 dict(segment='Day 3: hygiene, ranking, sickness',locations=['laundromat','panels: drink/wash/flush','home night']),
 dict(segment='Day 7: refill, flush, boil notice',locations=['hall WATER WORKS','home']),
 dict(segment='Already happened: Jackson 2022, Asheville 2024, Cape Town 2018',locations=['board: map','street queue','hall + headline','busstop','street close']),
 dict(segment='What helps, outro',locations=['hall','home','insert: list','street dusk','end screen 15 s']),
]
doc=dict(title='What If the Tap Water Stopped for 7 Days?',voice='bm_george',speed=0.95,fps=24,size=[1920,1080],plan=plan,shots=S,
 thumbnail=[dict(time=21.5,shift=380,title=['1 FLUSH','LEFT'],stamp='NO WATER',accent=1),dict(time=136.0,shift=380,title=['NO WATER','7 DAYS'],stamp='WHAT IF?',accent=1)])
os.makedirs('episodes/ep05-water-off',exist_ok=True)
json.dump(doc,open('episodes/ep05-water-off/script.json','w'),indent=1,ensure_ascii=False)
w=sum(len(l['text'].split()) for s in S for l in s.get('lines',[]))
print(len(S),'shots',w,'words', round(w/140,1),'min')

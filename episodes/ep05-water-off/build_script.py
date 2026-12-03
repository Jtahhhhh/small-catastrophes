import json, os
M=lambda at=(760,985),acts=None,**k: dict(id='mortimer',who='mortimer',at=list(at),**({'actions':acts} if acts else {}),**k)
G=lambda acts=None: dict(id='gristle',who='gristle',at=[1690,880],layer='behind',**({'actions':acts} if acts else {}))
A=lambda do,at,dur: dict(do=do,at=at,dur=dur)
L=lambda text,**k: dict(text=text,**k)
ST=lambda **k: {**dict(sky='day',sign='OPEN',atm='CASH'),**k}
EPA='U.S. EPA WaterSense'
S=[]
X=lambda at=(960,600): list(at)
# Cold open (worst picture first; sting + intro after 0:15)
S.append(dict(set='home',stamp='HOUR 0',fadeIn=True,variant=dict(sky='dusk'),camera=dict(size='close',on='mortimer',move='push'),actors=[M((1350,980),[A('shrug',2.6,1.6)],face='left')],
  lines=[L("At seven o'clock on a Tuesday morning, you turn on the tap, and nothing comes out.")]))
S.append(dict(set='street',vo=True,variant=ST(sky='dusk'),camera=dict(size='wide',move='pan-left'),actors=[dict(id='c',crowd=dict(n=4,seed=6101,area=[-200,800,2100,1000],walk='both',speed=60))],
  lines=[L("Not in your house. Not anywhere in town. For one week.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['TOILET TANK: 1 flush','Kettle: half full','Bath: empty','Bottled: 2 litres']),camera=dict(size='wide',move='push'),
  lines=[L("Right now, the most valuable water you own is sitting in the tank behind your toilet.")]))
S.append(dict(set='home',variant=dict(sky='dusk'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('raise',0.3,1.4)],face='left')],
  lines=[L("It's exactly one flush.",source='U.S. Energy Policy Act 1992: 1.6 gal per flush max')]))
S.append(dict(set='endcard',brand='intro',duration=3.4,transition='iris',tagline='everyday systems, breaking hour by hour'))
S.append(dict(set='street',variant=ST(sky='dusk'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('raise',0.4,1.6)]),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("I'm Mortimer Penny, and this is a small catastrophe."),L("Let's watch it happen, hour by hour.")]))
# So what
S.append(dict(set='hall',transition='tear',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',2.5,2.5)])],
  lines=[L("A typical American family uses more than three hundred gallons of water a day at home.",card=dict(big='300 gal',small='a day, per family'),source=EPA)]))
S.append(dict(set='home',variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),actors=[M((1350,980),[A('point-left',1.0,2.0)],face='left')],
  lines=[L("Almost a third of what goes on indoors goes straight down the toilet.",source='U.S. EPA WaterSense: toilets nearly 30% of indoor use')]))
S.append(dict(set='busstop',transition='ink',vo=True,variant=dict(sky='day',busSign='BUS'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='w1',who='person:6111',at=[1250,930],actions=[A('shrug',2.0,1.8)]),dict(id='w2',who='person:6112',at=[1480,905],face='left',age='old')],
  lines=[L("We never see any of it arrive. It's just there, under pressure, every time we twist a handle.")]))
S.append(dict(set='busstop',vo=True,variant=dict(sky='day',busSign='BUS'),camera=dict(size='close',on='w1',move='push'),
  actors=[dict(id='w1',who='person:6111',at=[1250,930]),dict(id='w2',who='person:6112',at=[1480,905],face='left',age='old')],
  lines=[L("So what happens when the pressure goes?")]))
# Hour 1
S.append(dict(set='street',transition='tear',stamp='HOUR 1',vo=True,variant=ST(sky='day'),camera=dict(size='wide',move='pan-left'),actors=[dict(id='c',crowd=dict(n=4,seed=6201,area=[-200,800,2100,1000],walk='both',speed=80))],
  lines=[L("Nobody panics at first. People assume it's a burst pipe on their street, and go to work unwashed.")]))
S.append(dict(set='home',camera=dict(size='wide',move='pan-right'),variant=dict(sky='day'),actors=[M((1350,980),[A('point-left',1.5,2.0)],face='left')],
  lines=[L("There's still some water in the pipes, so houses at the bottom of the hill get a trickle.")]))
S.append(dict(set='street',vo=True,variant=ST(sky='day'),camera=dict(size='wide',move='push'),actors=[dict(id='c',crowd=dict(n=3,seed=6211,area=[200,940,1700,1000],walk='both',speed=50))],
  lines=[L("The top floors of the tall buildings get nothing at all.")]))
S.append(dict(set='hall',variant=dict(sky='day',hallSign='APARTMENTS'),camera=dict(size='close',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',1.5,2.5)])],
  lines=[L("Tall buildings use electric booster pumps to lift water to the upper floors.",source='Consulting-Specifying Engineer (2025)')]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='APARTMENTS'),camera=dict(size='wide',move='pan-left'),
  lines=[L("No pressure at the bottom, no water at the top.")]))
S.append(dict(set='table',insert=dict(prop='phone',text=['CITY ALERT','Water outage','Do not use','Updates to follow']),camera=dict(size='wide',move='push'),
  lines=[L("By nine o'clock, the city sends an alert. A pump station has failed, and nobody can say when it will be fixed.")]))
# Hour 3-12
S.append(dict(set='supermarket',transition='iris',stamp='HOUR 3',vo=True,variant=dict(shopSign='2 PER PERSON'),camera=dict(size='medium',on='gristle',move='push'),actors=[G([A('nod',2.0,1.2)])],
  lines=[L("Mrs. Gristle's bottled water is gone before lunch.")]))
S.append(dict(set='supermarket',vo=True,variant=dict(shopSign='2 PER PERSON'),camera=dict(size='wide',move='pan-right'),actors=[G([A('shrug',1.0,1.6)])],
  lines=[L("She puts up a sign, two per person, about an hour too late.")]))
S.append(dict(set='market',transition='tear',stamp='HOUR 6',vo=True,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),actors=[dict(id='c',crowd=dict(n=5,seed=6301,area=[-200,760,2100,1000],walk='both',speed=70))],
  lines=[L("By the afternoon, the cafés close. So do the schools.")]))
S.append(dict(set='market',vo=True,variant=dict(sky='day'),camera=dict(size='medium',on=X(),move='push'),actors=[dict(id='c',crowd=dict(n=5,seed=6302,area=[-200,760,2100,1000],walk='both',speed=70))],
  lines=[L("It isn't about drinking. You can't run a kitchen, or a building full of children, without washing hands and flushing toilets.")]))
S.append(dict(set='busstop',transition='iris',stamp='HOUR 12',vo=True,dark=0.55,variant=dict(sky='night',busSign='BUS'),camera=dict(size='wide',move='pan-left'),
  actors=[dict(id='w1',who='person:6211',at=[1250,930],actions=[A('point-right',1.5,2.0)]),dict(id='w2',who='person:6212',at=[1480,905],face='left')],
  lines=[L("By nightfall, the roads out of town are busy.")]))
S.append(dict(set='busstop',vo=True,dark=0.55,variant=dict(sky='night',busSign='BUS'),camera=dict(size='medium',on='w2',move='push'),
  actors=[dict(id='w1',who='person:6211',at=[1250,930]),dict(id='w2',who='person:6212',at=[1480,905],face='left',actions=[A('nod',2.0,1.0)])],
  lines=[L("People drive to friends in the next town for a shower, and come back with every container they own, full.")]))
# Day 1
S.append(dict(set='home',transition='ink',stamp='DAY 1',variant=dict(sky='day'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('point-left',1.0,2.0)],face='left')],
  lines=[L("Day one, and that single flush has been used.")]))
S.append(dict(set='home',variant=dict(sky='day'),camera=dict(size='wide',move='pan-left'),actors=[M((1350,980),[A('shrug',2.0,1.6)],face='left')],
  lines=[L("Every house learns the same trick: pour a bucket of water into the bowl, and it flushes.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['Bucket 1: flush','Bucket 2: flush','Bucket 3: flush','Bucket 4: ...']),camera=dict(size='wide',move='pan-right'),
  lines=[L("Then you need another bucket.")]))
S.append(dict(set='street',transition='tear',vo=True,variant=ST(sky='day',sign='WATER'),camera=dict(size='wide',move='pan-left'),actors=[dict(id='q',crowd=dict(n=6,seed=6401,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("The city sets up water points in car parks. Trucks of bottles, and a long, polite queue.")]))
S.append(dict(set='street',variant=ST(sky='day',sign='WATER'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('raise',1.0,1.6)])],
  lines=[L("Emergency advice says to store one gallon per person, per day, for at least three days.",card=dict(big='1 gal',small='per person, per day'),source='CDC; Ready.gov')]))
S.append(dict(set='home',variant=dict(sky='day'),camera=dict(size='close',on='mortimer',move='push'),actors=[M((1350,980),[A('shrug',1.0,1.8)],face='left')],
  lines=[L("That's for drinking and washing. Not for flushing."),L("So, most people do the maths, and stop washing.")]))
# Day 2
S.append(dict(set='hall',transition='tear',stamp='DAY 2',variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',2.5,2.5)])],
  lines=[L("Day two, and the hospital has a problem you might not expect.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['DIALYSIS','1 session: ~120 gal','purified water','x every patient']),camera=dict(size='wide',move='push'),
  lines=[L("A single dialysis session uses roughly a hundred and twenty gallons of purified water.",card=dict(big='~120 gal',small='per dialysis session'),source='B. Braun, hemodialysis water consumption')]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='wide',move='pan-right'),actors=[dict(id='q',crowd=dict(n=5,seed=6501,area=[-60,1000,1700,1040],queue=True,fidget=True))],
  lines=[L("Tankers arrive at the back door. Planned operations are postponed.")]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='COUNTY HOSPITAL'),camera=dict(size='medium',on=X((900,700)),move='push'),actors=[dict(id='q',crowd=dict(n=5,seed=6502,area=[-60,1000,1700,1040],queue=True,fidget=True))],
  lines=[L("Patients who can travel are sent to the next town.")]))
S.append(dict(set='street',transition='iris',vo=True,variant=ST(sky='day',sign='FIRE'),camera=dict(size='wide',move='push'),actors=[dict(id='f',who='person:6601',at=[1100,985],actions=[A('nod',2.0,1.0)])],
  lines=[L("Then there's fire. Hydrants are fed by the same pipes.")]))
S.append(dict(set='street',vo=True,variant=ST(sky='day',sign='FIRE'),camera=dict(size='close',on='f',move='push'),actors=[dict(id='f',who='person:6601',at=[1100,985],actions=[A('shrug',1.5,1.6)])],
  lines=[L("Fire engines carry their own tank, but once it's empty, they have to drive somewhere else to refill.")]))
# Day 3
S.append(dict(set='laundromat',transition='tear',stamp='DAY 3',vo=True,variant=dict(sky='day',laundrySign='CLOSED: NO WATER'),camera=dict(size='wide',move='pan-left'),actors=[dict(id='l',who='person:6701',at=[1250,960])],
  lines=[L("By day three, the town smells different.")]))
S.append(dict(set='laundromat',vo=True,variant=dict(sky='day',laundrySign='CLOSED: NO WATER'),camera=dict(size='medium',on='l',move='push'),actors=[dict(id='l',who='person:6701',at=[1250,960],actions=[A('shrug',2.0,1.8)])],
  lines=[L("Bins fill with paper plates. Laundry piles up. Hand sanitiser becomes the most popular item in the shop.")]))
S.append(dict(set='street',transition='tear',reveal=True,panels=[
   dict(set='home',variant=dict(sky='day'),label='DRINK',camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6801',at=[760,985],age='old',actions=[A('point-right',1.0,2.0)]),dict(id='b',who='person:6802',at=[1000,985],face='left')]),
   dict(set='market',variant=dict(sky='day'),label='WASH',at=1.8,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6803',at=[760,985]),dict(id='b',who='person:6804',at=[1000,985],face='left',age='young',actions=[A('shrug',2.6,1.6)])]),
   dict(set='busstop',variant=dict(sky='day'),label='FLUSH',at=3.6,camera=dict(size='medium',on=[880,540],move='static'),actors=[dict(id='a',who='person:6805',at=[760,985],actions=[A('nod',4.6,1.0)]),dict(id='b',who='person:6806',at=[1000,985],face='left')])],
  camera=dict(size='wide',move='static'),
  lines=[L("Every bottle now has a ranking: first drink, then wash, and only then, flush.")]))
S.append(dict(set='home',variant=dict(sky='night',jarEmpty=True),dark=0.5,glow=[1450,700,520],camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('nod',2.0,1.0)],face='left')],
  lines=[L("Nobody in town goes thirsty. The trucks see to that.")]))
S.append(dict(set='home',variant=dict(sky='night',jarEmpty=True),dark=0.5,glow=[1450,700,520],camera=dict(size='close',on='mortimer',move='push'),actors=[M((1350,980),face='left')],
  lines=[L("The danger is slower: dirty hands, dirty dishes, and the stomach bugs that spread when nobody can wash.")]))
# Day 5
S.append(dict(set='market',transition='tear',stamp='DAY 5',vo=True,variant=dict(sky='day'),camera=dict(size='wide',move='pan-right'),actors=[dict(id='c',crowd=dict(n=6,seed=6851,area=[-200,760,2100,1000],walk='both',speed=90))],
  lines=[L("By day five, the town has a routine.")]))
S.append(dict(set='market',vo=True,variant=dict(sky='day'),camera=dict(size='medium',on=X(),move='pan-left'),actors=[dict(id='c',crowd=dict(n=6,seed=6852,area=[-200,760,2100,1000],walk='both',speed=90))],
  lines=[L("Someone with a well becomes very popular. Rain barrels are suddenly interesting.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['UNDER THE SINK','Bottles: 4','People: 3','Days left: ?']),camera=dict(size='wide',move='push'),
  lines=[L("And everyone knows exactly how many bottles are left under the sink.")]))
# Day 7
S.append(dict(set='hall',transition='tear',stamp='DAY 7',variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((960,985),[A('point-right',2.0,2.5)])],
  lines=[L("On day seven, the pump is fixed. And the taps still don't run clean.")]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='wide',move='pan-right'),actors=[dict(id='w',who='person:6901',at=[1100,985],actions=[A('nod',2.5,1.0)])],
  lines=[L("Empty pipes can suck in dirt, so they have to be refilled slowly, flushed, and tested.")]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',2.0,2.0)],face='left')],
  lines=[L("So the water comes back brown, then cloudy, then clear, with a boil-water notice attached.")]))
S.append(dict(set='home',variant=dict(sky='day'),camera=dict(size='close',on='mortimer',move='push'),actors=[M((1350,980),face='left')],
  lines=[L("You can flush again. You just can't trust the glass yet.")]))
# Already happened
S.append(dict(set='desk',transition='ink',camera=dict(size='wide',move='push'),
  map=dict(region='world',title='It has already happened',source='Natural Earth outlines',highlight=[dict(name='United States of America',label='Jackson 2022 · Asheville 2024',at=1.0,offset=[-260,-60]),dict(name='South Africa',label='Cape Town 2018',at=2.4,offset=[60,60])]),
  actors=[M((1680,1050),[A('point-left',1.0,2.5)])],
  lines=[L("A whole week sounds extreme. Real cities have done worse.")]))
S.append(dict(set='street',transition='tear',stamp='JACKSON, 2022',vo=True,variant=ST(sky='day',sign='WATER'),camera=dict(size='wide',move='pan-left'),actors=[dict(id='q',crowd=dict(n=6,seed=6911,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("In August 2022, flooding hit the main treatment plant in Jackson, Mississippi, whose pumps were already failing.",source='NPR (2022)')]))
S.append(dict(set='street',vo=True,variant=ST(sky='day',sign='WATER'),camera=dict(size='medium',on=X((850,750)),move='push'),actors=[dict(id='q',crowd=dict(n=6,seed=6912,area=[200,920,1500,1000],queue=True,fidget=True))],
  lines=[L("More than a hundred and fifty thousand people lost safe drinking water.",card=dict(big='150,000',small='without safe water'),source='NPR (2022)')]))
S.append(dict(set='hall',vo=True,variant=dict(sky='day',hallSign='WATER WORKS'),camera=dict(size='wide',move='push'),
  headline=dict(paper='THE MORNING STANDARD',date='15 September 2022',text='BOIL NOTICE LIFTED',sub='After nearly seven weeks',source='Illustration · NPR reporting'),
  lines=[L("The boil-water notice lasted nearly seven weeks.",source='NPR; Mississippi Free Press (2022)')]))
S.append(dict(set='busstop',transition='tear',stamp='ASHEVILLE, 2024',vo=True,variant=dict(sky='day',busSign='NO WATER'),camera=dict(size='wide',move='pan-right'),
  actors=[dict(id='s1',who='person:7011',at=[1250,930],actions=[A('point-right',2.0,2.0)]),dict(id='s2',who='person:7012',at=[1480,905],face='left',age='old')],
  lines=[L("In 2024, Hurricane Helene tore up the pipes that feed Asheville, North Carolina.",source='U.S. EPA (2024)')]))
S.append(dict(set='busstop',vo=True,variant=dict(sky='day',busSign='NO WATER'),camera=dict(size='medium',on='s2',move='push'),
  actors=[dict(id='s1',who='person:7011',at=[1250,930]),dict(id='s2',who='person:7012',at=[1480,905],face='left',age='old',actions=[A('nod',2.0,1.0)])],
  lines=[L("The city-wide boil-water notice wasn't lifted until mid-November, almost eight weeks later.",card=dict(big='~8 weeks',small='to lift the notice'),source='U.S. EPA (2024)')]))
S.append(dict(set='street',transition='ink',stamp='CAPE TOWN, 2018',variant=ST(sky='day',sign='50 L',atm='OFF'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M(acts=[A('raise',2.5,1.6)])],
  lines=[L("And in 2018, Cape Town counted down to 'Day Zero', when the taps would be switched off for four million people.",source='City of Cape Town; Wikipedia: Cape Town water crisis')]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['CAPE TOWN, 2018','50 litres','per person, per day','Day Zero: April?']),camera=dict(size='wide',move='pan-right'),
  lines=[L("Residents were limited to fifty litres a day each.",card=dict(big='50 L',small='per person, per day'),source='SAnews (2018)')]))
S.append(dict(set='street',variant=ST(sky='day',sign='50 L',atm='OFF'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(acts=[A('nod',0.8,1.0)])],
  lines=[L("It worked. Day Zero never came.",source='Wikipedia: Cape Town water crisis')]))
# Fix
S.append(dict(set='hall',transition='tear',variant=dict(sky='day',hallSign='CITY HALL'),camera=dict(size='close',on='mortimer',move='push'),actors=[M((760,985),[A('raise',0.5,1.4)])],
  lines=[L("So what actually helps?")]))
S.append(dict(set='hall',variant=dict(sky='day',hallSign='CITY HALL'),camera=dict(size='wide',move='pan-right'),actors=[M((760,985),[A('point-right',2.0,2.5)])],
  lines=[L("Mostly, boring maintenance. Spare pumps, backup power, and fixing old pipes before they break, not after.")]))
S.append(dict(set='home',transition='iris',variant=dict(sky='day'),camera=dict(size='wide',move='push'),actors=[M((1350,980),[A('shrug',1.0,1.6)],face='left')],
  lines=[L("And at home, the boring things win again.")]))
S.append(dict(set='home',variant=dict(sky='day'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M((1350,980),[A('point-left',1.5,2.0)],face='left')],
  lines=[L("A few big bottles in a cupboard. Wipes. Bin bags. And knowing that a bucket can flush a toilet.")]))
S.append(dict(set='table',insert=dict(prop='ledger',text=['Water: 1 gal x 3 days','x every person','Wipes, sanitiser','Bin bags','Paper plates','A bucket','Check on Mrs. Gristle']),camera=dict(size='wide',move='pan-right'),
  lines=[L("Not a bunker. Just a cupboard.")]))
S.append(dict(set='street',transition='iris',variant=ST(sky='dusk'),camera=dict(size='medium',on='mortimer',move='push'),actors=[M(acts=[A('raise',1.0,1.6)]),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("We only notice water when it stops.")]))
S.append(dict(set='street',variant=ST(sky='dusk'),camera=dict(size='close',on='mortimer',move='push'),actors=[M(),dict(id='tally',who='tally',at=[1560,300],scale=0.95,perch=True)],
  lines=[L("So, tonight, count how many times you turn on a tap without thinking about it.")]))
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
for s in S: s['variant']={**s.get('variant',{}),'noBills':True}   # no loose banknotes in a water episode
doc=dict(title='What If the Tap Water Stopped? Jackson Lived It in 2022',voice='bm_george',speed=0.95,fps=24,size=[1920,1080],plan=plan,shots=S,
 thumbnail=[dict(time=141.0,title=['1 FLUSH','LEFT'],accent=1,shift=0,size=210,ty=330,face={})])
os.makedirs('episodes/ep05-water-off',exist_ok=True)
json.dump(doc,open('episodes/ep05-water-off/script.json','w'),indent=1,ensure_ascii=False)
w=sum(len(l['text'].split()) for s in S for l in s.get('lines',[]))
print(len(S),'shots',w,'words', round(w/140,1),'min')

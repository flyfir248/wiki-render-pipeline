import json
BG=dict(kind='BG',depth=0.3,pos=[-120,-240],size=[1320,2400],colors=18)
def bg(prompt,objects,**k): d=dict(BG,name='bg',prompt=prompt+', background plate, no people, vertical composition',objects=objects); d.update(k); return d
def mid(name,prompt,objects,pos,size,depth=0.65,**k): d=dict(name=name,kind='MID',depth=depth,pos=pos,size=size,prompt=prompt,key=True,objects=objects); d.update(k); return d
def fg(name,prompt,objects,pos,size=[1300,900],depth=1.35,**k): d=dict(name=name,kind='FG',depth=depth,pos=pos,size=size,prompt=prompt,key=True,objects=objects,blur=3); d.update(k); return d
def hero(name,char,prompt,poses,pos,size=[700,1050],depth=0.85,**k): d=dict(name=name,kind='HERO',depth=depth,pos=pos,size=size,prompt=prompt,char=char,key=True,poses=poses,objects=[prompt.split(',')[0]]); d.update(k); return d
DESERT='red ochre gibber desert of Coober Pedy, pale mullock heaps, big blue outback sky, warm afternoon light'
S=dict(project='proj-coober-pedy-v2', voice='am_michael', speed=1.15, drone_hz=55,
 hook=['HALF THIS TOWN','LIVES UNDERGROUND'], dramatized=['s04','s05','s06','s07'],
 characters={
  'resident':dict(seed=21,desc='a weathered Australian opal miner in his fifties, grey stubble, faded wide-brim sun hat, faded blue work shirt with rolled sleeves, khaki shorts, dusty leather boots, stocky build'),
  'boy':dict(seed=1915,desc='a 14-year-old Australian boy in 1915, slim, wide-brim brown felt hat, collarless cream cotton shirt with braces, brown wool trousers, scuffed boots, sunburnt face')},
 lines=[
  dict(say="There's a town in the Australian desert where about half the people live underground."),
  dict(say="This is Coober Pedy, eight hundred and forty-six kilometres north of Adelaide.", show="This is Coober Pedy, 846 km north of Adelaide."),
  dict(say="In 1915, a teenage boy was searching this ground.", show="In 1915, a teenage boy was searching this ground."),
  dict(say="He found opal.", gap=1.6),
  dict(say="Today, the town supplies most of the world's gem-quality opal."),
  dict(say="But summers are brutal. It can hit forty-five degrees in the shade.", show="But summers are brutal. It can hit 45 degrees in the shade."),
  dict(say="So people dug their homes into the hills."),
  dict(say="Down here, it stays around twenty-four degrees, all year round.", show="Down here, it stays around 24 degrees, all year round."),
  dict(say="They even carved churches underground."),
  dict(say="The golf course has no grass, so people play at night, with glowing balls."),
  dict(say="And the name? It's thought to come from the Kokatha words kupa piti.", show="And the name? It's thought to come from the Kokatha words kupa piti."),
  dict(say="A white man's hole in the ground."),
 ],
 emphasis=[], shots=[
  dict(id='s01',line=0,share=1.3,size='wide',purpose='premise: a front door in a hill',camera=[[0,540,1000,1.12],[1.0,540,940,1.04]],
   layers=[bg('a sandstone hillside in the '+DESERT+', a rendered white arched doorway and two small windows cut into the hill, ventilation shafts poking out of the hilltop, solar panel, satellite dish',
              ['sandstone hillside home','arched front door','windows cut in rock','ventilation shafts','outback sky']),
           mid('yard','an outback yard cluster: dusty white ute, corrugated rainwater tank, red letterbox, saltbush, wheelbarrow, clothesline',['ute','rainwater tank','letterbox','saltbush','wheelbarrow','clothesline','gibber stones','tyre tracks'],[-60,1080],[1200,800]),
           hero('miner','resident','walking toward a door, three-quarter back view',['walk_a','walk_b','step_down'],[260,620],schedule=[[0,0],[0.45,1],[0.9,0],[1.35,1],[1.8,2]],path=[[0,140,640],[3.0,330,610]]),
           fg('fg','a weathered red sandstone boulder with a dry saltbush and a rusty steel star picket post beside it',['sandstone boulder','saltbush','steel post'],[-160,1260])],
   atmo=[dict(kind='haze',y=900,height=300,color='#F6E2C2',opacity=0.22),dict(kind='dust',count=40,box=[0,900,1080,1900],color='#F2C894',opacity=0.4),dict(kind='birds',count=3,y=360)]),
  dict(id='s02',line=0,share=1,size='wide',purpose='prove underground: crane down through the hill',camera=[[0,540,700,1.0],[1.0,540,1500,1.0]],
   layers=[dict(BG,name='bg',size=[1320,3000],pos=[-120,-200],depth=1.0,prompt='a cutaway diagram cross-section of the ground, like an ant farm: a flat red desert surface with a small doorway and a ventilation shaft at the top, below it a layer of pale sandstone rock with carved underground rooms with a doorway on top, below it underground carved rooms with a living room, kitchen and bedroom lit by warm lamps, tunnels connecting them, vertical composition, no people',
                   objects=['desert surface','cutaway sandstone layers','carved living room','kitchen','bedroom','connecting tunnel']),
           fg('roots','roots and rock strata edge, cross-section texture',['rock strata edge','roots'],[-140,1400],depth=1.3)],
   atmo=[dict(kind='dust',count=60,box=[0,0,1080,1920],color='#FFE8C0',opacity=0.35),dict(kind='haze',y=300,height=300,color='#F6E2C2',opacity=0.15)]),
  dict(id='s03',line=1,size='wide',purpose='place and scale from above',camera=[[0,540,820,1.0],[1.0,540,1000,1.07]],
   layers=[bg('high aerial view of Coober Pedy opal fields, thousands of pale cone-shaped mullock heaps to the horizon, a straight highway, small town in the distance, red desert',
              ['mullock heaps to the horizon','Stuart Highway','distant town','red desert','big sky']),
           mid('truck','an old battered 1970s outback truck carrying a large rusty cylindrical vacuum tank with a tall exhaust pipe, faded yellow paint, dusty, side view',['opal blower truck'],[220,860],[600,420],depth=0.7,path=[[0,180,860],[5,330,850]]),
           fg('sign','a large dry saltbush and a few red gibber stones, foreground cut-out',['saltbush','gibber stones'],[380,1250],size=[700,600])],
   atmo=[dict(kind='haze',y=1000,height=260,color='#F6E2C2',opacity=0.3),dict(kind='dust',count=40,box=[0,900,1080,1900],color='#F2C894',opacity=0.35)]),
  dict(id='s04',line=2,size='wide',purpose='1915: establish the boy, screen direction L to R',grade={'contrast':1.05,'lift':0.01},camera=[[0,520,960,1.0],[1.0,580,960,1.03]],
   layers=[bg('an empty red gibber plain in 1915 outback South Australia, low golden sun, a lone mulga tree, faint ridge, no mine heaps, sepia-warm',['gibber plain','low sun','lone mulga tree','distant ridge']),
           hero('boy','boy','walking across the plain, side view facing right, looking down at the ground',['walk_a','walk_b'],[0,560],fps=4,path=[[0,-60,560],[3.0,260,560]]),
           fg('fg','foreground gibber stones and a dry saltbush',['gibber stones','dry saltbush'],[-140,1350])],
   atmo=[dict(kind='dust',count=40,box=[0,900,1080,1900],color='#FFD8A0',opacity=0.4),dict(kind='haze',y=1000,height=300,color='#F8C890',opacity=0.2)]),
  dict(id='s05',line=2,size='medium',purpose='notice: he kneels and brushes the dirt',camera=[[0,540,980,1.05],[1.0,560,1040,1.12]],
   layers=[bg('close ground-level view of a red gibber plain in 1915 at golden hour, cracked earth, sandstone outcrop',['red earth','sandstone outcrop','golden sky']),
           hero('boy','boy','crouching low on the bare ground, brushing dirt with one hand, three-quarter view, no stool, no furniture',['kneel_lift_look','kneel_reach'],[180,700],size=[800,1200],schedule=[[0,0],[0.9,1]]),
           fg('fg','a canvas water bag and a pick lying on red ground',['canvas water bag','pick'],[-100,1300])],
   atmo=[dict(kind='dust',count=50,box=[200,1000,1000,1700],color='#FFD8A0',opacity=0.5)]),
  dict(id='s06',line=3,share=0.9,size='close',purpose='reveal: the opal fire in his fingers',camera=[[0,540,960,1.0],[1.0,540,960,1.12]],
   layers=[dict(BG,name='bg',depth=0.9,pos=[-120,-240],prompt='extreme close-up of a boy\'s dusty fingers holding a rough opal, flashes of blue green and red colour fire inside the stone, red earth behind, warm light',
                   objects=['dusty fingers','rough opal','colour fire','red earth'])],
   atmo=[dict(kind='dust',count=40,box=[200,500,900,1400],color='#B8F0FF',opacity=0.5)]),
  dict(id='s07',line=3,share=1,size='close',purpose='emotion: his face lit by the stone',camera=[[0,540,900,1.04],[1.0,540,900,1.1]],
   layers=[bg('blurred red desert and golden sky at dusk',['dusk sky','blurred desert'],pos=[-120,-240]),
           hero('face','boy','extreme close-up portrait of his face filling the frame, head and shoulders only, eyes wide and mouth open in amazement, face lit from below by cool blue-green light',[None],[0,360],size=[1080,1620],depth=0.9,ref_weight=0.45)],
   atmo=[dict(kind='dust',count=30,box=[200,900,900,1500],color='#B8F0FF',opacity=0.45)]),
  dict(id='s08',line=4,size='wide',purpose='then and now: same plain, now full of mine heaps',camera=[[0,520,960,1.0],[1.0,560,960,1.04]],
   layers=[bg('the same red gibber plain today, covered with hundreds of small pale cone-shaped dirt heaps like a field of anthills, a modern ute and a blower truck, Coober Pedy in the distance, golden light',
              ['mullock heaps','mine shafts','modern ute','blower truck','Coober Pedy skyline']),
           fg('fg','foreground gibber stones and a dry saltbush',['gibber stones','dry saltbush'],[-140,1350])],
   atmo=[dict(kind='dust',count=40,box=[0,900,1080,1900],color='#FFD8A0',opacity=0.35),dict(kind='haze',y=1000,height=300,color='#F8C890',opacity=0.2)]),
  dict(id='s09',line=5,size='medium',purpose='heat',grade={'contrast':1.02,'lift':0.03},camera=[[0,540,960,1.0],[1.0,540,960,1.08]],
   layers=[bg('a sun-bleached main street of an outback opal town at noon, white-hot sky, corrugated iron shops with verandahs, a dog sleeping in the shade, heat shimmer, empty road',
              ['white-hot sky','corrugated iron shops','verandahs','sleeping dog','empty main street']),
           mid('therm','a large old outdoor thermometer on a wooden post, red mercury near the top',['shade thermometer'],[380,420],[360,1000],depth=0.8),
           fg('fg','a verandah post and a dry saltbush in harsh sunlight',['verandah post','saltbush'],[-140,1250])],
   atmo=[dict(kind='haze',y=1050,height=420,color='#FFF0D0',opacity=0.35),dict(kind='dust',count=40,box=[0,900,1080,1900],color='#FFE8C0',opacity=0.35)]),
  dict(id='s10',line=6,size='medium',purpose='heat to cool: push through a dugout doorway',camera=[[0,540,980,1.0],[1.0,540,900,1.35]],
   layers=[bg('a dugout home entrance carved into a sandstone hillside, an open wooden door with a cool dark amber-lit hallway inside, bright hot desert sunlight outside',
              ['sandstone hillside','open dugout door','amber-lit hallway','pot plants','boot rack']),
           fg('fg','a sun-bleached wooden gate post and gibber stones',['gate post','gibber stones'],[-140,1300])],
   atmo=[dict(kind='haze',y=900,height=300,color='#FFF0D0',opacity=0.25)]),
  dict(id='s11',line=7,size='medium',purpose='the cool room underground',vignette=0.3,camera=[[0,500,960,1.04],[1.0,580,960,1.04]],
   layers=[bg('a cosy underground dugout living room carved from pale sandstone, curved scalloped walls with tool marks, bookshelves carved into the rock, a reading lamp, a rug, a skylight shaft of daylight, warm amber light, no people',
              ['carved sandstone walls','bookshelves in rock','reading lamp','rug','skylight shaft']),
           hero('miner','resident','sitting in an armchair reading a newspaper, relaxed, three-quarter view',['sit_read'],[220,700],size=[750,1100],depth=0.78,blinks=[1.2,3.6]),
           fg('fg','the edge of a leather armchair and a pot plant',['armchair edge','pot plant'],[-160,1300])],
   atmo=[dict(kind='dust',count=60,box=[300,0,900,1300],color='#FFF0D0',opacity=0.45),dict(kind='shafts',x=600,angle=6,count=2,spread=80,color='#FFF0C8',opacity=0.5)]),
  dict(id='s12',line=8,size='medium',purpose='awe: a church carved underground',vignette=0.3,camera=[[0,540,900,1.0],[1.0,540,900,1.08]],
   layers=[bg('interior of an underground Serbian Orthodox church carved from sandstone, high barrel-vaulted ceiling with relief carvings, wooden pews, red carpet aisle, coloured glass skylight above the altar, symmetrical, no people',
              ['carved barrel vault','relief carvings','wooden pews','red carpet aisle','coloured skylight']),
           mid('candles','a brass stand of lit thin beeswax candles',['candle stand'],[260,980],[560,420],depth=0.85),
           fg('fg','two carved sandstone pillars at the left and right edges',['carved pillars'],[-160,500],size=[1400,1100])],
   atmo=[dict(kind='dust',count=70,box=[200,300,900,1400],color='#FFE8C0',opacity=0.45),dict(kind='shafts',x=540,angle=0,count=3,spread=200,color='#FFE8B8',opacity=0.5)]),
  dict(id='s13',line=9,size='medium',purpose='a deliberate time change: night golf',grade={'contrast':1.06,'lift':0.03},vignette=0.3,camera=[[0,500,960,1.0],[1.0,580,960,1.02]],
   layers=[bg('an outback golf course at night with no grass, dirt fairway, a dark oiled-sand green with a red flag, moonlit mullock heaps, starry Milky Way sky, a distant clubhouse light',
              ['starry sky','dirt fairway','oiled-sand green','flag','moonlit mullock heaps']),
           hero('golfer','resident','swinging a golf club at night, side view, moonlight rim light',['golf_address','golf_top','golf_follow'],[80,640],schedule=[[0,0],[1.0,1],[1.25,2]]),
           dict(name='ball',kind='HERO',depth=0.75,pos=[0,0],size=[120,120],objects=['glowing golf ball'],borrow=None),
           fg('fg','a dark boulder and saltbush silhouette at night',['dark boulder','saltbush'],[-160,1350])],
   atmo=[dict(kind='dust',count=40,box=[0,1100,1080,1900],color='#B8C8F0',opacity=0.3)]),
  dict(id='s14',line=10,size='wide',purpose='the name, over the hill at night',grade={'contrast':1.05},camera=[[0,540,1300,1.15],[1.0,540,960,1.0]],
   layers=[bg('the same sandstone hillside home at night, ventilation shafts against a starry sky, the arched doorway and windows glowing warm yellow from inside, red earth in moonlight',
              ['hillside at night','glowing doorway','glowing windows','ventilation shafts','starry sky']),
           fg('fg','a weathered red sandstone boulder with a dry saltbush and a rusty steel star picket post beside it, at night',['boulder','saltbush','steel post'],[-160,1260])],
   atmo=[dict(kind='haze',y=1000,height=260,color='#3A4A7A',opacity=0.25)]),
  dict(id='s15',line=11,size='wide',purpose='loop: the door closes on the hole in the ground',camera=[[0,540,960,1.0],[1.0,540,1000,1.08]],
   layers=[dict(name='bg',borrow='s14',kind='BG',depth=0.3,pos=[-120,-240],size=[1320,2400],objects=['hillside at night','glowing doorway','glowing windows','ventilation shafts','starry sky']),
           dict(name='fg',borrow='s14',kind='FG',depth=1.35,pos=[-160,1260],size=[1300,900],objects=['boulder','warning sign'],blur=3)],
   atmo=[dict(kind='haze',y=1000,height=260,color='#3A4A7A',opacity=0.25)]),
 ])

# ---- density pass (skill 3A): every shot gets a keyed MID dressing cluster, a HERO subject and >=2 atmo ----
def sh(i): return next(s for s in S['shots'] if s['id']==i)
def ins_mid(i,L): sh(i)['layers'].insert(1,L)
def ins_hero(i,L): ly=sh(i)['layers']; ly.insert(len(ly)-1 if ly[-1]['kind']=='FG' else len(ly),L)
def atmo(i,a): sh(i)['atmo'].append(a)
def kind(i,name,k): next(L for L in sh(i)['layers'] if L['name']==name)['kind']=k
ins_mid('s02',mid('rooms','furniture catalogue cut-outs on a blank background: a red velvet sofa, a brass standard lamp, a wooden bookshelf, a kitchen table with two chairs, a rug, no walls, no windows, no floor, no room',['sofa','standard lamp','bookshelf','kitchen table','fridge','bed','framed picture','rug'],[110,1450],[1100,700],depth=1.0))
ins_hero('s02',hero('miner','resident','standing holding a mug, three-quarter view, single figure, no shadow',['stand_34'],[600,1600],size=[380,570],depth=1.0))
kind('s03','truck','HERO')
ins_mid('s03',mid('field','a cluster of opal field details: small pale mullock heaps, a mine shaft winch frame, yellow warning signs, a parked ute, a caravan, a water tank, rusty drums, a tin shed',['small mullock heaps','winch frame','warning signs','parked ute','caravan','water tank','rusty drums','tin shed'],[-60,1000],[1200,700],depth=0.6))
ins_mid('s04',mid('camp','a scattered 1915 prospector camp: a canvas tent, a campfire with a billy can, a resting camel, wooden crates, a windlass over a hole, a sieve, a water barrel, a rolled swag',['canvas tent','campfire and billy','camel','wooden crates','windlass','sieve','water barrel','swag'],[-60,880],[1200,600],depth=0.55))
sh('s04')['layers'][0]['objects'].append('scattered clouds')
ins_mid('s05',mid('ground','ground details: a tin sieve, a small pick, a tin cup, scattered pebbles, a dry twig, a leather satchel',['tin sieve','small pick','tin cup','pebbles','dry twig','leather satchel'],[-40,1180],[1150,600],depth=1.0))
atmo('s05',dict(kind='haze',y=900,height=300,color='#F8C890',opacity=0.2))
s6=sh('s06'); s6['layers'][0].update(prompt='blurred red earth and gibber stones at golden hour, shallow depth of field, warm light',objects=['red earth','gibber stones','golden light','dust'])
s6['layers'].append(dict(name='opal',kind='HERO',depth=1.0,pos=[90,420],size=[900,1100],key=True,prompt="extreme close-up of a boy's dusty hand holding a rough opal between finger and thumb, flashes of blue green and red colour fire inside the stone",objects=['dusty hand with opal']))
s6['layers'].insert(1,mid('chips','a few loose red pebbles, tiny opal chips and dry dirt clumps',['red pebbles','opal chips','dirt clumps'],[-40,1300],[1150,500],depth=1.1))
atmo('s06',dict(kind='shafts',x=700,angle=12,count=2,spread=120,color='#FFE8C0',opacity=0.35))
ins_mid('s07',mid('soft','out of focus: dry grass tufts, a pick handle and a canvas water bag',['grass tufts','pick handle','water bag'],[-60,1350],[1200,560],depth=1.2,blur=4))
atmo('s07',dict(kind='haze',y=1100,height=300,color='#F8C890',opacity=0.2))
ins_mid('s08',mid('field','opal field details: a blower truck, a winch frame, a warning sign, rusty drums, a caravan, a water tank, a generator, a ute',['blower truck','winch frame','warning sign','rusty drums','caravan','water tank','generator','ute'],[-60,960],[1200,650],depth=0.6))
ins_hero('s08',hero('miner','resident','standing and shading his eyes, looking out, three-quarter view, single figure, no shadow, no other people',['hand_shade_look'],[640,860],size=[380,570],depth=0.75))
kind('s09','therm','HERO')
ins_mid('s09',mid('street','outback street details: a wooden bench, a parked ute, a rubbish bin, an old fuel bowser, a hand-painted shop sign, a water trough',['bench','parked ute','rubbish bin','fuel bowser','shop sign','water trough'],[-60,1000],[1200,600],depth=0.6))
ins_mid('s10',mid('porch','dugout entrance details: a boot rack with boots, a potted cactus, a hose reel, a welcome mat, a hurricane lantern, a broom',['boot rack','potted cactus','hose reel','welcome mat','lantern','broom'],[-40,1150],[1150,600],depth=0.8))
ins_hero('s10',hero('miner','resident','stepping into a doorway, back view',['step_down'],[360,640],size=[500,750],depth=0.85))
atmo('s10',dict(kind='dust',count=40,box=[300,600,800,1400],color='#FFE0B0',opacity=0.4))
ins_mid('s11',mid('props','dugout room props: a side table with a tea mug, a stack of books, an old radio, a framed photo, a sleeping cat, a floor lamp',['side table and mug','stack of books','radio','framed photo','sleeping cat','floor lamp'],[-40,1150],[1150,600],depth=0.7))
kind('s12','candles','HERO')
ins_mid('s12',mid('church','church details: painted icons on easels, a wooden lectern, a carved cross, flower vases, a prayer book stand, a rope barrier',['icons','lectern','carved cross','flower vases','book stand','rope barrier'],[-40,880],[1150,600],depth=0.6))
ins_mid('s13',mid('course','night golf details: a golf buggy, a tee box marker, a hurricane lantern, a golf bag, a bench, a distance post',['golf buggy','tee marker','lantern','golf bag','bench','distance post'],[-40,1000],[1150,600],depth=0.6))
atmo('s13',dict(kind='haze',y=1100,height=300,color='#3A4A7A',opacity=0.25))
ins_mid('s14',mid('yard','an outback yard at night in moonlight: a ute, a rainwater tank, a letterbox, saltbush, a wheelbarrow, a clothesline, a dog kennel, a hurricane lantern',['ute','rainwater tank','letterbox','saltbush','wheelbarrow','clothesline','dog kennel','lantern'],[-60,1080],[1200,800]))
ins_hero('s14',hero('miner','resident','walking home at night carrying a lantern, three-quarter back view, moonlight',['walk_a'],[300,640],size=[600,900],path=[[0,240,660],[4.0,380,620]]))
atmo('s14',dict(kind='dust',count=30,box=[0,900,1080,1900],color='#B8C8F0',opacity=0.3))
s15=sh('s15'); s15['layers'].insert(1,dict(name='yard',borrow='s14',kind='MID',depth=0.65,pos=[-60,1080],size=[1200,800],objects=['ute','rainwater tank','letterbox','saltbush','wheelbarrow','clothesline','dog kennel','lantern']))
s15['layers'].insert(2,dict(name='miner',borrow='s14',kind='HERO',depth=0.85,pos=[420,600],size=[600,900],objects=['resident at door'],opacity=0.9))
atmo('s15',dict(kind='dust',count=30,box=[0,900,1080,1900],color='#B8C8F0',opacity=0.3))
S['emphasis']=[dict(shot='s03',text='846 KM'),dict(shot='s09',text='45 °C'),dict(shot='s11',text='24 °C',color='blue'),dict(shot='s14',text='KUPA PITI')]
# ball: a small glow sprite drawn by the compositor step (no image model needed)
for s in S['shots']:
    s['layers']=[L for L in s['layers'] if L['name']!='ball']
json.dump(S,open('spec.json','w'),indent=1)
print(len(S['shots']),'shots', sum(sum(len(L.get('poses') or [1]) for L in s['layers'] if 'prompt' in L) for s in S['shots']),'images +',4*len(S['characters']),'char views')

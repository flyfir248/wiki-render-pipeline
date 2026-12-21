import json
# 16 Dec: Lake Natron. Template = coober_pedy_v2/mkspec.py. No people: heroes are props/animals (keyed HERO layers, no IP-Adapter).
BG=dict(kind='BG',depth=0.3,pos=[-120,-240],size=[1320,2400],colors=18)
def bg(prompt,objects,**k): d=dict(BG,name='bg',prompt=prompt+', background plate, no people, vertical composition',objects=objects); d.update(k); return d
def mid(name,prompt,objects,pos,size,depth=0.65,**k): d=dict(name=name,kind='MID',depth=depth,pos=pos,size=size,prompt=prompt,key=True,objects=objects); d.update(k); return d
def fg(name,prompt,objects,pos,size=[1300,900],depth=1.35,**k): d=dict(name=name,kind='FG',depth=depth,pos=pos,size=size,prompt=prompt,key=True,objects=objects,blur=3); d.update(k); return d
def subj(name,prompt,obj,pos,size,depth=0.85,**k): d=dict(name=name,kind='HERO',depth=depth,pos=pos,size=size,prompt=prompt,key=True,objects=[obj]); d.update(k); return d
LAKE='Lake Natron in northern Tanzania, shallow blood-red and orange soda lake, white salt crust, the volcano Ol Doinyo Lengai on the horizon, hazy hot sky'
SOMBRE={'contrast':1.06,'lift':-0.01}
S=dict(project='proj-lake-natron', voice='am_michael', speed=1.15, drone_hz=49,
 hook=['THIS LAKE TURNS','ANIMALS TO STONE'], dramatized=[], characters={},
 lines=[
  dict(say="In northern Tanzania, there's a lake so harsh it can turn dead animals to stone."),
  dict(say="Lake Natron's water can reach a pH above twelve.", show="Lake Natron's water can reach a pH above 12."),
  dict(say="And it can heat up to sixty degrees.", show="And it can heat up to 60 °C."),
  dict(say="Salt-loving microbes stain it blood red."),
  dict(say="Animals that die in it can end up coated in minerals, preserved like statues."),
  dict(say="Yet for one bird, it's the safest place on Earth.", gap=0.5),
  dict(say="About three quarters of the world's lesser flamingos are born here.", show="About 75% of the world's lesser flamingos are born here."),
  dict(say="Predators can't cross the caustic water to reach their nests."),
 ],
 emphasis=[dict(shot='s03',text='pH 12'),dict(shot='s04',text='60 °C'),dict(shot='s09',text='75%',color='blue')],
 shots=[
  dict(id='s01',line=0,share=1.4,size='wide',purpose='hook: a bird turned to stone',grade=SOMBRE,camera=[[0,540,900,1.14],[1.0,540,960,1.02]],
   layers=[bg('the shore of '+LAKE,['red lake','salt crust','Ol Doinyo Lengai volcano','hazy sky','distant shoreline']),
           mid('shore','a cluster of shoreline details: white trona salt crust plates, cracked soda mud, dead dry reeds, pale pebbles, small salt pillars, a bleached branch, mineral-crusted stones, shallow red pools',['salt crust plates','cracked soda mud','dead reeds','pale pebbles','salt pillars','bleached branch','crusted stones','red pools'],[-60,1050],[1200,700]),
           subj('bird','a small dead bird calcified into a chalky white mineral statue, wings folded, perched upright on a rock, side view','calcified bird statue',[300,780],[520,620],depth=0.95),
           fg('fg','a foreground slab of white salt crust and a dead reed stem',['salt slab','dead reed'],[-160,1300])],
   atmo=[dict(kind='haze',y=900,height=320,color='#F4D6C0',opacity=0.28),dict(kind='dust',count=40,box=[0,900,1080,1900],color='#FFE6D0',opacity=0.35)]),
  dict(id='s02',line=0,size='wide',purpose='place and scale from above',camera=[[0,540,820,1.0],[1.0,540,1000,1.07]],
   layers=[bg('high aerial view of '+LAKE+', swirling red, orange and pink water patterns, white salt flats, a dark volcanic cone',['red water swirls','salt flats','volcano','escarpment','sky']),
           mid('flats','aerial detail cluster: small salt islands, dry river channels, soda crust ridges, a dirt track, thorn trees, a Maasai boma enclosure, a lone acacia, scattered rocks',['salt islands','river channels','crust ridges','dirt track','thorn trees','boma','acacia','rocks'],[-60,1050],[1200,700],depth=0.55),
           subj('cloud','a long drifting white cloud seen from above, soft edges','drifting cloud',[-100,500],[900,360],depth=0.9,path=[[0,-160,500],[5,40,480]]),
           fg('fg','the blurred tip of a light aircraft wing strut at the top edge of frame',['aircraft wing strut'],[-160,-200],size=[1300,600],depth=1.4)],
   atmo=[dict(kind='haze',y=700,height=400,color='#F4D6C0',opacity=0.3),dict(kind='birds',count=4,y=420)]),
  dict(id='s03',line=1,size='medium',purpose='caustic: pH above 12',camera=[[0,540,960,1.0],[1.0,540,960,1.1]],
   layers=[bg('close view of the caustic edge of a red soda lake, foamy alkaline scum, white crystals growing on the mud, bright harsh light',['red water','alkaline foam','white crystals','mud bank']),
           mid('edge','a cluster of shoreline details: soda crystal crusts, foam clumps, dead reed stalks, cracked mud plates, a bleached bone, small salt pillars',['soda crystals','foam clumps','dead reeds','mud plates','bleached bone','salt pillars'],[-40,1150],[1150,600],depth=0.8),
           subj('jar','a glass sample bottle filled with blood-red lake water standing on a white salt crust rock, a paper pH strip turned deep purple leaning against it','sample bottle and pH strip',[330,640],[440,720],depth=0.9),
           fg('fg','a foreground white salt crust ledge',['salt ledge'],[-160,1350])],
   atmo=[dict(kind='haze',y=1000,height=300,color='#FFE8D8',opacity=0.25),dict(kind='dust',count=40,box=[0,800,1080,1800],color='#FFFFFF',opacity=0.3)]),
  dict(id='s04',line=2,size='medium',purpose='heat: up to 60 C',grade={'contrast':1.03,'lift':0.03},camera=[[0,540,980,1.0],[1.0,540,940,1.09]],
   layers=[bg('shimmering hot shallows of a red soda lake at noon, white-hot sky, heat haze over the water, steam-like shimmer, distant volcano',['white-hot sky','heat shimmer','red shallows','distant volcano']),
           mid('shallows','a cluster of hot shallows details: bubbling mud pockets, cracked salt plates, dead reeds, a sun-bleached log, small rocks, crusted pools',['mud pockets','salt plates','dead reeds','bleached log','rocks','crusted pools'],[-40,1150],[1150,600],depth=0.75),
           subj('probe','an old field thermometer with a long metal probe stuck into red mud, round dial with the needle pointing high, sun glare on the glass','field thermometer',[360,560],[400,900],depth=0.9),
           fg('fg','a foreground dry thorn branch in harsh sunlight',['thorn branch'],[-160,1300])],
   atmo=[dict(kind='haze',y=1000,height=460,color='#FFF0D8',opacity=0.38),dict(kind='dust',count=30,box=[0,900,1080,1900],color='#FFF0D8',opacity=0.3)]),
  dict(id='s05',line=3,size='wide',purpose='why red: microbial mats from above',camera=[[0,540,960,1.08],[1.0,560,920,1.0]],
   layers=[bg('top-down view of a soda lake surface, abstract patterns of blood-red, orange, pink and white microbial mats and salt crust polygons, like a painting',['red microbial mats','orange swirls','pink shallows','salt polygons','white crust']),
           mid('mats','a cluster of floating details on a red soda lake seen from above: salt rafts, foam lines, small crust islands, flamingo feathers, ripples, reed debris, crystal plates, a dark channel',['salt rafts','foam lines','crust islands','feathers','ripples','reed debris','crystal plates','dark channel'],[-60,900],[1200,800],depth=0.5),
           subj('flock','a small V of pink lesser flamingos flying, seen from above, wings spread','flamingos flying',[200,520],[640,420],depth=1.0,path=[[0,120,600],[4,420,420]]),
           fg('fg','soft out-of-focus pink feather at the frame edge',['feather'],[-200,1400],size=[900,700],depth=1.5,blur=6)],
   atmo=[dict(kind='haze',y=500,height=400,color='#FFD0C0',opacity=0.2),dict(kind='dust',count=30,box=[0,0,1080,1920],color='#FFFFFF',opacity=0.25)]),
  dict(id='s06',line=4,share=1.2,size='medium',purpose='the statues: calcified animals on a ledge',grade=SOMBRE,vignette=0.32,camera=[[0,500,960,1.04],[1.0,580,960,1.04]],
   layers=[bg('a grey stone ledge above a red soda lake under an overcast sky, muted sombre light, dead reeds',['stone ledge','red lake','overcast sky','dead reeds']),
           mid('ledge','a cluster of mineral-crusted remains on a ledge: a chalky white calcified bat, a calcified swallow, a calcified fish eagle, a crusted dove, white mineral crusts, dead twigs',['calcified bat','calcified swallow','calcified fish eagle','crusted dove','mineral crusts','dead twigs'],[-40,820],[1150,700],depth=0.7),
           subj('eagle','a calcified fish eagle statue, chalky white mineral crust, wings half open, perched on a stone, three-quarter view, eerie','calcified fish eagle',[300,520],[560,700],depth=0.9),
           fg('fg','a foreground dark stone and dead reed silhouettes',['dark stone','dead reeds'],[-160,1300])],
   atmo=[dict(kind='haze',y=1000,height=300,color='#C8C0C0',opacity=0.25),dict(kind='dust',count=30,box=[200,600,900,1500],color='#E0E0E0',opacity=0.3)]),
  dict(id='s07',line=5,size='medium',purpose='turn: one living bird lands',camera=[[0,540,980,1.0],[1.0,540,940,1.08]],
   layers=[bg('a red soda lake at golden hour, warm pink light, calm water reflections, the volcano silhouette',['red lake','golden light','reflections','volcano silhouette']),
           mid('flock','a loose group of pink lesser flamingos standing in red shallow water, heads down feeding',['flamingo group','feeding flamingos','ripples','salt crust','reeds','nest mounds'],[-40,1000],[1150,600],depth=0.65),
           subj('flamingo','a single lesser flamingo landing with wings spread wide, legs down, deep pink, side view','landing flamingo',[180,420],[720,720],depth=0.9,path=[[0,120,360],[1.6,220,520]]),
           fg('fg','foreground red water ripples and a salt crust edge',['ripples','salt crust'],[-160,1350])],
   atmo=[dict(kind='haze',y=1000,height=300,color='#FFC8B0',opacity=0.22),dict(kind='dust',count=30,box=[0,900,1080,1900],color='#FFE0D0',opacity=0.3)]),
  dict(id='s08',line=6,share=1.2,size='wide',purpose='scale: the nursery of a species',camera=[[0,540,1000,1.12],[1.0,540,920,1.0]],
   layers=[bg('a vast pink carpet of hundreds of thousands of lesser flamingos on the white salt flats of a red soda lake, the volcano behind, golden hour',['flamingo multitudes','salt flats','red lake','volcano','golden sky']),
           mid('nests','a cluster of flamingo nest mounds made of mud on salt flats, grey fluffy chicks, eggs, adult flamingos standing, feathers, footprints, a crèche of chicks',['mud nest mounds','grey chicks','eggs','adult flamingos','feathers','footprints','chick crèche','salt flat'],[-60,1000],[1200,700],depth=0.65),
           subj('chick','a fluffy grey lesser flamingo chick standing on a mud nest mound, front view','flamingo chick',[360,820],[420,520],depth=0.95),
           fg('fg','foreground pink flamingo legs and bodies out of focus at the frame edge',['flamingo bodies'],[-160,1250])],
   atmo=[dict(kind='haze',y=900,height=320,color='#FFC8B0',opacity=0.25),dict(kind='birds',count=6,y=380)]),
  dict(id='s09',line=7,size='medium',purpose='payoff: predators stop at the water',camera=[[0,520,960,1.0],[1.0,580,960,1.05]],
   layers=[bg('looking across a wide red caustic lagoon toward a distant salt island covered in pink flamingo nests, hot hazy light',['red lagoon','salt island','flamingo nests','hazy sky']),
           mid('bank','a cluster of near-shore details: cracked soda mud, paw prints, dead reeds, crusted stones, a bleached bone, foam lines',['cracked mud','paw prints','dead reeds','crusted stones','bleached bone','foam lines'],[-40,1150],[1150,600],depth=0.8),
           subj('jackal','a golden jackal standing at the edge of red water, hesitating, one paw raised, side view facing right','jackal at water edge',[60,700],[560,520],depth=0.9),
           fg('fg','a foreground thorn bush silhouette',['thorn bush'],[-160,1300])],
   atmo=[dict(kind='haze',y=900,height=380,color='#FFE0C8',opacity=0.3),dict(kind='birds',count=5,y=600)]),
 ])
# loop: back to the stone bird, now with live flamingos crossing the sky
S['shots'].append(dict(id='s10',line=7,share=0.6,size='wide',purpose='loop: the stone bird and the living flock',camera=[[0,540,960,1.02],[1.0,540,900,1.12]],
   layers=[dict(name='bg',borrow='s01',kind='BG',depth=0.3,pos=[-120,-240],size=[1320,2400],objects=['red lake','salt crust','volcano','hazy sky','shoreline']),
           dict(name='shore',borrow='s01',kind='MID',depth=0.65,pos=[-60,1050],size=[1200,700],objects=['salt crust plates','cracked soda mud','dead reeds','pale pebbles','salt pillars','bleached branch','crusted stones','red pools']),
           dict(name='flock',borrow='s05',kind='MID',depth=0.4,pos=[-200,300],size=[640,420],path=[[0,-300,320],[3,500,260]],objects=['flamingos crossing']),
           dict(name='bird',borrow='s01',kind='HERO',depth=0.95,pos=[300,780],size=[520,620],objects=['calcified bird statue']),
           dict(name='fg',borrow='s01',kind='FG',depth=1.35,pos=[-160,1300],size=[1300,900],objects=['salt slab','dead reed'],blur=3)],
   atmo=[dict(kind='haze',y=900,height=320,color='#F4D6C0',opacity=0.28),dict(kind='dust',count=40,box=[0,900,1080,1900],color='#FFE6D0',opacity=0.35)]))
# 7 Dec density fix: s02/s05/s08 (wide) had one FG object; the v1.2 gate needs two.
_sh = {s['id']: s for s in S['shots']}
_sh['s02']['layers'].append(dict(name='frame', kind='FG', depth=1.4, pos=[620,-120], size=[700,1000], prompt='the blurred curved edge of a small aircraft cabin window frame with a rivet line, seen from inside', key=True, objects=['window frame','rivets'], blur=4))
_sh['s05']['layers'].append(dict(name='frame', borrow='s02', kind='FG', depth=1.4, pos=[-260,-140], size=[700,1000], objects=['window frame','rivets'], blur=4))
_sh['s08']['layers'].append(dict(name='fg', borrow='s01', kind='FG', depth=1.35, pos=[560,1420], size=[900,620], objects=['salt slab','dead reed'], blur=3))
json.dump(S,open('spec.json','w'),indent=1)
print(len(S['shots']),'shots', sum(sum(len(L.get('poses') or [1]) for L in s['layers'] if 'prompt' in L) for s in S['shots']),'images')

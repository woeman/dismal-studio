# Source of truth for War of the Worlds episode 2, "Against the Lightning" (28 panels), and its art prompts.
# Run: python3 episode-source.py
#   -> writes episode-script.md, episode-prompts.md, wotw2-prompts-groups.md, wotw2-setup-and-sheets.md, comic.json
# Text: H. G. Wells, The War of the Worlds (1898), Book One, chapter XII and the close of chapter XIII,
# trimmed and occasionally joined, but not reworded.
import json, os, copy

HERE = os.path.dirname(os.path.abspath(__file__))
SLUG = "wotw-shepperton"
PREFIX = "wotw2"

def C(text, voice="narrator", band=None):
    d = {"type": "caption", "voice": voice, "text": text}
    if band: d["band"] = band
    return d
def S(speaker, text, **k): d = {"type": "speech", "speaker": speaker, "text": text}; d.update(k); return d
def X(text): return {"type": "sfx", "text": text}

PARTS = [("I. Sunday Morning", "p01"), ("II. Shepperton Lock", "p08"), ("III. The Boiling River", "p17")]
FRESH_CHAT = [8, 15, 22]

# id, beat, shape, refs, quiet zone, light, what we see, shot, words
PANELS = [
 # ---- Part I: Sunday Morning
 ("p01","Packing the flask","square",["R1","R3","R5"],"top","DAWN",
  "The narrator's dining room in cold grey first light, no lamp lit. At the table the young soldier, hatless, tunic torn, carefully pours whiskey from a decanter into a small flask. Beside him the narrator pushes packets of biscuits into the pockets of his tweed jacket. Through the window behind them: a trampled lawn, broken rose bushes and thin smoke.",
  "Medium shot across the table, both men hurried and intent, not speaking.",
  [C("As the dawn grew brighter we withdrew from the window, and went very quietly downstairs."),
   C("My plan was to return at once to Leatherhead. But the artilleryman dissuaded me:"),
   S("artilleryman", "It's no kindness to the right sort of wife to make her a widow.")]),
 ("p02","The dropped things","tall",["R1","R3","R6"],"top","DAWN",
  "A rough, unpaved road running downhill between brick villas at dawn, utterly deserted, the chimney tops of the houses sheared clean off. In the middle distance the narrator and the soldier run down the road towards us, bent low. In the near foreground, lying on the road where people dropped them: a mantel clock, a single slipper and a silver spoon. Beyond the roofs, thin pillars of smoke.",
  "Low shot from road level looking up the hill, the three dropped things large and sharp in the foreground, the two men small above them.",
  [C("Then we crept out of the house, and ran as quickly as we could down the ill-made road by which I had come overnight."),
   C("Here and there were things that people had dropped—a clock, a slipper, a silver spoon, and the like poor valuables.")]),
 ("p03","The hussars","wide",["R1","R3","R7"],"top","DAY",
  "A sandy road through a pine wood in clear, windless morning sun. The trees on the far side of the road are scorched: bare grey stems with dead foliage. On the near side they are untouched. Three hussars on horseback have halted in the road: a young lieutenant in front, two privates behind him, one carrying a brass signalling instrument folded on a tripod stand. The young soldier has jumped down the bank into the road and stands at the salute before the lieutenant. The narrator stands above on the bank among the tree stems.",
  "Wide shot along the road, the riders on the right, the saluting soldier in the centre, the narrator high on the left.",
  [C("Everything was strangely still. Even the birds were hushed."),
   S("lieutenant", "You are the first men I've seen coming this way this morning. What's brewing?"),
   S("artilleryman", "Gun destroyed last night, sir. Have been hiding. Trying to rejoin battery, sir.")]),
 ("p04","Giants in armour","square",["R3","R7"],"top","DAY",
  "The hussar lieutenant leans down from his saddle, eager and amused, one eyebrow raised in open disbelief. Below him the young soldier stands stiffly at attention in his torn tunic, face blackened with smoke, looking up in dead earnest, one hand lifted high above his own head to show a great height. The horse's neck and bridle fill one side.",
  "Close two-shot, slightly from below, the mounted officer above, the soldier below.",
  [S("lieutenant", "What the dickens are they like?"),
   S("artilleryman", "Giants in armour, sir. Hundred feet high. Three legs and a body like 'luminium, with a mighty great head in a hood, sir."),
   S("lieutenant", "Get out! What confounded nonsense!")]),
 ("p05","We saw them no more","wide",["R1","R7"],"bottom","DAY",
  "Seen from behind the narrator, who stands on the bank pointing away over the treetops. Below him on the road the lieutenant has turned in his saddle to look back up at him, sober now, already wheeling his horse away. Ahead of the officer the two privates ride off down the long straight road between the burnt pines, towards a low haze of smoke above the distant treetops.",
  "Over-the-shoulder wide shot from the bank, the road running away into the distance.",
  [S("narrator", "It's perfectly true."),
   S("lieutenant", "Well, I suppose it's my business to see it too."),
   C("He thanked me and rode on, and we saw them no more.", band="bottom")]),
 ("p06","Bows and arrows","wide",["R1","R3","R7"],"top","DAY",
  "Seen through an open five-barred field gate: across a stretch of flat green meadow, six field guns stand in a perfectly neat row at equal distances, all pointing the same way, their gunners standing by them as stiffly as if on parade, the ammunition waggons drawn up behind. In the foreground at the gate, seen from behind: the narrator looking on, relieved, and the young soldier hanging back from the gate, grim, already half turned to walk on.",
  "Wide shot through the gate, the row of guns small, bright and orderly in the sunlit middle distance.",
  [C("Suddenly through the gate of a field we saw six twelve-pounders standing neatly at equal distances pointing towards Woking."),
   S("narrator", "That's good! They will get one fair shot, at any rate."),
   S("artilleryman", "It's bows and arrows against the lightning, anyhow. They 'aven't seen that fire-beam yet.")]),
 ("p07","Death is coming","tall",["R1"],"top","DAY",
  "A village street in a tumult of Sunday-morning flight: carts and an old horse omnibus being loaded, families in their best clothes, straw hats and bonnets, a mounted hussar hurrying them along. In the foreground a shrivelled old man stands guard over a huge wooden box with a row of flower pots holding orchids set out on its lid. The narrator has gripped the old man by the arm and points away over the pine tops beyond the roofs, shouting into his face. The old man only blinks at him, puzzled and cross.",
  "Medium shot, the narrator and the old man in the foreground, the street crowding away behind them.",
  [S("narrator", "Do you know what's over there?"),
   S("oldman", "Eh? I was explainin' these is vallyble."),
   S("narrator", "Death! Death is coming! Death!")]),
 # ---- Part II: Shepperton Lock
 ("p08","The crowd at the ferry","wide",["R1","R3","R8"],"top","NOON",
  "Midday at the river, hot and bright. A gravelly beach on the near bank, crowded with fugitives and their bundles and boxes; rowing boats and a big flat ferry-boat going to and fro, all overloaded. Across the broad water: an inn with a lawn, and beyond it a square stone church tower rising above the trees. In the crowd, a husband and wife carry a small wooden door between them like a stretcher, piled with household goods. The narrator and the young soldier stand at the edge of the crowd, watching.",
  "Wide establishing shot from a little above the beach, the whole river and the far bank laid out clearly.",
  [C("We remained at Weybridge until midday, and at that hour we found ourselves at the place near Shepperton Lock where the Wey and Thames join."),
   C("As yet the flight had not grown to a panic, but there were already far more people than all the boats going to and fro could enable to cross.")]),
 ("p09","The sound of a gun","square",["R8"],"top","NOON",
  "The crowd on the beach suddenly frozen, every head turned the same way, upriver. A boatman stands in his boat with one hand raised for quiet. A small dog yelps at nothing. A stout woman in a bonnet clutches her shawl, trying to look sure of herself. Behind them everything is still: flat meadows, cows grazing unconcerned, pollard willows motionless in the sun, and a faint haze beginning to rise over the distant treetops.",
  "Medium shot along the beach, the listening faces in profile, the quiet meadows beyond.",
  [S("boatman", "What's that?"),
   C("Then the sound came again, a muffled thud—the sound of a gun. The fighting was beginning."),
   S("woman", "The sojers'll stop 'em.")]),
 ("p10","Here they are","wide",["R2","R8"],"top","NOON",
  "Far away across flat meadows, over the tops of little trees, four fighting machines appear one after another in a line, striding fast towards the river. They are tiny at this distance, small as birds on the horizon, little cowled figures, their hoods catching the sun. In the near foreground, seen from behind, a man in a fisherman's jersey stands up in a rocking boat, pointing at them with his whole arm, and the heads of the crowd turn to look.",
  "Very wide shot from the beach, the pointing man large and dark in the foreground, the machines minute and bright on the horizon.",
  [S("jersey", "Here they are! Yonder! D'yer see them? Yonder!"),
   C("Little cowled figures they seemed at first, going with a rolling motion and as fast as flying birds.")]),
 ("p11","The Heat-Ray strikes Chertsey","wide",["R2","R8"],"top","NOON, with FIRE",
  "The same view moments later. Five fighting machines now, much nearer and much larger, sweeping across the flat meadows at different distances, their metal bodies glittering in the sun. The farthest one, on the extreme left, flourishes a boxy metal case high in the air on a jointed arm. On the horizon beyond it, the roofs and steeple of a small town burst into flame and smoke.",
  "Wide panorama from the riverbank, the five machines spread across the frame, the nearest already towering over the willows.",
  [C("Their armoured bodies glittered in the sun as they swept swiftly forward upon the guns, growing rapidly larger as they drew nearer."),
   C("The ghostly, terrible Heat-Ray smote towards Chertsey, and struck the town.")]),
 ("p12","A silence","square",["R1"],"top","NOON",
  "The crowd at the water's edge, seen from the river, facing us: a wall of faces all staring up and past us at something enormous, struck silent with horror. A mother gripping a child, a man with a heavy portmanteau on his shoulder, an old woman, a boy with his mouth open, a boatman with his oars forgotten. Nobody screams and nobody moves. Among them the narrator, hatless, his eyes narrowed: the only face already thinking.",
  "Close frontal shot of the crowd, shoulder to shoulder, a strong hard shadow beginning to fall across them from the left.",
  [C("There was no screaming or shouting, but a silence."),
   C("Then a hoarse murmur and a movement of feet—a splashing from the water.")]),
 ("p13","Get under water","wide",["R1"],"top","NOON",
  "The crowd breaks and runs up the beach, away from the river. Against the whole rush, the narrator alone runs the other way, down the gravelly beach and into the shallows, one arm flung out, his mouth wide open in a shout. A man with a portmanteau on his shoulder knocks him staggering as he passes. Behind the narrator a few others begin to follow him into the water, and people leap out of a boat that is putting back to shore.",
  "Side-on medium shot, the crowd streaming one way across the frame and the narrator driving the other way through them.",
  [C("The terrible Heat-Ray was in my mind. To get under water! That was it!"),
   S("narrator", "Get under water!"),
   C("I faced about again, and rushed towards the approaching Martian, rushed right down the gravelly beach and headlong into the water.")]),
 ("p14","Ants in a nest","tall",["R1","R2","R8"],"bottom","NOON",
  "The fighting machine towers over the river, immense, one foot planted on the near bank, its hood turned away from us towards the far bank, a boxy metal case swinging loose on a jointed arm. Far below it, tiny, the narrator, waist-deep, throws himself forward under the water; around him small figures leap from boats and splash. The machine pays them no attention at all.",
  "Extreme low angle from the surface of the water, the machine filling the whole height of the frame against a blank bright sky.",
  [C("Then, as the Martian towered overhead scarcely a couple of hundred yards away, I flung myself forward under the surface.", band="bottom"),
   C("The Martian machine took no more notice for the moment of the people running this way and that than a man would of the confusion of ants in a nest against which his foot has kicked.", band="bottom")]),
 ("p15","The hidden guns","wide",["R2","R7","R8"],"top","NOON, with FIRE",
  "The machine has waded across the river and risen to its full height on the far bank, close beside the village. From behind the cottages and garden walls at the edge of the village, six hidden field guns fire all at once: six jets of flame and white smoke, the gunners braced at the recoil. The first shell bursts in the air just above the machine's hood. In the near foreground, seen from behind, the narrator's head and shoulders rise out of the river, watching.",
  "Wide shot across the water, the guns low on the right, the machine tall on the left, the shell burst a hard star of smoke above it.",
  [C("Forthwith the six guns which, unknown to anyone on the right bank, had been hidden behind the outskirts of that village, fired simultaneously."),
   X("BOOM"),
   C("The first shell burst six yards above the hood.")]),
 ("p16","Clean in the face","tall",["R2","R9"],"bottom","NOON, with FIRE",
  "The fourth shell bursts full on the machine's hood as it twists round. The hood bulges and flies apart in a dozen torn fragments of glittering metal, with a flash of fire and a ball of smoke where the head was. Below the burst, the body and the three long legs still stand upright, frozen in the instant. The river lies flat and bright at its feet.",
  "Low angle from the water, the burst at the top of the frame, the legs running the height of the panel.",
  [C("The shell burst clean in the face of the Thing.", band="bottom"),
   C("The hood bulged, flashed, was whirled off in a dozen tattered fragments of red flesh and glittering metal.", band="bottom")]),
 # ---- Part III: The Boiling River
 ("p17","Like a drunken giant","square",["R1","R8","R9"],"top","NOON",
  "The headless machine reels like a drunken giant, staggering sideways with its long legs crossing, smoke pouring from the torn stump where the hood was, the boxy metal case still held stiffly up on its arm. It lurches towards the village. In the foreground, the narrator and other people shoulder-deep in the river throw up their arms and cheer.",
  "Shot from the water, the cheering heads and arms small along the bottom edge, the machine tilted steeply across the frame.",
  [S("narrator", "Hit!"),
   C("The decapitated colossus reeled like a drunken giant; but it did not fall over."),
   C("The Thing was now but a mere intricate device of metal whirling to destruction.")]),
 ("p18","The church tower","tall",["R8","R9"],"bottom","NOON",
  "The headless machine blunders in a straight line into the square stone tower of the village church and smashes it down like a battering ram: the top of the tower breaks and topples, stones and dust bursting outward, rooks scattering into the air. The machine's legs are tangled in the falling masonry, its body pitching forward. Elms and the roof of the inn below.",
  "Long shot from the river, looking up over the inn roof and the trees, the tower breaking at the centre of the frame.",
  [C("It drove along in a straight line, incapable of guidance.", band="bottom"),
   C("It struck the tower of Shepperton Church, smashing it down as the impact of a battering ram might have done, swerved aside, blundered on and collapsed with tremendous force into the river out of my sight.", band="bottom")]),
 ("p19","The spout","tall",["R8"],"bottom","STEAM",
  "Beyond a bend of the river, behind a line of trees, a colossal spout of water, steam, mud and shattered metal shoots far up into the sky, many times higher than the trees, like a geyser. Towards us round the bend sweeps a huge muddy wave, steaming. In the middle distance small empty boats begin to toss, and tiny figures in the water struggle for the shore.",
  "Long vertical shot down the river, the spout a towering white column, the wave a low dark line advancing under it.",
  [C("A violent explosion shook the air, and a spout of water, steam, mud, and shattered metal shot far up into the sky.", band="bottom"),
   C("In another moment a huge wave, like a muddy tidal bore but almost scaldingly hot, came sweeping round the bend upstream.", band="bottom")]),
 ("p20","The death flurry","wide",["R9"],"top","STEAM, with RED-BROWN",
  "The fallen machine lies right across the river, for the most part under water, thick clouds of steam pouring off the wreck. Its gigantic jointed legs churn the water, flinging up mud and froth. Its steel tentacles sway and strike in the air like living arms. Jets of a red-brown fluid spurt up out of the wreckage. Half a dozen empty rowing boats pitch on the waves around it.",
  "Wide shot from water level, the wreck a dark thrashing mass in the centre, wrapped in white steam.",
  [C("The tentacles swayed and struck like living arms, and it was as if some wounded thing were struggling for its life amid the waves."),
   C("Enormous quantities of a ruddy-brown fluid were spurting up in noisy jets out of the machine.")]),
 ("p21","The others come","square",["R1","R2"],"top","STEAM",
  "A man standing knee-deep near the towing path shouts and points upriver, his words lost in the noise. The narrator, chest-deep in the steaming water, has turned to look back. Through the thinning steam four fighting machines come with gigantic strides down the riverbank straight towards us, one with its hood thrown back as if howling. Far behind them, small flashes of gunfire from the village.",
  "Medium shot over the narrator's shoulder, the pointing man to one side, the four machines rising grey and enormous in the steam behind.",
  [C("My attention was diverted from this death flurry by a furious yelling, like that of the thing called a siren in our manufacturing towns."),
   C("Looking back, I saw the other Martians advancing with gigantic strides down the riverbank from the direction of Chertsey."),
   C("The Shepperton guns spoke this time unavailingly.")]),
 ("p22","Figures of grey","tall",["R2","R9"],"top","STEAM, with FIRE",
  "A whirling white fog of steam fills the whole scene. Through it, dim and enormous, like pale grey shadows: two fighting machines stoop low over the frothing wreck of their comrade in the river. Two more stand in the water beyond them, each holding a boxy metal case high on a jointed arm; from the cases, thin straight beams strike down at the far bank this way and that, and wherever they touch, houses and trees burst into flame.",
  "Low shot from the water, the machines rising the full height of the frame, only silhouettes in the steam, magnified by the mist, the fires small and sharp behind.",
  [C("Then I saw them dimly, colossal figures of grey, magnified by the mist."),
   C("The generators of the Heat-Rays waved high, and the hissing beams smote down this way and that.")]),
 ("p23","The Ray comes leaping","wide",["R1","R8"],"top","STEAM, with FIRE",
  "The narrator stands breast-high in steaming water, seen from behind and a little to one side, dumbfounded. Ahead of him along the riverbank, houses cave in and dart out flames, and the trees turn to fire. Tiny figures scramble out of the river through the reeds and run to and fro on the towing path. A line of blinding white flashes comes leaping along the path towards him, and where it crosses the river the water rises in a long boiling ridge crested with steam.",
  "Wide shot over the narrator's shoulder, the line of white flashes running from the far distance straight towards the foreground.",
  [C("Then suddenly the white flashes of the Heat-Ray came leaping towards me."),
   C("It swept across the river to Shepperton, and the water in its track rose in a boiling weal crested with steam.")]),
 ("p24","The scalding wave","square",["R1"],"top","STEAM",
  "A huge steaming wave breaks over the narrator from behind. He staggers through leaping, hissing water towards the shore, half blind, one forearm across his eyes, his mouth open in a cry, his soaked clothes plastered to him, his hair in his face. The gravel bank is just ahead of him.",
  "Close shot from the shore, the narrator coming straight towards us, the wave rearing white behind his shoulders.",
  [C("In another moment the huge wave, well-nigh at the boiling-point had rushed upon me."),
   C("I screamed aloud, and scalded, half blinded, agonised, I staggered through the leaping, hissing water towards the shore."),
   C("Had my foot stumbled, it would have been the end.")]),
 ("p25","The foot","wide",["R1","R2"],"top","STEAM",
  "The narrator lies face down, helpless, on a broad bare spit of loose gravel running out into the river, one arm stretched in front of him. A few yards beyond his head, the colossal metal foot of a fighting machine drives straight down into the gravel, scattering stones in a ring; the jointed leg rises out of the top of the frame into the steam. Nothing else of the machine is seen.",
  "Ground-level shot along the gravel, the narrator's head and hand near us, the foot huge and sharp just behind him.",
  [C("I fell helplessly, in full sight of the Martians, upon the broad, bare gravelly spit. I expected nothing but death."),
   C("I have a dim memory of the foot of a Martian coming down within a score of yards of my head, driving straight into the loose gravel, whirling it this way and that and lifting again;")]),
 ("p26","By a miracle","wide",["R1","R2","R9"],"top","STEAM, with FIRE",
  "Far away across a vast space of river and flat meadow, four fighting machines walk off in a close group, carrying between them the limp wreckage of the fifth, its long legs trailing. They are pale and faint through veils of smoke and steam, growing small. Behind them the riverside burns. In the near foreground, the narrator on the gravel has raised himself on one arm, watching them go.",
  "Very wide, very still shot from the gravel spit, the narrator small and dark at one lower corner, the four machines distant in the haze.",
  [C("of a long suspense, and then of the four carrying the debris of their comrade between them, receding interminably, as it seemed to me, across a vast space of river and meadow."),
   C("And then, very slowly, I realised that by a miracle I had escaped.")]),
 ("p27","The drifting boat","wide",["R1"],"top","DAY, with FIRE",
  "A hot, still, windless afternoon. A very small rowing boat with no oars drifts down the wide river through wisps of steam. In it the narrator, stripped to his trousers, scalded and smoke-blackened, paddles weakly with his bare hands and looks back over his shoulder. On the bank a row of riverside houses burns quietly with nobody near them, thin threads of flame and smoke going straight up into the empty sky.",
  "Wide shot from the opposite bank, the boat small in the middle of the river, the burning houses reflected in the water.",
  [C("There were no oars in the boat, but I contrived to paddle, as well as my parboiled hands would allow, down the river towards Halliford and Walton."),
   C("It was strange to see the place quite tranquil, quite desolate under the hot blue sky, with the smoke and little threads of flame going straight up into the heat of the afternoon.")]),
 ("p28","What does it mean?","tall",["R1","R10"],"top","SUNSET",
  "Sunset at the edge of a meadow, in the shadow of a hedge. The narrator, bare-chested, scalded, his face and shoulders blackened by smoke, has just sat up in the long grass. Beside him sits a young curate in soot-smudged shirt sleeves, hugging his knees, his pale clean-shaven face turned up, staring blankly at the sky. Above them a mackerel sky: rows and rows of small soft clouds across the middle of the frame, thinning to plain sky at the top. Low on the horizon, smoke.",
  "Two-shot from the meadow, the two seated figures low in the frame, the sky filling the upper two-thirds.",
  [C("I became aware of him as a seated figure in soot-smudged shirt sleeves, and with his upturned, clean-shaven face staring at a faint flickering that danced over the sky."),
   S("narrator", "Have you any water?"),
   S("curate", "You have been asking for water for the last hour."),
   S("curate", "What does it mean? What do these things mean?")]),
]

# id, name, file stem, status ("pilot" = reuse the sheet already made, "new" = make it now), prompt
REFS = [
 ("R1","The narrator","wotw-ref-narrator","pilot", None),
 ("R2","The fighting machine","wotw-ref-machine","pilot", None),
 ("R3","The artilleryman","wotw-ref-artilleryman","pilot", None),
 ("R5","The narrator's house","wotw-ref-house","pilot", None),
 ("R6","Maybury Hill and the country","wotw-ref-country","pilot", None),
 ("R7","The soldiers and the guns","wotw2-ref-army","new",
  "Reference sheet for the British army of 1898 as it appears in this story. Three studies on one sheet, spaced well apart. Left: a young hussar lieutenant on horseback, with a neat moustache and an eager face, in a dark blue tunic with rows of braid across the chest, a fur busby cap, a sword and riding boots. Middle: a twelve-pounder field gun of the Royal Horse Artillery, a slim steel barrel on a two-wheeled wooden carriage with a long trail, with three gunners in dark blue standing by it. Right: an ammunition waggon with its team of two horses. Realistic and exact, like a plate in a military handbook. Landscape 3:2, plain paper background."),
 ("R8","Shepperton Lock and the river","wotw2-ref-river","new",
  "Reference sheet for the place where most of this episode happens: the River Thames near Shepperton Lock, Surrey, on a hot Sunday in June 1898. One wide view from the near bank, drawn clearly, like a map of the place. Near bank, in the foreground: a gravelly beach sloping into shallow water, with a long bare spit of gravel running out on the left where a smaller river joins; a few rowing boats pulled up; a towing path with reeds. The river: broad, low and calm, with one big flat ferry-boat. Far bank: a riverside inn with a lawn down to the water; behind it, above tall elms, the square stone tower of a village church; and the roofs of a small village to the right of the tower. Far left, upriver: flat meadows with grazing cows and rows of pollard willows, running away to a low line of trees. Then, below it on the same sheet, the same view again filled with white steam, the far bank only a pale grey silhouette. No people. Landscape 3:2."),
 ("R9","The machine in battle","wotw2-ref-battle","new",
  "Reference sheet: the Martian fighting machine in battle. I have attached its first reference sheet; keep the machine exactly as it is there. Three studies on one sheet, spaced well apart. Left: the machine wading knee-deep in a river, one thin jointed arm holding up the Heat-Ray: a boxy metal case with a short funnel at the front, like a heavy lantern or a plate camera. Middle: the same machine with its hood blown away, only a torn, smoking metal stump left on top of the body, the three legs staggering, the case still held stiffly up. Right: the wrecked machine lying on its side half under water, legs bent and tangled, tentacles trailing, steam rising. It always has exactly three legs and never a face. Landscape 3:2, plain paper background."),
 ("R10","The curate","wotw2-ref-curate","new",
  "Reference sheet for the curate. A young Church of England curate of about 28, in 1898. Slight and soft; a clean-shaven, fair, weak face with a receding chin; crisp, almost flaxen curls lying low on his forehead; rather large, pale, blankly staring eyes; thin white hands. He has lost his coat: black clerical waistcoat and trousers, a white clerical collar, and soot-smudged white shirt sleeves. Show him three times on one sheet, spaced apart: sitting on the ground hugging his knees with his face turned up to the sky; standing and pointing with one lean finger, his eyes wild; and a head-and-shoulders portrait. Realistic proportions. Landscape 3:2, plain paper background."),
]

SETUP = """You are illustrating a wordless comic adapted from H. G. Wells's The War of the Worlds (1898), set in Surrey, England, on a hot Sunday in June 1898. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: a fine late-Victorian wood engraving or etching, like the full-page plates in an 1890s illustrated magazine. Everything is built from fine engraved lines: close parallel hatching, cross-hatching, stippling, and white lines cut out of solid black. Crisp, confident contours; realistic anatomy and proportions; careful perspective. Printed in black ink on warm off-white paper.
3. It must never look cartoonish or like a modern comic: no bold outlines, no exaggerated faces or big eyes, no flat digital colour, no soft airbrush glow, no painterly brushwork, no grey wash, no 3D render.
4. Light: I will give each panel one light key.
   DAWN: cold grey first light, with a little red in the smoke.
   DAY: a clear summer morning; the sky left as open paper, fine light hatching, short soft shadows. No colour at all.
   NOON: hot, bright midday; strong small shadows, glitter on water and metal. A thin pale gold tint in the sky and on the sunlit water, and nothing else.
   STEAM: scalding white steam fills the air; near things are sharp and black, and everything beyond a few yards is a pale grey silhouette drawn in light broken lines. No colour at all.
   SUNSET: low warm evening light, long shadows, with a thin rose tint in the sky.
   If a key says "with FIRE", add a thin red-orange tint in the flames only. If it says "with RED-BROWN", add a thin rust tint where I say.
5. Colour: black ink and paper tone only, EXCEPT the colour named in the light key, laid on thinly like a single printed tint over the engraving. Never full colour.
6. Daylight is drawn the engraver's way: bright things are bare paper, and shade is made of lines. Do not darken a daytime scene into dusk.
7. Period: 1898 England. Horse-drawn carts, rowing boats, straw boaters, bonnets and long skirts, flat caps, tweed, high collars, brick villas, pine woods. No modern objects.
8. The Martian fighting machine always matches its reference sheet: three legs, a turning hood with no face, hanging steel tentacles. Never a robot with arms or a face. It is colossal: many times taller than a house, so people beside it are tiny.
9. The Heat-Ray is not a coloured laser. It is a thin, perfectly straight beam left as bare white paper, nearly invisible, with white flashes, flame and smoke where it strikes.
10. Violence is shown with Victorian restraint: no blood, no gore, no bodies. Shock is shown in poses and faces.
11. Absolutely no text of any kind: no letters, numbers, signatures, captions, speech bubbles, borders or panel frames.
12. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain sky, plain water, plain steam or plain ground, with nothing important in it.
13. When I attach reference sheets, keep those characters, the machine and the places exactly as they look there.

Reply "Ready" and wait for my first request."""

SHAPE_ASK = {"wide": "Landscape 3:2", "square": "Square 1:1", "tall": "Portrait 2:3"}
ZONE = {"top": "the top quarter", "middle": "a band across the middle", "bottom": "the bottom quarter"}
REFNAME = {r[0]: r[1] for r in REFS}
SPEAKERS = {"narrator": "The narrator", "artilleryman": "The artilleryman", "lieutenant": "The lieutenant of hussars",
            "oldman": "The old man with the orchids", "boatman": "A boatman", "woman": "A woman in the crowd",
            "jersey": "A man in a blue jersey", "curate": "The curate"}

def prompt(num, p):
    pid, beat, shape, refs, zone, light, see, shot, words = p
    return (f"Panel {num}. {SHAPE_ASK[shape]}. Light: {light}. {see} {shot} "
            f"Keep {ZONE[zone]} plain and empty for words. Victorian engraving style, no text.")

def word_line(w):
    if w["type"] == "caption": return f"*Caption:* {w['text']}"
    if w["type"] == "sfx": return f"*Sound:* {w['text']}"
    return f"**{SPEAKERS[w['speaker']]}:** {w['text']}"

def attach(refs): return ", ".join(f"{r} {REFNAME[r]}" for r in refs) or "nothing"

def build():
    w = lambda name, text: open(os.path.join(HERE, name), "w").write(text)
    # 1. panel prompts, one box each
    md = []
    for i, p in enumerate(PANELS, 1):
        part = next((t for t, s in PARTS if s == p[0]), None)
        if part: md.append(f"### {part}\n")
        if i in FRESH_CHAT: md.append("*Fresh chat here: paste Prompt 0, then the sheets each panel lists.*\n")
        md.append(f"**{i}. {p[1]}{'' if p[1][-1] in '?!' else '.'}** Attach: {attach(p[3])}\n\n```\n{prompt(i, p)}\n```\n")
    w("episode-prompts.md", "\n".join(md))
    # 2. script table
    rows = ["| # | Shape | Light | Beat | Words |", "| --- | --- | --- | --- | --- |"]
    for i, p in enumerate(PANELS, 1):
        part = next((t for t, s in PARTS if s == p[0]), None)
        if part: rows.append(f"|  |  |  | **{part}** |  |")
        rows.append(f"| {i} | {p[2].capitalize()} | {p[5]} | {p[1]} | {' · '.join(word_line(x) for x in p[8])} |")
    w("episode-script.md", "\n".join(rows) + "\n")
    # 3. groups of seven, one copy box per group
    g = ["# War of the Worlds episode 2, \"Against the Lightning\": panel prompts in groups of seven\n",
         "Start each group in a fresh chat: paste Prompt 0 first, then attach the sheets listed for that group, then paste the box.\n"]
    chunks = [PANELS[i:i + 7] for i in range(0, len(PANELS), 7)]
    for n, ch in enumerate(chunks):
        a = n * 7 + 1
        used = [r[0] for r in REFS if any(r[0] in p[3] for p in ch)]
        g.append(f"## Panels {a} to {a + len(ch) - 1}\n")
        g.append(f"Attach: {attach(used)}\n")
        g.append("```\n" + "\n\n".join(prompt(a + k, p) for k, p in enumerate(ch)) + "\n```\n")
        if n < len(chunks) - 1: g.append("\n&\n\n")
    w(f"{PREFIX}-prompts-groups.md", "\n".join(g))
    # 4. setup prompt and the new reference sheets
    s = ["# War of the Worlds episode 2: Prompt 0 and the new reference sheets\n", "## Prompt 0: the house style\n",
         "```\n" + SETUP + "\n```\n", "## New reference sheets\n"]
    for r in REFS:
        if r[3] == "new":
            extra = " Attach: R2 The fighting machine" if r[0] == "R9" else ""
            s.append(f"**{r[0]}. {r[1]}.**{extra}\n\n```\n{r[4]}\n```\n")
    w(f"{PREFIX}-setup-and-sheets.md", "\n".join(s))

def make_comic(base_path, out_path):
    """Write comic.json for the reader, borrowing the look (theme, fonts, colours) of episode 1.
    Word boxes are first-pass defaults; they get tuned once real art is in."""
    old = json.load(open(base_path))
    c = {k: copy.deepcopy(v) for k, v in old.items() if k in ("author", "source", "work", "formatVersion", "theme", "ambient")}
    c = {"slug": SLUG, "title": "Against the Lightning",
         "series": "The War of the Worlds, Book One, Chapters XII and XIII", **c}
    c["style"] = "Victorian engraving in broad daylight, then steam"
    c["artFolder"] = f"source-art/{SLUG}"
    c["episode"] = 2
    c["theme"]["atmosphere"] = "fog"
    c["theme"]["tagline"] = "Black ink in broad daylight"
    c["parts"] = [{"title": t, "start": s} for t, s in PARTS]
    c["blurb"] = ("On a hot Sunday morning the guns are waiting in the meadows, and the people of Weybridge still think "
                  "it an outing. At Shepperton Lock one shell finds its mark, and the river boils for it.")
    c["speakers"] = SPEAKERS
    c["voices"] = {"narrator": "The narrator, remembering"}
    c["refs"] = [{"id": r[0], "name": r[1], "file": r[2] + ".png"} for r in REFS]
    SPOTS = [((5, 4, 46), (23, 31)), ((49, 21, 46), (77, 48)), ((5, 38, 46), (23, 65)), ((49, 55, 46), (77, 82))]
    panels = []
    for p in PANELS:
        pid, beat, shape, refs, zone, light, see, shot, words = p
        ws, n = [], 0
        for x in copy.deepcopy(words):
            if x["type"] == "caption":
                x["box"] = {"band": x.pop("band", "bottom" if zone == "bottom" else "top"), "x": 3, "w": 67}
            elif x["type"] == "sfx":
                x["box"] = {"x": 52, "y": 30, "w": 44, "rotate": -6}
            else:
                (bx, by, bw), (tx, ty) = SPOTS[min(n, 3)]
                x["box"] = {"x": bx, "y": by, "w": bw}
                x["tail"] = {"x": tx, "y": ty}
                n += 1
            ws.append(x)
        panels.append({"id": pid, "beat": beat, "file": f"{PREFIX}-{pid}.png", "shape": shape,
                       "aspect": {"wide": "3:2", "square": "1:1", "tall": "2:3"}[shape],
                       "refs": refs, "see": see, "shot": shot, "light": light,
                       "quietZone": zone, "words": ws, "media": None})
    c["panels"] = panels
    with open(out_path, "w") as f:
        json.dump(c, f, indent=2, ensure_ascii=False); f.write("\n")
    return c

if __name__ == "__main__":
    build()
    base = os.path.join(HERE, "..", "wotw-storm", "comic.json")
    make_comic(base, os.path.join(HERE, "comic.json"))
    print(len(PANELS), "panels")

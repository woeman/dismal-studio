# Source of truth for Odyssey episode 0 (order 5), "The Lotus-Eaters" (Book IX, from the start up to the land of the Cyclopes). Comes before Noman.
# Written by Grok, pasted in by Will 2026-12-10. Claude's review edits: p01/p02 tightened (no fragment balloons), p03 runs on into p04,
# p25/p26 keep Butler's "munching lotus" sentence (was cut), p28 ends before "the land of the lawless and inhuman Cyclopes" so
# Noman's first caption picks it up. R6 file name corrected to odyssey-ref-ship (the real file).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Feast", "p01"), ("II. The Cicons", "p10"), ("III. The Lotus", "p19")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R37","R39","R40"],"top",
  "The great hall of King Alcinous at night, lit by torches on stands. Odysseus, bare-headed and bearded, has risen to his feet among the seated feasters and speaks with one hand held out towards the blind bard Demodocus, who sits against a column with his lyre. King Alcinous and Queen Arete sit at the head of the hall.",
  "Side-on and wide: the long tables and guests across the picture, Odysseus standing in the middle, the bard at one side, the king and queen at the other.",
  [S("odysseus","King Alcinous, it is a good thing to hear a bard with such a divine voice as this man has.")]),
 ("p02","wide",["R37","R40"],"top",
  "The feast in the great hall: guests sitting in orderly rows along long tables loaded with bread and roast meats, all turned to listen to Demodocus the blind bard, who plays his lyre against the column. A young cup-bearer fills a guest's cup from a jug.",
  "Side-on and wide: the rows of listening guests and laden tables across the picture, the cup-bearer in the middle, the bard at one edge.",
  [S("odysseus","There is nothing better or more delightful than when a whole people make merry together, with the guests sitting orderly to listen."),
   S("odysseus","This is indeed as fair a sight as a man can see.")]),
 ("p03","square",["R37","R39"],"top",
  "Odysseus, standing, turns from the bard to King Alcinous, his face grave and tired. Alcinous, grey-bearded, leans forward on his seat, waiting.",
  "Side-on, Odysseus standing at one side, the seated king at the other.",
  [S("odysseus","Now, however, since you are inclined to ask the story of my sorrows, and rekindle my own sad memories in respect of them,")]),
 ("p04","square",["R39"],"top",
  "Close on Odysseus, bare-headed: a strong bearded face, eyes lowered and wet, one hand resting on his breast.",
  "Close-up, profile, head and shoulders.",
  [S("odysseus","I do not know how to begin, nor yet how to continue and conclude my tale, for the hand of heaven has been laid heavily upon me.")]),
 ("p05","square",["R37","R39"],"top",
  "Odysseus, standing, opens both hands towards King Alcinous and Queen Arete, who sit side by side listening. A torch burns on a stand between them.",
  "Side-on, Odysseus standing at one side, the king and queen seated at the other.",
  [S("odysseus","Firstly, then, I will tell you my name that you too may know it, and one day, if I outlive this time of sorrow, may become my guests though I live so far away from all of you.")]),
 ("p06","tall",["R39"],"top",
  "Odysseus stands up at full height in the middle of the hall, bare-headed, one hand on his breast. Below him, small, the seated guests turn their faces up to him.",
  "Tall: Odysseus standing full length in the middle, the heads of the listeners along the bottom.",
  [S("odysseus","I am Odysseus son of Laertes, renowned among mankind for all manner of subtlety, so that my fame ascends to heaven.")]),
 ("p07","wide",[],"top",
  "A memory, drawn in thin pale cream outline only: a rocky island low on a sea of curling waves, with one high forested mountain, goats on its slopes, and a small house with smoke rising from its roof.",
  "Side-on and wide: the island across the middle, the mountain at one side, sea along the bottom. All in pale outline.",
  [C("I live in Ithaca, where there is a high mountain called Neritum, covered with forests."),
   C("It is a rugged island, but it breeds brave men, and my eyes know none that they better love to look upon.")]),
 ("p08","square",["R37","R39"],"top",
  "Odysseus sits again beside Alcinous and speaks quietly, looking past him into the dark. The king listens, still.",
  "Side-on, the two men seated close, Odysseus at one side, the king at the other.",
  [S("odysseus","There is nothing dearer to a man than his own country and his parents, and however splendid a home he may have in a foreign country, if it be far from father or mother, he does not care about it.")]),
 ("p09","square",["R37","R39"],"top",
  "Odysseus leans forward on his seat, hands open, beginning his story. Around him the feasters have fallen silent, cups forgotten in their hands.",
  "Side-on, Odysseus leaning forward at one side, two or three silent listeners at the other.",
  [S("odysseus","Now, however, I will tell you of the many hazardous adventures which by Zeus's will I met with on my return from Troy.")]),
 # ---- Part II
 ("p10","wide",["R1","R3","R6"],"top",
  "A memory of the sailing from Troy, drawn in thin pale cream outline only: a line of black ships with square sails set, rowing out from a long beach across rows of curling waves. On the shore behind them the walls and towers of Troy burn, smoke rising into the sky. Odysseus in his pointed felt cap stands in the stern of the leading ship.",
  "Side-on and very wide: the burning city at one edge, the ships stretching across the sea towards the other edge. All in pale outline.",
  []),
 ("p11","wide",["R1","R3","R6"],"top",
  "Ships drawn up on a beach below a walled hill town. Smoke rises from inside the walls. Odysseus's men come down the slope towards the ships driving sheep and oxen and carrying jars and bundles; Odysseus in his felt cap leads them with his spear.",
  "Side-on: the town on its hill at one side, the men coming down across the middle, the beached ships at the other side.",
  [C("When I had set sail thence the wind took me first to Ismarus, which is the city of the Cicons."),
   C("There I sacked the town and put the people to the sword.")]),
 ("p12","square",["R1","R3"],"top",
  "Evening on the beach, round a fire where sheep are roasting. Two of the men, laughing, lift wine cups and wave Odysseus away. Odysseus stands over them pointing urgently back to the ships.",
  "Side-on, Odysseus standing and pointing at one side, the two seated drinkers by the fire at the other.",
  [C("I then said that we had better make off at once, but my men very foolishly would not obey me, so they staid there drinking much wine and killing great numbers of sheep and oxen on the sea shore.")]),
 ("p13","tall",["R60"],"top",
  "Night on a high hill inland. A Cicon warrior in a crested helmet stands on the summit with one arm raised, shouting into the dark. Far below, up the slope, a long line of torches and armed men with spears is climbing towards him.",
  "Tall: the shouting warrior at the top of the hill in the upper middle, the torch-lit line winding up from the bottom.",
  [C("Meanwhile the Cicons cried out for help to other Cicons who lived inland."),
   C("These were more in number, and stronger, and they were more skilled in the art of war.")]),
 ("p14","wide",["R60"],"top",
  "Dawn on a plain by the sea. The whole plain is filled with Cicon warriors on foot and in two-horse chariots, so many and so close that their crests and spears stand together like a field of leaves.",
  "Wide and side-on: rank behind rank of the Cicon host from edge to edge, a strip of sea at the bottom.",
  [C("In the morning, therefore, they came as thick as leaves and bloom in summer, and the hand of heaven was against us, so that we were hard pressed.")]),
 ("p15","wide",["R1","R3","R60"],"top",
  "The battle by the ships, as on a vase: a line of Odysseus's men behind round shields, spears levelled, facing a line of Cicons with spears and chariots. Odysseus in his felt cap is in the front of his line. Spears cross in the air; no one is shown wounded.",
  "Side-on and balanced: Odysseus's line at one side with the ships behind, the Cicons at the other side, the crossing spears in the middle.",
  [C("They set the battle in array near the ships, and the hosts aimed their bronze-shod spears at one another."),
   C("So long as the day waxed and it was still morning, we held our own against them.")]),
 ("p16","square",["R1","R3","R6"],"top",
  "Sunset. Odysseus stands in the stern of a ship that is already afloat and reaches down to haul a last man up over the side. The low sun is a plain disc behind them.",
  "Side-on, close on the stern: Odysseus leaning down, the man climbing up, the sun behind.",
  [C("As the sun went down, towards the time when men loose their oxen, the Cicons got the better of us, and we lost half a dozen men from every ship we had.")]),
 ("p17","square",["R1","R3","R6"],"top",
  "Out at sea. Odysseus stands at the stern with both hands cupped to his mouth, calling back across the water towards the shore. The men at the oars sit with bowed heads.",
  "Side-on, Odysseus calling at one side, the bowed rowers along the bottom.",
  [C("Thence we sailed onward with sorrow in our hearts, but glad to have escaped death."),
   C("Nor did we leave till we had thrice invoked each one of the poor fellows who had perished by the hands of the Cicons.")]),
 ("p18","tall",["R6","R8"],"bottom",
  "The North wind, a winged man with puffed cheeks, flies down out of a black sky and blows on a single ship. The ship heels over on great curling waves, its sail bellying and tearing.",
  "Tall: the wind figure large in the top half, the small heeling ship in the middle, waves below it.",
  [C("Then Zeus raised the North wind against us till it blew a hurricane, so that land and sky were hidden in thick clouds, and night sprang forth out of the heavens.")]),
 # ---- Part III
 ("p19","wide",["R1","R3","R6"],"top",
  "The ships in the storm with bare masts, their torn sails taken down. The men pull at the oars with all their strength towards a dark shore. Odysseus in his felt cap stands at the steering oar.",
  "Side-on and wide: the rowing ships across the waves, the shore at one edge.",
  [C("We let the ships run before the gale, but the force of the wind tore our sails to tatters, so we took them down for fear of shipwreck, and rowed our hardest towards the land.")]),
 ("p20","tall",["R1","R3","R6"],"top",
  "Morning on a beach after the storm. Worn-out men, some still lying on the sand, haul on ropes to raise a ship's mast, which rises straight up towards the sky. Odysseus in his felt cap pulls on a rope with them.",
  "Tall: the rising mast running up the middle of the picture, the hauling men and the beached ship along the bottom.",
  [C("There we lay two days and two nights suffering much alike from toil and distress of mind, but on the morning of the third day we again raised our masts, set sail, and took our places.")]),
 ("p21","wide",["R1","R6"],"top",
  "A single ship being driven out past a great rocky headland, its sail full, the waves running the wrong way. Odysseus in his felt cap stands at the stern looking back over his shoulder at the headland and the land beyond it, homeward.",
  "Side-on and wide: the headland at one edge, the ship being carried towards the open sea at the other.",
  [C("I should have got home at that time unharmed had not the North wind and the currents been against me as I was doubling Cape Malea, and set me off my course hard by the island of Cythera.")]),
 ("p22","tall",["R6"],"top",
  "One small ship alone on endless rows of curling waves, under a night sky full of stars and a thin crescent moon. No land anywhere.",
  "Tall: the ship small near the bottom, the empty waves and the high starry sky above it.",
  [C("I was driven thence by foul winds for a space of nine days upon the sea.")]),
 ("p23","wide",["R6","R61"],"top",
  "Noon. The ships come in to a calm, warm shore. Along the beach and up the low hills grow lotus trees and great flowers, and among them a few gentle people sit at ease, watching the ships arrive without alarm.",
  "Side-on and wide: the ships at one edge, the flowering shore across the rest of the picture.",
  [C("On the tenth day we reached the land of the Lotus-eaters, who live on a food that comes from a kind of flower.")]),
 ("p24","square",["R1","R3"],"top",
  "On the beach beside the ships, Odysseus in his felt cap points inland. Two of his men and a third, an older man with a herald's staff, set off up the shore.",
  "Side-on, Odysseus pointing at one side, the three men walking away towards the other.",
  [C("When they had eaten and drunk I sent two of my company to see what manner of men the people of the place might be, and they had a third man under them.")]),
 ("p25","wide",["R3","R61"],"top",
  "Under the lotus trees, the smiling Lotus-eaters, unarmed and in soft robes, offer the three sailors flowers and fruit from baskets. One sailor has already taken a fruit and lifts it to his mouth.",
  "Side-on and wide: the three sailors at one side, the Lotus-eaters and their trees across the rest.",
  [C("They started at once, and went about among the Lotus-eaters, who did them no hurt, but gave them to eat of the lotus.")]),
 ("p26","square",["R3","R61"],"top",
  "Close on one of the sailors lying back against a lotus tree, a half-eaten fruit in his hand, eyes half closed, smiling, his spear dropped in the grass beside him.",
  "Close-up, side-on, the sailor's head and shoulders against the tree trunk.",
  [C("Those who ate of it left off caring about home, and did not even want to go back and say what had happened to them, but were for staying and munching lotus with the Lotus-eaters without thinking further of their return.")]),
 ("p27","square",["R1","R3","R6"],"top",
  "On the deck of a ship, Odysseus in his felt cap is tying a weeping sailor to the bench with a rope while another bound man reaches back towards the shore, crying.",
  "Side-on, Odysseus bending over the bench, the two weeping men at the other side.",
  [C("Nevertheless, though they wept bitterly I forced them back to the ships and made them fast under the benches."),
   C("Then I told the rest to go on board at once, lest any of them should taste of the lotus.")]),
 ("p28","wide",["R1","R3","R6"],"top",
  "Dawn. The ships row across a calm sea. Ahead lies a wooded island, and beyond it a high, wild coast of mountains with cave mouths, where thin columns of smoke rise from the hilltops. Odysseus in his felt cap stands in the bow, looking at it.",
  "Side-on and wide: the ships at one edge, Odysseus in the leading bow, the island and the smoking mountains filling the far side.",
  [C("So they took their places and smote the grey sea with their oars."),
   C("We sailed hence, always in much distress.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R8","The winds and the sack","winds-ref-winds",True,""),
 ("R37","Alcinous and Arete","nausicaa-ref-king-queen",True,""),
 ("R39","Odysseus among the Phaeacians","nausicaa-ref-odysseus",True,""),
 ("R40","Demodocus the bard","nausicaa-ref-bard",True,""),
 ("R60","The Cicons","lotus-ref-cicons",False,
  "Reference sheet for the Cicons, the warlike people of Ismarus on the coast of Thrace. Grown men, strong and bearded, in short tunics with bronze breastplates, greaves and tall crested helmets with cheek-pieces, carrying round shields and long spears; their shields have plain painted rims and no devices. Show three views, side-on: one warrior standing with spear and shield; a warrior shouting with one arm raised; and a light two-horse chariot with a driver and a spearman. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R61","The Lotus-eaters and their land","lotus-ref-lotus-eaters",False,
  "Reference sheet for the Lotus-eaters and their country. Left: two of the Lotus-eaters, a man and a woman of no fixed age, slim and gentle, smiling and sleepy-eyed, in long soft robes with flowers in their hair, unarmed, one holding out a basket of round lotus fruit and the other a lotus flower. Right: their shore, a warm, low coast with lotus trees: smooth trunks, broad leaves, large open flowers and clusters of round fruit, the grass beneath scattered with fallen flowers. Landscape 3:2. Greek red-figure vase style, no text."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book IX: Odysseus, a guest at the Phaeacian court, praises the feast and the bard, tells his name and begins his story: the sailing from Troy, the raid on the Cicons, the storm off Cape Malea and the land of the Lotus-eaters. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. The first part is inside a king's great hall at night: columns, torches, long tables. The rest is coast and open sea: black ships with oars and one square sail, beaches, a walled hill town, a plain, a warm shore of lotus trees. The sea is always rows of stylised curling waves.
5. Odysseus is a strong, compact, bearded man of about forty. In the king's hall he is bare-headed; in the story he tells he always wears his pointed felt cap. Battle is shown as vase painters showed it: lines of shields and spears, clear and flat, no blood, no wounds, no gore. Everyone is fully clothed.
6. Memories, songs and stories being told are drawn in thin pale cream outline only, with no fill, like a faint drawing on the black. Real people are solid terracotta.
7. Night is shown by a lamp, a torch, a fire, stars or a crescent moon, never by glow. Nothing glows.
8. Winds are small winged men, never clouds. The Lotus-eaters are gentle, smiling people, not monsters, and the lotus is flowers and round fruit on trees, nothing magical-looking.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-lotus", "prefix": "lotus", "title": "The Lotus-Eaters", "series": "The Odyssey, Book IX", "order": 5,
 "blurb": ("At a king's feast a nameless guest praises the bard and the laden tables, then tells who he is and where he lives. Then he tells where the gods have driven him, beginning with a raid that went wrong and a shore where men forget their homes."),
 "speakers": {"odysseus": "Odysseus", "alcinous": "Alcinous"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

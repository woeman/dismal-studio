# Source of truth for Odyssey episode 2, "The Bag of Winds" (Book X: Aeolus and the Laestrygonians).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Keeper of the Winds", "p01"), ("II. In Sight of Home", "p09"), ("III. The Harbour", "p19")]

# id, shape, refs, quiet zone, what we see, shot, words
PANELS = [
 # ---- Part I
 ("p01","wide",["R6"],"top",
  "A fleet of twelve Greek ships under sail crosses a wide patterned sea in a long line, one ship leading. Dolphins leap beside them.",
  "Side-on, the ships small and overlapping like a frieze, the leading ship a little larger.",
  [C("Thence we went on to the Aeolian island, where lives Aeolus son of Hippotas, dear to the immortal gods.")]),
 ("p02","wide",["R6","R9"],"top",
  "A strange island that floats on the sea: sheer smooth cliffs ringed all round by a high wall of riveted metal plates, a palace roof showing above the wall. The ships, tiny, draw in beneath it.",
  "Side-on, the island in the middle like a great bowl resting on the waves, the ships small at one side.",
  [C("It is an island that floats, as it were, upon the sea, iron bound with a wall that girds it.")]),
 ("p03","wide",["R7","R9"],"top",
  "Inside the palace hall, a long feast. Old King Aeolus and his wife sit at the head; their grown sons and daughters recline on couches in pairs, the tables heaped with roast meat, a servant pouring wine.",
  "Side-on frieze of feasters, the king and queen at one end.",
  [C("Aeolus has six daughters and six lusty sons, and they all live with their dear father and mother, feasting and enjoying every conceivable kind of luxury.")]),
 ("p04","square",["R1","R7"],"top",
  "Odysseus sits on a stool in front of Aeolus's chair, telling his story with one hand raised. The old king leans forward to listen, chin on his fist. A cup stands forgotten on the small table between them.",
  "Side-on, the two figures facing each other.",
  [C("Aeolus entertained me for a whole month, asking me questions all the time about Troy."),
   C("When I said I must go, and asked him to further me on my way, he made no sort of difficulty.")]),
 ("p05","tall",["R7","R8"],"top",
  "Aeolus stands on a high rock with both arms raised in command. Small winged wind-spirits with puffed cheeks and streaming hair spiral down around him and dive, one after another, into the open mouth of a great ox-hide sack at his feet.",
  "Tall: the king in the middle, the winds circling down around him, the sack at the bottom.",
  [C("He flayed me a prime ox-hide to hold the ways of the roaring winds."),
   C("For Zeus had made him captain over the winds, and he could stir or still each one of them according to his own pleasure.")]),
 ("p06","square",["R1","R7","R8"],"top",
  "On the deck of the ship, Aeolus kneels and knots a bright silver cord round the neck of the bulging sack. Odysseus stands over him, watching closely.",
  "Side-on, close on the sack, the old king's hands and the two faces.",
  [C("He put the sack in the ship, and bound the mouth so tightly with a silver thread that not even a breath of a side-wind could blow from any quarter.")]),
 ("p07","wide",["R6","R8"],"top",
  "The fleet runs before the wind with every sail full. Behind the ships a single gentle winged youth, the West Wind, flies low over the waves and blows into the sails.",
  "Side-on, the ships racing one way across the panel, the wind-spirit behind them.",
  [C("The West wind, which was fair for us, did he alone let blow as it chose."),
   C("But it all came to nothing, for we were lost through our own folly.")]),
 ("p08","wide",["R1","R3","R6"],"top",
  "Night, shown by a thin crescent moon and a few stars. Odysseus stands alone at the stern, both hands gripping the steering oar, eyes fixed ahead. The crew sleep slumped over their oars. The tied sack lies at his feet.",
  "Side-on, the ship filling the width, Odysseus at the stern.",
  [C("Nine days and nine nights did we sail."),
   C("I never let the rudder out of my own hands, that we might get home the faster.")]),
 # ---- Part II
 ("p09","wide",["R1","R6"],"top",
  "Dawn. Ahead of the ship a rocky island rises from the sea: steep hills, olive trees, and on the slopes small fires with tiny figures tending them, thin smoke going straight up. At the stern Odysseus lifts his head towards it.",
  "Side-on: the stern of the ship and Odysseus at one side, the island across the rest.",
  [C("On the tenth day our native land showed on the horizon."),
   C("We got so close in that we could see the stubble fires burning.")]),
 ("p10","square",["R1","R8"],"top",
  "Odysseus has sunk down asleep at the stern, his head on his arm, one hand still resting on the steering oar. The tied sack sits beside him. Small in the distance behind him, the island with its fires.",
  "Side-on, close on the sleeping man and the sack.",
  [C("And I, being then dead beat, fell into a light sleep.")]),
 ("p11","square",["R3","R8"],"top",
  "Four crewmen huddle together in the middle of the ship, heads close, whispering. One jerks a thumb back towards the sleeping captain; another points at the bulging sack. Their faces are sour and greedy.",
  "Side-on group, the sack at one edge.",
  [S("men","See what fine prizes he is taking home from Troy, while we come back with hands as empty as we set out with.")]),
 ("p12","square",["R3","R8"],"top",
  "Close on the sack. Two pairs of hands pick at the silver cord round its neck, the knot already half undone. Eager faces crowd in at the edges. The sack bulges and strains.",
  "Close-up, the sack filling the lower middle.",
  [S("men","Quick, let us see how much gold and silver there is in the sack he gave him."),
   C("Thus they talked, and evil counsels prevailed.")]),
 ("p13","tall",["R3","R8"],"top",
  "The sack bursts open. A roaring column of winged wind-spirits, cheeks puffed and hair streaming, spirals up out of it. The men are flung backwards off their feet, and the sail tears loose.",
  "Tall: the open sack and the tumbling men at the bottom, the winds spiralling up through the middle.",
  [X("WHOOOSH"),
   C("They loosed the sack, whereupon the wind flew howling forth.")]),
 ("p14","wide",["R6","R8"],"top",
  "A storm. Huge curling waves toss the ships about like toys, sails torn, oars flying. Wind-spirits tear across the sky, blowing hard. Far behind at one edge, the island of home shrinks away, very small.",
  "Side-on, the ships tilted at wild angles among the waves.",
  [C("It raised a storm that carried us weeping out to sea, and away from our own country.")]),
 ("p15","square",["R1","R6"],"top",
  "Odysseus, awake now, stands gripping the ship's rail with both hands and stares down into the heaving sea beneath him, his cloak whipped out by the wind.",
  "Side-on, Odysseus large, the waves reaching up below him.",
  [C("Then I awoke, and knew not whether to throw myself into the sea, or to live on and make the best of it.")]),
 ("p16","wide",["R1","R3","R6"],"top",
  "Odysseus lies on the deck wrapped from head to foot in his cloak, his face covered, still as a dead man; his pointed cap lies on the planks beside him. Around him the crew sit with their heads in their hands. The ship drives on under a torn sail.",
  "Side-on, the wrapped figure lying along the deck, the mourning men around him.",
  [C("But I bore it, covered myself up, and lay down in the ship."),
   C("The men lamented bitterly as the fierce winds bore our fleet back to the Aeolian island.")]),
 ("p17","wide",["R1","R3","R7","R9"],"top",
  "The doorway of Aeolus's hall. Odysseus and two of his men sit low on the stone threshold with bowed heads and open hands, like beggars. Inside, the feasting family have stopped and turned to stare, their cups halted in the air.",
  "Side-on: the three men on the threshold at one side, the frozen feast at the other.",
  [S("household","Odysseus, what brings you here? What god has been ill-treating you?"),
   S("odysseus","My men have undone me; they, and cruel sleep, have ruined me. My friends, mend me this mischief, for you can if you will.")]),
 ("p18","tall",["R1","R7"],"top",
  "Aeolus has risen to his full height from his chair, one arm flung out pointing at the door, his face hard with anger and fear. At the bottom of the panel Odysseus, small, turns away with his head bowed.",
  "Tall: the king towering in the middle, Odysseus small below him.",
  [S("aeolus","Vilest of mankind, get you gone at once out of the island; him whom heaven hates will I in no wise help."),
   C("And with these words he sent me sorrowing from his door.")]),
 # ---- Part III
 ("p19","wide",["R3","R6"],"top",
  "A flat, dead-calm sea with no waves at all. The ships crawl across it under bare masts, sails furled. The rowers are bent double over their oars, exhausted, some collapsed where they sit.",
  "Side-on, the ships in a slow line, the water drawn as plain level bands.",
  [C("Thence we sailed sadly on till the men were worn out with long and fruitless rowing, for there was no longer any wind to help them."),
   C("On the seventh day we reached the rocky stronghold of Lamus: Telepylus, the city of the Laestrygonians.")]),
 ("p20","tall",["R6","R11"],"top",
  "A harbour shut in by towering sheer cliffs, with only a narrow gap between two headlands. Inside, on still flat water, eleven ships lie moored close together side by side. Outside the gap, alone, one ship is tied by a rope to a rock at the very end of the point.",
  "Tall: the cliffs rising up both sides like walls, the crowded ships in the middle, the single ship low at one side outside the gap.",
  [C("My captains took all their ships inside, and made them fast close to one another, for there was never so much as a breath of wind inside."),
   C("I kept my own ship outside, and moored it to a rock at the very end of the point.")]),
 ("p21","square",["R3","R10"],"top",
  "On a road outside a town, three crewmen stop a tall, strong young woman who carries a big water jar on her head; she stands a full head taller than the men. She points calmly up the road towards a great stone house.",
  "Side-on, the three men facing the young woman.",
  [S("men","Who is the king of this country, and over what kind of people does he rule?"),
   C("She was daughter to a Laestrygonian named Antiphates, and she directed them to her father's house.")]),
 ("p22","tall",["R3","R10"],"top",
  "The doorway of a huge stone house. In it stands the queen, a giantess as tall as the house itself, looking down. At her feet the three men, tiny, shrink back in horror, one of them dropping his staff.",
  "Full figure, the giantess filling the height, the men tiny at her feet.",
  [C("They found his wife to be a giantess as huge as a mountain, and they were horrified at the sight of her.")]),
 ("p23","wide",["R3","R10"],"top",
  "The giant king Antiphates strides in and snatches up one of the three men in his fist. The other two are already running flat out away down the road, looking back over their shoulders.",
  "Side-on frieze, stylised, no gore.",
  [C("She at once called her husband Antiphates, and forthwith he set about killing my men."),
   C("He snatched up one of them, and began to make his dinner off him then and there, whereon the other two ran back to the ships as fast as ever they could.")]),
 ("p24","wide",["R10","R11"],"top",
  "Antiphates stands at the cliff edge bellowing, his hands cupped round his mouth. All along the cliff top beyond him giants rise up in a long row, dozens of them, heaving boulders above their heads. Far below lie the moored ships.",
  "Side-on, the row of giants along the cliff top, the harbour small beneath.",
  [C("Antiphates raised a hue-and-cry after them, and thousands of sturdy Laestrygonians sprang up from every quarter: ogres, not men.")]),
 ("p25","tall",["R6","R10","R11"],"middle",
  "From the cliff tops the giants hurl boulders down into the harbour. Below, the trapped ships are smashed and tipped over, masts snapping, hulls driven into one another, men leaping into the water.",
  "Tall view: the giants throwing at the top, the broken ships at the bottom.",
  [X("KRAKK"),
   C("They threw vast rocks at us from the cliffs as though they had been mere stones, and I heard the horrid sound of the ships crunching up against one another.")]),
 ("p26","wide",["R3","R10"],"top",
  "At the water's edge giants wade among the wreckage with long fishing spears raised, like fishermen on a vase. Men swim and cling to broken planks and oars in the patterned water.",
  "Side-on frieze, stylised, the spears raised but not striking, no gore.",
  [C("And I heard the death cries of my men, as the Laestrygonians speared them like fishes and took them home to eat them.")]),
 ("p27","square",["R1","R3","R6"],"top",
  "At the bow of his ship, Odysseus swings his sword down on the taut mooring rope where it runs to the rock, cutting it through. Behind him his crew are already throwing themselves onto the oars.",
  "Side-on, Odysseus and the rope close, the rowers behind.",
  [C("I drew my sword, and cut the cable of my own ship."),
   S("odysseus","Row with all your might, if you too would not fare like the rest!")]),
 ("p28","wide",["R6"],"top",
  "One ship, alone and very small, rows away across a huge empty patterned sea. Behind it at the far edge stand the dark cliffs of the harbour. There is nothing else on the water.",
  "Wide and empty, the ship small at one side.",
  [C("As for the others, there was not one of them left."),
   C("Thence we sailed sadly on, glad to have escaped death, though we had lost our comrades.")]),
]

# id, name, file stem, already made for Noman?, prompt
REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R7","Aeolus and his household","winds-ref-aeolus",False,
  "Reference sheet for Aeolus, keeper of the winds, and his household. Aeolus is a tall, stately old king with a long pale beard and long hair bound by a narrow band, wearing a long pleated robe to his feet and a cloak over one shoulder, and carrying a tall staff. Show him three times on one sheet, side-on, spaced apart: standing with his staff; seated on a high-backed chair holding a wine cup; and standing with one arm flung out, pointing, in anger. Beside him, smaller, show his wife in a long dress and veil, and one grown son and one grown daughter reclining together on a feasting couch. Landscape 3:2."),
 ("R8","The winds and the sack","winds-ref-winds",False,
  "Reference sheet for the winds and the sack of winds. Left: a great bulging sack made from a whole ox-hide, its neck tied tight with a bright pale silver cord. Show it twice: tied shut and straining, and burst open with the cord flying loose. Right: the winds, drawn the way Greek vase painters drew them, as small winged men with puffed cheeks, wild streaming hair and short fluttering tunics, flying side-on. Show four of them, fierce and bearded, and one gentle beardless youth with larger wings, the West Wind. Landscape 3:2."),
 ("R9","Aeolus's island and hall","winds-ref-island",False,
  "Reference sheet for the floating island of Aeolus. Two views on one sheet. Left: the outside, a round island with sheer smooth cliffs, ringed all the way round by a high wall of riveted metal plates, a palace roof with columns showing above the wall; the island rests on a patterned sea as if floating. Right: the inside, a rich feasting hall with slender columns, couches with cushions, small three-legged tables heaped with food, large wine bowls, and a wide doorway with a raised stone threshold. No people. Landscape 3:2."),
 ("R10","The Laestrygonians","winds-ref-laestrygonians",False,
  "Reference sheet for the Laestrygonians, a race of man-eating giants. They are four times the height of a man, heavy and brutal, with thick necks, heavy jaws, shaggy manes of hair and TWO ordinary eyes (they are not Cyclopes). Show, side-on and spaced apart: King Antiphates, bearded, with a plain band round his head and a short kilt, bellowing with a hand cupped to his mouth; his wife the queen, a massive giantess in a long belted dress with her hair tied up; a giant lifting a boulder over his head; and a giant holding a long fishing spear. At one side show their daughter, who is only a head taller than a man, a strong young woman in a long dress carrying a big water jar on her head. Add one small standing man for scale. Landscape 3:2."),
 ("R11","The harbour of Telepylus","winds-ref-harbour",False,
  "Reference sheet for the harbour of the Laestrygonians. Two views on one sheet. Left: the harbour seen side-on, a pool of perfectly flat calm water walled in by towering sheer cliffs, with one narrow gap to the open sea between two headlands, and a single low rock at the tip of the outer point. Right: the cliff top above it, with a level road leading to a town of huge, rough stone houses with giant doorways, and a spring with a stone basin beside the road. No people, no ships. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book X: the bag of winds and the harbour of the giants. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground; some animals, rocks and ships may be solid black with scratched-in detail. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else. The silver cord on the sack is drawn in cream.
4. Period: Bronze Age Greece. Men in short tunics with bronze swords and beards. Odysseus always wears his pointed felt cap.
5. The winds are small winged men with puffed cheeks and streaming hair, as on Greek vases. Never draw wind as clouds, swirls of smoke or speed lines.
6. The Laestrygonians are giants four times the height of a man, with two ordinary eyes. They are not Cyclopes.
7. The sea is drawn as vase painters drew it: rows of stylised curling waves. Night is shown only by a thin crescent moon and a few small stars on the black ground.
8. Violence is shown the way vase painters did: clear, flat and stylised. No blood, no gore.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-winds", "prefix": "winds", "title": "The Bag of Winds", "series": "The Odyssey, Book X", "order": 20,
 "blurb": ("A king gives Odysseus every storm in the world, tied up in a sack. Ithaca is in sight, "
           "close enough to see the fires burning, when his crew decide to look inside."),
 "speakers": {"odysseus": "Odysseus", "men": "Odysseus's men", "aeolus": "Aeolus", "household": "Aeolus's household"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

# Source of truth for Odyssey episode 3, "Circe" (Book X: the Aeaean island).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Smoke in the Forest", "p01"), ("II. The Sty", "p09"), ("III. The Oath", "p18")]

# id, shape, refs, quiet zone, what we see, shot, words
PANELS = [
 # ---- Part I
 ("p01","wide",["R6"],"top",
  "A single Greek ship glides silently into a sheltered bay under a low, thickly wooded island. Its sail is furled, and the rowers sit slumped and still at their oars.",
  "Side-on, the ship small, the dark wooded shore rising behind it.",
  [C("We came to the Aeaean island, where Circe lives, a great and cunning goddess."),
   C("We brought our ship into a safe harbour without a word, for some god guided us thither.")]),
 ("p02","tall",["R1"],"top",
  "Odysseus stands on a high crag with his spear, one hand shading his eyes. Far below, from the middle of a dense forest that covers the island, one thin column of smoke rises straight up.",
  "Tall: Odysseus on the crag in the upper middle, the forest and the smoke below and beside him.",
  [C("Climbing to the top of a high look-out, I espied the smoke of Circe's house rising upwards amid a dense forest of trees.")]),
 ("p03","wide",["R1","R3","R6"],"top",
  "Odysseus comes down to the beached ship bent under a huge antlered stag slung round his neck, its four feet tied together, leaning on his spear as he walks. The hungry crew jump up from the sand and stare.",
  "Side-on, Odysseus and the stag at one side, the ship and the men at the other.",
  [C("Some god took pity upon my solitude, and sent a fine antlered stag right into the middle of my path."),
   S("odysseus","Look here, my friends, we are not going to die so much before our time after all.")]),
 ("p04","square",["R1","R3","R16"],"top",
  "Odysseus and Eurylochus stand facing each other, each with a group of men behind him. Between them a third man shakes a bronze helmet, and one pebble leaps out of it towards Eurylochus, who flinches.",
  "Side-on, the helmet in the middle.",
  [C("I divided them into two companies. I gave one company to Eurylochus, while I took command of the other myself."),
   C("Then we cast lots in a helmet, and the lot fell upon Eurylochus.")]),
 ("p05","wide",["R3","R16"],"top",
  "Eurylochus leads a long file of men away from the beach into tall dark trees. Some wipe their eyes; the last man looks back over his shoulder. At the edge of the panel the men left behind stand at the ship and weep too.",
  "Side-on procession, like a vase frieze, walking into the forest.",
  [C("So he set out with his twenty-two men, and they wept, as also did we who were left behind.")]),
 ("p06","wide",["R3","R13","R14"],"top",
  "A clearing in the forest, with a house of cut stone and tall doors. Wolves and lions come crowding round the men like dogs greeting their master, wagging their tails, rearing up to nuzzle them. The men stand frozen with fear, arms held high out of reach.",
  "Side-on frieze, men and tame beasts mixed together, the house at one side.",
  [C("There were wild mountain wolves and lions prowling all round it: poor bewitched creatures whom she had tamed by her enchantments."),
   C("They did not attack my men, but wagged their great tails, and rubbed their noses lovingly against them.")]),
 ("p07","square",["R3","R12","R13"],"top",
  "Seen through the open upper half of a doorway: Circe stands working at a tall upright loom, her head lifted, singing. Outside, in front of the door, three men stand listening, heads tilted; one raises a hand to call out.",
  "Side-on: the three men at one side, Circe and the loom framed by the doorway at the other.",
  [S("polites","There is some one inside working at a loom and singing most beautifully. Let us call her, and see whether she is woman or goddess.")]),
 ("p08","tall",["R3","R12","R13","R16"],"top",
  "Circe stands in her open doorway, smiling, one arm held out in welcome. The men file in past her. At the bottom corner of the panel Eurylochus alone hangs back, half hidden behind a tree trunk, watching.",
  "Tall: Circe in the doorway in the middle, the men going in, Eurylochus small behind the tree at the bottom.",
  [C("She came down, unfastened the door, and bade them enter. They, thinking no evil, followed her."),
   C("All except Eurylochus, who suspected mischief and staid outside.")]),
 # ---- Part II
 ("p09","wide",["R3","R12","R13"],"top",
  "Inside the hall the men sit in a row on benches and chairs, drinking greedily from wide cups. At one end Circe stirs a large mixing bowl with her wand, and with her other hand tips a small flask into it. She watches the men, not the bowl.",
  "Side-on frieze: Circe and the bowl at one end, the row of drinking men.",
  [C("She mixed them a mess with cheese, honey, meal and Pramnian wine, but she drugged it with wicked poisons to make them forget their homes.")]),
 ("p10","wide",["R3","R12","R14"],"top",
  "The famous vase scene. Circe stands with her wand raised. Before her the men are caught half changed: men's bodies with the heads of boars, one with a curling pig's tail, one dropping to all fours, cups falling from their hands.",
  "Side-on frieze, exactly like an ancient vase.",
  [C("When they had drunk, she turned them into pigs by a stroke of her wand.")]),
 ("p11","square",["R12","R14"],"top",
  "A stone pigsty. Circe leans over the wall scattering acorns from a basket. Inside, a crowd of bristly pigs; one stands apart with its head raised, looking straight out with sad, human eyes.",
  "Side-on, the pigs close, Circe above them.",
  [C("They were like pigs, head, hair, and all, and they grunted just as pigs do."),
   C("But their senses were the same as before, and they remembered everything.")]),
 ("p12","square",["R1","R16"],"top",
  "At the ship, Eurylochus has collapsed to his knees on the sand, his face in his hands, shaking. Odysseus grips him by both shoulders. Other men crowd round.",
  "Side-on, the two figures close, the ship's prow behind.",
  [S("eurylochus","They followed her into the house, and from that moment I saw them no more, for not one of them ever came out.")]),
 ("p13","square",["R1","R16"],"top",
  "Odysseus stands with his sword slung over his shoulder and his bow in his hand, already turned towards the forest. Eurylochus kneels and holds him back, both arms wrapped round his knees.",
  "Side-on, Odysseus standing, Eurylochus kneeling.",
  [S("eurylochus","Sir, do not force me to go with you. You will not bring one of them back, nor even return alive yourself."),
   S("odysseus","Stay where you are, then, eating and drinking at the ship. But I must go.")]),
 ("p14","tall",["R1","R15"],"top",
  "Among the tall trees a young god steps into Odysseus's path: Hermes, a beardless youth in a traveller's broad hat and winged sandals, holding a herald's wand. He takes Odysseus's hand in his own. Far off between the trunks, the stone house.",
  "Tall: the two figures face to face in the middle, tall tree trunks rising on both sides.",
  [S("hermes","My poor unhappy man, whither are you going over this mountain top, alone and without knowing the way?"),
   S("hermes","Your men are shut up in Circe's pigstyes, like so many wild boars in their lairs.")]),
 ("p15","square",["R1","R15"],"top",
  "Hermes stoops and pulls a small plant easily from the ground: a black root and a single milk-white flower. He holds it up to Odysseus, who reaches out an open hand for it.",
  "Side-on, close on the two hands and the plant, the two faces above.",
  [C("The root was black, while the flower was as white as milk. The gods call it Moly, and mortal men cannot uproot it."),
   S("hermes","When Circe strikes you with her wand, draw your sword and spring upon her as though you were going to kill her.")]),
 ("p16","square",["R1","R12","R13"],"top",
  "Odysseus sits on a fine chair with a footstool under his feet, drinking deep from a golden cup. Circe stands close in front of him, watching his face intently, her wand held ready behind her back.",
  "Side-on, the seated man and the standing woman.",
  [C("She set me on a richly decorated seat inlaid with silver, and mixed a mess in a golden goblet for me to drink."),
   C("But she drugged it, for she meant me mischief.")]),
 ("p17","wide",["R1","R12"],"top",
  "Circe brings her wand down on Odysseus's shoulder and points with her other arm towards the door. He sits exactly as he was, unchanged, looking calmly up at her over the rim of the empty cup.",
  "Side-on, the wand touching his shoulder, a wide gap of plain ground behind her pointing arm.",
  [C("When I had drunk it without its charming me, she struck me with her wand."),
   S("circe","There now, be off to the pigstye, and make your lair with the rest of them.")]),
 # ---- Part III
 ("p18","wide",["R1","R12"],"top",
  "Another famous vase scene. Odysseus springs up from the chair with his sword drawn. Circe recoils, her wand and the cup flying from her hands, her head turned back to look at him.",
  "Side-on, exactly like an ancient vase: Odysseus lunging from one side, Circe starting away at the other.",
  [C("But I rushed at her with my sword drawn, as though I would kill her."),
   C("Whereon she fell with a loud scream.")]),
 ("p19","square",["R1","R12"],"top",
  "Circe kneels and clasps Odysseus's knees with both arms, her face turned up to him in astonishment. He stands over her with the sword still in his hand. The wand lies on the floor.",
  "Side-on, close on the two figures.",
  [S("circe","Who and whence are you? How can it be that my drugs have no power to charm you?"),
   S("circe","Surely you can be none other than the bold hero Odysseus, who Hermes always said would come here some day.")]),
 ("p20","square",["R1","R12"],"top",
  "Odysseus stands with his sword lowered but still drawn, his other hand raised, demanding. Circe has risen and lifts her right hand high, palm open, swearing an oath.",
  "Side-on, the two figures facing each other, hands raised.",
  [S("odysseus","Circe, how can you expect me to be friendly with you when you have just been turning all my men into pigs? First take your solemn oath to plot no further harm against me."),
   C("So she swore at once, as I had told her.")]),
 ("p21","wide",["R1","R12","R13"],"top",
  "A rich table is set before Odysseus: bread, meat, golden cups, a maid pouring water into a basin. He sits with his chin on his fist and touches nothing. Circe leans towards him, one hand open, asking.",
  "Side-on, Odysseus seated and brooding at one side, Circe and the laden table at the other.",
  [S("circe","Odysseus, why do you sit like that as though you were dumb, gnawing at your own heart, and refusing both meat and drink?"),
   S("odysseus","If you want me to eat and drink, you must free my men, and bring them to me that I may see them with my own eyes.")]),
 ("p22","wide",["R12","R13","R14"],"top",
  "Circe, wand in hand, throws open the gate of the sty. The big hogs come out in a line and stand in the courtyard looking up at her.",
  "Side-on frieze: Circe at the open gate, the line of hogs facing her.",
  [C("She went straight through the court with her wand in her hand, and opened the pigstye doors."),
   C("My men came out like so many prime hogs, and stood looking at her.")]),
 ("p23","tall",["R3","R12","R14"],"top",
  "Circe pours ointment from a small jar over the hogs. The change is shown rising up the panel in three figures: at the bottom a hog; in the middle a man with a boar's head rearing upright, bristles dropping away; above, a tall, handsome young man standing straight, looking at his own hands.",
  "Tall: the three stages rising one above another, Circe at the side with her jar.",
  [C("She anointed each with a second drug, whereon the bristles fell off, and they became men again, younger than they were before, and much taller and better looking.")]),
 ("p24","wide",["R1","R3","R12"],"top",
  "The restored men crowd round Odysseus, seizing his hands, weeping and laughing at once. At the side Circe stands watching them, her head bowed, moved.",
  "Side-on group, Odysseus in the middle of the men, Circe a little apart.",
  [C("They knew me at once, seized me each of them by the hand, and wept for joy till the whole house was filled with the sound of their halloa-ballooing."),
   S("circe","I know how much you have all of you suffered at sea, but that is over now, so stay here, and eat and drink.")]),
 ("p25","wide",["R1","R3","R13","R14"],"top",
  "A long feast in Circe's hall: the whole crew eating and drinking on couches, fat and at ease, the tame wolves and lions asleep under the tables. Three men have drawn Odysseus aside at one end, and one of them points away towards the door and the sea.",
  "Side-on frieze of feasters, the small group with Odysseus at one end.",
  [C("We stayed with Circe for a whole twelvemonth, feasting upon an untold quantity both of meat and wine."),
   S("men","Sir, it is time you began to think about going home, if so be you are to be spared to see your house and native country at all.")]),
 ("p26","square",["R1","R12"],"top",
  "Night, shown by a small lamp on a tall stand. Circe sits on the edge of a couch. Odysseus kneels before her with his arms round her knees, asking. She looks down at him gravely, one hand raised.",
  "Side-on, the kneeling man and the seated goddess.",
  [S("odysseus","Circe, please to keep the promise you made me about furthering me on my homeward voyage."),
   S("circe","There is another journey which you have got to take before you can sail homewards. You must go to the house of Hades, to consult the ghost of the blind Theban prophet Teiresias.")]),
 ("p27","tall",["R1","R6","R12"],"top",
  "At the bottom of the panel Odysseus sits hunched with his head in his hands, Circe standing beside him and pointing upward. Above them, like a vision: the ship under a white sail, driven by a small winged man with puffed cheeks, the North Wind, across the sea towards a dark shore of tall poplars and drooping willows where pale, thin shades wait.",
  "Tall: the vision of the ship and the shore of the dead in the upper middle, Odysseus and Circe small at the bottom.",
  [C("I was dismayed when I heard this. I sat up and wept, and would gladly have lived no longer to see the light of the sun."),
   S("circe","You will want no guide. Raise your mast, set your white sails, sit quite still, and the North Wind will blow you there of itself.")]),
 ("p28","wide",["R3","R6","R12"],"top",
  "Dawn on the beach. The ship is drawn up ready; a black ram and a black ewe stand tied beside it. The men sit weeping on the sand with their heads down. Behind their backs Circe walks away along the shore, drawn only as a thin pale outline, as if half invisible. No one sees her.",
  "Side-on: the ship and the two sheep at one side, the weeping men in the middle, the faint outline of Circe leaving at the other side.",
  [C("Circe brought the ram and the ewe, and we made them fast hard by the ship. She passed through the midst of us without our knowing it."),
   C("For who can see the comings and goings of a god, if the god does not wish to be seen?")]),
]

# id, name, file stem, already made for Noman?, prompt
REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R12","Circe","circe-ref-circe",False,
  "Reference sheet for Circe, the enchantress, a goddess. A tall, beautiful, commanding woman with long dark hair in braids bound up with a band, and large calm eyes. She wears a long finely pleated dress to her feet with a patterned hem, a light mantle over her shoulders and a wide belt, and she always carries a thin straight wand about as long as her forearm. Show her four times on one sheet, side-on, spaced apart: standing with her wand raised; stirring a large mixing bowl with the wand; recoiling in alarm with the wand and a cup flying from her hands; and kneeling with her arms held out to clasp someone's knees. Landscape 3:2."),
 ("R13","Circe's house","circe-ref-house",False,
  "Reference sheet for the house of Circe. Three views on one sheet. Left: the outside, a tall house of smooth cut stone with bright double doors, standing in a clearing ringed by a dense forest of tall trees, smoke rising from the roof. Middle: the inside, a hall with a tall upright weaving loom hung with a half-made cloth, high-backed chairs with footstools, benches, a large mixing bowl on a stand, cups and a small flask. Right: the courtyard pigsty, a low stone-walled pen with a wooden gate and a trough. No people, no animals. Landscape 3:2."),
 ("R14","The beasts and the swine","circe-ref-beasts",False,
  "Reference sheet for Circe's animals. Top row: a wolf and a lion, each shown twice, side-on: once standing, and once tame and fawning like a pet dog, tail wagging, rearing up on its hind legs to nuzzle. Bottom row: a big bristly boar-like pig standing side-on; a group of three such pigs; and, as on ancient Greek vases of Circe, two half-transformed men: clothed men's bodies standing upright with the heads of boars, one with a curling pig's tail. Landscape 3:2."),
 ("R15","Hermes and the moly","circe-ref-hermes",False,
  "Reference sheet for the god Hermes and the herb moly. Hermes is a slim, beardless youth, drawn as on Greek vases: a broad-brimmed traveller's hat, a short cloak pinned at one shoulder over a short tunic, winged sandals, and a herald's wand topped with two twined snakes. Show him three times, side-on, spaced apart: walking; standing and holding out his open hand; and stooping to pull a plant from the ground. At one side, drawn large on its own, the herb moly: a small plant with a black root and a single milk-white flower. Landscape 3:2."),
 ("R16","Eurylochus","circe-ref-eurylochus",False,
  "Reference sheet for Eurylochus, Odysseus's second-in-command, a wary and anxious man. Tall and lean, about 35, with a short neat beard, a receding hairline and a headband, wearing a short tunic and a cloak fastened at one shoulder, and carrying a spear. He wears no cap (only Odysseus wears the pointed cap). Show him four times on one sheet, side-on, spaced apart: standing with his spear; peering out from behind a tree trunk; on his knees with his face in his hands; and kneeling to clasp someone's knees, pleading. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book X: Odysseus and the enchantress Circe. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground; some animals, rocks and trees may be solid black with scratched-in detail. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. Men in short tunics with bronze swords and beards. Odysseus always wears his pointed felt cap. Everyone is fully clothed.
5. Circe is a tall, grave, beautiful goddess in a long pleated dress, and she always holds her thin straight wand.
6. Magic is never drawn as glows, sparkles, smoke or lightning. It is shown only by the wand, the cup, and the changed bodies. Men who are half changed are drawn as on the ancient vases: clothed men's bodies with the heads of boars.
7. The pigs, wolves and lions are drawn as vase painters drew animals: lean, side-on and dignified. Never cute, never cartoonish.
8. Trees are drawn as vase painters drew them: a few slender trunks with stylised sprays of leaves, standing for a whole forest. Night is shown only by a lamp, or by a thin crescent moon and a few small stars on the black ground.
9. Violence is shown the way vase painters did: clear, flat and stylised. No blood, no gore.
10. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
11. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
12. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-circe", "prefix": "circe", "title": "Circe", "series": "The Odyssey, Book X", "order": 30,
 "blurb": ("One ship left, and an island with a single thread of smoke. Half the crew walk into the forest "
           "to find out who lives there. Only one of them comes back on two legs."),
 "speakers": {"odysseus": "Odysseus", "men": "Odysseus's men", "eurylochus": "Eurylochus", "polites": "Polites",
              "circe": "Circe", "hermes": "Hermes"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

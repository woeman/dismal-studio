# Source of truth for Odyssey episode "Telemachus" (order 65, Books I and II). Sits between Cattle of the Sun and Calypso.
# Written by Grok, pasted in by Will 2026-12-10. Claude's review edits: R64 (Antinous and Eurymachus) dropped because
# R49 The suitors already shows both leaders; R6 file name corrected to odyssey-ref-ship (the real file).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Stranger", "p01"), ("II. The Bard", "p11"), ("III. The Assembly", "p20")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R6"],"top",
  "Dawn over an endless sea of curling waves, and far off a single small ship with one square sail. Above the sea, drawn in thin pale cream outline only, a seated Muse in a long robe leans forward with a lyre, as if beginning a song.",
  "Side-on and very wide: the tiny ship low at one side, the pale Muse large across the upper middle, the waves along the bottom.",
  [C("Tell me, O Muse, of that ingenious hero who travelled far and wide after he had sacked the famous town of Troy."),
   C("Many cities did he visit, and many were the nations with whose manners and customs he was acquainted.")]),
 ("p02","square",["R28","R33"],"top",
  "On Olympus, Zeus, bearded and enthroned with his sceptre, listens. Athena stands before him in her crested helmet with her spear, one hand stretched out to him, pleading.",
  "Side-on, Zeus seated at one side, Athena standing at the other.",
  [S("athena","It is for Odysseus that my heart bleeds."),
   S("athena","He is tired of life, and thinks of nothing but how he may once more see the smoke of his own chimneys.")]),
 ("p03","tall",["R33"],"top",
  "Athena darts head-first down from a mountain peak, golden sandals on her feet and the bronze-shod spear held out before her, her snake-edged cape streaming behind. Far below, small, lies an island with a great house on it.",
  "Tall: the mountain peak at the top edge, Athena diving through the middle, the little island at the bottom.",
  [C("So saying she bound on her glittering golden sandals, imperishable, with which she can fly like the wind over land or sea.")]),
 ("p04","wide",["R48","R49","R62"],"top",
  "The gateway of the house of Odysseus by day. Athena, disguised as Mentes, a grey-bearded sea-captain with a bronze spear, stands waiting at the gate. In front of the house the young suitors lounge on ox-hides playing draughts while servants mix wine and carry meat.",
  "Side-on and wide: Mentes at the gate at one edge, the sprawling suitors across the rest.",
  [C("There she found the lordly suitors seated on hides of the oxen which they had killed and eaten, and playing draughts in front of the house.")]),
 ("p05","wide",["R45","R49"],"top",
  "Telemachus, a young man not yet twenty, sits apart among the noisy suitors with his chin on his fist, not eating, staring at nothing. Around him the suitors laugh and drink.",
  "Side-on: the suitors across the picture, Telemachus still and silent in the middle.",
  [C("He was sitting moodily among the suitors thinking about his brave father, and how he would send them flying out of the house, if he were to come to his own again and be honoured as in days gone by.")]),
 ("p06","square",["R45","R62"],"top",
  "At the gate Telemachus takes the stranger Mentes by the right hand and reaches with his other hand to take his spear.",
  "Side-on, the two men face to face at the gate.",
  [C("He took her right hand in his own, and bade her give him her spear."),
   S("telemachus","Welcome to our house, and when you have partaken of food you shall tell us what you have come for.")]),
 ("p07","wide",["R45","R48","R49","R62"],"top",
  "The hall at evening, crowded with feasting suitors. A bard, Phemius, an anxious man with a lyre, has been pushed forward to play. At the far side, away from the noise, Telemachus and Mentes sit at a small table of their own.",
  "Side-on and wide: the feasting suitors and the bard across most of the picture, the two quiet figures at one edge.",
  [C("As soon as they had had enough to eat and drink they wanted music and dancing, which are the crowning embellishments of a banquet.")]),
 ("p08","square",["R45","R62"],"top",
  "Close on Telemachus leaning his head close to the stranger's, speaking low and bitterly behind his hand. Mentes listens, grave.",
  "Close-up, side-on, the two heads almost touching.",
  [S("telemachus","Singing comes cheap to those who do not pay for it, and all this is done at the cost of one whose bones lie rotting in some wilderness or grinding to powder in the surf.")]),
 ("p09","square",["R45","R62"],"top",
  "Mentes sits upright, one hand on his knee, speaking with calm certainty. Telemachus looks at him, wanting to believe.",
  "Side-on, the two seated men facing each other.",
  [S("mentes","I am Mentes, son of Anchialus, and I am King of the Taphians."),
   S("mentes","He is a man of such resource that even though he were in chains of iron he would find some means of getting home again.")]),
 ("p10","square",["R45","R62"],"top",
  "Mentes studies Telemachus's face closely. Telemachus looks down and away, unsure of himself.",
  "Side-on, Mentes leaning in at one side, Telemachus turning away at the other.",
  [S("mentes","You are indeed wonderfully like him about the head and eyes."),
   S("telemachus","My mother tells me I am son to Odysseus, but it is a wise child that knows his own father.")]),
 # ---- Part II
 ("p11","square",["R45","R62"],"top",
  "Mentes has risen to go and holds Telemachus by the shoulder, pointing away over the sea. Telemachus stands straighter than before.",
  "Side-on, the two standing, Mentes pointing out of the picture.",
  [S("mentes","First go to Pylos and ask Nestor; thence go on to Sparta and visit Menelaus, for he got home last of all the Achaeans."),
   S("mentes","Show your mettle, then, and make yourself a name in story.")]),
 ("p12","tall",["R45"],"top",
  "A great bird flies up through the smoke-hole in the roof of the hall. Below, Telemachus stands alone by the empty seat with his face turned up after it, amazed.",
  "Tall: the bird near the top, the roof beams across the middle, Telemachus standing at the bottom looking up.",
  [C("With these words she flew away like a bird into the air, but she had given Telemachus courage, and had made him think more than ever about his father.")]),
 ("p13","wide",["R47","R48","R49"],"top",
  "In the hall the bard Phemius sings and the suitors sit silent and rapt. On the great staircase at one side Penelope has come down with a maid on either side of her and stands by a pillar, holding her veil before her face, weeping.",
  "Side-on and wide: Penelope and her maids on the stair at one edge, the singer in the middle, the still suitors at the other side.",
  [C("Phemius was still singing, and his hearers sat rapt in silence as he told the sad tale of the return from Troy."),
   C("She held a veil, moreover, before her face, and was weeping bitterly.")]),
 ("p14","square",["R47"],"top",
  "Close on Penelope, a dignified woman of about forty, lowering her veil to speak to the bard, her eyes wet.",
  "Close-up, profile, Penelope's head and veiled shoulders, one hand holding the veil.",
  [S("penelope","Phemius, you know many another feat of gods and heroes, such as poets love to celebrate."),
   S("penelope","Cease this sad tale, for it breaks my sorrowful heart, and reminds me of my lost husband whom I mourn ever without ceasing.")]),
 ("p15","tall",["R45","R47"],"top",
  "Telemachus stands at the foot of the staircase, upright, one arm pointing his mother back up the stairs. Penelope, on a step above him, turns to look at her son as if seeing him for the first time.",
  "Tall: Penelope on the stair in the upper half, Telemachus standing at the bottom.",
  [S("telemachus","Go, then, within the house and busy yourself with your daily duties, your loom, your distaff, and the ordering of your servants; for speech is man's matter, and mine above all others.")]),
 ("p16","wide",["R47"],"top",
  "Penelope's upstairs room at night, one lamp burning. Penelope lies on her couch weeping, two maids beside her. Above her, drawn in thin pale cream outline, Athena bends and lets fall sleep from her open hand.",
  "Side-on and wide: the couch along the bottom, the maids at one side, the pale goddess over the sleeper.",
  [C("She went wondering back into the house, and laid her son's saying in her heart."),
   C("Then, going upstairs with her handmaids into her room, she mourned her dear husband till Athena shed sweet sleep over her eyes.")]),
 ("p17","wide",["R45","R49"],"top",
  "Telemachus stands in the middle of the hall facing the suitors. The suitors sit with angry, startled faces; Antinous, the tallest and boldest, glares at him.",
  "Side-on: Telemachus at one side, the row of suitors and Antinous at the other.",
  [S("telemachus","Shameless and insolent suitors, let us feast at our pleasure now, and let there be no brawling."),
   C("The suitors bit their lips as they heard him, and marvelled at the boldness of his speech.")]),
 ("p18","square",["R45"],"top",
  "Telemachus lies awake in his room high in a tower, covered with a woollen fleece, his eyes open in the dark. His shirt hangs folded on a peg by the bed.",
  "Side-on, the bed along the bottom, Telemachus lying with his face turned up.",
  [C("Telemachus as he lay covered with a woollen fleece kept thinking all night through of his intended voyage and of the counsel that Athena had given him.")]),
 ("p19","wide",["R45"],"top",
  "Dawn. Telemachus strides out of the house with a spear in his hand and a sword at his shoulder, two hounds trotting at his heels.",
  "Side-on and wide: the doorway at one edge, Telemachus and his hounds walking across the picture.",
  [C("Now when the child of morning, rosy-fingered Dawn, appeared Telemachus rose and dressed himself."),
   C("He bound his sandals on to his comely feet, girded his sword about his shoulder, and left his room looking like an immortal god.")]),
 # ---- Part III
 ("p20","wide",["R45","R49"],"top",
  "The open-air assembly of Ithaca, the old men on stone seats and the suitors among the crowd. In the middle Telemachus has flung the herald's staff down on the ground and stands with his hands over his face, weeping.",
  "Side-on and wide: the seated crowd across the picture, Telemachus standing alone in the open middle, the staff at his feet.",
  [S("telemachus","No estate can stand such recklessness; we have now no Odysseus to ward off harm from our doors, and I cannot hold my own against them."),
   C("With this Telemachus dashed his staff to the ground and burst into tears.")]),
 ("p21","square",["R49"],"top",
  "Antinous rises from his seat in the assembly, sneering, one hand flung out towards the house.",
  "Side-on, Antinous standing, the edge of the crowd behind him.",
  [S("antinous","It is your mother's fault not ours, for she is a very artful woman."),
   S("antinous","She set up a great tambour frame in her room, and began to work on an enormous piece of fine needlework.")]),
 ("p22","tall",["R47"],"top",
  "A memory, in thin pale cream outline only: at night, by a single torch, Penelope stands at a tall upright loom, picking out the threads of a great half-woven cloth with her fingers.",
  "Tall: the high loom filling the picture, the torch at one side, Penelope standing at its foot. All in pale outline.",
  [S("antinous","We could see her working on her great web all day long, but at night she would unpick the stitches again by torchlight."),
   S("antinous","She fooled us in this way for three years and we never found her out.")]),
 ("p23","wide",["R45"],"top",
  "Two great eagles wheel side by side above the assembly with their wings spread wide. Below, the whole crowd, and Telemachus among them, look up in wonder.",
  "Side-on and wide: the eagles across the upper middle, the upturned faces of the crowd along the bottom.",
  [C("As he spoke Zeus sent two eagles from the top of the mountain, and they flew on and on with the wind, sailing side by side in their own lordly flight.")]),
 ("p24","wide",["R45"],"top",
  "Evening on a lonely beach. Telemachus kneels at the edge of the grey waves, washing his hands in the sea, his face lifted in prayer.",
  "Side-on and wide: the long empty beach, the small kneeling figure at the water's edge, the waves along the bottom.",
  [C("Then Telemachus went all alone by the sea side, washed his hands in the grey waves, and prayed to Athena."),
   S("telemachus","Hear me, you god who visited me yesterday, and bade me sail the seas in search of my father.")]),
 ("p25","square",["R45","R63"],"top",
  "On the beach Athena, disguised as old Mentor, a white-bearded friend of the family with a staff, has come up beside Telemachus and lays a hand on his shoulder. Telemachus rises from his knees.",
  "Side-on, Mentor standing at one side, Telemachus rising at the other, the sea behind.",
  [S("mentor","Telemachus, if you are made of the same stuff as your father you will be neither fool nor coward henceforward, for Odysseus never broke his word nor left his work half done.")]),
 ("p26","square",["R45","R52"],"top",
  "The store-room, lined with tall wine jars and chests. Old Eurycleia, white-haired and bent, holds Telemachus by both arms and weeps; he gently stands firm.",
  "Side-on, the old nurse and the young man in the middle, wine jars along the wall behind.",
  [S("eurycleia","My dear child, what ever can have put such notion as that into your head?"),
   S("eurycleia","Stay where you are among your own people, and do not go wandering and worrying your life out on the barren ocean.")]),
 ("p27","wide",["R6","R45","R63"],"top",
  "Night at sea. The ship runs before the wind with its white sail full, foam at its bow. Mentor sits in the stern and Telemachus beside him, looking ahead; the young crew sit along the benches.",
  "Side-on and wide: the whole ship across the picture, moving from one edge towards the other.",
  [C("As the sail bellied out with the wind, the ship flew through the deep blue water, and the foam hissed against her bows as she sped onward.")]),
 ("p28","tall",["R6"],"top",
  "The same ship, small now, alone on the curling waves under a sky full of stars and a crescent moon. Far behind it, low on the horizon, the dark shape of Ithaca.",
  "Tall: the high starry sky, the ship small near the bottom, the island a thin dark line behind it.",
  [C("Thus, then, the ship sped on her way through the watches of the night from dark till dawn.")]),
]

REFS = [
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R28","Zeus","cattle-ref-zeus",True,""),
 ("R33","Athena","calypso-ref-athena",True,""),
 ("R45","Telemachus","beggar-ref-telemachus",True,""),
 ("R47","Penelope","stranger-ref-penelope",True,""),
 ("R48","The house of Odysseus","stranger-ref-house",True,""),
 ("R49","The suitors","stranger-ref-suitors",True,""),
 ("R52","Eurycleia","stranger-ref-eurycleia",True,""),
 ("R62","Athena as Mentes","tele-ref-mentes",False,
  "Reference sheet for the goddess Athena disguised as Mentes, a sea-captain and king of the Taphians. A tall, broad-shouldered man of about fifty-five with a short grey beard, weathered face and steady eyes, in a plain traveller's tunic and a long dark cloak pinned at the shoulder, sandals, and a bronze-tipped spear in his hand. Nothing about him looks divine except that he is a head taller than other men. Show three views, side-on: standing at a gate with the spear upright; seated, one hand on his knee, talking; and walking away with his cloak blowing. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R63","Athena as Mentor","tele-ref-mentor",False,
  "Reference sheet for the goddess Athena disguised as Mentor, an old friend of Odysseus's family. An old man of about seventy, upright and lean, with a long white beard and white hair bound with a band, in a long plain cloak over his tunic, carrying a tall staff. Kind but stern. Show three views, side-on: standing with the staff; laying a hand on a young man's shoulder; and seated in the stern of a ship, wrapped in the cloak. Landscape 3:2. Greek red-figure vase style, no text."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books I and II: Athena visits Ithaca disguised as a sea-captain, the suitors feast in the house of Odysseus, Penelope weeps at the bard's song, Telemachus calls the assembly and sails away at night. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. Most of it is in and around a great house on a rocky island: a gateway and courtyard, a hall with columns and one fire, a great staircase, upstairs rooms, a store-room of wine jars. Then an open-air assembly place, a lonely beach, and a ship at sea. The sea is always rows of stylised curling waves.
5. Telemachus is a young man of about twenty, beardless or nearly so. Penelope is a dignified woman of about forty, always veiled in public. The suitors are young noblemen, richly dressed and insolent. Everyone is fully clothed.
6. Memories, sayings, visions and stories being told are drawn in thin pale cream outline only, with no fill, like a faint drawing on the black. Real people are solid terracotta.
7. Night is shown by a lamp, a torch, a fire, stars or a crescent moon, never by glow. Nothing glows.
8. Athena in her own form is a tall woman in a crested helmet with a spear and a scaly cape edged with snakes. In disguise she looks exactly like the man on her disguise sheet, with no helmet and no glow.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-telemachus", "prefix": "tele", "title": "Telemachus", "series": "The Odyssey, Books I and II", "order": 65,
 "blurb": ("For twenty years strangers have eaten the house of Odysseus bare, and his son has only watched. Then a stranger comes to the gate with a spear and tells him to go and look for his father."),
 "speakers": {"telemachus": "Telemachus", "athena": "Athena", "mentes": "Athena, as Mentes", "mentor": "Athena, as Mentor",
              "penelope": "Penelope", "antinous": "Antinous", "eurycleia": "Eurycleia"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

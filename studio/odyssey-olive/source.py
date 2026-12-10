# Source of truth for Odyssey episode 12, "The Olive Tree" (Books XXIII and XXIV). The last episode.
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Bed", "p01"), ("II. The Long Night", "p13"), ("III. The Orchard", "p20")]

PANELS = [
 # ---- Part I
 ("p01","tall",["R47","R52"],"top",
  "An upstairs bedroom at night, one small lamp burning. Old Eurycleia, out of breath and laughing, bends over Penelope, who lies asleep on a couch, and shakes her gently by the shoulder.",
  "Tall: the staircase coming up at the bottom, the old nurse bending over the sleeping queen in the middle.",
  [S("eurycleia","Wake up Penelope, my dear child, and see with your own eyes something that you have been wanting this long time past. Odysseus has at last indeed come home again.")]),
 ("p02","square",["R47","R52"],"top",
  "Penelope sits up on the couch, pushing the nurse's hand away, frowning, not believing a word. Eurycleia clasps her hands together, begging to be believed.",
  "Side-on, Penelope sitting up at one side, the nurse pleading at the other.",
  [S("penelope","My good nurse, you must be mad."),
   S("penelope","Odysseus is dead far away from the Achaean land; he will never return home again.")]),
 ("p03","wide",["R47","R48","R55"],"top",
  "The great hall, swept and empty, lit by one fire in the middle. On one side Penelope sits upright on a chair against the wall, staring across. On the other side Odysseus, still ragged and grimy from the fight, sits against a tall column looking at the ground. The whole width of the hall lies between them.",
  "Side-on, very wide and still: Penelope at one edge, the fire in the middle, Odysseus at the other edge, a long empty floor between.",
  [C("She sat down opposite Odysseus by the fire, while Odysseus sat looking upon the ground, waiting to see what his brave wife would say to him."),
   C("For a long time she sat silent and as one lost in amazement.")]),
 ("p04","square",["R45","R47"],"top",
  "Telemachus stands over his seated mother, both hands thrown out towards his father, impatient. Penelope does not look at her son; her eyes stay fixed across the hall.",
  "Side-on, Telemachus standing and pointing across, Penelope seated and still.",
  [S("telemachus","Mother, why do you keep away from my father in this way? Your heart always was as hard as a stone."),
   S("penelope","If he really is Odysseus, we shall get to understand one another better by and by, for there are tokens with which we two are alone acquainted.")]),
 ("p05","square",["R45","R55"],"top",
  "Odysseus, ragged and tired, looks up at his son with a slow smile and lifts one hand to calm him.",
  "Side-on, Odysseus seated against the column, smiling, Telemachus at the edge.",
  [S("odysseus","Let your mother put me to any proof she likes; she will make up her mind about it presently.")]),
 ("p06","wide",["R48"],"top",
  "Inside the house a bard plays the lyre and men and maids dance in a ring with joined hands. A wall divides the picture. Outside it, in the dark street, two townspeople have stopped to listen, one with a hand cupped to his ear, the other shaking his head.",
  "Side-on, cut by the house wall: the dancers and the lyre player across most of the picture, the two listeners in the street at one edge.",
  [C("The house re-echoed with the sound of men and women dancing, so that no rumours about the death of the suitors should get about in the town."),
   S("townsfolk","I suppose the queen has been getting married at last.")]),
 ("p07","tall",["R33","R56"],"top",
  "Odysseus steps out of a tall bronze bath, washed and oiled, a fine cloak round his shoulders, taller and broader than before, his hair thick and curling. Behind him stands Athena, one hand held over his head as if pouring something unseen upon it.",
  "Tall: Odysseus full length in the middle, the bath at his feet, Athena standing behind and a little above him.",
  [C("Athena made him look taller and stronger than before; she made the hair grow thick on the top of his head, and flow down in curls like hyacinth blossoms."),
   C("He came from the bath looking like one of the immortals.")]),
 ("p08","square",["R47","R52","R56"],"top",
  "Odysseus, now clean and splendid in his cloak, has sat down again opposite Penelope and turned half away from her, speaking over his shoulder to the old nurse. Penelope has still not moved.",
  "Side-on, Odysseus seated and turning away at one side, Penelope seated upright at the other, the nurse behind.",
  [S("odysseus","My dear, heaven has endowed you with a heart more unyielding than woman ever yet had."),
   S("odysseus","Come, nurse, get a bed ready for me; I will sleep alone, for this woman has a heart as hard as iron.")]),
 ("p09","square",["R47","R52"],"top",
  "Close on Penelope. She speaks to the nurse and points towards an inner door, but her eyes are turned sideways, watching the man.",
  "Close-up, profile, Penelope's head and pointing hand, her eye turned back the other way.",
  [S("penelope","Eurycleia, take his bed outside the bed chamber that he himself built. Bring the bed outside this room, and put bedding upon it."),
   C("She said this to try him.")]),
 ("p10","square",["R56"],"top",
  "Odysseus has sprung to his feet, the chair knocked back, one hand flung out, hurt and angry.",
  "Side-on, Odysseus standing, leaning forward, arm out.",
  [S("odysseus","Wife, I am much displeased at what you have just been saying. Who has been taking my bed from the place in which I left it?"),
   S("odysseus","There is no man living who could move it from its place, for I made it with my very own hands.")]),
 ("p11","tall",["R57"],"top",
  "A memory, drawn in thin pale cream outline: a young Odysseus builds a stone wall, stone by stone, round a living olive tree that grows straight up through the middle of the unfinished room, its leafy crown above the walls.",
  "Tall: the olive tree rising up the middle of the picture, the half-built walls round its trunk, the young builder small at its foot. All in pale outline, like a drawing of something remembered.",
  [S("odysseus","There was a young olive growing within the precincts of the house, in full vigour, and about as thick as a bearing-post. I built my room round this with strong walls of stone and a roof to cover them.")]),
 ("p12","square",["R57"],"top",
  "The bed itself, in an empty room. One of its four posts is the trunk of an olive tree, rooted in the floor, smoothed and inlaid, with a few cut stubs of branches still showing. Crimson leather straps are stretched across the frame.",
  "Side-on, the great bed alone, the rooted olive post nearest us, roots going into the floor.",
  [S("odysseus","I cut off the top boughs of the olive tree and left the stump standing, and made it the centre-post of my bed."),
   S("odysseus","I desire to learn whether it is still there, or whether any one has been removing it by cutting down the olive tree at its roots.")]),
 # ---- Part II
 ("p13","wide",["R47","R56"],"top",
  "Penelope runs the width of the hall, her chair fallen behind her, veil flying, arms already out. Odysseus stands waiting, his own arms just beginning to lift.",
  "Side-on: the empty chair at one edge, Penelope running in the middle, Odysseus standing at the other edge.",
  [C("When she heard the sure proofs Odysseus now gave her, she fairly broke down. She flew weeping to his side, flung her arms about his neck, and kissed him."),
   S("penelope","Do not be angry with me, Odysseus. Hard of belief though I have been, I can mistrust no longer.")]),
 ("p14","square",["R47","R56"],"top",
  "Close on the two of them holding each other, her arms round his neck, his face bowed on her shoulder, both weeping.",
  "Close-up, the two heads and shoulders, side-on, filling the lower three quarters.",
  [C("Then Odysseus in his turn melted, and wept as he clasped his dear and faithful wife to his bosom.")]),
 ("p15","wide",[],"top",
  "A picture of a saying, drawn in thin pale cream outline: a wrecked ship going down in high waves, and three or four swimmers, heads and arms above the water, struggling towards a low shore where one man is already crawling up on to the sand.",
  "Side-on: the sinking ship at one edge, the swimmers across the middle, the shore at the other edge. All in pale outline.",
  [C("As the sight of land is welcome to men who are swimming towards the shore, when Poseidon has wrecked their ship, even so was her husband welcome to her."),
   C("She could not tear her two fair arms from about his neck.")]),
 ("p16","tall",["R33"],"top",
  "The edge of the world at night. Athena stands at the horizon with one arm stretched out, palm flat, holding back a chariot whose two horses are just rising out of the sea. Its driver, the Dawn, a woman with a veil, waits with slack reins. Stars and a crescent moon above.",
  "Tall: stars and moon in the upper middle, Athena large in the middle with her arm out, the horses' heads rising from the waves at the bottom.",
  [C("Athena held night back in the far west, while she would not suffer Dawn to leave Oceanus, nor to yoke the two steeds that bear her onward to break the day upon mankind.")]),
 ("p17","square",["R47","R56"],"top",
  "Odysseus and Penelope sit side by side on a bench, her hand in his. Above their heads, in thin pale outline, a small lone figure walks inland over hills with a ship's oar on his shoulder.",
  "Side-on, the two seated in the lower half, the small pale walker with the oar above them.",
  [S("odysseus","Wife, we have not yet reached the end of our troubles. I must go carrying an oar, till I come to a country where the people have never heard of the sea."),
   S("penelope","If the gods are going to vouchsafe you a happier time in your old age, you may hope then to have some respite from misfortune.")]),
 ("p18","wide",["R47","R56","R57"],"top",
  "A maid with a burning torch leads Odysseus and Penelope, hand in hand, through a doorway into the bedroom, where the great bed with its olive-tree post stands made up with soft coverlets.",
  "Side-on: the bed with the olive post at one side, the maid with the torch in the middle, the couple coming in at the other side.",
  [C("They made the bed ready with soft coverlets, and showed Odysseus and Penelope to bed by torch light."),
   C("They then came joyfully to the rites of their own old bed.")]),
 ("p19","wide",["R47","R56"],"top",
  "Odysseus and Penelope lie side by side under a coverlet, propped on their elbows, talking, a lamp beside them. Across the dark wall behind them, in thin pale cream outline, his whole journey runs in a row of small pictures: a one-eyed giant, a ship with a full sail, a woman with a cup among pigs, a bird-woman singing, a six-headed monster, a raft.",
  "Side-on: the bed and the two of them along the bottom, the row of small pale pictures across the middle.",
  [C("He told her everything, and she was so delighted to listen that she never went to sleep till he had ended his whole story."),
   C("Here a deep sleep took hold upon him and eased the burden of his sorrows.")]),
 # ---- Part III
 ("p20","square",["R47","R56"],"top",
  "First light. Odysseus buckles on a sword at the door of the house; a helmet and a spear wait beside him. Penelope stands close, one hand on his arm.",
  "Side-on, Odysseus arming at the doorway, Penelope beside him.",
  [S("odysseus","Wife, we have both of us had our full share of troubles. I am now going to the wooded lands out in the country to see my father, who has so long been grieved on my account.")]),
 ("p21","wide",["R56","R58"],"top",
  "A terraced orchard and vineyard in morning sun. An old man in a patched shirt, leather leggings and a goatskin cap is bent double, hoeing round a vine, alone. Some way off, half hidden under a tall pear tree, Odysseus stands watching him with a hand over his eyes.",
  "Side-on: Odysseus under the pear tree at one edge, rows of vines between, the bent old man at the other.",
  [C("He found his father alone, hoeing a vine. He had on a dirty old shirt, patched and very shabby, and a goat skin cap on his head."),
   C("When Odysseus saw him so worn, so old and full of sorrow, he stood still under a tall pear tree and began to weep.")]),
 ("p22","square",["R56","R58"],"top",
  "Odysseus has walked up and stands beside the old man with a polite hand out, like a passing stranger. Laertes, still bent over his hoe, looks up at him sideways without knowing him.",
  "Side-on, Odysseus standing at one side, old Laertes bent over the vine at the other.",
  [C("In the end he deemed it best to be crafty with him."),
   S("odysseus","I see, sir, that you are an excellent gardener. But you take better care of your garden than of yourself.")]),
 ("p23","square",["R58"],"top",
  "Old Laertes on his knees among the vines, pouring dust from both cupped hands over his own grey head, his mouth open in a groan.",
  "Side-on, the kneeling old man alone, dust falling from his hands.",
  [S("laertes","My unhappy son! He has perished far from his own country; the fishes of the sea have eaten him."),
   C("He filled both hands with the dust from off the ground and poured it over his grey head.")]),
 ("p24","square",["R56","R58"],"top",
  "Odysseus has dropped to his knees and thrown both arms round his father, kissing him. The old man holds him off a little with one dusty hand, peering into his face.",
  "Side-on, the two kneeling figures together among the vines.",
  [S("odysseus","I am he, father, about whom you are asking. I have returned after having been away for twenty years."),
   S("laertes","If you really are my son Odysseus, you must give me such manifest proof as shall convince me.")]),
 ("p25","wide",["R56","R58"],"top",
  "Odysseus stands with his father and points along the rows of fruit trees. Among the trees, in thin pale cream outline, a small boy trots behind a younger, upright Laertes, who is touching each trunk as he names it.",
  "Side-on: Odysseus pointing and old Laertes at one side, the rows of trees across the picture, the pale boy and his father walking among them.",
  [S("odysseus","I will point out to you the trees in the vineyard which you gave me, and I asked you all about them as I followed you round the garden."),
   S("odysseus","You gave me thirteen pear trees, ten apple trees, and forty fig trees; you also said you would give me fifty rows of vines.")]),
 ("p26","square",["R56","R58"],"top",
  "The old man's knees have given way. Odysseus catches him and holds him up against his chest. Laertes' face is turned up to the sky.",
  "Side-on, Odysseus holding his father up, the old man's head thrown back.",
  [C("Laertes' strength failed him. He threw his arms about him, and Odysseus had to support him."),
   S("laertes","O father Zeus, then you gods are still in Olympus after all.")]),
 ("p27","wide",["R45","R55","R58","R59"],"top",
  "Outside the farm gate three generations stand in a row in helmets with shields and spears: white-haired Laertes, washed and standing straight, Odysseus, and young Telemachus. The old man looks along the row and laughs. Across the fields a crowd of armed townsmen is coming, led by a grey-bearded man in black.",
  "Side-on: grandfather, father and son in a row at one side, open ground, the armed crowd small at the far edge.",
  [C("The fathers of the suitors hurried off for their armour, and Eupeithes led them on in their folly."),
   S("laertes","Good heavens, what a day I am enjoying. My son and grandson are vying with one another in the matter of valour.")]),
 ("p28","wide",["R33","R55","R59"],"top",
  "Athena stands between the two sides with both arms spread wide, one palm towards each. In front of her feet a thunderbolt has struck the earth. On one side the townsmen's spears and shields are dropping from their hands. On the other Odysseus, in mid-charge, has stopped and is lowering his spear.",
  "Side-on and balanced: the townsmen at one edge, Athena in the exact middle with the thunderbolt at her feet, Odysseus at the other edge.",
  [S("athena","Men of Ithaca, cease this dreadful war. Odysseus, noble son of Laertes, stop this warful strife, or Zeus will be angry with you."),
   C("Odysseus obeyed her gladly. Then Athena made a covenant of peace between the two contending parties.")]),
]

REFS = [
 ("R33","Athena","calypso-ref-athena",True,""),
 ("R45","Telemachus","beggar-ref-telemachus",True,""),
 ("R47","Penelope","stranger-ref-penelope",True,""),
 ("R48","The house of Odysseus","stranger-ref-house",True,""),
 ("R52","Eurycleia","stranger-ref-eurycleia",True,""),
 ("R55","Odysseus revealed","bow-ref-odysseus",True,""),
 ("R56","Odysseus restored","olive-ref-odysseus",False,
  "Reference sheet for Odysseus after his bath, as his wife finally sees him. He is the man from the attached sheets (strong, compact, bearded, about forty-five, grey in his dark hair and beard), now washed and oiled, a little taller and broader, his hair thick and curling, in a clean tunic and a fine long cloak pinned at the shoulder. Show him four ways, side-on: standing; seated on a chair; kneeling with his arms held out; and with a sword belt over the cloak. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R57","The olive-tree bed","olive-ref-bed",False,
  "Reference sheet for the bed of Odysseus. Left: a large, heavy wooden bed seen side-on. Three of its posts are ordinary turned posts. The fourth, at the head, is the trunk of a living olive tree, thick as a house pillar, rooted in the floor, cut off above the bed, smoothed and inlaid with small bands of gold and silver, with two or three cut stubs of branches still showing. Crimson leather straps stretch across the frame. Right: the same bed made up with coverlets, and beside it a small drawing of how it began: an olive tree in full leaf with a low stone wall being built round it. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R58","Laertes and his orchard","olive-ref-laertes",False,
  "Reference sheet for Laertes, the father of Odysseus, and his farm. Left: Laertes, a thin, bent man of about seventy-five with a white beard, in a dirty patched shirt, leather sleeves, ox-hide leggings tied with thongs and a goatskin cap, shown three ways, side-on: bent over a hoe; kneeling; and later, washed, standing straight in a good cloak, then in a helmet with a shield and spear. Right: his orchard on a terraced hillside: rows of vines on stakes, pear, apple and fig trees, one tall pear tree, a small farmhouse with a lean-to behind. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R59","The men of Ithaca","olive-ref-ithacans",False,
  "Reference sheet for the townsmen of Ithaca, the fathers and brothers of the dead suitors. A crowd of about ten men of different ages, most of them grey or middle-aged, in plain dark cloaks, hastily armed with odd helmets, shields and spears, grieving and angry rather than warlike. In front, their leader Eupeithes: a tall grey-bearded man of about sixty in a black cloak, with a helmet and spear. Show the crowd twice, side-on: marching with spears up; and stopped in fear, their spears and shields dropping from their hands. Landscape 3:2. Greek red-figure vase style, no text."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books XXIII and XXIV: Odysseus and Penelope, the bed built round an olive tree, old Laertes in his orchard, and the peace. This is the last chapter and it is quiet. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. The first two parts are inside a great house at night: a hall with columns and one fire, a bedroom. The third part is a farm orchard in daylight: vines, fruit trees, terraces.
5. Odysseus and Penelope are a husband and wife of middle age meeting after twenty years. Draw them with dignity and restraint. Everyone is fully clothed.
6. Memories, sayings and stories being told are drawn in thin pale cream outline only, with no fill, like a faint drawing on the black. Real people are solid terracotta.
7. Night is shown by a lamp, a torch, a fire, stars or a crescent moon, never by glow. Nothing glows.
8. Athena is a tall woman in a crested helmet with a spear and a scaly cape edged with snakes.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-olive", "prefix": "olive", "title": "The Olive Tree", "series": "The Odyssey, Books XXIII and XXIV", "order": 120,
 "blurb": ("The suitors are gone, and his wife still will not cross the room. There is one thing only the two of them know: what their bed is made of."),
 "speakers": {"odysseus": "Odysseus", "penelope": "Penelope", "telemachus": "Telemachus", "eurycleia": "Eurycleia",
              "laertes": "Laertes", "athena": "Athena", "townsfolk": "The people outside"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

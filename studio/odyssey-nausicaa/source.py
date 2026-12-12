# Source of truth for Odyssey episode 8, "Nausicaa" (Books VI to VIII and the start of XIII).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Washing Day", "p01"), ("II. The Stranger", "p11"), ("III. The Song", "p19")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R33","R39"],"top",
  "A thicket above a river mouth. Under two olive bushes grown together, a man lies buried in a heap of dry leaves, only his head and one arm showing, fast asleep. Athena stands over him with one hand stretched out above his eyes.",
  "Side-on, the sleeper low under the bushes, Athena standing beside him.",
  [C("He crept beneath two shoots of olive that grew from a single stock, laid himself down, and heaped the leaves all round him."),
   C("And Athena shed a sweet sleep upon his eyes, and made him lose all memories of his sorrows.")]),
 ("p02","square",["R33","R36"],"top",
  "A bedroom. A girl, Nausicaa, sleeps on a fine bed with carved legs. Bending over her head is Athena, drawn in thin pale outline as a dream, one finger raised. Clothes lie heaped untidily on a chest.",
  "Side-on, the bed along the bottom, the pale dream figure bending over the pillow.",
  [S("athena","Nausicaa, what can your mother have been about, to have such a lazy daughter? Here are your clothes all lying in disorder, yet you are going to be married almost immediately."),
   S("athena","Suppose, then, that we make tomorrow a washing day, and start at daybreak.")]),
 ("p03","square",["R36","R37"],"top",
  "Morning, in a doorway. Nausicaa has caught her father, King Alcinous, by the arm as he goes out with his staff. She looks up at him sweetly; he smiles down at her.",
  "Side-on, father and daughter in the doorway.",
  [S("nausicaa","Papa dear, could you manage to let me have a good big waggon? I want to take all our dirty clothes to the river and wash them."),
   S("alcinous","You shall have the mules, my love, and whatever else you have a mind for.")]),
 ("p04","wide",["R36"],"top",
  "A four-wheeled waggon drawn by two mules rattles along a road. Nausicaa stands at the front with the reins and a whip. Behind her the waggon is piled high with folded cloth, and her maids walk and ride alongside with baskets.",
  "Side-on procession: the mules, the waggon, the maids following.",
  [C("She took the whip and reins and lashed the mules on, whereon they set off, and their hoofs clattered on the road.")]),
 ("p05","wide",["R36","R38"],"top",
  "The river mouth. Stone washing pools filled by a running stream. The girls, skirts tucked up to the knee, tread the washing in the pools with their feet, laughing, racing each other. The mules graze, unharnessed.",
  "Side-on, the row of pools with the treading girls across the middle.",
  [C("They took the clothes out of the waggon, put them in the water, and vied with one another in treading them in the pits to get the dirt out.")]),
 ("p06","wide",["R36","R38"],"top",
  "The washing lies spread to dry in long rows on a pebble beach. The girls, bare-headed now, play catch with a ball in a ring. Nausicaa, a head taller than the rest, has the ball raised to throw.",
  "Side-on, the ring of girls, Nausicaa in the middle with the ball, the rows of cloth behind.",
  [C("When they had done dinner they threw off the veils that covered their heads and began to play at ball, while Nausicaa sang for them.")]),
 ("p07","square",["R36"],"top",
  "The ball sails past a maid's outstretched hands and drops into the river with a ring of ripples. The girls throw up their arms and cry out.",
  "Side-on, the reaching maid at one side, the ball and the ripples at the other.",
  [C("The girl threw a ball at one of the maids, which missed her and fell into deep water. On this they all shouted, and the noise they made woke Odysseus."),
   X("AIEEE!")]),
 ("p08","tall",["R39"],"top",
  "Odysseus steps out of the thicket: gaunt, crusted with salt, hair and beard wild and matted with leaves, bare-headed. He holds a big leafy olive branch in front of him that covers him from chest to knee. His eyes are fierce with hunger.",
  "Tall: Odysseus full length, the dark bushes behind him.",
  [C("He crept from under his bush, and broke off a bough covered with thick leaves to hide his nakedness."),
   C("He looked like some lion of the wilderness, for he was in great want.")]),
 ("p09","wide",["R36","R39"],"top",
  "The maids scatter in every direction, running along the beach and out on to the sandbanks, veils flying. In the middle Nausicaa alone stands perfectly still, facing the wild man with his branch, who has stopped a good way off.",
  "Side-on: Odysseus at one side, a wide gap, Nausicaa standing firm in the middle, the fleeing maids beyond her.",
  [C("On seeing one so unkempt and so begrimed with salt water, the others scampered off along the spits that jutted out into the sea."),
   C("But the daughter of Alcinous stood firm.")]),
 ("p10","square",["R36","R39"],"top",
  "Odysseus keeps his distance. He has gone down on one knee behind his branch and holds out an open hand towards her, speaking. Nausicaa listens, head slightly tilted.",
  "Side-on, the two figures at opposite sides, well apart.",
  [S("odysseus","O queen, I implore your aid. But tell me, are you a goddess, or are you a mortal woman?"),
   S("odysseus","I never yet saw any one so beautiful. I dare not clasp your knees, but I am in great distress.")]),
 # ---- Part II
 ("p11","square",["R36"],"top",
  "Close on Nausicaa, calm and kind, one hand raised a little as she answers.",
  "Close-up, profile, head and shoulders.",
  [S("nausicaa","Stranger, you appear to be a sensible, well-disposed person."),
   S("nausicaa","You shall not want for clothes, nor for anything else that a foreigner in distress may reasonably look for.")]),
 ("p12","wide",["R36","R39"],"top",
  "Nausicaa has turned to call after her maids, one hand cupped to her mouth, the other on her hip. The maids have stopped running and peer back sheepishly from behind rocks and from the sandbanks. Behind her Odysseus waits with his branch.",
  "Side-on: Odysseus at one side, Nausicaa calling in the middle, the peeping maids at the other side.",
  [S("nausicaa","Stay where you are, you girls. Can you not see a man without running away from him?"),
   S("nausicaa","This is only some poor man who has lost his way, and we must be kind to him.")]),
 ("p13","square",["R36","R39"],"top",
  "By the stream. Two maids have set down a folded tunic and cloak and a small oil flask on a rock. Odysseus, still behind his branch, politely waves them away with his free hand. The maids hide their smiles.",
  "Side-on, Odysseus at one side, the clothes on the rock in the middle, the two maids at the other.",
  [S("odysseus","Young women, please to stand a little on one side. I am ashamed to strip before a number of good looking young women.")]),
 ("p14","tall",["R33","R39"],"top",
  "Odysseus transformed. Washed and oiled, in a clean tunic and a fine cloak, he sits on a rock on the beach, upright and handsome, his hair and beard now thick and curled. Behind him stands Athena, taller, both her hands held just above his head and shoulders.",
  "Tall: Odysseus seated in the lower half, Athena standing behind and above him.",
  [C("Athena then made him look taller and stronger than before. She made the hair grow thick on the top of his head, and flow down in curls like hyacinth blossoms.")]),
 ("p15","square",["R36"],"top",
  "Nausicaa leans close to two of her maids and whispers behind her hand, her eyes turned sideways towards something outside the picture. The maids look the same way, wide-eyed.",
  "Side-on, the three heads close together.",
  [S("nausicaa","When I first saw him I thought him plain, but now his appearance is like that of the gods who dwell in heaven."),
   S("nausicaa","I should like my future husband to be just such another as he is, if he would only stay here and not want to go away.")]),
 ("p16","wide",["R36","R38","R39"],"top",
  "The road home at sunset. Nausicaa drives the waggon, now loaded with clean folded washing. Behind it walk the maids, and among them Odysseus in his borrowed cloak. Ahead stands a walled town with the masts and curved sterns of ships along its harbour.",
  "Side-on procession moving towards the town: waggon in front, the walkers behind, the walls and ships ahead.",
  [S("nausicaa","Follow briskly behind the waggon along with the maids. I am afraid of the gossip and scandal that may be set on foot against me later on.")]),
 ("p17","wide",["R37","R38","R39"],"top",
  "A great hall. Queen Arete sits by the hearth with her spindle; beside her King Alcinous sits on a throne with a cup. Odysseus has gone down on his knees in front of the queen with both hands on her knees. The guests on their benches stare, cups half way to their mouths.",
  "Side-on: the king and queen seated at one side, Odysseus kneeling before the queen, the astonished guests at the other side.",
  [S("odysseus","Queen Arete, in my distress I humbly pray you to help me home to my own country as soon as possible, for I have been long in trouble and away from my friends.")]),
 ("p18","square",["R37","R39"],"top",
  "Odysseus sits on the floor in the ashes at the edge of the hearth, head bowed. King Alcinous has risen from his throne and bends to take him by the hand.",
  "Side-on, Odysseus low by the hearth, the king reaching down to him.",
  [C("Then he sat down on the hearth among the ashes, and they all held their peace."),
   C("Alcinous took Odysseus by the hand, raised him from the hearth, and bade him take the seat beside him.")]),
 # ---- Part III
 ("p19","wide",["R37","R39","R40"],"top",
  "A feast in the hall. In the middle sits a blind old bard on a silver-studded chair, holding a lyre, his face lifted. Odysseus, seated beside the king, leans forward and holds out a portion of meat on a dish towards the bard as he speaks.",
  "Side-on: the king and Odysseus at one side, the bard with his lyre in the middle, feasters at the other.",
  [S("odysseus","Demodocus, there is no one in the world whom I admire more than I do you."),
   S("odysseus","Now change your song, and tell us of the wooden horse, which Odysseus got by stratagem into the fort of Troy.")]),
 ("p20","wide",["R40"],"top",
  "The bard sings, head back, fingers on the strings. Behind and above him his song takes shape in thin pale outline: a huge wooden horse on wheels standing inside high city walls, a trap door open in its belly, and armed men climbing down a rope out of it.",
  "Side-on: the bard at one side, the pale vision of the horse and the walls across the rest.",
  [C("He sang how the sons of the Achaeans issued from the horse, and sacked the town, breaking out from their ambuscade.")]),
 ("p21","square",["R37","R39"],"top",
  "Odysseus has pulled a fold of his cloak up over his head and holds it across his face with one hand; his shoulders are hunched. Beside him King Alcinous has turned to look at him, concerned.",
  "Side-on, close on the two seated men.",
  [C("Odysseus was overcome as he heard him, and his cheeks were wet with tears."),
   C("None of those present perceived his tears except Alcinous, who was sitting near him.")]),
 ("p22","square",["R37","R40"],"top",
  "King Alcinous stands with one hand raised, palm out, towards the bard, who has stopped with his hand flat on the strings.",
  "Side-on, the king standing at one side, the bard seated at the other.",
  [S("alcinous","Let Demodocus cease his song, for there are those present who do not seem to like it."),
   S("alcinous","Sir, tell me the name by which your father and mother over yonder used to call you.")]),
 ("p23","tall",["R39"],"top",
  "Odysseus has risen to his feet in the middle of the hall and let the cloak fall back from his head. He stands straight, one hand on his chest. Every face in the hall is turned up to him.",
  "Tall: Odysseus standing full length in the middle, small seated listeners at the bottom corners.",
  [S("odysseus","I am Odysseus, son of Laertes, renowned among mankind for all manner of subtlety, so that my fame ascends to heaven."),
   S("odysseus","I live in Ithaca. It is a rugged island, but it breeds brave men.")]),
 ("p24","wide",["R37","R39"],"top",
  "Late night; the torches burn low. Odysseus sits telling his story with one arm stretched out. Behind him, in thin pale outline, drift small pictures of what he has seen: a great single eye, a bulging sack, a pig, a bird with a woman's head, a rock with six long necks. The king, the queen and the guests listen without moving.",
  "Side-on: Odysseus at one side, the pale pictures drifting across the middle, the rapt listeners at the other side.",
  [C("Thus did he speak, and they all held their peace throughout the covered cloister, enthralled by the charm of his story.")]),
 ("p25","square",["R36","R39"],"top",
  "Nausicaa stands half hidden beside a tall pillar of the hall. Odysseus, passing, has stopped and turned to her. They stand a little apart.",
  "Side-on, Nausicaa by the pillar at one side, Odysseus at the other.",
  [S("nausicaa","Farewell stranger, do not forget me when you are safe at home again, for it is to me first that you owe a ransom for having saved your life."),
   S("odysseus","Nausicaa, I shall bless you as my guardian angel all my days, for it was you who saved me.")]),
 ("p26","wide",["R39","R41"],"top",
  "Night, shown by a crescent moon and stars. A long, slim ship races over the sea, her rowers bent to the oars, her prow lifting like a horse's neck. On the stern deck Odysseus lies on a rug under a sheet, fast asleep. A falcon flies behind, unable to keep up.",
  "Side-on, the ship across the whole width, the sleeper at the stern.",
  [C("When they began rowing out to sea, Odysseus fell into a deep, sweet, and almost deathlike slumber."),
   C("Even a falcon, swiftest of all birds, could not have kept pace with her.")]),
 ("p27","wide",["R39","R41"],"top",
  "A quiet cove before dawn; one star in the sky. The ship is run up on the sand. Four sailors carry Odysseus ashore, still asleep, in his rug, as gently as a child. Others carry bronze tripods and a chest towards a big olive tree beside the mouth of a cave.",
  "Side-on: the ship at one side, the men carrying the sleeper in the middle, the olive tree and cave at the other.",
  [C("The first thing they did was to lift Odysseus with his rug and linen sheet out of the ship, and lay him down upon the sand still fast asleep.")]),
 ("p28","wide",["R39"],"top",
  "Dawn. The cove is empty; far out, the ship is a speck going away. Odysseus sleeps on alone on the sand. Beside him, at the root of the great olive tree, stand bronze tripods, cauldrons and a chest. Behind rise the steep rocky hills of an island.",
  "Side-on, the sleeper and the treasure under the olive tree at one side, the empty sea and the far ship at the other.",
  [C("They put the presents all together by the root of the olive tree, and then they made the best of their way home again.")]),
]

REFS = [
 ("R33","Athena","calypso-ref-athena",True,""),
 ("R36","Nausicaa and her maids","nausicaa-ref-nausicaa",False,
  "Reference sheet for the princess Nausicaa, a girl of about seventeen: tall, slim and upright, with a long neck, her hair bound up in a band with a few curls loose, in a long belted dress with a patterned hem. A frank, fearless, friendly face. Show her three ways, side-on: standing still with her hands at her sides; driving a mule waggon with reins and a whip; and with one arm raised to throw a ball. Beside her, three of her maids, a little shorter, in plainer dresses with veils over their hair. Also their four-wheeled waggon with two mules. Landscape 3:2."),
 ("R37","Alcinous and Arete","nausicaa-ref-king-queen",False,
  "Reference sheet for the king and queen of the Phaeacians. King Alcinous: a stout, kindly, bearded man of about fifty with a band round his hair, in a long robe, seated on a throne with a drinking cup, a staff leaning beside him. Queen Arete: a calm, dignified woman, her hair covered, seated beside a hearth on a chair with a footstool, spinning wool with a distaff and spindle. Show each seated and standing, side-on. Landscape 3:2."),
 ("R38","The river mouth and the palace","nausicaa-ref-places",False,
  "Reference sheet of two places in the land of the Phaeacians. Left: a river mouth by the sea, with a row of square stone washing pools fed by a running stream, a pebble beach, and a thicket of olive bushes on a rise behind. Right: a rich palace hall seen side-on: tall columns, a round central hearth with a fire, a throne against a pillar, benches for guests along the wall, and torches held up by statues of boys. Far behind, a walled harbour town with ships' masts. Landscape 3:2."),
 ("R39","Odysseus among the Phaeacians","nausicaa-ref-odysseus",False,
  "Reference sheet for Odysseus in this story, matching his own reference sheet in face and build (strong, compact, short black beard), but bare-headed: his pointed cap was lost at sea. Show him three ways, side-on. One: shipwrecked, gaunt and crusted with salt, hair and beard wild and full of leaves, holding a big leafy olive branch that covers him from chest to knee. Two: washed and handsome, hair and beard thick and neatly curled, in a clean tunic and a fine long cloak pinned at the shoulder. Three: asleep on his side on a rug, under a sheet. Landscape 3:2."),
 ("R40","Demodocus the bard","nausicaa-ref-bard",False,
  "Reference sheet for the blind bard Demodocus: an old man with a long white beard and closed eyes, a wreath on his head, in a long robe, seated on a chair studded with silver, holding a lyre made from a tortoise shell with two curved arms. Show him twice, side-on: listening, with the lyre on his knee; and singing, head thrown back, fingers on the strings. Beside the chair a small table with a cup and a basket of bread. Landscape 3:2."),
 ("R41","The Phaeacian ship","nausicaa-ref-ship",False,
  "Reference sheet for a Phaeacian ship and her crew. The ship is longer, slimmer and finer than any other ship in this comic: a high curved prow like a horse's neck, a high curled stern, a single bank of many oars, a small stern deck, and no steering oar at all. Her crew are young beardless men in short tunics with bands round their hair. Show the ship side-on at full speed, and four of the sailors on a beach carrying a sleeping man in a rug. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books VI to VIII: Odysseus, shipwrecked, is found by the princess Nausicaa and taken in by the Phaeacians. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. This is a gentle, sunny story: a rich, peaceful people, girls in long dresses, a kind king and queen.
5. Odysseus is bare-headed in this story. When he first appears he hides behind a large leafy branch; he is always decently covered. Everyone else is fully dressed.
6. Athena is a tall woman in a crested helmet with a spear. Nothing glows: no halos, no light rays, no sparkles.
7. Dreams, songs and stories being told are drawn smaller, in thin pale cream outline with the black ground showing through.
8. Night is shown only by a thin crescent moon and a few small stars, or by torches indoors.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, musical notes, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-nausicaa", "prefix": "nausicaa", "title": "Nausicaa", "series": "The Odyssey, Books VI to VIII", "order": 80,
 "blurb": ("A princess goes to do the washing and finds a shipwrecked man in the bushes. He will not say who he is, "
           "until a song makes him weep."),
 "speakers": {"odysseus": "Odysseus", "nausicaa": "Nausicaa", "athena": "Athena", "alcinous": "King Alcinous"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

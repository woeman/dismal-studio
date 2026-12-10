# Source of truth for Odyssey episode 9, "The Beggar" (Books XIII, XIV and XVI).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Mist", "p01"), ("II. The Swineherd", "p10"), ("III. Father and Son", "p19")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R39","R46"],"top",
  "A cove wrapped in mist, drawn as soft level bands that hide the hills. Odysseus has woken on the sand and sits up beside a pile of bronze tripods and a chest, slapping his thighs with both hands in despair, staring round at a place he does not know.",
  "Side-on, Odysseus sitting up in the middle, the treasure beside him, bands of mist across the background.",
  [C("Odysseus woke up once more upon his own soil. He had been so long away that he did not know it again."),
   S("odysseus","Alas, among what manner of people am I fallen? Are they savage and uncivilised, or hospitable and humane?")]),
 ("p02","square",["R39"],"top",
  "A slim young shepherd in a cloak folded double over the shoulders, with sandals and a light javelin, has walked up out of the mist. Odysseus, on his feet now, greets the youth with an open hand.",
  "Side-on, Odysseus at one side, the young shepherd at the other.",
  [S("odysseus","My friend, tell me truly, what land and country is this?"),
   S("shepherd","Stranger, you must be very simple not to know what country this is. The name of Ithaca is known even as far as Troy.")]),
 ("p03","square",["R39"],"top",
  "Close on Odysseus. His eyes have lit up, but he keeps his face smooth and spreads one hand in an easy, storytelling gesture. The shepherd, at the edge of the panel, listens with the hint of a smile.",
  "Side-on, close on Odysseus, the shepherd's face at the edge.",
  [C("He did not speak the truth, and made up a lying story in the instinctive wiliness of his heart."),
   S("odysseus","I heard of Ithaca when I was in Crete beyond the seas. I am flying because I killed the fleetest runner in Crete.")]),
 ("p04","tall",["R33","R39"],"top",
  "The shepherd is gone. In the same spot stands Athena, tall, in her crested helmet and scaly cape, the javelin now a long spear. She smiles and strokes Odysseus's cheek with one hand. He stares up at her.",
  "Tall: Athena standing full height, Odysseus smaller beside her, looking up.",
  [S("athena","He must be indeed a shifty lying fellow who could surpass you in all manner of craft. Can you not drop your tricks, even now that you are in your own country again?"),
   S("athena","Did you not know Zeus's daughter Athena, me, who have been ever with you?")]),
 ("p05","wide",["R33","R39","R46"],"top",
  "The mist has rolled back. Athena points with her spear and the whole place stands clear: a sheltered harbour between two headlands, a great old olive tree at its head, the dark mouth of a cave beside it, and behind, a steep wooded mountain.",
  "Side-on: Athena and Odysseus at one side, the harbour, olive tree, cave and mountain across the rest.",
  [S("athena","This is the haven of the old merman Phorcys, and here is the olive tree that grows at the head of it, and this is the wooded mountain Neritum.")]),
 ("p06","square",["R39"],"top",
  "Odysseus on his knees, bent right down, both hands flat on the earth, kissing the ground.",
  "Side-on, the kneeling figure low in the square.",
  [C("Then Odysseus rejoiced at finding himself again in his own land, and kissed the bounteous soil.")]),
 ("p07","wide",["R33","R39","R46"],"top",
  "At the mouth of the cave Athena rolls a big stone across the entrance with one hand; inside, the bronze gleams. In front, under the great olive tree, two places on its roots where they will sit. Odysseus sets down the last tripod.",
  "Side-on: the cave and Athena with the stone at one side, the olive tree in the middle, Odysseus at the other.",
  [C("They stowed everything carefully away, and Athena set a stone against the door of the cave."),
   C("Then the two sat down by the root of the great olive, and consulted how to compass the destruction of the wicked suitors.")]),
 ("p08","wide",["R33","R39"],"top",
  "Athena and Odysseus sit facing each other on the roots of the olive tree. Between and behind them, in thin pale outline, what she describes: a hall full of young men sprawled on couches, feasting and drinking, and above them a woman alone at a loom.",
  "Side-on: Athena at one side, Odysseus at the other, the pale vision of the hall between them.",
  [S("athena","Think how you can lay hands on these disreputable people who have been lording it in your house these three years, courting your wife."),
   S("odysseus","Stand by my side, and I will fight three hundred men, if you, goddess, will be with me.")]),
 ("p09","tall",["R33","R42"],"top",
  "Athena touches Odysseus on the head with a short wand. He has become an old beggar: bent, wrinkled, thin-limbed, in a filthy torn tunic with a ragged deer skin over it, a battered old felt cap, leaning on a staff, a bag full of holes slung on a cord from his shoulder.",
  "Tall: Athena standing straight behind, the bent beggar in front and below her.",
  [C("Athena touched him with her wand and covered him with wrinkles, and withered the flesh over his whole body."),
   C("She threw an old rag of a wrap about him, and furnished him with a staff and a wallet all in holes.")]),
 # ---- Part II
 ("p10","wide",["R42","R43","R44"],"top",
  "A farm on a hilltop: a round yard walled with rough stones and topped with thorn bushes, a row of low sties, pigs everywhere, and a small hut. In front of the hut a sturdy old man, the swineherd Eumaeus, sits cutting a piece of leather with a knife. Up the track, small, comes the beggar on his staff.",
  "Side-on: the beggar small on the track at one side, the yard, sties and hut across the rest, Eumaeus seated by the hut.",
  [C("He took the rough track up through the wooded country, till he reached the place where Athena had said that he would find the swineherd."),
   C("He found him sitting in front of his hut, cutting out a pair of sandals from a good stout ox hide.")]),
 ("p11","square",["R42","R43"],"top",
  "Four big hounds, teeth bared, rush at the beggar. He has sat straight down on the ground and let his staff drop from his open hand.",
  "Side-on, the dogs charging from one side, the seated beggar at the other.",
  [C("When the hounds saw Odysseus they set up a furious barking and flew at him, but Odysseus was cunning enough to sit down and loose his hold of the stick."),
   X("RRRAUF!")]),
 ("p12","square",["R42","R43"],"top",
  "Eumaeus has run out, his piece of leather dropped behind him, and is flinging stones at the dogs, which slink away. With his other hand he reaches down to help the beggar up.",
  "Side-on, Eumaeus in the middle, the dogs retreating at one side, the beggar on the ground at the other.",
  [S("eumaeus","Old man, the dogs were likely to have made short work of you."),
   S("eumaeus","I have lost the best of masters, and am in continual grief on his account. But come inside.")]),
 ("p13","wide",["R42","R43"],"top",
  "Inside the hut, by a small fire. Eumaeus spreads a thick shaggy goat skin over a heap of rushes for his guest. The beggar stands leaning on his staff, one hand raised in thanks.",
  "Side-on, Eumaeus bending over the bed at one side, the beggar at the other, the fire between.",
  [S("odysseus","May Zeus, sir, grant you your heart's desire in return for the kind way in which you have received me."),
   S("eumaeus","Stranger, though a still poorer man should come here, it would not be right for me to insult him, for all strangers and beggars are from Zeus.")]),
 ("p14","square",["R42","R43"],"top",
  "The two sit facing each other on the floor. Eumaeus holds out roast meat still on the spit; beside him stands a wooden bowl of wine. The beggar reaches for the meat with both hands.",
  "Side-on, the two seated men, the spit between them.",
  [S("eumaeus","Fall to, stranger, on a dish of servant's pork. The fat pigs have to go to the suitors, who eat them up without shame or scruple.")]),
 ("p15","square",["R42"],"top",
  "Close on the beggar eating, tearing meat with his teeth. Under the ragged cap his eyes are not an old man's eyes: they are hard and fixed, looking at nothing.",
  "Close-up, profile.",
  [C("Odysseus went on eating and drinking ravenously without a word, brooding his revenge.")]),
 ("p16","wide",["R42","R43"],"top",
  "Night in the hut. Eumaeus talks sadly, staring into the fire, one hand open and empty. The beggar sits listening with his head bowed so that the cap hides his face. A dog sleeps with its head on Eumaeus's foot.",
  "Side-on, the two men seated either side of the fire.",
  [S("eumaeus","The wolves and birds of prey have long since torn Odysseus to pieces, or the fishes of the sea have eaten him."),
   S("eumaeus","Go where I may, I shall never find so good a master.")]),
 ("p17","wide",["R42","R43","R44","R45"],"top",
  "Early morning. A tall young man, Telemachus, with a spear and a traveller's cloak, walks in at the gate of the yard. The four hounds run to him wagging their tails and jumping up to lick his hands. In the doorway of the hut the beggar turns his head sharply.",
  "Side-on: Telemachus and the fawning dogs at the gate at one side, the hut with the beggar in the doorway at the other.",
  [S("odysseus","Eumaeus, I hear footsteps. The dogs are fawning upon him and not barking.")]),
 ("p18","square",["R42","R43","R45"],"top",
  "Eumaeus has dropped two wooden bowls, which roll on the floor, and thrown his arms round Telemachus, kissing his forehead. Behind them, in the corner, the beggar has half risen and stares at the young man.",
  "Side-on, Eumaeus and Telemachus embracing in the middle, the beggar smaller in the corner.",
  [S("eumaeus","So you are come, Telemachus, light of my eyes that you are."),
   C("A father could not be more delighted at the return of an only son.")]),
 # ---- Part III
 ("p19","square",["R42","R45"],"top",
  "Telemachus steps into the hut. The beggar has stood up stiffly to give him his seat. Telemachus stops him with a gentle hand on his shoulder.",
  "Side-on, the two facing each other, the young man taller and straight, the beggar bent.",
  [S("telemachus","Sit down, stranger. I can easily find another seat.")]),
 ("p20","wide",["R42","R43","R45"],"top",
  "The three sit at their meal. Telemachus speaks with his head low, turning a cup in his hands. The beggar leans forward, gripping his staff, his voice fierce. Eumaeus looks from one to the other.",
  "Side-on, the three seated figures: Telemachus, Eumaeus in the middle, the beggar.",
  [S("telemachus","My house is in the hands of numberless marauders, eating up my house under the pretext of paying court to my mother."),
   S("odysseus","If I were son to Odysseus, or indeed Odysseus himself, I would rather die fighting in my own house than see such disgraceful sights day after day.")]),
 ("p21","square",["R43","R45"],"top",
  "Eumaeus kneels at the door tying on his sandals, already half turned to go. Telemachus bends to him, a hand on his arm, speaking low.",
  "Side-on, Eumaeus kneeling at the doorway, Telemachus bending over him.",
  [S("telemachus","Old friend Eumaeus, go at once and tell Penelope that I am safe. Tell it to herself alone.")]),
 ("p22","tall",["R33","R42","R43","R45"],"top",
  "Athena stands outside the open door of the hut, tall as the doorpost, and beckons with a lift of her chin. The beggar, inside, sees her. Telemachus, sitting with his back to the door, sees nothing. The four hounds cower away along the wall, tails between their legs.",
  "Tall: Athena full height at the door, the hut interior beside her, the cowering dogs at the bottom.",
  [C("Athena stood against the side of the entry, and revealed herself to Odysseus, but Telemachus could not see her."),
   C("The dogs did not bark, but went scared and whining off to the other side of the yards.")]),
 ("p23","square",["R33","R42"],"top",
  "Outside, by the yard wall. Athena raises her short wand over the beggar's head. He looks up at her, waiting.",
  "Side-on, Athena at one side with the wand raised, the beggar at the other.",
  [S("athena","Odysseus, noble son of Laertes, it is now time for you to tell your son. Do not keep him in the dark any longer.")]),
 ("p24","tall",["R39","R45"],"top",
  "Odysseus stands in the doorway of the hut as himself: upright, strong, dark-bearded, in a clean tunic and cloak. Telemachus has jumped up and backed away, one arm across his eyes.",
  "Tall: Odysseus full length in the doorway, Telemachus shrinking back at the lower corner.",
  [S("telemachus","Stranger, how suddenly you have changed from what you were a moment or two ago. Are you some one or other of the gods that live in heaven?")]),
 ("p25","square",["R39","R45"],"top",
  "Odysseus has stepped forward and taken his son's face between his hands. A single tear runs down his cheek.",
  "Side-on, close on the two heads, father and son face to face.",
  [S("odysseus","I am no god. Why should you take me for one? I am your father, on whose account you grieve and suffer so much at the hands of lawless men.")]),
 ("p26","square",["R39","R45"],"top",
  "Telemachus has pulled back out of his hands and holds up a palm between them, shaking his head. Odysseus stands with his arms open and empty.",
  "Side-on, the two a pace apart.",
  [S("telemachus","You are not my father, but some god is flattering me with vain hopes."),
   S("odysseus","There is no other Odysseus who will come hereafter. Such as I am, it is I, who after long wandering have got home in the twentieth year to my own country.")]),
 ("p27","wide",["R39","R45"],"top",
  "Father and son sit on the floor of the hut locked in each other's arms, heads on each other's shoulders, both weeping with open mouths. Above the hut roof two eagles circle.",
  "Side-on, the embracing pair in the middle, the two eagles small above.",
  [C("Telemachus threw his arms about his father and wept."),
   C("They were both so much moved that they cried aloud like eagles that have been robbed of their half fledged young.")]),
 ("p28","wide",["R39","R45"],"top",
  "Later, by the fire. The two sit close, heads together, planning. Telemachus counts on his fingers, worried. Odysseus, calm, points one finger straight up.",
  "Side-on, the two seated figures leaning together over the fire.",
  [S("telemachus","Father, two men cannot stand against many and brave ones."),
   S("odysseus","Think whether Athena and her father Zeus may seem sufficient, or whether I am to try and find some one else as well.")]),
]

REFS = [
 ("R33","Athena","calypso-ref-athena",True,""),
 ("R39","Odysseus among the Phaeacians","nausicaa-ref-odysseus",True,""),
 ("R42","The beggar","beggar-ref-beggar",False,
  "Reference sheet for Odysseus disguised by Athena as an old beggar. It is the same man as on his own reference sheet, aged thirty years: bent back, deep wrinkles, thin withered arms and legs, a straggly grey beard, bleary eyes. He wears a filthy torn tunic, a ragged deer skin over one shoulder, and a battered, shapeless old pointed felt cap. He leans on a rough staff, and a leather bag full of holes hangs from his shoulder on a twisted cord. Show him four ways, side-on: standing bent over his staff; sitting on the ground; holding out a hand to beg; and a close-up of the face, where the eyes are still sharp. Landscape 3:2."),
 ("R43","Eumaeus and his dogs","beggar-ref-eumaeus",False,
  "Reference sheet for Eumaeus the swineherd: a sturdy, weather-beaten man of about sixty with a short grey beard and a kind, honest face, in a rough belted tunic and a shaggy goat-skin cloak, with a herdsman's staff. Show him three ways, side-on: seated, cutting leather with a knife; standing with his staff; and holding out meat on a spit. Beside him his four hounds, big, lean and fierce as wolves. Landscape 3:2."),
 ("R44","The swineherd's farm","beggar-ref-farm",False,
  "Reference sheet for the swineherd's farm on a hilltop in Ithaca. A large round yard walled with rough field stones and topped with thorn bushes, with an outer fence of split oak posts; inside, a row of twelve low stone sties, and pigs of all sizes wandering and wallowing. Beside the gate a small plain hut with a thatched roof and one door; inside it a hearth, a heap of rushes covered with a shaggy skin, and wooden bowls. Landscape 3:2."),
 ("R45","Telemachus","beggar-ref-telemachus",False,
  "Reference sheet for Telemachus, the son of Odysseus, about twenty years old: tall, slim, beardless or with only the first trace of a beard, short curly hair with a band round it, a serious, anxious, decent face. He looks like a young Odysseus. He wears a good tunic and a traveller's cloak, with a sword on a strap, and carries a long spear. Show him three ways, side-on: standing with his spear; seated, turning a cup in his hands; and full of emotion with one arm across his eyes. Landscape 3:2."),
 ("R46","The cove of Ithaca","beggar-ref-cove",False,
  "Reference sheet for the place where Odysseus lands in Ithaca. A small sheltered harbour between two rocky headlands. At the head of the beach, one great old olive tree with a thick twisted trunk. Beside it the dark mouth of a cave, with stone jars and bowls just visible inside. Behind, a steep mountain covered in trees. Show it twice: clear; and wrapped in mist, drawn as soft level bands that hide the mountain. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books XIII to XVI: Odysseus comes home to Ithaca after twenty years, disguised as an old beggar. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. This part of the story is set among poor country people: a stone pig farm, a thatched hut, rough clothes.
5. Odysseus has two looks. As himself he is strong, upright and dark-bearded in a clean cloak. As the beggar he is bent, wrinkled and ragged, with a battered felt cap, a staff and a bag. I will always say which.
6. Athena is a tall woman in a crested helmet with a spear. Nothing glows: no halos, no light rays, no sparkles, even when she works magic.
7. Things someone is describing are drawn smaller, in thin pale cream outline with the black ground showing through.
8. Night is shown only by a thin crescent moon and a few small stars, or by a small fire indoors. Mist is drawn as soft level bands.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-beggar", "prefix": "beggar", "title": "The Beggar", "series": "The Odyssey, Books XIII to XVI", "order": 90,
 "blurb": ("Home after twenty years, and he does not recognise it. A goddess turns him into an old tramp; "
           "a pig farmer feeds him; and a young man walks in at the gate."),
 "speakers": {"odysseus": "Odysseus", "athena": "Athena", "shepherd": "A young shepherd", "eumaeus": "Eumaeus",
              "telemachus": "Telemachus"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

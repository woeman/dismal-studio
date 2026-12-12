# Source of truth for Odyssey episode 7, "Calypso" (Book V: Calypso, the raft, Poseidon's storm).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Island", "p01"), ("II. The Raft", "p11"), ("III. The Storm", "p19")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R28","R33"],"top",
  "The council of the gods. Zeus sits on his throne with his sceptre. Before him stands Athena in her crested helmet, holding her spear, one hand out, pleading.",
  "Side-on, Zeus seated at one side, Athena standing at the other.",
  [S("athena","Father Zeus, there is not one of his subjects but has forgotten Odysseus, who ruled them as though he were their father."),
   S("athena","There he is, lying in great pain in an island where dwells the nymph Calypso, who will not let him go.")]),
 ("p02","square",["R15","R28"],"top",
  "Zeus turns on his throne and points with his sceptre at Hermes, who stands ready in his traveller's hat and winged sandals, holding his herald's wand.",
  "Side-on, Zeus seated, Hermes standing before him.",
  [S("zeus","Hermes, you are our messenger. Go and tell Calypso we have decreed that poor Odysseus is to return home.")]),
 ("p03","wide",["R15"],"top",
  "Hermes flies low and fast over the sea, his body stretched out flat, wand held forward, his winged sandals just clear of the wave tops. A sea bird flies beside him.",
  "Side-on, Hermes flying across the whole width just above the waves.",
  [C("He bound on his glittering golden sandals, and swooped down till he reached the level of the sea, whose waves he skimmed like a cormorant.")]),
 ("p04","wide",["R15","R30","R31"],"top",
  "The mouth of a great cave hung with a vine heavy with grapes. Inside, a fire burns and Calypso stands working at a tall loom. Round the cave grow tall trees full of birds, and four small streams run through flowers. Hermes has stopped at the edge to look.",
  "Side-on: Hermes small at one side, the cave mouth and Calypso at her loom in the middle, trees and streams round it.",
  [C("He found her at home. She was busy at her loom, shooting her golden shuttle through the warp and singing beautifully."),
   C("Even a god could not help being charmed with such a lovely spot.")]),
 ("p05","square",["R15","R30"],"top",
  "Inside the cave. Hermes sits on a fine chair with a small table of food and a cup beside him, one hand raised as he speaks. Calypso stands facing him, very still.",
  "Side-on, Hermes seated, Calypso standing.",
  [S("hermes","Zeus says that you are to let this man go at once, for it is decreed that he shall not perish here, far from his own people.")]),
 ("p06","square",["R30"],"top",
  "Close on Calypso, shaking with anger, fists clenched at her sides, chin up.",
  "Close-up, profile, head and shoulders.",
  [S("calypso","You gods ought to be ashamed of yourselves. You are always jealous, and hate seeing a goddess take a fancy to a mortal man."),
   S("calypso","I got fond of him and cherished him, and had set my heart on making him immortal.")]),
 ("p07","wide",["R1","R31"],"top",
  "A bare rocky shore. Odysseus sits hunched on a rock at the water's edge with his back to the island, head in his hand, staring out over a completely empty sea.",
  "Side-on, Odysseus small on his rock at one side, the empty sea across the rest.",
  [C("Odysseus was on the sea-shore as usual, looking out upon the barren ocean with tears in his eyes, groaning and breaking his heart for sorrow.")]),
 ("p08","square",["R1","R30"],"top",
  "Calypso has come up behind Odysseus on his rock and bends to lay a hand on his shoulder. He half turns his head.",
  "Side-on, the two figures close.",
  [S("calypso","My poor fellow, you shall not stay here grieving and fretting your life out any longer. I am going to send you away of my own free will."),
   S("calypso","Go, cut some beams of wood, and make yourself a large raft.")]),
 ("p09","square",["R1","R30"],"top",
  "Odysseus has sprung up and stepped back from her, one hand raised, palm out, eyes narrowed in suspicion. Calypso smiles and reaches out to touch his cheek.",
  "Side-on, the two facing each other.",
  [S("odysseus","Now goddess, there is something behind all this. Nothing shall make me go on board a raft unless you first solemnly swear that you mean me no mischief."),
   S("calypso","You know a great deal, but you are quite wrong here. My heart is not made of iron, and I am very sorry for you.")]),
 ("p10","wide",["R1","R30","R31"],"top",
  "Evening in the cave, by the fire. Odysseus and Calypso sit facing each other, each at a small table. On his are bread and meat; on hers a cup and a bowl of something finer. She leans towards him; he looks down at his hands.",
  "Side-on, the two seated figures facing each other, the fire between them.",
  [S("calypso","If you could only know how much suffering is in store for you, you would stay where you are, keep house along with me, and let me make you immortal."),
   S("odysseus","I am quite aware that my wife Penelope is nothing like so tall or so beautiful as yourself. Nevertheless, I want to get home, and can think of nothing else.")]),
 # ---- Part II
 ("p11","tall",["R1","R30"],"top",
  "Morning. Among very tall straight trees, Calypso hands Odysseus a great bronze axe with a double blade. He takes it in both hands, looking up at the trunks.",
  "Tall: the tree trunks running the whole height, the two figures at the bottom.",
  [C("She gave him a great bronze axe that suited his hands, and led the way to the far end of the island, where the largest trees grew.")]),
 ("p12","wide",["R1"],"top",
  "Odysseus at work, stripped to the waist. A tree is falling at one side. In the middle he swings the axe at another. At the other side lie trunks already trimmed and squared, laid in a row.",
  "Side-on: the falling tree, Odysseus mid-swing, the row of squared trunks.",
  [C("He cut down twenty trees in all and adzed them smooth, squaring them by rule in good workmanlike fashion.")]),
 ("p13","square",["R1","R34"],"top",
  "Close on Odysseus kneeling on the timbers, turning an auger with both hands to bore a hole. Wooden pegs and a mallet lie beside him. The timbers are already joined side by side.",
  "Side-on, close on the hands, the auger and the timbers.",
  [C("Calypso came back with some augers, so he bored holes with them, and fitted the timbers together with bolts and rivets.")]),
 ("p14","wide",["R1","R30","R34"],"top",
  "The finished raft on the beach: broad and flat, with a raised deck, a low fence of woven wicker round the edge, a mast with a yard, and a steering oar. Odysseus ties off a rope. Calypso arrives carrying a folded cloth for the sail.",
  "Side-on, the raft across the middle, Calypso arriving at one side.",
  [C("He made a mast with a yard arm, and a rudder to steer with. Calypso brought him some linen to make the sails, and he made these too, excellently."),
   C("In four days he had completed the whole work.")]),
 ("p15","wide",["R1","R30","R34"],"top",
  "The raft moves away from the shore under its square sail. Odysseus sits at the steering oar facing forward, with two skins and a bag at his feet. On the beach behind him Calypso stands alone, hands empty at her sides, watching.",
  "Side-on, Calypso small on the shore at one side, the raft leaving at the other.",
  [C("On the fifth day Calypso sent him from the island. She gave him a goat skin full of black wine, and another larger one of water."),
   C("Moreover, she made the wind fair and warm for him, and gladly did Odysseus spread his sail before it.")]),
 ("p16","square",["R1","R34"],"top",
  "Night at sea, shown by a crescent moon. Odysseus sits wide awake at the steering oar, his face turned up and to his left, where seven small stars are set in the shape of a ladle.",
  "Side-on, Odysseus on the raft low in the picture, the stars above and to one side.",
  [C("He never closed his eyes, but kept them fixed on the Pleiads and on the Bear, for Calypso had told him to keep this to his left.")]),
 ("p17","wide",["R1","R34"],"top",
  "Day. Far ahead of the raft, low on the horizon, a rounded line of mountains rises out of the sea like a shield lying flat. Odysseus half stands at the oar, shading his eyes.",
  "Side-on, the raft at one side, the low rounded land small at the far side.",
  [C("Days seven and ten did he sail over the sea, and on the eighteenth the dim outlines of the mountains of the Phaeacian coast appeared, rising like a shield on the horizon.")]),
 ("p18","tall",["R32","R34"],"top",
  "Poseidon stands in his chariot on a mountain peak, trident in hand, and glares down. Far below and far away, tiny on the sea, is the raft with its sail.",
  "Tall: Poseidon large on the peak in the upper middle, the tiny raft at the bottom corner.",
  [S("poseidon","So the gods have been changing their minds about Odysseus while I was away. Still, he shall have plenty of hardship yet before he has done with it.")]),
 # ---- Part III
 ("p19","wide",["R8","R32"],"top",
  "Poseidon, waist-deep in the sea, drives his trident down into the water and stirs it. Round him the waves rise into steep curling peaks, and four small winged men with puffed cheeks, the winds, rush in from every side at once.",
  "Side-on, Poseidon in the middle, the four winds flying in from both sides.",
  [C("He grasped his trident, stirred it round in the sea, and roused the rage of every wind that blows."),
   C("Winds from East, South, North and West fell upon him all at the same time.")]),
 ("p20","tall",["R1","R34"],"top",
  "A towering wave curls over the raft. The mast has snapped half way up, the sail and yard are flying off, and Odysseus is thrown through the air off the deck, arms spread.",
  "Tall: the wave rearing up one side, the broken mast in the middle, Odysseus in mid-air.",
  [S("odysseus","I am afraid Calypso was right when she said I should have trouble by sea before I got back home. It is all coming true."),
   C("As he spoke, a sea broke over him with such terrific fury that he was carried overboard a long way off."),
   X("KRAKK")]),
 ("p21","square",["R1","R8","R34"],"top",
  "Odysseus hauls himself back on to the mastless raft by his arms, hair and beard streaming water. Two winged winds blow at the raft from opposite sides, spinning it.",
  "Side-on, Odysseus climbing aboard in the middle, a wind at each side.",
  [C("He swam as fast as he could towards it, got hold of it, and climbed on board again."),
   C("The sea took the raft and tossed it about as Autumn winds whirl thistledown round and round upon a road.")]),
 ("p22","wide",["R1","R34","R35"],"top",
  "A sea goddess, Ino, has risen out of the waves and sits lightly on the edge of the raft: a young woman with wet hair, the lower folds of her robe still in the water. She holds out a long veil to Odysseus, who kneels on the deck gripping the timbers.",
  "Side-on, Ino at one end of the raft, Odysseus at the other, the veil between them.",
  [S("ino","My poor good man, why is Poseidon so furiously angry with you? For all his bluster he will not kill you."),
   S("ino","Take my veil and put it round your chest. You can come to no harm so long as you wear it.")]),
 ("p23","square",["R1","R34"],"top",
  "Odysseus alone again on the pitching raft, holding the veil up in one hand and frowning at it with deep distrust. With the other hand he grips the deck. Behind him rings spread on the water where the goddess dived.",
  "Side-on, close on Odysseus and the veil.",
  [S("odysseus","This is only some one or other of the gods who is luring me to ruin by advising me to quit my raft."),
   S("odysseus","I will stick to the raft as long as her timbers hold together.")]),
 ("p24","tall",["R1","R34"],"top",
  "A huge wave breaks straight down on the raft and bursts it apart. Timbers fly outward in every direction like straws. Odysseus is in the middle of them, arms over his head.",
  "Tall: the wave coming down from the upper middle, the raft exploding at the bottom.",
  [C("Poseidon sent a terrible great wave that broke right over the raft, which then went to pieces as though it were a heap of dry chaff tossed about by a whirlwind.")]),
 ("p25","square",["R1","R32","R35"],"top",
  "Odysseus sits astride a single plank like a rider on a horse, the veil tied round his chest under his arms. Behind him, smaller, Poseidon turns his sea chariot and horses away, looking back over his shoulder.",
  "Side-on, Odysseus on the plank in front, Poseidon driving away behind.",
  [C("Odysseus got astride of one plank and rode upon it as if he were on horseback. He bound Ino's veil under his arms, and plunged into the sea."),
   S("poseidon","There now, swim up and down as you best can. I do not think you will be able to say that I have let you off too lightly.")]),
 ("p26","wide",["R1","R8","R33"],"top",
  "Athena stands on a cloud bank holding three of the small winged winds still, gathered under her arm and by the wrist like naughty children. The fourth she lets fly. Below, on long smooth swells, a tiny swimmer with a veil round his chest.",
  "Side-on, Athena and the winds across the upper middle, the swimmer small below.",
  [C("But Athena resolved to help Odysseus, so she bound the ways of all the winds except one."),
   C("He floated about for two nights and two days in the water, with a heavy swell on the sea and death staring him in the face.")]),
 ("p27","tall",["R1"],"top",
  "A sheer black cliff with surf exploding against it. Odysseus clings to the rock face with both hands, his body flattened against it, as a wave drags back at him.",
  "Tall: the cliff running the whole height, Odysseus clinging in the middle, the wave pulling away below.",
  [C("A wave caught him and took him with such force against the rocks that he would have been smashed, if Athena had not shown him what to do."),
   C("He caught hold of the rock with both hands and clung to it, groaning with pain, till the wave retired.")]),
 ("p28","wide",["R1","R35"],"top",
  "The calm mouth of a river, with reeds on its bank. Odysseus lies face down among the reeds, arms spread, his lips to the ground. Behind him the veil floats away down the stream, and at the edge of the panel two hands rise from the water to take it.",
  "Side-on, Odysseus lying in the reeds in the middle, the veil and the two hands at the far side.",
  [C("He swam on till he came to the mouth of a river. Then the god staid his stream and stilled the waves, making all calm before him."),
   C("He left the river, laid himself down among the rushes, and kissed the bounteous earth.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R8","The winds and the sack","winds-ref-winds",True,""),
 ("R15","Hermes and the moly","circe-ref-hermes",True,""),
 ("R28","Zeus","cattle-ref-zeus",True,""),
 ("R30","Calypso","calypso-ref-calypso",False,
  "Reference sheet for the nymph Calypso, a goddess: tall, taller than a mortal woman, and beautiful, with long braided hair. She wears a long fine robe with many thin folds, a golden belt and a light veil over the back of her head. She must look clearly different from Circe: gentler and sadder, with no wand and no animals. Show her three ways, side-on: standing at a tall upright loom holding a shuttle; standing with her arms at her sides, proud and angry; and standing alone with empty hands, looking away to one side. Landscape 3:2."),
 ("R31","Calypso's cave","calypso-ref-cave",False,
  "Reference sheet for Calypso's island of Ogygia. Left: the wide mouth of a cave in a hillside, hung with a vine heavy with bunches of grapes; inside, a hearth fire and a tall loom. Round the cave stand tall trees, poplar and cypress, with owls, hawks and sea-crows perched in them; four small streams run side by side through beds of flowers. Right: the island's bare rocky shore, with one flat rock at the water's edge where a man might sit and look out to sea. Landscape 3:2."),
 ("R32","Poseidon","calypso-ref-poseidon",False,
  "Reference sheet for Poseidon, god of the sea, as on ancient Greek vases: a big, powerful, bearded man with long wet hair bound by a band, in a long robe draped over one shoulder, always holding a trident, a tall three-pronged fish spear. He looks like Zeus's brother, but wilder. Show him three ways, side-on: standing with the trident upright, scowling; driving the trident downward to stir the sea; and driving a chariot drawn by two horses across the wave tops. Landscape 3:2."),
 ("R33","Athena","calypso-ref-athena",False,
  "Reference sheet for the goddess Athena, as on ancient Greek vases: a tall, upright young woman in a long robe, wearing a helmet with a high crest pushed back on her head, and over her shoulders the aegis, a short scaly cape edged with small snakes. She carries a long spear. Calm, clever, watchful face. An owl sits near her. Show her three ways, side-on: standing with her spear upright; one arm stretched out, pointing; and bending slightly forward, speaking kindly to someone smaller. Landscape 3:2."),
 ("R34","The raft","calypso-ref-raft",False,
  "Reference sheet for the raft Odysseus builds: broad and flat, made of squared tree trunks pegged side by side, with a raised plank deck, a low fence of woven wicker round the edge, a single mast with a yard and a square linen sail, and a steering oar at the back. Show it three ways, side-on: whole, under sail, with one man sitting at the steering oar; with the mast snapped half way up and no sail; and broken into loose timbers, with one man astride a single plank. Landscape 3:2."),
 ("R35","Ino and her veil","calypso-ref-ino",False,
  "Reference sheet for the sea goddess Ino, also called Leucothea: a slender young woman with long wet hair and a kind face, in a thin clinging robe, who rises out of the sea. In her hands she holds a long, light veil or scarf. Show her three ways, side-on: rising from the waves to the waist with a gull beside her; sitting lightly on the edge of a raft holding out the veil; and only her two hands reaching up out of the water to catch the floating veil. Also show the veil tied round a man's chest, under his arms. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book V: Calypso's island, the raft and Poseidon's storm. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground; rocks and ships may be solid black with scratched-in detail. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. Odysseus is alone in this story: he has no crew and no ship. He always wears his pointed felt cap.
5. Gods are drawn like people, a little taller than mortals, each with their own sign: Zeus a sceptre, Hermes a wand and winged sandals, Poseidon a trident, Athena a crested helmet and spear. Nothing glows: no halos, no light rays, no magic sparkles.
6. The winds are small winged men with puffed cheeks, as on the winds reference sheet. Never clouds with faces.
7. The sea is drawn as vase painters drew it: rows of stylised curling waves, rising into tall curling peaks in the storm. Night is shown only by a thin crescent moon and a few small stars.
8. Everyone is decently draped. Violence is flat and stylised, with no blood and no gore.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-calypso", "prefix": "calypso", "title": "Calypso", "series": "The Odyssey, Book V", "order": 70,
 "blurb": ("Seven years on an island with a goddess who offers to make him immortal. He builds a raft instead."),
 "speakers": {"odysseus": "Odysseus", "calypso": "Calypso", "hermes": "Hermes", "zeus": "Zeus", "athena": "Athena",
              "poseidon": "Poseidon", "ino": "Ino"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

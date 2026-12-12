# Source of truth for Odyssey episode 10, "The Stranger" (Books XVII to XX).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Threshold", "p01"), ("II. The King of the Beggars", "p11"), ("III. The Scar", "p17")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R42","R43","R48"],"top",
  "A road ending at the gate of a great house with a high wall and tall double doors. Eumaeus, with his staff, has stopped and turned to warn the beggar, pointing at the doors. The beggar leans on his own staff and shrugs.",
  "Side-on: the two men on the road at one side, the wall and great doors of the house at the other.",
  [S("eumaeus","Do not wait long, or some one may see you loitering about outside, and throw something at you."),
   S("odysseus","I am quite used to being beaten and having things thrown at me. I have been so much buffeted about in war and by sea that I am case-hardened.")]),
 ("p02","wide",["R42","R43","R50"],"top",
  "Just inside the gate, beside the stable doors, a heap of straw and dung. On it lies a very old hound, thin, ribs showing, coat patchy. He has lifted his grey head and pricked his ears towards the two men walking past.",
  "Side-on: the old dog on his heap at one side, the two men passing at the other.",
  [C("A dog that had been lying asleep raised his head and pricked up his ears. This was Argos, whom Odysseus had bred before setting out for Troy.")]),
 ("p03","square",["R50"],"top",
  "Close on the old hound. His ears are laid back flat now and his tail beats the straw, his eyes fixed on someone outside the picture. His front legs strain, but he cannot get up.",
  "Side-on, the dog filling the lower two thirds of the square.",
  [C("As soon as he saw Odysseus standing there, he dropped his ears and wagged his tail, but he could not get close up to his master.")]),
 ("p04","square",["R42","R43"],"top",
  "The beggar has turned his face away from Eumaeus and wipes one eye quickly with the back of his hand. Eumaeus, looking the other way at the dog, notices nothing.",
  "Side-on, the two men back to back, the beggar nearer.",
  [C("Odysseus dashed a tear from his eyes without Eumaeus seeing it."),
   S("odysseus","Eumaeus, what a noble hound that is over yonder on the manure heap."),
   S("eumaeus","This hound belonged to him who has died in a far country.")]),
 ("p05","wide",["R42","R48","R50"],"top",
  "Eumaeus has gone in through the house door. The beggar stands alone in the courtyard, looking back. On his heap the old hound lies stretched out flat, head on his paws, eyes closed, perfectly still.",
  "Side-on: the still dog at one side, a wide empty space, the beggar at the door at the other.",
  [C("But Argos died as soon as he had recognised his master.")]),
 ("p06","wide",["R42","R45","R48","R49"],"top",
  "The great hall. Dozens of richly dressed young men sprawl at small tables, eating and drinking; servants carve meat and pour wine; meat bones litter the floor. The beggar shuffles from table to table with his hand held out. At one table Telemachus sits rigid, watching.",
  "Side-on along the hall: the row of feasting suitors, the bent beggar among them, Telemachus at one end.",
  [C("Odysseus went on his round, going from left to right, and stretched out his hands to beg as though he were a real beggar.")]),
 ("p07","square",["R42","R49"],"top",
  "A handsome, arrogant young man, Antinous, leans back in his chair with a full table in front of him and scowls at the beggar, flicking his hand to shoo him away.",
  "Side-on, Antinous seated at one side, the beggar's outstretched hand entering from the other.",
  [S("antinous","What god can have sent such a pestilence to plague us during our dinner? Get out, into the open part of the court.")]),
 ("p08","square",["R42","R49"],"top",
  "The beggar has stepped back from the table but looks Antinous straight in the eye, one finger raised. Antinous is half out of his chair, furious.",
  "Side-on, the two facing each other across the loaded table.",
  [S("odysseus","Your looks, my fine sir, are better than your breeding."),
   S("odysseus","Though you are in another man's house, and surrounded with abundance, you cannot find it in you to give him even a piece of bread.")]),
 ("p09","tall",["R42","R49"],"top",
  "Antinous, on his feet, has hurled a heavy wooden footstool. It strikes the beggar high on the back of the right shoulder. The beggar does not move at all: he stands planted like a post, head lowered.",
  "Tall: the beggar standing full length in the middle, the footstool striking his shoulder, Antinous's throwing arm at one edge.",
  [C("With these words he threw a footstool at him, and hit him on the right shoulder blade."),
   C("Odysseus stood firm as a rock, and the blow did not even stagger him, but he shook his head in silence as he brooded on his revenge."),
   X("THUD")]),
 ("p10","square",["R42","R48"],"top",
  "The beggar sits on the wide stone threshold of the hall with his back against the doorpost, his bag at his feet, and speaks out into the room with one hand raised.",
  "Side-on, the beggar seated in the doorway.",
  [S("odysseus","If the poor have gods and avenging deities at all, I pray them that Antinous may come to a bad end before his marriage.")]),
 # ---- Part II
 ("p11","wide",["R42","R48","R51"],"top",
  "A second beggar has arrived: Irus, a huge, flabby, swaggering tramp. He stands over Odysseus on the threshold with his fists on his hips, belly out. Odysseus, seated, looks up at him without moving.",
  "Side-on: Irus standing large at one side, the beggar seated in the doorway at the other.",
  [S("irus","Be off, old man, from the doorway, or you shall be dragged out neck and heels."),
   S("odysseus","There is room enough in this doorway for the pair of us.")]),
 ("p12","wide",["R42","R49","R51"],"top",
  "The suitors have left their tables and crowd round the two tramps in a laughing ring, cups in hand. Antinous, in front, claps his hands with delight.",
  "Side-on: the ring of laughing young men, the two ragged figures in the middle.",
  [S("antinous","This is the finest sport that you ever saw. The stranger and Irus have quarreled and are going to fight. Let us set them on to do so at once.")]),
 ("p13","tall",["R42","R51"],"top",
  "The beggar has tied his rags up round his waist for the fight. Under them his thighs, chest and arms are thick with muscle: a fighter's body under an old man's head. Behind him Irus stares, his knees knocking, held in place by two grinning servants.",
  "Tall: the beggar full length in front, Irus trembling smaller behind.",
  [C("Odysseus girded his old rags about his loins, thus baring his stalwart thighs, his broad chest and shoulders, and his mighty arms."),
   S("suitors","The stranger has brought such a thigh out of his old rags that there will soon be nothing left of Irus.")]),
 ("p14","square",["R42","R51"],"top",
  "One blow. The beggar's fist has landed under Irus's ear. Irus is toppling over backwards, arms flung wide, feet leaving the ground.",
  "Side-on, the beggar's arm fully stretched, Irus falling away from it. Stylised, no blood.",
  [C("Irus hit Odysseus on the right shoulder. But Odysseus gave Irus a blow on the neck under the ear, and he fell groaning in the dust."),
   X("KRAK")]),
 ("p15","wide",["R42","R48","R49","R51"],"top",
  "The beggar has dragged Irus by one foot across the courtyard and props him sitting against the wall by the gate, pushing a staff into his limp hands. Behind, the suitors are helpless with laughter, bent double, arms in the air.",
  "Side-on: the laughing suitors at one side, the beggar propping Irus against the gate wall at the other.",
  [S("odysseus","Sit here, and keep the dogs and pigs off. If you try to make yourself king of the beggars any more you shall fare still worse."),
   C("The suitors threw up their hands and nearly died of laughter.")]),
 ("p16","wide",["R42","R47","R48"],"top",
  "Night. The hall is empty of suitors; tables are pushed aside, a brazier burns. The beggar sits alone near the fire. Down a staircase at the far end comes Penelope, veiled, followed by two maids, one carrying a chair inlaid with spirals.",
  "Side-on: the beggar by the fire at one side, Penelope coming down the stairs at the other.",
  [C("Then Penelope came down from her room, and they set her a seat inlaid with scrolls of silver and ivory near the fire in her accustomed place.")]),
 # ---- Part III
 ("p17","wide",["R42","R47"],"top",
  "Penelope sits in her fine chair on one side of the brazier; the beggar sits on a low stool covered with a fleece on the other. She leans a little forward, hands in her lap. He keeps his head down under the battered cap.",
  "Side-on, the two seated figures facing each other across the fire.",
  [S("penelope","Stranger, I shall first ask you who and whence are you? Tell me of your town and parents."),
   S("odysseus","Madam, ask me some other question, and do not seek to know my race and family, or you will recall memories that will yet more increase my sorrow.")]),
 ("p18","wide",["R47"],"top",
  "Penelope speaks, one hand lifted. Behind her, in thin pale outline, two small pictures of herself: in one she weaves at a tall loom under a sun disc; in the other she stands at the same loom under a crescent moon, holding a torch and pulling the threads out.",
  "Side-on: Penelope at one side, the two pale pictures of the loom across the rest.",
  [S("penelope","I used to keep working at my great web all day long, but at night I would unpick the stitches again by torch light. I fooled them in this way for three years.")]),
 ("p19","square",["R42"],"top",
  "Close on the beggar, speaking smoothly, eyes lowered, one hand spread as if laying out a tale.",
  "Close-up, profile, head and shoulders.",
  [S("odysseus","It was in Crete that I saw Odysseus and showed him hospitality, for the winds took him there as he was on his way to Troy.")]),
 ("p20","tall",["R42","R47"],"top",
  "Penelope weeps, her veil pulled half across her face, tears running down her cheek and falling. An arm's length away the beggar sits rigid, staring straight ahead with wide fixed eyes, his hands gripping his own knees.",
  "Tall: Penelope above and to one side, the rigid beggar below and to the other.",
  [C("Penelope wept as she listened, for the husband who was all the time sitting by her side."),
   C("Odysseus felt for her and was sorry for her, but he kept his eyes as hard as horn or iron.")]),
 ("p21","square",["R47","R52"],"top",
  "Penelope, composed again, turns in her chair and beckons to a very old woman, Eurycleia, who comes forward bent, in a plain dress and head cloth.",
  "Side-on, Penelope seated at one side, the old nurse approaching from the other.",
  [S("penelope","Come here, Eurycleia, and wash your master's age-mate. I suppose Odysseus's hands and feet are very much the same now as his are, for trouble ages all of us dreadfully fast.")]),
 ("p22","square",["R42","R52"],"top",
  "Eurycleia kneels and sets down a wide bronze basin, pouring water into it from a jug. The beggar has shifted his stool round so that his back is to the fire and his legs are in shadow; he watches her warily.",
  "Side-on, the kneeling nurse and basin at one side, the beggar turned away from the fire at the other.",
  [C("Odysseus sat by the fire, but ere long he turned away from the light, for it occurred to him that when the old woman had hold of his leg she would recognise a certain scar which it bore.")]),
 ("p23","wide",["R42","R52"],"top",
  "Close on the old woman's two hands holding the beggar's leg above the basin; on the thigh just above the knee is a long pale scar. Behind, in thin pale outline, her memory: a boy with a spear, and a great wild boar charging him out of a thicket, its tusk at his leg.",
  "Side-on: the hands, the leg and the scar large at one side, the pale boar hunt across the rest.",
  [C("She at once knew the scar as one that had been given him by a wild boar, when he was hunting on Mount Parnassus.")]),
 ("p24","tall",["R42","R52"],"top",
  "She has let go. The leg drops, the bronze basin tips over and water pours out across the floor. The old woman's hands are still in the air, open, and her mouth is open too.",
  "Tall: her raised hands near the middle, the falling leg and the overturning basin below.",
  [C("She dropped the foot at once. The leg fell into the bath, which rang out and was overturned, so that all the water was spilt on the ground."),
   X("CLANG")]),
 ("p25","square",["R42","R52"],"top",
  "Eurycleia, tears running down her face, has reached up and taken the beggar's chin in her hand, as one would a child's. He looks down at her.",
  "Side-on, close on the two faces, hers lower, looking up.",
  [S("eurycleia","My dear child, I am sure you must be Odysseus himself, only I did not know you till I had actually touched and handled you.")]),
 ("p26","square",["R42","R47","R52"],"top",
  "The beggar has gripped the old woman by the throat with his right hand and pulled her close with his left, his mouth at her ear. Behind them, small, Penelope sits gazing into the fire, turned the other way, noticing nothing.",
  "Side-on, the two heads close together in front, Penelope small in the background facing away.",
  [S("odysseus","Nurse, do you wish to be the ruin of me? Hold your tongue, and do not say a word about it to any one else in the house."),
   S("eurycleia","I will hold my tongue like a stone or a piece of iron.")]),
 ("p27","wide",["R42","R47"],"top",
  "Penelope and the beggar by the fire again. She points across the hall. Behind her, in thin pale outline, what she plans: twelve axe heads set upright in a straight row, and a great curved bow hanging on a peg.",
  "Side-on: Penelope at one side, the beggar at the other, the pale row of axes and the bow between and above them.",
  [S("penelope","I am about to hold a tournament of axes. Whichever of them can string the bow most easily, and send his arrow through all the twelve axes, him will I follow."),
   S("odysseus","You need not defer your tournament, for Odysseus will return ere ever they can string the bow.")]),
 ("p28","wide",["R42","R48"],"top",
  "Deep night, a crescent moon over the courtyard. The beggar lies on a spread ox hide in the porch of his own house, wide awake, on his back, one fist pressed hard against his chest.",
  "Side-on, the lying figure along the bottom, the dark doorway behind, the moon above.",
  [S("odysseus","Heart, be still. You had worse than this to bear on the day when the terrible Cyclops ate your brave companions.")]),
]

REFS = [
 ("R42","The beggar","beggar-ref-beggar",True,""),
 ("R43","Eumaeus and his dogs","beggar-ref-eumaeus",True,""),
 ("R45","Telemachus","beggar-ref-telemachus",True,""),
 ("R47","Penelope","stranger-ref-penelope",False,
  "Reference sheet for Penelope, wife of Odysseus and queen of Ithaca, about forty: tall, grave and beautiful, with a tired, watchful, intelligent face. Her hair is bound up and covered by a long veil that she can draw across her face; she wears a long, finely pleated dress with a patterned border. She must look different from Circe, Calypso and Nausicaa: older, plainer in dress, and sad. Show her four ways, side-on: standing, holding the edge of her veil beside her cheek; seated in a chair inlaid with spirals, hands in her lap; weeping, the veil half across her face; and standing at a tall upright loom. Landscape 3:2."),
 ("R48","The house of Odysseus","stranger-ref-house",False,
  "Reference sheet for the house of Odysseus in Ithaca, side-on. Left: the outside, a high wall with tall double doors, and inside it a courtyard with stable doors. Middle: the great hall, long and high, with painted columns, a central hearth, a wide stone threshold at the doorway, many small tables and chairs, shields and spears hung in a row on the wall. Right: a staircase going up to the women's rooms, and a porch with a bed of ox hides. It is a rich house that has been badly used: bones and spilt cups on the floor. Landscape 3:2."),
 ("R49","The suitors","stranger-ref-suitors",False,
  "Reference sheet for the suitors, the young noblemen who have taken over Odysseus's house: handsome, idle, overfed young men with oiled curly hair and wreaths, in fine patterned cloaks, with wine cups. Show five of them, side-on. In front, larger, their two leaders. Antinous: the handsomest and the cruellest, dark hair, a sneer, his chin up. Eurymachus: smooth and smiling, with a short neat beard. Behind them three others lounging, drinking and laughing. Landscape 3:2."),
 ("R50","Argos the hound","stranger-ref-argos",False,
  "Reference sheet for Argos, the old hunting dog of Odysseus: a large, long-legged, once splendid hound, now very old, thin and grey-muzzled, his ribs showing, his coat patchy. Show him three ways, side-on: lying on a heap of straw with his head raised and ears pricked; ears flat back and tail wagging, trying to rise; and lying stretched out with his head on his paws, eyes closed. In one corner, small, the same dog young and strong, running. Landscape 3:2."),
 ("R51","Irus the tramp","stranger-ref-irus",False,
  "Reference sheet for Irus, a town beggar: a huge, tall, flabby man with a big belly and thin legs, a round greedy face and a wide mouth, in dirty rags, with a staff. He is all bulk and no strength. Show him three ways, side-on: swaggering with his fists on his hips; frightened, knees knocking, hands up; and slumped sitting against a wall with a staff propped in his hands. Landscape 3:2."),
 ("R52","Eurycleia","stranger-ref-eurycleia",False,
  "Reference sheet for Eurycleia, the old nurse of Odysseus: a very old, small, bent but tough woman with a deeply lined, loving face, her hair tied up in a plain cloth, in a simple long dress with the sleeves pushed up. Show her three ways, side-on: standing, hands clasped; kneeling beside a wide bronze basin with a water jug; and with both hands thrown up in astonishment. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books XVII to XX: Odysseus, disguised as an old beggar, enters his own house, which is full of his wife's suitors. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece, inside a rich house: columns, small tables, cups, braziers.
5. Odysseus is the beggar throughout: bent, wrinkled and ragged, with a battered felt cap, a staff and a bag. Nobody in the pictures knows who he is. Only in the fight does his body show strong under the rags.
6. The suitors are well-dressed, idle young men. They sneer and laugh; they are not monsters.
7. Memories, and things someone is describing, are drawn smaller, in thin pale cream outline with the black ground showing through.
8. Night is shown only by a thin crescent moon and a few small stars, or indoors by a brazier or a torch. Nothing glows.
9. Violence is flat and stylised, with no blood and no gore.
10. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
11. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
12. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-stranger", "prefix": "stranger", "title": "The Stranger", "series": "The Odyssey, Books XVII to XX", "order": 100,
 "blurb": ("An old tramp begs for scraps in a great house. The dog knows him. The nurse knows him. "
           "His wife sits an arm's length away and weeps for her husband."),
 "speakers": {"odysseus": "Odysseus", "eumaeus": "Eumaeus", "antinous": "Antinous", "irus": "Irus",
              "suitors": "The suitors", "penelope": "Penelope", "eurycleia": "Eurycleia"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

# Source of truth for Odyssey episode 11, "The Bow" (Books XXI and XXII).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Contest", "p01"), ("II. The String", "p11"), ("III. The Reckoning", "p19")]

PANELS = [
 # ---- Part I
 ("p01","tall",["R47","R53"],"top",
  "A storeroom lined with chests and jars. Penelope stands on a low platform and reaches up with both hands to lift a great curved bow in its case down from a peg high on the wall. A quiver hangs beside it.",
  "Tall: Penelope reaching up in the lower half, the bow on its peg in the upper middle.",
  [C("She took down the bow with its bow case from the peg on which it hung.")]),
 ("p02","square",["R47","R53"],"top",
  "Penelope sits on a chest with the great bow laid across her knees, half drawn out of its case, her head bowed over it, weeping.",
  "Side-on, the seated figure and the bow.",
  [C("She sat down with it on her knees, weeping bitterly as she took the bow out of its case.")]),
 ("p03","wide",["R47","R49","R53"],"top",
  "The great hall. Penelope stands beside a tall column with her veil held before her face, a maid on each side of her, one carrying the bow, the other the quiver. All along the hall the suitors have stopped eating and turned to stare.",
  "Side-on: Penelope and her two maids by the column at one side, the row of staring suitors across the rest.",
  [S("penelope","Listen to me, you suitors. I will bring out the mighty bow of Odysseus, and whomsoever of you shall string it most easily, and send his arrow through each one of twelve axes, him will I follow.")]),
 ("p04","wide",["R43","R45","R53"],"top",
  "Down the middle of the hall twelve axes stand upright in one straight row, set in a shallow trench, each with a round hole in its blade, all the holes in a line. Telemachus stamps the earth firm round the last one. Eumaeus carries the bow forward in both arms, tears on his face.",
  "Side-on: the long row of twelve axes across the middle, Telemachus at one end, Eumaeus with the bow at the other.",
  [C("She told Eumaeus to set the bow and the pieces of iron before the suitors, and Eumaeus wept as he took them.")]),
 ("p05","square",["R49","R53"],"top",
  "A slim young suitor with soft hands strains to bend the great bow against his knee, his face twisted, the loose string dangling. The bow has not moved.",
  "Side-on, the straining suitor and the unbent bow.",
  [S("suitor","My friends, I cannot string it. Let another have it."),
   S("suitor","This bow shall take the life and soul out of many a chief among us.")]),
 ("p06","wide",["R49","R53"],"top",
  "A fire burns in a brazier. One suitor holds the bow over the flames to warm it; another rubs it with a lump of fat; a third, red in the face, heaves at it with all his weight and fails. Others wait their turn, less cheerful than before.",
  "Side-on, the brazier in the middle, the suitors working at the bow round it.",
  [C("The suitors warmed the bow and again made trial of it, but they were none of them nearly strong enough to string it.")]),
 ("p07","square",["R42","R43","R54"],"top",
  "Outside, by the courtyard gate. The beggar has pulled his rags aside from his thigh and points to a long pale scar above the knee. Eumaeus and a big cattleman, Philoetius, bend to look, mouths open.",
  "Side-on, the beggar at one side showing his leg, the two herdsmen bending towards it.",
  [S("odysseus","It is I, Odysseus, who am here. See, here is the scar from the boar's tooth that ripped me when I was out hunting on Mount Parnassus.")]),
 ("p08","square",["R42","R43","R54"],"top",
  "The two herdsmen have thrown their arms round the beggar from both sides, weeping, kissing his head and shoulders. He holds a finger to his lips and glances at the house door.",
  "Side-on, the three figures in one tight group.",
  [C("They both of them wept about Odysseus, threw their arms round him, and kissed his head and shoulders."),
   S("odysseus","Cease your weeping, lest some one should come outside and see us.")]),
 ("p09","square",["R49","R53"],"top",
  "Eurymachus, the smooth suitor with the neat beard, sits by the brazier with the unstrung bow across his knees, shoulders slumped, staring at his own hands.",
  "Side-on, Eurymachus seated with the bow.",
  [S("eurymachus","What I feel most is the fact of our being so inferior to Odysseus in strength that we cannot string his bow. This will disgrace us in the eyes of those who are yet unborn.")]),
 ("p10","wide",["R42","R49","R53"],"top",
  "The beggar, on his stool by the door, holds out one open hand towards the bow. Antinous has jumped to his feet and points at him in fury; the other suitors shout and wave him down.",
  "Side-on: the seated beggar with his hand out at one side, Antinous and the shouting suitors across the rest.",
  [S("odysseus","Give me the bow, that I may prove the power of my hands among you all."),
   S("antinous","Wretched creature, you have not so much as a grain of sense in your whole body.")]),
 # ---- Part II
 ("p11","square",["R47","R49"],"top",
  "Penelope has stepped forward from her column, veil lowered, and speaks straight at Antinous with one hand raised. He looks away, sulky.",
  "Side-on, Penelope standing at one side, Antinous at the other.",
  [S("penelope","This stranger is strong and well-built. Give him the bow, and let us see whether he can string it or no.")]),
 ("p12","square",["R45","R47"],"top",
  "Telemachus stands between his mother and the hall, one arm out, firmly pointing her towards the staircase. Penelope looks at her son in surprise, already turning to go.",
  "Side-on, Telemachus in the middle, Penelope turning away towards the stairs.",
  [S("telemachus","Mother, go within the house and busy yourself with your loom. This bow is a man's matter, and mine above all others, for it is I who am master here."),
   C("She went wondering back into the house.")]),
 ("p13","wide",["R42","R43","R48","R52","R54"],"top",
  "Three things at once. In the middle, Eumaeus lays the great bow in the beggar's hands. At one end of the hall, old Eurycleia pulls a pair of doors shut. At the other end, out in the courtyard, Philoetius ties the big gates together with a thick ship's rope.",
  "Side-on: the nurse closing doors at one edge, Eumaeus and the beggar with the bow in the middle, the cattleman roping the gates at the other edge.",
  [C("Eumaeus brought the bow on and placed it in the hands of Odysseus."),
   C("Meanwhile Philoetius slipped quietly out and made fast the gates of the outer court.")]),
 ("p14","square",["R42","R49","R53"],"top",
  "The beggar, still seated, turns the bow slowly in his hands, holding it up to look along it, running a thumb over the horn. Two suitors behind him nudge each other and smirk.",
  "Side-on, the beggar and the bow in front, the two smirking faces behind.",
  [S("suitors","This is some tricky old bow-fancier. In such workmanlike style does the old vagabond handle it.")]),
 ("p15","tall",["R42","R53"],"top",
  "Still sitting on his stool, without effort, the beggar bends the great bow against his foot and slips the loop of the string over its tip. His old arms are suddenly all muscle.",
  "Tall: the bow curving the full height of the picture, the seated beggar bending it.",
  [C("Odysseus strung it as easily as a skilled bard strings a new peg of his lyre.")]),
 ("p16","square",["R42","R49","R53"],"top",
  "Close on the beggar's right hand plucking the taut bowstring with one finger. A swallow darts past above it. Behind, three suitors' faces have frozen, eyes wide.",
  "Close-up on the hand and string, the swallow above, the frozen faces small behind.",
  [C("He took it in his right hand to prove the string, and it sang sweetly under his touch like the twittering of a swallow."),
   C("The suitors were dismayed, and turned colour as they heard it."),
   X("TINNG")]),
 ("p17","wide",["R42","R53"],"top",
  "The shot. At one side the beggar, still seated, has just loosed. The arrow is flying dead level through the line of holes in the twelve axe blades, already past the last one.",
  "Side-on, exactly level: the seated archer at one edge, the twelve axes in a row across the picture, the arrow coming out of the last.",
  [C("When he had taken aim he let fly, and his arrow pierced every one of the handle-holes of the axes, from the first onwards till it had gone right through them.")]),
 ("p18","square",["R42","R45"],"top",
  "The beggar looks sideways at Telemachus and lifts his eyebrows. Telemachus, beside his chair, has buckled on his sword and holds a long spear upright.",
  "Side-on, the seated beggar and the armed young man standing beside him.",
  [S("odysseus","Your guest has not disgraced you, Telemachus."),
   C("As he spoke he made a sign with his eyebrows, and Telemachus girded on his sword, grasped his spear, and stood armed beside his father's seat.")]),
 # ---- Part III
 ("p19","tall",["R53","R55"],"top",
  "Odysseus stands on the high stone threshold, upright at last, rags torn away from his shoulders and tied at his waist, the battered cap gone, the great bow in his hand. He tips the quiver and the arrows pour out at his feet.",
  "Tall: Odysseus full length on the threshold, the doorway behind him, arrows scattered at the bottom.",
  [C("Then Odysseus tore off his rags, and sprang on to the broad pavement with his bow and his quiver full of arrows."),
   S("odysseus","The mighty contest is at an end. I will now see whether Apollo will vouchsafe it to me to hit another mark which no man has yet hit.")]),
 ("p20","wide",["R49","R55"],"top",
  "Antinous, leaning back in his chair, was lifting a two-handled gold cup to drink. An arrow has struck him at the neck. He is falling backwards, the cup flying from his hand, his foot kicking the table over, bread and meat sliding off.",
  "Side-on: Odysseus with the bow at one edge, a long gap, Antinous falling at the other. Stylised like a vase painting, no blood.",
  [C("He aimed a deadly arrow at Antinous, who was about to take up a two-handled gold cup to drink his wine. He had no thought of death.")]),
 ("p21","wide",["R48","R49"],"top",
  "The suitors have leapt up, chairs falling. Every one of them is looking up at the wall, where a long row of empty pegs and the pale outlines of round shields show that the weapons that hung there are gone. Hands reach for nothing.",
  "Side-on, the crowd of suitors below, the bare wall with its empty pegs above the middle.",
  [C("The suitors sprang in dismay from their seats and looked everywhere towards the walls, but there was neither shield nor spear.")]),
 ("p22","square",["R55"],"top",
  "Close on Odysseus, an arrow on the string, glaring down the hall.",
  "Close-up, profile, head, shoulders and the drawn bow.",
  [S("odysseus","Dogs, did you think that I should not come back from Troy? You have wasted my substance, and have wooed my wife while I was still living."),
   S("odysseus","You have feared neither God nor man, and now you shall die.")]),
 ("p23","square",["R49","R55"],"top",
  "Eurymachus has stepped out in front of the others with both hands spread, palms up, trying to smile. Behind him the suitors huddle. At the edge of the panel, the point of Odysseus's arrow.",
  "Side-on, Eurymachus pleading in the middle, the arrow point entering from one edge.",
  [S("eurymachus","If you are Odysseus, then what you have said is just. But Antinous, who was the head and front of the offending, lies low already. Spare the lives of your people."),
   S("odysseus","I will not stay my hand till I have paid all of you in full.")]),
 ("p24","wide",["R49","R55"],"top",
  "Eurymachus charges with a drawn sword, mouth open in a shout. Behind him suitors come on holding small tables up in front of them as shields. Odysseus, on the threshold, has already loosed: the arrow has reached Eurymachus's chest and he is doubling over.",
  "Side-on: Odysseus at one edge, Eurymachus struck in the middle, the men behind tables at the other. Stylised, no blood.",
  [C("With a loud cry he sprang towards Odysseus, but Odysseus instantly shot an arrow into his breast. He dropped his sword and fell doubled up over his table.")]),
 ("p25","wide",["R43","R45","R54","R55"],"top",
  "Four men stand shoulder to shoulder in the doorway, each now with a round shield, a crested helmet and two spears: Odysseus, Telemachus, Eumaeus and Philoetius. Facing them across the hall, the crowd of suitors with swords and upturned tables.",
  "Side-on: the four armed men in a row at one side, the crowd of suitors at the other, bare floor between.",
  [C("Telemachus chose four shields, eight spears, and four brass helmets with horse-hair plumes."),
   C("He brought them with all speed to his father.")]),
 ("p26","tall",["R33","R49"],"top",
  "High on a roof beam sits Athena, holding out her aegis, the scaly cape with its fringe of snakes, spread wide like a banner. Far below, the suitors run for the far end of the hall in a mass, trampling each other, heads down like stampeding cattle.",
  "Tall: Athena on the beam in the upper middle with the aegis spread, the fleeing crowd at the bottom.",
  [C("Then Athena from her seat on the rafter held up her deadly aegis, and the hearts of the suitors quailed."),
   C("They fled to the other end of the court like a herd of cattle maddened by the gadfly.")]),
 ("p27","wide",["R48","R55"],"top",
  "Silence. The hall is wrecked: tables overturned, cups rolling. The suitors lie still in a long heap, drawn simply, one against another, like a catch of fish tipped out on a beach. Odysseus stands over them leaning on a spear, head bowed, breathing hard.",
  "Side-on: the long heap of still figures across the bottom, Odysseus standing at one end. Stylised and quiet, no blood, no wounds.",
  [C("He found them all lying in the dust. They were like fishes which fishermen have netted out of the sea, and thrown upon the beach."),
   C("Even so were the suitors lying all huddled up one against the other.")]),
 ("p28","square",["R52","R55"],"top",
  "Old Eurycleia has come in and thrown up both arms, her mouth open to cry out in triumph. Odysseus, weary, raises one flat hand to stop her. Behind them a thin line of smoke rises from a small bowl of fire on the floor.",
  "Side-on, the nurse with her arms up at one side, Odysseus with his hand raised at the other, the smoking bowl between.",
  [S("odysseus","Old woman, rejoice in silence. It is an unholy thing to vaunt over dead men."),
   S("odysseus","Bring me sulphur, which cleanses all pollution, and fetch fire also, that I may purify the cloisters.")]),
]

REFS = [
 ("R33","Athena","calypso-ref-athena",True,""),
 ("R42","The beggar","beggar-ref-beggar",True,""),
 ("R43","Eumaeus and his dogs","beggar-ref-eumaeus",True,""),
 ("R45","Telemachus","beggar-ref-telemachus",True,""),
 ("R47","Penelope","stranger-ref-penelope",True,""),
 ("R48","The house of Odysseus","stranger-ref-house",True,""),
 ("R49","The suitors","stranger-ref-suitors",True,""),
 ("R52","Eurycleia","stranger-ref-eurycleia",True,""),
 ("R53","The bow and the axes","bow-ref-bow",False,
  "Reference sheet for the great bow of Odysseus and the contest. Top: the bow, drawn large, three ways: unstrung, a heavy double-curved bow of horn and wood nearly as tall as a man, with the string hanging loose from one tip; strung and at rest; and fully drawn with an arrow. Beside it its leather bow case, a quiver full of arrows, and a single arrow. Bottom: twelve axes standing upright in one straight row in a shallow trench, each a bronze axe blade on a short shaft with a round hole through the blade, all twelve holes exactly in line, with an arrow flying through them. Landscape 3:2."),
 ("R54","Philoetius the cattleman","bow-ref-philoetius",False,
  "Reference sheet for Philoetius, the cattle herdsman of Odysseus: a big, broad, slow, loyal man of about forty-five with a thick dark beard and a broad-brimmed herdsman's hat, in a rough tunic and an ox-hide cloak, with a long cattle goad. He must look clearly different from the swineherd Eumaeus, who is older, smaller and grey. Show him three ways, side-on: standing with his goad; tying two big gates together with a thick rope; and armed, with a round shield, a crested helmet and a spear. Landscape 3:2."),
 ("R55","Odysseus revealed","bow-ref-odysseus",False,
  "Reference sheet for Odysseus when he throws off his disguise. He is the man from his own reference sheet (strong, compact, bearded), now about forty-five, his dark hair and beard streaked with grey, bare-headed, standing fully upright. His beggar's rags are torn away from his shoulders and knotted round his waist, leaving his chest and arms bare. Show him four ways, side-on: standing on a stone threshold with the great bow in his hand and arrows at his feet; drawing the bow; armed, with a round shield, a crested helmet and two spears; and leaning wearily on a spear with his head bowed. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books XXI and XXII: the contest of the bow, and Odysseus's revenge on the suitors. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece, inside the great hall of a rich house: columns, small tables, cups, a brazier, a wide stone threshold at the door.
5. Odysseus is the bent old beggar in rags until I say otherwise. Then he is himself: upright, strong, bare-headed, rags tied at his waist, with the great bow.
6. The suitors are well-dressed, idle young men, not soldiers. They have swords but no armour.
7. The fighting is drawn the way Greek vases show battles: clear, flat, formal poses. No blood, no gore, no wounds. A man who is hit is shown falling.
8. Athena is a tall woman in a crested helmet with a spear and a scaly cape edged with snakes. Nothing glows.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-bow", "prefix": "bow", "title": "The Bow", "series": "The Odyssey, Books XXI and XXII", "order": 110,
 "blurb": ("Twelve axes in a row, and a bow that no one in the house can string. Then the old beggar by the door asks for a turn."),
 "speakers": {"odysseus": "Odysseus", "penelope": "Penelope", "telemachus": "Telemachus", "antinous": "Antinous",
              "eurymachus": "Eurymachus", "suitors": "The suitors", "suitor": "A suitor"},
 "voices": {"narrator": "The poet"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

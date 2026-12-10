# Source of truth for Odyssey episode 5, "The Sirens" (Book XII: the Sirens, Scylla and Charybdis).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. Circe's Warning", "p01"), ("II. The Song", "p10"), ("III. The Strait", "p19")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R3","R6"],"top",
  "A headland above the sea. The crew stand with bowed heads round a fresh mound of stones; on top of it a single oar is planted upright. Below, the beached ship.",
  "Side-on, the mound and the oar in the middle, the mourners on each side.",
  [C("We performed the funeral rites of Elpenor. We raised a cairn, set a stone over it, and at the top of the cairn we fixed the oar that he had been used to row with.")]),
 ("p02","wide",["R1","R3","R12"],"top",
  "Circe comes down to the shore with her wand, followed by maids carrying baskets of bread, meat and a jar of wine. The crew turn to her; Odysseus steps forward.",
  "Side-on procession: Circe leading her maids towards the men.",
  [S("circe","You have done a bold thing in going down alive to the house of Hades, and you will have died twice, to other people's once.")]),
 ("p03","square",["R1","R12"],"top",
  "Night, shown by a crescent moon and stars. Circe leads Odysseus by the hand away from the crew, who lie asleep beside the ship's stern in the background. The two sit down together on a rock.",
  "Side-on, the two figures close, the sleeping men small behind.",
  [C("Then Circe took me by the hand, and bade me be seated away from the others."),
   S("circe","Now pay attention to what I am about to tell you.")]),
 ("p04","wide",["R12","R22"],"top",
  "Circe speaks with one hand raised. Behind her, drawn smaller in thin pale outline, her words take shape: two Sirens, birds with the heads of women, sitting in a meadow of flowers among heaps of bones.",
  "Side-on: Circe at one side, the pale vision of the Sirens across the rest.",
  [S("circe","First you will come to the Sirens, who enchant all who come near them."),
   S("circe","They sit in a green field and warble him to death with the sweetness of their song.")]),
 ("p05","square",["R1","R12","R25"],"top",
  "Circe touches her own ear with one finger. Behind her, in thin pale outline, a small vision: a man tied upright to a ship's mast while rowers bend to their oars.",
  "Side-on, Circe and Odysseus facing each other, the small vision between and above them.",
  [S("circe","Stop your men's ears with wax, that none of them may hear. But if you like you can listen yourself, for you may get the men to bind you to the mast.")]),
 ("p06","tall",["R23"],"top",
  "The next vision, in thin pale outline, filling the panel: a sheer smooth rock whose peak is lost in a cloud. Half way up is a dark cave, and out of it reach six long necks, each ending in a dog-like head with rows of teeth.",
  "Tall: the rock running the whole height, the cave and the six necks in the middle.",
  [S("circe","Inside it Scylla sits. She has twelve mis-shapen feet, and six necks of the most prodigious length, and at the end of each neck a frightful head with three rows of teeth.")]),
 ("p07","wide",["R12","R24"],"top",
  "The vision changes: a lower rock with a great fig tree in full leaf growing on it, and beneath it a huge whirlpool, a spiral funnel in the sea. Circe holds up six fingers.",
  "Side-on: Circe at one side, the pale vision of the fig tree and whirlpool across the rest.",
  [S("circe","Under it lies the sucking whirlpool of Charybdis. Three times in the day does she vomit forth her waters, and three times she sucks them down again."),
   S("circe","Hug the Scylla side, for you had better lose six men than your whole crew.")]),
 ("p08","square",["R1","R12"],"top",
  "Odysseus has jumped to his feet, gripping his sword hilt, arguing. Circe, still seated, looks up at him with a tired half smile and shakes her head.",
  "Side-on, Odysseus standing, Circe seated.",
  [S("odysseus","Is there no way of escaping Charybdis, and at the same time keeping Scylla off when she is trying to harm my men?"),
   S("circe","You dare devil, you are always wanting to fight somebody or something. Scylla is not mortal. There is no help for it.")]),
 ("p09","wide",["R6","R12"],"top",
  "Dawn. The ship pulls away from the shore under a filling sail. On the beach Circe, small, walks away inland towards the trees without looking back.",
  "Side-on, the ship leaving at one side, Circe walking the other way at the far side.",
  [C("Here she ended, and dawn enthroned in gold began to show in heaven, whereon she returned inland."),
   C("Presently the great and cunning goddess befriended us with a fair wind that blew dead aft.")]),
 # ---- Part II
 ("p10","square",["R1","R3"],"top",
  "On deck Odysseus stands by the mast with one hand flat against it, speaking to the crew, who have turned on their benches to listen. One man holds up a coil of rope.",
  "Side-on, Odysseus at the mast, the listening men.",
  [S("odysseus","Take me and bind me to the crosspiece half way up the mast, with a bond so fast that I cannot possibly break away."),
   S("odysseus","If I beg and pray you to set me free, then bind me more tightly still.")]),
 ("p11","wide",["R3","R6"],"top",
  "The sea has gone perfectly flat. The sail hangs slack, and men are gathering it in. Ahead lies a low island bright with flowers.",
  "Side-on, the ship on level bands of water, the island small ahead.",
  [C("Then all of a sudden it fell dead calm. There was not a breath of wind nor a ripple upon the water, so the men furled the sails and took to their oars.")]),
 ("p12","square",["R1"],"top",
  "Close on Odysseus's hands. He slices a round wheel of wax into pieces with his sword and kneads a piece between his palms. Above, a sun disc.",
  "Close-up on the hands, the wax and the sword.",
  [C("I took a large wheel of wax and cut it up small with my sword. Then I kneaded the wax in my strong hands till it became soft.")]),
 ("p13","square",["R1","R3"],"top",
  "Odysseus presses a plug of wax into the ear of a rower, who tilts his head patiently. Behind, other rowers wait their turn, each already holding a hand out.",
  "Side-on, close on Odysseus and the rower.",
  [C("Then I stopped the ears of all my men.")]),
 ("p14","tall",["R3","R25"],"top",
  "Odysseus stands upright against the mast with his arms behind it. Two men wind rope round and round him and the mast, from his ankles to his chest, pulling it tight.",
  "Tall: the mast and the bound man filling the height, the two men working at each side.",
  [C("They bound me hands and feet to the mast as I stood upright on the cross piece. But they went on rowing themselves.")]),
 ("p15","wide",["R6","R22","R25"],"top",
  "The famous vase scene. The ship is rowed past two rocky outcrops. Odysseus stands bound to the mast, his head thrown back to listen. On the rocks perch the Sirens, great birds with the heads of women, one with her wings spread, singing down at him.",
  "Side-on, exactly like an ancient vase: the ship in the middle, a Siren on a rock at each side.",
  [S("sirens","Come here, renowned Odysseus, honour to the Achaean name, and listen to our two voices.")]),
 ("p16","square",["R22"],"top",
  "Close on the two Sirens on their rock: bird bodies and claws, beautiful women's faces with open mouths, singing. Among the flowers at their feet lie bones and an old helmet.",
  "Side-on, the two Sirens close.",
  [S("sirens","He who listens will go on his way not only charmed, but wiser, for we can tell you everything that is going to happen over the whole world.")]),
 ("p17","square",["R25"],"top",
  "Close on Odysseus at the mast, straining forward against the ropes with his whole body, his face twisted, jerking his head and frowning hard at the rowers.",
  "Close-up, side-on, the ropes cutting across his chest.",
  [C("They sang these words most musically, and as I longed to hear them further I made signs by frowning to my men that they should set me free.")]),
 ("p18","wide",["R3","R16","R25"],"top",
  "Eurylochus and another man have left their oars and are winding still more rope round Odysseus and the mast. The rowers pull harder than ever. Behind the stern, the Sirens' island falls away.",
  "Side-on, the mast and the two men binding in the middle, the rowers along the ship.",
  [C("But they quickened their stroke, and Eurylochus and Perimedes bound me with still stronger bonds, till we had got out of hearing of the Sirens' voices.")]),
 # ---- Part III
 ("p19","wide",["R3","R6"],"top",
  "Ahead of the ship a huge wave rears up, throwing spray. The rowers have let go of their oars, which trail loose in the water; the men sit frozen, staring ahead.",
  "Side-on, the ship at one side, the great wave and spray at the other.",
  [C("I saw a great wave from which spray was rising, and I heard a loud roaring sound."),
   C("The men were so frightened that they loosed hold of their oars.")]),
 ("p20","square",["R1","R3"],"top",
  "Odysseus, untied, walks down the ship between the benches with a hand on one rower's shoulder, speaking to him face to face. The others look up at him.",
  "Side-on, Odysseus leaning to the rower.",
  [S("odysseus","My friends, this is not the first time that we have been in danger, and we are in nothing like so bad a case as when the Cyclops shut us up in his cave."),
   S("odysseus","Trust in Zeus, and row on with might and main.")]),
 ("p21","square",["R1"],"top",
  "Close on Odysseus's face in profile, lips pressed shut, eyes turned up towards something high above him that the men cannot see.",
  "Close-up, profile.",
  [C("But I said nothing about the awful monster Scylla, for I knew the men would not go on rowing if I did, but would huddle together in the hold.")]),
 ("p22","tall",["R23","R25"],"top",
  "Odysseus stands on the bow in a breastplate and greaves, a long spear in each hand, searching upward. Above him the smooth rock climbs out of sight into cloud. The cave mouth is dark and empty.",
  "Tall: Odysseus small on the bow at the bottom, the sheer rock filling the rest.",
  [C("In one thing only did I disobey Circe's strict instructions: I put on my armour, and seizing two strong spears I took my stand on the ship's bows."),
   C("But I could not make her out anywhere, though I strained my eyes with looking the gloomy rock all over and over.")]),
 ("p23","wide",["R6","R23","R24"],"top",
  "The ship in the strait. On one side the tall sheer rock; on the other the lower rock with its fig tree, and beneath it the sea spiralling down into a great whirlpool. Every man in the ship has his head turned towards the whirlpool.",
  "Side-on: the tall rock at one edge, the ship in the middle, the fig tree and whirlpool at the other edge.",
  [C("Then we entered the Straits in great fear of mind, for on the one hand was Scylla, and on the other dread Charybdis kept sucking up the salt water.")]),
 ("p24","square",["R3","R24"],"top",
  "Close on the whirlpool: rings of water spiralling down to a black bottom. At the edge of the panel the faces of three rowers stare into it, eyes wide.",
  "The spiral filling most of the square, the three faces at one edge.",
  [C("We could see the bottom of the whirlpool all black with sand and mud, and the men were at their wits ends for fear.")]),
 ("p25","tall",["R3","R6","R23"],"top",
  "Scylla strikes. Six long necks shoot down out of the cave high in the rock, and each dog-like head snatches a man up off the rowing benches. The ship rocks beneath them. Odysseus on the bow spins round too late.",
  "Tall: the cave near the top, the six necks reaching down the height, the ship at the bottom. Stylised, no gore.",
  [C("While we were taken up with this, Scylla pounced down suddenly upon us, and snatched up my six best men.")]),
 ("p26","square",["R1","R23"],"top",
  "Seen from the deck, looking up past Odysseus's shoulder: high above, small against the rock, the arms and legs of men kick in the air at the ends of the long necks. Odysseus reaches up one helpless hand.",
  "Odysseus low at one corner, the tiny struggling figures high above.",
  [C("In a moment I saw their hands and feet ever so high above me, struggling in the air as Scylla was carrying them off."),
   S("men","Odysseus!")]),
 ("p27","wide",["R1","R3","R6","R23"],"top",
  "The ship rows clear of the strait, six benches empty, six oars trailing. At the stern Odysseus stands looking back, his two spears hanging useless in his hands. Behind, the necks draw back into the cave.",
  "Side-on, the ship leaving at one side, the rock behind at the other.",
  [C("They screamed and stretched out their hands to me in their mortal agony."),
   C("This was the most sickening sight that I saw throughout all my voyages.")]),
 ("p28","wide",["R6"],"top",
  "Evening on open water. Ahead of the ship lies a long green island under a huge low sun disc. On its hills, small, stand long-horned cattle and sheep.",
  "Side-on, the ship small at one side, the island and the great sun across the rest.",
  [C("When we had passed Scylla and terrible Charybdis, we reached the noble island of the sun-god."),
   C("While still at sea in my ship I could hear the cattle lowing as they came home to the yards, and the sheep bleating.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R12","Circe","circe-ref-circe",True,""),
 ("R16","Eurylochus","circe-ref-eurylochus",True,""),
 ("R22","The Sirens","sirens-ref-sirens",False,
  "Reference sheet for the Sirens, drawn as on ancient Greek vases: large birds with the heads of beautiful women. Feathered bird bodies, strong clawed feet, folded or spread wings, and a woman's head with long hair bound by a band, mouth open in song. Show two of them, side-on: one perched on a rock with folded wings, one with wings spread wide. Below them, their island: a low meadow of flowers with human bones, a skull and an old bronze helmet lying among the flowers. Landscape 3:2."),
 ("R23","Scylla and her rock","sirens-ref-scylla",False,
  "Reference sheet for the monster Scylla and her rock. Left: a tall, sheer, perfectly smooth rock rising out of the sea, its top hidden in a small cloud, with one dark cave mouth half way up. Right: Scylla reaching out of the cave: six very long snake-like necks, each ending in a fierce dog-like head with pointed ears and three rows of teeth. Her body stays hidden inside the cave; only the necks, the heads and a few clawed feet at the cave's lip are seen. Show one head large, in profile. Add a small ship at the foot of the rock for scale. Landscape 3:2."),
 ("R24","Charybdis and the fig tree","sirens-ref-charybdis",False,
  "Reference sheet for the whirlpool Charybdis. A low, broad rock in the sea with one great fig tree in full leaf growing from its top, its branches spreading out over the water. Directly beneath the tree the sea spirals down into a huge whirlpool, drawn as vase painters would draw it: clean concentric spiralling bands of stylised waves, with a black centre. Show it twice: sucking down, as a deep funnel; and spouting up, as a column of water and spray. Add a small ship for scale. Landscape 3:2."),
 ("R25","Odysseus at the mast","sirens-ref-mast",False,
  "Reference sheet for Odysseus in two special states, matching his own reference sheet (strong, compact, short black beard, pointed felt cap). Left: Odysseus bound to the mast of his ship, standing upright on a cross piece, arms behind the mast, rope wound round him from ankles to chest; show him once calm and once straining forward against the ropes. Right: Odysseus in armour, with a bronze breastplate and greaves over his tunic, still wearing his pointed cap, holding a long spear in each hand. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book XII: the Sirens, Scylla and Charybdis. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground; rocks and ships may be solid black with scratched-in detail. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. Men in short tunics with bronze swords and beards. Odysseus always wears his pointed felt cap, even in armour.
5. The Sirens are birds with the heads of women, as on Greek vases. They are never mermaids and never have fish tails.
6. Scylla is six long necks with dog-like heads reaching out of a cave high in a rock. Her body is never shown.
7. Visions, and things someone is describing, are drawn smaller, in thin pale cream outline with the black ground showing through.
8. The sea is drawn as vase painters drew it: rows of stylised curling waves, or plain level bands when it is calm. Night is shown only by a thin crescent moon and a few small stars.
9. Violence is shown the way vase painters did: clear, flat and stylised. No blood, no gore.
10. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, musical notes, borders or panel frames. No Greek key pattern bands either.
11. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
12. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-sirens", "prefix": "sirens", "title": "The Sirens", "series": "The Odyssey, Book XII", "order": 50,
 "blurb": ("A song no sailor survives, and one man who means to hear it. Then the strait, where the only choice "
           "is which monster to feed."),
 "speakers": {"odysseus": "Odysseus", "men": "Odysseus's men", "circe": "Circe", "sirens": "The Sirens"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

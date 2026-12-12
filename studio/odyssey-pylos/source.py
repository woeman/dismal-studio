# Source of truth for Odyssey episode "Nestor and Menelaus" (order 67, Books III and IV). Sits between Telemachus and Calypso.
# Telemachus visits Nestor at Pylos and Menelaus and Helen at Sparta, and hears Proteus' news that Odysseus is held by Calypso;
# at home the suitors plot an ambush, Penelope learns her son has gone, and Athena sends her a dream.
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. Pylos", "p01"), ("II. Sparta", "p10"), ("III. The Ambush", "p22")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R6","R65"],"top",
  "Sunrise over the sea. A ship with its sail furled lies at anchor off a long sandy beach. On the beach a great crowd of men stands in groups round many altar fires, with black bulls waiting beside them and thin columns of smoke rising straight up.",
  "Side-on and very wide: the ship small at one edge, the beach and the crowds across the rest, the waves along the bottom.",
  [C("As the sun was rising from the fair sea, they reached Pylos the city of Neleus."),
   C("Now the people of Pylos were gathered on the sea shore to offer sacrifice of black bulls to Poseidon lord of the Earthquake.")]),
 ("p02","square",["R45","R63"],"top",
  "On the sand below the ship, old Mentor walks ahead with his staff, turning back to speak. Telemachus follows a step behind, hanging back, one hand raised uncertainly.",
  "Side-on, the two walking figures, Mentor ahead at one side, Telemachus behind at the other.",
  [S("mentor","Telemachus, you must not be in the least shy or nervous; so go straight up to Nestor that we may see what he has got to tell us."),
   S("telemachus","But how, Mentor, dare I go up to Nestor, and how am I to address him?")]),
 ("p03","wide",["R45","R63","R64","R65"],"top",
  "The feast on the beach. Old Nestor sits among his sons by a fire where young men turn meat on long spits. His son Pisistratus, a young man of Telemachus's age, holds out his hand to the two strangers and shows them to soft sheepskins spread on the sand.",
  "Side-on and wide: Nestor and his sons at the fire on one side, Pisistratus in the middle, Mentor and Telemachus arriving at the other side.",
  [C("There they found Nestor sitting with his sons, while his company round him were busy getting dinner ready."),
   C("Nestor's son Pisistratus at once offered his hand to each of them, and seated them on some soft sheepskins that were lying on the sands near his father.")]),
 ("p04","square",["R63","R64"],"top",
  "Mentor stands and lifts a golden cup high in both hands, praying, wine pouring from it on to the sand. Pisistratus, who handed it to him, watches respectfully; old Nestor looks on from his seat.",
  "Side-on, Mentor standing tall in the middle with the raised cup, Pisistratus and Nestor smaller at one side.",
  [S("mentor","O thou that encirclest the earth, vouchsafe to grant the prayers of thy servants that call upon thee.")]),
 ("p05","square",["R45","R64"],"top",
  "After the meal. Nestor, white-bearded, leans forward on his seat with his sceptre, questioning. Telemachus, seated opposite on his sheepskin, sits up straight and answers boldly.",
  "Side-on, the old king at one side, the young man at the other, facing each other.",
  [S("nestor","Who, then, sir strangers, are you? Are you traders? or do you sail the seas as rovers with your hand against every man, and every man's hand against you?"),
   S("telemachus","I seek news of my unhappy father Odysseus, who is said to have sacked the town of Troy in company with yourself.")]),
 ("p06","square",["R45","R64"],"top",
  "Close on old Nestor peering hard into Telemachus's face, one hand lifted in wonder. Telemachus holds still under his gaze.",
  "Close-up, side-on, the two heads facing each other, Nestor's larger and nearer.",
  [S("nestor","There was no one who could compare with your father in subtlety—if indeed you are his son—I can hardly believe my eyes—and you talk just like him too.")]),
 ("p07","wide",["R45","R64"],"top",
  "Nestor sits telling a story, one hand raised. Behind him, drawn in thin pale cream outline only, a young man, Orestes, stands tall in a palace doorway with a lowered sword, and an empty throne lies tipped over beside him. Telemachus listens with his fists clenched on his knees.",
  "Side-on and wide: Nestor at one side, the pale outline story across the middle, Telemachus at the other side.",
  [S("nestor","See what a good thing it is for a man to leave a son behind him to do as Orestes did, who killed false Aegisthus the murderer of his noble father."),
   S("telemachus","Would that heaven might grant me to do like vengeance on the insolence of the wicked suitors, who are ill treating me and plotting my ruin.")]),
 ("p08","tall",["R45","R63","R64"],"top",
  "Dusk on the beach, shown by the fires and a crescent moon. Where Mentor was standing, an eagle rises with spread wings, high over the heads of the feasters. Below, the whole company look up amazed, and old Nestor takes Telemachus by the hand.",
  "Tall: the eagle near the top, the upturned faces across the middle, Nestor and Telemachus hand in hand at the bottom.",
  [C("When she had thus spoken, she flew away in the form of an eagle, and all marvelled as they beheld it."),
   S("nestor","My friend, I see that you are going to be a great hero some day, since the gods wait upon you thus while you are still so young.")]),
 ("p09","wide",["R45","R64"],"top",
  "Morning. A light two-horse chariot races out of the gate of a hilltop citadel into open country. Pisistratus stands driving, the reins in one hand and a whip in the other; Telemachus stands beside him holding the rail.",
  "Side-on and wide: the citadel small at one edge, the galloping horses and chariot across the middle, open fields ahead.",
  [C("Then Telemachus got into the chariot, while Pisistratus gathered up the reins and took his seat beside him."),
   C("He lashed the horses on and they flew forward nothing loth into the open country.")]),
 # ---- Part II
 ("p10","wide",["R45","R64","R66","R68"],"top",
  "The great hall of Menelaus at Sparta during a wedding feast: tall columns, walls set with bronze, gold, silver and ivory, a bard with a lyre and two tumblers turning cartwheels between the tables. Telemachus and Pisistratus, washed and in fresh cloaks, stand gazing up. Menelaus, on a high carved seat, stretches out a hand to them.",
  "Side-on and wide: the two young men small at one side, the shining hall and feast across the middle, Menelaus enthroned at the other side.",
  [C("Telemachus and Pisistratus were astonished when they saw it, for its splendour was as that of the sun and moon."),
   S("menelaus","Fall to, and welcome; when you have done supper I shall ask who you are.")]),
 ("p11","square",["R45","R64","R66"],"top",
  "At table, Menelaus, red-bearded, speaks with his eyes cast down in grief. Beside him Telemachus holds up his cloak with both hands to hide his face. Pisistratus glances at his friend.",
  "Side-on, Menelaus at one side, Telemachus behind his cloak in the middle, Pisistratus at the other side.",
  [S("menelaus","His old father, his long-suffering wife Penelope, and his son Telemachus, whom he left behind him an infant in arms, are plunged in grief on his account."),
   C("Tears fell from his eyes as he heard him thus mentioned, so that he held his cloak before his face with both hands.")]),
 ("p12","tall",["R67","R68"],"top",
  "Helen comes down a stair from her high room, tall and beautiful in a long fine robe, a light veil over her hair. Three maids follow her: one carries a chair, one a soft folded rug, and one a little silver work-box that runs on wheels.",
  "Tall: Helen descending through the middle, the three maids following on the steps above her.",
  [C("While he was thus in two minds Helen came down from her high vaulted and perfumed room, looking as lovely as Artemis herself."),
   C("Adraste brought her a seat, Alcippe a soft woollen rug while Phylo fetched her the silver work-box.")]),
 ("p13","square",["R45","R66","R67"],"top",
  "Helen sits with her feet on a footstool and her spindle forgotten in her lap, staring at Telemachus. Menelaus turns to her and nods. Telemachus looks down, shy.",
  "Side-on, Helen seated at one side, Menelaus in the middle, Telemachus at the other side.",
  [S("helen","Never yet have I seen either man or woman so like somebody else as this young man is like Telemachus, whom Odysseus left as a baby behind him."),
   S("menelaus","His hands and feet are just like Odysseus; so is his hair, with the shape of his head and the expression of his eyes.")]),
 ("p14","square",["R67"],"top",
  "Helen stands alone at a great mixing bowl, and from a small carved box she lets fall a pinch of dried herb into the wine. Her face is calm and secret.",
  "Close, side-on: Helen, the box in her hand and the mixing bowl on its stand.",
  [C("Then Zeus's daughter Helen drugged the wine with an herb that banishes all care, sorrow, and ill humour."),
   C("Whoever drinks wine thus drugged cannot shed a single tear all the rest of the day.")]),
 ("p15","wide",["R1","R67"],"top",
  "A memory, drawn in thin pale cream outline only: inside the walls of Troy, a man dressed in rags with a stick slips along a street like a beggar. From a doorway a beautiful veiled woman, Helen, has stopped and is looking straight at him; she knows him.",
  "Side-on and wide: the city wall along the top, the ragged man walking across the middle, Helen in her doorway at one side. All in pale outline.",
  [S("helen","He dressed himself all in rags, and entered the enemy's city looking like a menial or a beggar."),
   S("helen","I alone recognised him and began to question him, but he was too cunning for me.")]),
 ("p16","tall",["R1","R66","R67"],"top",
  "A memory, drawn in thin pale cream outline only: a huge wooden horse on wheels at night. Its side is shown cut away, and inside, crouched in a row, sit armed warriors; one of them, Odysseus, claps both hands over the mouth of the man beside him. Outside, a woman, Helen, lays her palm on the horse's flank.",
  "Tall: the great horse filling the picture, the warriors inside its body in the middle, Helen small at its feet. All in pale outline.",
  [S("menelaus","Three times did you go all round our hiding place and pat it."),
   S("menelaus","Odysseus held us all in check, so we sat quite still, all except Anticlus, who was beginning to answer you, when Odysseus clapped his two brawny hands over his mouth.")]),
 ("p17","square",["R45","R66"],"top",
  "Morning. Menelaus, now dressed with his sword at his shoulder, sits beside Telemachus. Telemachus speaks earnestly; Menelaus has half risen in anger, one fist clenched.",
  "Side-on, the two seated men facing each other.",
  [S("telemachus","I am being eaten out of house and home; my house is full of miscreants who keep killing great numbers of my sheep and oxen."),
   S("menelaus","So these cowards would usurp a brave man's bed?")]),
 ("p18","wide",["R66","R69"],"top",
  "Menelaus's tale, drawn solid like the rest. A flat island shore in Egypt with ships drawn up on the sand and their sails furled. Far off, thin starving sailors fish with hooks from the rocks. Menelaus sits alone, head bowed. Out of the waves beside him rises Idothea, a sea goddess, speaking to him.",
  "Side-on and wide: the ships and fishermen small at one side, Menelaus and Idothea large at the other.",
  [C("Here the gods becalmed me twenty days without so much as a breath of fair wind to help me forward.", "second"),
   S("idothea","There is an old immortal who lives under the sea hereabouts and whose name is Proteus."),
   S("idothea","If you can snare him and hold him tight, he will tell you about your voyage.")]),
 ("p19","wide",["R66","R69"],"top",
  "Noon on the beach. Hundreds of seals bask on the sand in rows. Among them lie four men, Menelaus and three companions, each hidden under a fresh seal skin with only his face showing. Out of the sea walks an old man with a long wet beard, Proteus, pointing at each seal in turn as he counts them.",
  "Side-on and wide: Proteus walking in from the waves at one side, the rows of seals and the four hidden men across the rest.",
  [C("Then she dug four pits for us to lie in, and threw a seal skin over each of us.", "second"),
   C("At noon the old man of the sea came up too, and when he had found his fat seals he went over them and counted them.", "second")]),
 ("p20","tall",["R66","R69"],"top",
  "Four men cling with all their strength to a struggling shape on the sand. The old man is changing as they hold him: out of his body rise, overlapping, the head of a maned lion, the coils of a great serpent, a leopard, a wild boar, a spout of running water and the branches of a tree.",
  "Tall: the changing shapes rising up the middle, the four gripping men round them at the bottom.",
  [C("Then we rushed upon him with a shout and seized him; on which he began at once with his old tricks, and changed himself first into a lion with a great mane;", "second"),
   C("then all of a sudden he became a dragon, a leopard, a wild boar; the next moment he was running water, and then again directly he was a tree.", "second")]),
 ("p21","square",["R1","R31","R66","R69"],"top",
  "Proteus, back in his own shape, sits on the sand, worn out, and speaks. Menelaus kneels before him, listening. Above them, drawn in thin pale cream outline only, a small vision: a man in a pointed cap sits alone on a rock by the sea, head in hand, with a cave hung with vines behind him.",
  "Side-on, Proteus and Menelaus at the bottom, the pale vision small in the upper middle.",
  [S("proteus","The third man is Odysseus who dwells in Ithaca. I can see him in an island sorrowing bitterly in the house of the nymph Calypso, who is keeping him prisoner,"),
   S("proteus","and he cannot reach his home for he has no ships nor sailors to take him over the sea.")]),
 # ---- Part III
 ("p22","wide",["R48","R49"],"top",
  "Ithaca. On the levelled ground in front of the house of Odysseus the suitors throw discs and spears at a mark. Antinous and Eurymachus sit together at one side. A young townsman in a plain cloak, Noemon, has come up to Antinous with a question; Antinous's face has gone hard.",
  "Side-on and wide: the games across most of the picture, Noemon and the two seated leaders at one side.",
  [S("noemon","Have we any idea, Antinous, on what day Telemachus returns from Pylos? He has a ship of mine, and I want it."),
   C("They were astounded when they heard this, for they had made sure that Telemachus had not gone to the city of Neleus.")]),
 ("p23","square",["R49"],"top",
  "Antinous stands in the middle of the seated suitors, one hand flung out, glaring. The others lean in to listen.",
  "Side-on, Antinous standing, the suitors seated round him.",
  [C("His heart was black with rage, and his eyes flashed fire."),
   S("antinous","Find me a ship, therefore, with a crew of twenty men, and I will lie in wait for him in the straits between Ithaca and Samos.")]),
 ("p24","square",["R47"],"top",
  "The threshold of Penelope's upstairs room. Medon, a grey-haired household herald with a staff, stands in the doorway with bad news. Penelope, veiled, has risen from her seat, one hand pressed to her breast.",
  "Side-on, Medon in the doorway at one side, Penelope at the other.",
  [S("medon","They are going to try and murder Telemachus as he is coming home from Pylos and Lacedaemon."),
   S("penelope","Why did my son leave me? What business had he to go sailing off in ships that make long voyages over the ocean like sea-horses?")]),
 ("p25","wide",["R47","R52"],"top",
  "Penelope lies flung down on the floor of her room, weeping. Her maids, old and young, kneel round her crying too. Old Eurycleia kneels closest, holding out her hands, confessing.",
  "Side-on and wide: Penelope along the floor in the middle, the maids round her, Eurycleia at her head.",
  [C("She could only fling herself on the floor of her own room and cry; whereon all the maids in the house, both old and young, gathered round her and began to cry too."),
   S("eurycleia","I knew all about it, but he made me take my solemn oath that I would not tell you anything.")]),
 ("p26","tall",["R47"],"top",
  "Night, one small lamp. Penelope lies asleep on her bed. Through a small hole in the door, drawn in thin pale cream outline only, floats the vision of a woman who looks like Penelope's sister, and it hovers over her head.",
  "Tall: the door and the floating vision in the upper half, the sleeping Penelope at the bottom.",
  [C("Then Athena bethought her of another matter, and made a vision in the likeness of Penelope's sister Iphthime."),
   S("iphthime","You are asleep, Penelope: the gods who live at ease will not suffer you to weep and be so sad. Your son has done them no wrong, so he will yet come back to you.")]),
 ("p27","square",["R47"],"top",
  "Close on Penelope asleep, her face lifted towards the pale outline vision bending over her. The vision turns its face away.",
  "Close-up, side-on, the two heads, Penelope solid below, the vision pale above.",
  [S("penelope","Tell me also about that other unhappy one—is he still alive, or is he already dead and in the house of Hades?"),
   S("iphthime","I shall not tell you for certain whether he is alive or dead, and there is no use in idle conversation.")]),
 ("p28","wide",["R6","R49"],"top",
  "Night, with a crescent moon and stars. A small rocky islet in the middle of a channel between two dark islands. In its little harbour lies a black ship with its sail furled, and on deck sit armed suitors with spears, all watching the empty sea.",
  "Side-on and wide: the two dark islands at the edges, the islet and the waiting ship in the middle, the waves along the bottom.",
  [C("Meantime the suitors went on board and sailed their ways over the sea, intent on murdering Telemachus."),
   C("Now there is a rocky islet called Asteris, of no great size, in mid channel between Ithaca and Samos. Here then the Achaeans placed themselves in ambush.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R31","Calypso's cave","calypso-ref-cave",True,""),
 ("R45","Telemachus","beggar-ref-telemachus",True,""),
 ("R47","Penelope","stranger-ref-penelope",True,""),
 ("R48","The house of Odysseus","stranger-ref-house",True,""),
 ("R49","The suitors","stranger-ref-suitors",True,""),
 ("R52","Eurycleia","stranger-ref-eurycleia",True,""),
 ("R63","Athena as Mentor","tele-ref-mentor",True,""),
 ("R64","Nestor and Pisistratus","pylos-ref-nestor",False,
  "Reference sheet for old King Nestor of Pylos and his youngest son Pisistratus. Nestor is a very old man, past eighty, but upright and hearty, with a long white beard, a broad kind face and bright eyes, in a long rich robe with a cloak over it, holding a royal sceptre. Pisistratus is a young man of about twenty, beardless, cheerful and open-faced, in a short tunic and cloak, the same age and height as Telemachus but clearly a different young man: curly hair bound with a band. Show three views, side-on: Nestor seated on a stone seat with his sceptre, talking; Pisistratus holding out a golden cup in both hands; and Pisistratus standing in a light two-horse chariot holding the reins. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R65","The beach at Pylos","pylos-ref-beach",False,
  "Reference sheet for the sacrifice on the beach at Pylos. A long sandy beach with a hilltop citadel behind it. On the sand, groups of men stand round low stone altars with wood fires, thin columns of smoke rising straight up; black bulls stand waiting, garlanded, beside them. Young men hold long spits of meat over the fires. Soft sheepskins are spread on the sand for guests to sit on. No killing and no blood: only fires, smoke and meat on spits. Rows of stylised curling waves along the bottom. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R66","Menelaus","pylos-ref-menelaus",False,
  "Reference sheet for King Menelaus of Sparta, brother of Agamemnon and husband of Helen. A strong, broad man of about fifty with thick hair and a full red-brown beard, shown in dark red on the vase, a warm but quick-tempered face. At home he wears a long fine embroidered robe and cloak; on campaign a short tunic, bronze breastplate and a sword on a shoulder strap. Show three views, side-on: seated on a high carved chair, one hand stretched out in welcome; standing in his tunic with the sword at his shoulder, one fist clenched in anger; and as a younger, thinner, weather-beaten sailor in a short tunic, kneeling on a beach. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R67","Helen and her maids","pylos-ref-helen",False,
  "Reference sheet for Helen, queen of Sparta, and her three maids. Helen is a tall woman of about forty and still the most beautiful woman in the world: long hair dressed high, a light veil over the back of her head, a long fine robe with many thin folds and a jewelled belt. Calm, knowing face. Her maids are young women in plain robes. Show three views, side-on: Helen walking down a stair, her three maids behind her carrying a chair, a folded rug and a small silver work-box that runs on wheels; Helen seated with her feet on a footstool and a spindle of violet wool in her hand; and Helen tipping a pinch of herb from a small carved box into a large mixing bowl. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R68","The palace of Menelaus","pylos-ref-palace",False,
  "Reference sheet for the palace of Menelaus at Sparta, the richest house in Greece. Left: the gateway and courtyard, with a light chariot leaning against the end wall and horses at a manger. Right: the great hall with tall columns, its walls set with bands of bronze, gold, silver, amber and ivory, a high carved royal seat, small tables of food, golden cups, and a bard with a lyre. Show the splendour with pattern and detail on the walls, not with glow. Landscape 3:2. Greek red-figure vase style, no text."),
 ("R69","Proteus, Idothea and the seals","pylos-ref-proteus",False,
  "Reference sheet for the beach of Pharos in Egypt and its sea gods. Proteus, the old man of the sea: a wiry, very old man with a long wet tangled beard and wild hair, an ordinary old man's body, in a short sea-weed coloured wrap, with a sly face. His daughter Idothea: a slender young sea goddess with long wet hair in a clinging robe, rising out of the waves to the waist. Seals: rows of fat seals basking on the sand, drawn as vase painters drew animals, in profile. Show four views, side-on: Proteus walking out of the sea pointing as he counts; Proteus lying asleep among his seals; Idothea rising from the waves, holding out four fresh seal skins; and a man lying hidden under a seal skin on the sand with only his face showing. Landscape 3:2. Greek red-figure vase style, no text."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Books III and IV: Telemachus sails to Pylos and visits old King Nestor, drives to Sparta to visit Menelaus and Helen, and hears Menelaus's tale of catching the old man of the sea; meanwhile on Ithaca the suitors plot to ambush him and his mother Penelope learns he has gone. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. The places are a long beach at Pylos with altar fires, a chariot road through open country, the shining palace of Menelaus at Sparta, a flat beach in Egypt crowded with seals, the house of Odysseus on rocky Ithaca, and a small rocky islet at sea. The sea is always rows of stylised curling waves.
5. Telemachus is a young man of about twenty, beardless or nearly so. Pisistratus is a different young man of the same age. Nestor is very old with a long white beard. Menelaus has a full red-brown beard. Helen is tall, calm and beautiful, about forty. Penelope is a dignified woman of about forty, always veiled in public. The suitors are young noblemen, richly dressed and insolent. Everyone is decently draped and fully clothed.
6. Memories, visions and dreams are drawn in thin pale cream outline only, with no fill, like a faint drawing on the black. Real people are solid terracotta. The one exception is Menelaus's long tale of the seals and the old man of the sea, which is drawn solid, as if it were happening now; I will say so in those panels.
7. Night is shown by a lamp, a torch, a fire, stars or a crescent moon, never by glow. Nothing glows: no halos, no light rays, no magic sparkles.
8. Athena never appears in her own form in this story. She is old Mentor, exactly as on his sheet, and once she flies away as an ordinary eagle.
9. Sacrifices are shown only by altar fires, smoke and meat on spits. No killing, no blood and no gore anywhere.
10. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
11. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
12. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-pylos", "prefix": "pylos", "title": "Nestor and Menelaus", "series": "The Odyssey, Books III and IV", "order": 67,
 "blurb": ("Telemachus sails to the old kings who fought beside his father, and in Sparta hears at last where Odysseus is. At home, the suitors launch a ship to kill him on his way back."),
 "speakers": {"telemachus": "Telemachus", "mentor": "Athena, as Mentor", "nestor": "Nestor", "menelaus": "Menelaus",
              "helen": "Helen", "idothea": "Idothea", "proteus": "Proteus", "noemon": "Noemon", "antinous": "Antinous",
              "medon": "Medon", "penelope": "Penelope", "eurycleia": "Eurycleia", "iphthime": "The vision, as Iphthime"},
 "voices": {"narrator": "The poet", "second": "Menelaus, telling his tale"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

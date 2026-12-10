# Source of truth for Odyssey episode 4, "The Land of the Dead" (Book XI).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Trench", "p01"), ("II. The Prophet", "p09"), ("III. The Mighty Dead", "p17")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R6"],"top",
  "The ship runs under a full sail across a sea that grows stranger: on one side a low setting sun, on the other the waves give way to long bands of mist. The crew sit hunched, heads down.",
  "Side-on, the ship sailing out of the sunlit side into the mist.",
  [C("Circe sent us a fair wind that blew dead aft. All day long her sails were full as she held her course over the sea."),
   C("But when the sun went down, and darkness was over all the earth, we got into the deep waters of the river Oceanus.")]),
 ("p02","wide",["R3","R6","R21"],"top",
  "A dark shore under bands of mist: tall thin poplars, drooping willows, a great rock where two rivers meet. The ship is beached. Men lead a black ram and a black ewe up the bank.",
  "Side-on, the ship at one side, the men and the two sheep walking towards the rock.",
  [C("There lie the land and city of the Cimmerians, who live enshrouded in mist and darkness which the rays of the sun never pierce."),
   C("We went along by the waters of Oceanus till we came to the place of which Circe had told us.")]),
 ("p03","square",["R1","R16","R21"],"top",
  "Odysseus kneels and cuts a small square trench in the ground with his sword. Beside it stand three jars. Behind him Eurylochus and another man hold the two black sheep by their horns.",
  "Side-on, Odysseus and the trench close, the men and sheep behind.",
  [C("Perimedes and Eurylochus held the victims, while I drew my sword and dug the trench a cubit each way."),
   C("I made a drink-offering to all the dead, first with honey and milk, then with wine, and thirdly with water.")]),
 ("p04","tall",["R1","R17","R21"],"top",
  "The trench now brims dark red. From below and behind it the dead rise in a great crowd, drawn as thin pale outlines: brides in veils, young men, bent old men, warriors in dented armour, all with open mouths. Odysseus, solid and small, shrinks back at the trench's edge.",
  "Tall: the crowd of pale ghosts rising up the panel, the trench and Odysseus at the bottom.",
  [C("I let the blood run into the trench, whereon the ghosts came trooping up from Erebus: brides, young bachelors, old men worn out with toil, and brave men who had been killed in battle."),
   C("They flitted round the trench with a strange kind of screaming sound that made me turn pale with fear.")]),
 ("p05","square",["R1","R17"],"top",
  "Odysseus sits on the ground at the edge of the dark red trench, his drawn sword held out level over it. On the far side the pale ghosts press forward, reaching, and stop short of the blade.",
  "Side-on, Odysseus and the sword at one side, the ghosts at the other, the trench between.",
  [C("I sat where I was with my sword drawn, and would not let the poor feckless ghosts come near the blood till Teiresias should have answered my questions.")]),
 ("p06","square",["R1","R17"],"top",
  "One ghost stands out in front of the rest: Elpenor, a very young man drawn in pale outline, his head hanging sadly to one side, holding an oar. Odysseus leans towards him across the trench, astonished, a hand to his own face.",
  "Side-on, the two figures facing each other over the trench.",
  [S("odysseus","Elpenor, how did you come down here into this gloom and darkness? You have got here on foot quicker than I have with my ship."),
   S("elpenor","Sir, it was all bad luck, and my own unspeakable drunkenness. I fell right off the roof of Circe's house and broke my neck.")]),
 ("p07","wide",["R1","R17"],"top",
  "Elpenor's ghost stretches out both hands, begging. Behind him, drawn small in the same pale outline, is what he asks for: a rounded burial mound on a sea shore with a single oar planted upright on top of it.",
  "Side-on: Odysseus at one side, the pleading ghost in the middle, the mound and the oar at the other side.",
  [S("elpenor","Do not go thence leaving me unwaked and unburied behind you. Build a barrow for me on the sea shore, and plant over my grave the oar I used to row with when I was yet alive."),
   S("odysseus","My poor fellow, I will do all that you have asked of me.")]),
 ("p08","square",["R1","R19"],"top",
  "The ghost of an old woman, Anticlea, drawn in pale outline, comes towards the trench with her eyes blank. Odysseus weeps openly, but holds his sword out between her and the blood.",
  "Side-on, mother and son with the sword between them.",
  [C("Then came the ghost of my dead mother Anticlea. I had left her alive when I set out for Troy, and was moved to tears when I saw her."),
   C("But even so, for all my sorrow, I would not let her come near the blood.")]),
 # ---- Part II
 ("p09","tall",["R1","R18"],"top",
  "The ghost of the prophet Teiresias rises tall above the trench: a blind old man in a long robe, eyes closed, holding a golden sceptre, drawn in pale outline but grander and clearer than the other ghosts. Odysseus looks up at him from below.",
  "Tall: the prophet filling the height, Odysseus small at the bottom corner.",
  [S("teiresias","Odysseus, why, poor man, have you left the light of day and come down to visit the dead in this sad place?"),
   S("teiresias","Stand back from the trench and withdraw your sword, that I may drink of the blood and answer your questions truly.")]),
 ("p10","square",["R1","R18"],"top",
  "Teiresias kneels at the trench and drinks from his cupped hand, the sceptre laid beside him. Odysseus has stepped back and slides his sword into its sheath.",
  "Side-on, the kneeling prophet at the trench, Odysseus standing behind.",
  [C("So I drew back, and sheathed my sword, whereon when he had drank of the blood he began with his prophecy.")]),
 ("p11","wide",["R1","R18"],"top",
  "Teiresias stands and speaks with one hand raised. Above and behind him, drawn in pale outline, his words take shape: a heaving sea whose waves curl into a vast bearded face with one angry eye open, watching a tiny ship.",
  "Side-on: the prophet and Odysseus low at one side, the vision of the sea-god filling the rest.",
  [S("teiresias","Heaven will make this hard for you. I do not think that you will escape the eye of Poseidon, who still nurses his bitter grudge against you for having blinded his son.")]),
 ("p12","wide",["R1","R18"],"top",
  "The vision changes: an island of rich pasture where sleek long-horned cattle and fat sheep graze under a great sun disc with a face. On the island's shore a tiny ship is drawn up.",
  "Side-on: the prophet's raised hand at one edge, the vision of the island and its herds across the panel.",
  [S("teiresias","On the Thrinacian island you will find the sheep and cattle belonging to the sun. If you leave these flocks unharmed, you may yet reach Ithaca."),
   S("teiresias","But if you harm them, then I forewarn you of the destruction both of your ship and of your men.")]),
 ("p13","wide",["R1","R18"],"top",
  "The vision changes again: a great hall crowded with young men feasting greedily, sprawled on couches, servants carving whole animals. Apart from them, high in an upper room, a woman sits at a loom with her head bowed.",
  "Side-on frieze of the feasters in pale outline, the woman at her loom small and apart at one side.",
  [S("teiresias","You will find trouble in your house, which will be overrun by high-handed people, who are devouring your substance under the pretext of paying court to your wife.")]),
 ("p14","tall",["R1","R18"],"top",
  "The last vision: an old, white-bearded Odysseus in his pointed cap walks up a mountain road far inland, carrying a long oar on his shoulder. A countryman stops and points at the oar, puzzled. At the very top, a calm sea with a small quiet wave.",
  "Tall: the old man with the oar climbing through the middle, the puzzled countryman beside him.",
  [S("teiresias","You must take a well made oar and carry it on and on, till you come to a country where the people have never heard of the sea."),
   S("teiresias","Death shall come to you from the sea, and your life shall ebb away very gently when you are full of years and peace of mind.")]),
 ("p15","square",["R1","R18","R19"],"top",
  "Odysseus points past the prophet to where his mother's ghost sits silent on the ground near the trench, staring at nothing. Teiresias turns his blind face towards her.",
  "Side-on: Odysseus pointing, the prophet in the middle, the seated mother at the far side.",
  [S("odysseus","I see my poor mother's ghost close by us. Though I am her own son she does not remember me. Tell me, Sir, how I can make her know me."),
   S("teiresias","Any ghost that you let taste of the blood will talk with you like a reasonable being.")]),
 ("p16","square",["R1","R19"],"top",
  "Anticlea has bent to the trench and drunk. She lifts her head and her blank eyes are suddenly alive; she sees her son, and both her hands fly up. Odysseus kneels opposite her, sword laid aside.",
  "Side-on, close on the two faces across the trench.",
  [C("My mother came up and tasted the blood. Then she knew me at once."),
   S("anticlea","My son, how did you come down to this abode of darkness while you are still alive?")]),
 # ---- Part III
 ("p17","wide",["R1","R19"],"top",
  "Anticlea speaks, one hand on her heart. Behind her, in pale outline, two small pictures of home: a woman weeping at a loom, and an old man asleep on a heap of vine leaves under a trellis.",
  "Side-on: mother and son at one side, the two small visions of home across the rest.",
  [S("anticlea","Your wife still remains in your house, but she spends her whole time in tears both night and day."),
   S("anticlea","Your father lies out in the vineyard on a bed of vine leaves, and grieves continually about your never having come home.")]),
 ("p18","square",["R19"],"top",
  "Close on Anticlea's face in profile, drawn in pale outline: an old, gentle face, looking steadily at her son, who is out of the picture.",
  "Close-up, profile.",
  [S("anticlea","As for my own end, it was my longing to know what you were doing, and the force of my affection for you: this it was that was the death of me.")]),
 ("p19","wide",["R1","R19"],"top",
  "Odysseus is shown three times across the panel, springing forward with open arms. Each time his arms close on nothing, and his mother's pale outline slips away from him like smoke, a little further off each time.",
  "Side-on, three figures of Odysseus in a row, the ghost drifting away before each.",
  [C("Thrice I sprang towards her and tried to clasp her in my arms, but each time she flitted from my embrace as it were a dream or phantom.")]),
 ("p20","square",["R1","R19"],"top",
  "Odysseus has sunk to his knees with his empty arms still half raised. His mother's ghost stands a little way off, already fading at the edges, one hand lifted in farewell.",
  "Side-on, the kneeling son and the fading mother.",
  [S("anticlea","All people are like this when they are dead. The sinews no longer hold the flesh and bones together, and the soul flits away as though it were a dream."),
   S("anticlea","Go back to the light of day as soon as you can.")]),
 ("p21","wide",["R1","R20"],"top",
  "The ghost of King Agamemnon, in pale outline, crowned and broad-shouldered, a crowd of dead soldiers behind him, stretches out both arms to embrace Odysseus. His arms pass through empty air. Both men weep.",
  "Side-on, Agamemnon and his men at one side, Odysseus at the other.",
  [C("The ghost of Agamemnon came sadly up to me. He stretched out his arms to embrace me, but he had no strength nor substance any more."),
   S("agamemnon","Aegisthus and my wicked wife were the death of me between them. He feasted me, and then butchered me as though I were a fat beast in a slaughter house.")]),
 ("p22","square",["R1","R20"],"top",
  "Agamemnon's ghost leans close to Odysseus and raises a warning finger, glancing over his shoulder as he speaks. Odysseus listens, grim.",
  "Side-on, close on the two heads.",
  [S("agamemnon","Not that your wife, Odysseus, is likely to murder you, for Penelope is a very admirable woman."),
   S("agamemnon","But do not tell people when you are bringing your ship to Ithaca. Steal a march upon them.")]),
 ("p23","tall",["R1","R20"],"top",
  "The ghost of Achilles strides up: the tallest of all the dead, young, in a crested helmet and full armour with a great round shield and a long spear, drawn in pale outline. Other dead heroes follow at his shoulder. Odysseus stands before him, small.",
  "Tall: Achilles filling the height, Odysseus small at the bottom.",
  [S("achilles","Odysseus, what deed of daring will you undertake next, that you venture down to the house of Hades among us silly dead?"),
   S("odysseus","Achilles, you are a great prince among the dead. Do not take it so much to heart even if you are dead.")]),
 ("p24","square",["R20"],"top",
  "Close on the head of Achilles in profile, drawn in pale outline: he has pushed his helmet back, and his young face is bitter.",
  "Close-up, profile.",
  [S("achilles","Say not a word in death's favour. I would rather be a paid servant in a poor man's house and be above ground than king of kings among the dead.")]),
 ("p25","wide",["R1","R20"],"top",
  "Achilles walks away with long proud strides across a flat meadow of tall thin flowers, his spear on his shoulder, head high. Odysseus watches him go.",
  "Side-on, wide and open, Achilles striding away from Odysseus across the flowers.",
  [C("When I had told him of his son, the ghost of Achilles strode off across a meadow full of asphodel, exulting over what I had said concerning the prowess of his son.")]),
 ("p26","square",["R1","R20"],"top",
  "The ghost of Ajax, a huge warrior with a tall tower-like shield, stands with his back turned to Odysseus, his head bowed and stubborn. Odysseus holds out an open hand to him. Ajax does not turn.",
  "Side-on, Odysseus reaching at one side, Ajax turned away at the other, a gap between them.",
  [S("odysseus","Ajax, will you not forget and forgive even in death?"),
   C("He would not answer, but turned away to Erebus and to the other ghosts.")]),
 ("p27","tall",["R17"],"top",
  "A steep hill. Near the top a straining man in pale outline, Sisyphus, pushes a huge round stone upward with both hands and one knee. Lower down the same slope, the same stone is shown again bounding back down to the plain.",
  "Tall: the hill running up the panel, Sisyphus and the stone near the top, the falling stone below.",
  [C("And I saw Sisyphus at his endless task, raising his prodigious stone with both his hands."),
   C("Always, just before he could roll it over on to the other side, the pitiless stone would come thundering down again on to the plain.")]),
 ("p28","wide",["R1","R3","R6","R17"],"top",
  "Thousands of pale ghosts pour after Odysseus in a screaming crowd, hands reaching. He runs flat out for the ship, looking back over his shoulder. On board the men are already pushing off with their oars.",
  "Side-on: the ship at one side, Odysseus running in the middle, the flood of ghosts behind him.",
  [C("So many thousands of ghosts came round me, and uttered such appalling cries, that I was panic stricken."),
   C("I hastened back to my ship, and ordered my men to go on board at once and loose the hawsers.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R16","Eurylochus","circe-ref-eurylochus",True,""),
 ("R17","The ghosts","dead-ref-ghosts",False,
  "Reference sheet showing how the dead are drawn in this comic. Every ghost is drawn ONLY as a thin pale cream outline on the black ground, with the black showing through the body: no terracotta fill at all. They are a little thinner and taller than living people, with hollow eyes and open mouths. Show a row of them side-on: a bride in a veil; a bent old man with a stick; a warrior in a dented helmet and breastplate; a girl; and Elpenor, a very young man with his head hanging to one side, holding an oar. At one end, for contrast, one living man drawn solid terracotta in the normal way. Landscape 3:2."),
 ("R18","Teiresias","dead-ref-teiresias",False,
  "Reference sheet for the ghost of Teiresias, the blind prophet of Thebes. A tall, very old man with a long beard, his eyes closed, wearing a long robe to his feet and a wreath, and carrying a tall sceptre. Like all the dead he is drawn as a pale cream outline with the black ground showing through, but his lines are firmer and clearer than the other ghosts, and his sceptre is filled in solid cream. Show him three times, side-on, spaced apart: standing with the sceptre; kneeling to drink from his cupped hand; and standing with one hand raised, speaking. Landscape 3:2."),
 ("R19","Anticlea","dead-ref-anticlea",False,
  "Reference sheet for the ghost of Anticlea, the mother of Odysseus. A small, slight old woman with a gentle lined face, her hair covered by a veil, in a long plain dress and a shawl. Like all the dead she is drawn only as a thin pale cream outline with the black ground showing through. Show her four times, side-on, spaced apart: walking with blank empty eyes; sitting on the ground staring at nothing; with her eyes alive and both hands raised in recognition; and drifting backwards with one hand lifted in farewell. Add a close-up of her face in profile. Landscape 3:2."),
 ("R20","The dead heroes","dead-ref-heroes",False,
  "Reference sheet for three dead heroes of the Trojan War, all drawn only as thin pale cream outlines with the black ground showing through. Agamemnon: a broad, heavy, bearded king wearing a crown-like band and a long cloak, no weapons, arms held out. Achilles: the tallest and youngest, beardless, in a tall crested helmet, breastplate and greaves, with a great round shield and a long spear; show him once standing and once striding away. Ajax: a huge thick-set bearded warrior with a tall rectangular tower shield, shown with his back half turned and his head bowed. Add one small living man in solid terracotta for scale. Landscape 3:2."),
 ("R21","The shore of the dead","dead-ref-shore",False,
  "Reference sheet for the shore of the dead at the edge of the world. Two views on one sheet. Left: a low dark river bank under long level bands of mist, with tall thin poplars and drooping willows, and a great rock where two rivers pour together. Right: a close view of the ground in front of the rock, with a small square trench cut in the earth, three offering jars standing beside it, and beyond it a flat meadow of tall thin flowers on long stalks. No people. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book XI: Odysseus among the dead. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Living figures in terracotta orange with fine black detail lines, set against a deep black ground. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, pale cream, and dark red for the trench only. Nothing else.
4. Period: Bronze Age Greece. Men in short tunics with bronze swords and beards. Odysseus always wears his pointed felt cap.
5. THE DEAD are drawn only as thin pale cream outlines on the black ground, with the black showing through their bodies and no terracotta fill. The living (Odysseus and his crew) are solid terracotta as usual. This contrast is the most important thing in every picture.
6. Visions, and things a ghost is describing, are drawn smaller, in the same thin pale cream outline.
7. There is no sun or sky here. Mist is drawn as a few long level bands. Ghosts never glow, and there is no smoke or light effect around them.
8. The trench is filled with flat dark red. Apart from that: no blood, no gore, no wounds.
9. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
10. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black, with nothing important in it.
11. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-dead", "prefix": "dead", "title": "The Land of the Dead", "series": "The Odyssey, Book XI", "order": 40,
 "blurb": ("To find the way home, Odysseus must ask a dead man. At the edge of the world he digs a trench, "
           "fills it with blood, and waits with his sword drawn to see who comes."),
 "speakers": {"odysseus": "Odysseus", "elpenor": "Elpenor's ghost", "teiresias": "Teiresias", "anticlea": "Anticlea",
              "agamemnon": "Agamemnon's ghost", "achilles": "Achilles's ghost"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

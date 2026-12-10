# Source of truth for Odyssey episode 6, "The Cattle of the Sun" (Book XII, second half).
# Run: python3 source.py  -> writes script.md, prompts.md, prompts-in-sevens.md, comic.json next to it.
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from odyssey_epgen import C, S, X, build

PARTS = [("I. The Oath", "p01"), ("II. The Feast", "p10"), ("III. The Bolt", "p20")]

PANELS = [
 # ---- Part I
 ("p01","wide",["R1","R6","R26"],"top",
  "The ship close under a green island. On its slopes graze magnificent long-horned cattle. At the stern Odysseus holds up a flat hand towards the island, signalling to keep away.",
  "Side-on, the ship at one side, the island and its cattle across the rest.",
  [C("Then I remembered what the blind prophet Teiresias had told me, and how carefully Circe had warned me to shun the island of the blessed sun-god."),
   S("odysseus","Head the ship away from the island.")]),
 ("p02","square",["R1","R16"],"top",
  "Eurylochus has stood up from his rowing bench, his oar dropped, and jabs a finger at Odysseus. He is hollow-cheeked and angry. Odysseus faces him from the stern.",
  "Side-on, the two men facing each other, Eurylochus the larger figure.",
  [S("eurylochus","Odysseus, you are cruel. You are very strong yourself and never get worn out. You seem to be made of iron."),
   S("eurylochus","Your men are exhausted with toil and want of sleep. Let us prepare our supper here, hard by the ship.")]),
 ("p03","wide",["R1","R3","R16"],"top",
  "The whole crew have turned on their benches towards Eurylochus, nodding, some raising a hand in agreement. Odysseus stands alone at the stern, shoulders dropped.",
  "Side-on along the ship: the crew massed round Eurylochus at one end, Odysseus alone at the other.",
  [C("Thus spoke Eurylochus, and the men approved his words. I saw that heaven meant us a mischief."),
   S("odysseus","You force me to yield, for you are many against one.")]),
 ("p04","square",["R1","R3","R16"],"top",
  "On the beach the men stand in a ring, each with his right hand raised to swear. Odysseus stands in the middle, pointing at the cattle on the hill behind. Eurylochus has his hand raised with the rest.",
  "Side-on, Odysseus in the middle of the ring of raised hands.",
  [S("odysseus","Each one of you must take his solemn oath that if he meet with a herd of cattle, he will not be so mad as to kill a single head."),
   C("They all swore as I bade them.")]),
 ("p05","wide",["R3","R6"],"top",
  "Night, shown by a crescent moon and stars. The men sit round a small fire by the beached ship, heads in their hands, weeping. One has already fallen asleep against another's shoulder.",
  "Side-on, the fire in the middle, the grieving men round it.",
  [C("They began talking about their poor comrades whom Scylla had snatched up and eaten. This set them weeping, and they went on crying till they fell off into a sound sleep.")]),
 ("p06","tall",["R3","R6","R8"],"top",
  "A gale. Small winged men with puffed cheeks, the winds, swoop over the island blowing hard. Below, the crew haul the ship by ropes into the mouth of a sea cave.",
  "Tall: the winds flying across the upper middle, the men and ship at the cave mouth at the bottom.",
  [C("In the third watch of the night Zeus raised a great gale of wind, so that land and sea were covered with thick clouds."),
   C("When Dawn appeared, we brought the ship to land and drew her into a cave.")]),
 ("p07","wide",["R1","R3","R26"],"top",
  "The sun's cattle graze close by, sleek and enormous, watched by a nymph with a herding staff. The men stand looking at them. Odysseus stands between his men and the herd with his arm out like a barrier.",
  "Side-on: the cattle and nymph at one side, Odysseus in the middle, the men at the other side.",
  [S("odysseus","We have meat and drink in the ship. These cattle belong to the mighty sun, who sees and gives ear to everything."),
   C("And again they promised that they would obey.")]),
 ("p08","square",["R3"],"top",
  "Hunger. Empty jars lie tipped over on the sand beside a slack empty sack. Thin men fish from a rock with hook and line; one holds up a single small fish, another a small bird.",
  "Side-on, the empty jars in front, the thin men fishing behind.",
  [C("For a whole month the wind blew steadily from the South."),
   C("When they had eaten all there was in the ship, they were forced to go further afield, with hook and line, catching birds, for they were starving.")]),
 ("p09","tall",["R1"],"top",
  "Odysseus alone, far inland, stands beside a spring under an olive tree with both arms raised to the sky in prayer. Far below and small, the shore and the cave.",
  "Tall: Odysseus praying in the middle, the tree beside him, the tiny shore at the bottom.",
  [C("One day I went up inland, that I might pray heaven to show me some means of getting away.")]),
 # ---- Part II
 ("p10","square",["R1"],"top",
  "Odysseus lies fast asleep under the olive tree, his cap tipped forward, one arm flung out. Above him the sun disc looks down.",
  "Side-on, the sleeping man along the bottom, the sun above.",
  [C("I washed my hands and prayed to all the gods in Olympus, till by and by they sent me off into a sweet sleep.")]),
 ("p11","wide",["R3","R16","R26"],"top",
  "Eurylochus stands on a rock speaking to the gaunt crew gathered below him. Behind him, close and calm, the great cattle graze.",
  "Side-on: the cattle at one side, Eurylochus on his rock in the middle, the listening men at the other side.",
  [S("eurylochus","Listen to me, my poor comrades. All deaths are bad enough, but there is none so bad as famine."),
   S("eurylochus","Why should not we drive in the best of these cows, and offer them in sacrifice to the immortal gods?")]),
 ("p12","square",["R16"],"top",
  "Close on Eurylochus, hollow-eyed, one arm thrown out towards the sea behind him.",
  "Close-up, profile, the arm pointing to the waves.",
  [S("eurylochus","If the sun-god is determined to sink our ship, I for one would rather drink salt water once for all and have done with it, than be starved to death by inches in such a desert island as this is.")]),
 ("p13","wide",["R3","R16","R26"],"top",
  "The men drive three of the finest cattle down to the shore with sticks. Others stand round in a ring with their hands raised in prayer, holding leafy oak twigs.",
  "Side-on procession: the cattle driven in the middle, the ring of praying men at one side.",
  [C("The men drove in the best of them, and they all stood round them saying their prayers, using young oak-shoots instead of barley-meal, for there was no barley left.")]),
 ("p14","square",["R3"],"top",
  "A cooking fire on the beach. Joints of meat roast on long spits. One man pours water from a cup on to the flames as an offering; another turns a spit. Hides lie spread on the sand.",
  "Side-on, the fire and the spits in the middle.",
  [C("They had no wine with which to make drink-offerings, so they kept pouring on a little water from time to time.")]),
 ("p15","tall",["R1"],"top",
  "Odysseus comes down a hill path and stops dead, a hand clapped to his forehead. From the shore far below a thin line of smoke climbs past him.",
  "Tall: Odysseus on the path in the middle, the smoke rising up one side from the tiny camp at the bottom.",
  [C("As I drew near I began to smell hot roast meat, so I groaned out a prayer to the immortal gods."),
   S("odysseus","Father Zeus, you have done me a cruel mischief by the sleep into which you have sent me.")]),
 ("p16","wide",["R26","R27"],"top",
  "The nymph who herds the cattle runs up a path of cloud, her robe flying, pointing back and down. Ahead of her the Sun god stands in his chariot behind four horses, a crown of rays round his head, and turns to hear her.",
  "Side-on: the running nymph at one side, the Sun and his chariot at the other.",
  [C("Meanwhile Lampetie went straight off to the sun, and told him we had been killing his cows.")]),
 ("p17","wide",["R27","R28"],"top",
  "The Sun god, crowned with rays, stands before Zeus, who sits on a throne holding a sceptre. The Sun points furiously downward with one hand.",
  "Side-on, the two gods facing each other: Zeus seated at one side, the Sun standing at the other.",
  [S("sun","Father Zeus, I must have vengeance on the crew of Odysseus's ship. They have had the insolence to kill my cows, which were the one thing I loved to look upon."),
   S("sun","If they do not square accounts with me, I will go down to Hades and shine there among the dead.")]),
 ("p18","square",["R28"],"top",
  "Zeus has risen from his throne. In his raised right hand he holds a thunderbolt, drawn as on vases: a short double-ended bundle of flames. His face is calm.",
  "Side-on, Zeus alone, the thunderbolt held high.",
  [S("zeus","Sun, go on shining upon us gods and upon mankind. I will shiver their ship into little pieces with a bolt of white lightning as soon as they get out to sea.")]),
 ("p19","wide",["R1","R3","R16"],"top",
  "The camp. Odysseus stands over Eurylochus, shouting. But every man is staring at the ground, where the flayed hides are crawling across the sand by themselves, and at the meat on the spits. The men shrink back.",
  "Side-on: Odysseus and Eurylochus at one side, the crawling hides and the spits in the middle, the frightened men at the other.",
  [C("I rebuked each one of the men separately, but we could see no way out of it, for the cows were dead already."),
   C("And the gods began at once to show signs and wonders among us: the hides of the cattle crawled about, and the joints upon the spits began to low like cows."),
   X("MMOOOO")]),
 # ---- Part III
 ("p20","wide",["R1","R3","R6"],"top",
  "A calm bright day. The ship runs out to sea under a full sail. The men, well fed now, sit easy at their benches. Odysseus stands at the stern looking back at the island, grim.",
  "Side-on, the ship in the middle, the island small behind it.",
  [C("For six days my men kept driving in the best cows and feasting upon them."),
   C("On the seventh day the fury of the gale abated. We went on board, raised our masts, spread sail, and put out to sea.")]),
 ("p21","square",["R6"],"top",
  "Open sea, no land anywhere. Directly over the small ship hangs one heavy black cloud with a scalloped edge, and under it the waves are drawn darker and steeper.",
  "The ship small at the bottom, the cloud hanging over it.",
  [C("As soon as we could see nothing but sky and sea, Zeus raised a black cloud over our ship, and the sea grew dark beneath it.")]),
 ("p22","tall",["R3","R6","R8"],"top",
  "A squall. A winged wind with puffed cheeks blows hard from one side. The mast has snapped and is falling towards the stern, ropes flying. The helmsman at the steering oar throws up his arms beneath it.",
  "Tall: the falling mast slanting across the middle, the helmsman at the bottom corner.",
  [C("A terrific squall from the West snapped the forestays of the mast, so that it fell aft."),
   C("The mast fell upon the head of the helmsman, and he fell overboard as though he were diving."),
   X("KRAKK")]),
 ("p23","wide",["R6","R28"],"bottom",
  "From the top corner the arm of Zeus reaches out of the black cloud and hurls a thunderbolt. A great jagged bolt strikes the ship amidships. The ship spins, timbers and oars flying outward.",
  "Side-on: Zeus's arm at the top corner, the bolt slanting down, the struck ship in the middle.",
  [C("Then Zeus let fly with his thunderbolts, and the ship went round and round, and was filled with fire and brimstone as the lightning struck it.")]),
 ("p24","wide",["R3"],"top",
  "The broken hull settles among steep waves. All round it the heads and arms of men bob in the water, small and scattered, rising and falling on the waves like sea-birds.",
  "Side-on, the wreck in the middle, the swimmers scattered across the whole width.",
  [C("The men all fell into the sea. They were carried about in the water round the ship, looking like so many sea-gulls."),
   C("But the god presently deprived them of all chance of getting home again.")]),
 ("p25","square",["R1","R29"],"top",
  "Odysseus, alone in the water, sits astride two long timbers, the mast and the keel, and lashes them together with a leather rope, pulling the knot tight with his teeth.",
  "Side-on, Odysseus on the timbers, close.",
  [C("I lashed the mast and keel together, and getting astride of them was carried wherever the winds chose to take me.")]),
 ("p26","tall",["R1","R24","R29"],"middle",
  "The fig tree above the whirlpool. Odysseus hangs from a branch by his hands and feet, like a bat. Directly beneath him the whirlpool spirals down, and his raft of two timbers is being sucked into it.",
  "Tall: the fig tree at the top, Odysseus hanging below it, the whirlpool at the bottom.",
  [C("By sunrise I had reached the rock of Scylla, and the whirlpool. I was carried aloft toward the fig tree, which I caught hold of and clung on to like a bat.")]),
 ("p27","square",["R1","R29"],"top",
  "The whirlpool has gone flat. Odysseus lies along his two timbers and paddles with both hands, looking back over his shoulder at the rock and the fig tree behind him.",
  "Side-on, Odysseus on the raft, the rock small behind.",
  [C("At last I let go with my hands and feet, and fell heavily into the sea, hard by my raft, on to which I then got, and began to row with my hands.")]),
 ("p28","wide",["R29"],"top",
  "A vast empty sea of level wave bands under a crescent moon. One tiny figure lies along two timbers. Far ahead, small, is an island with tall trees and the mouth of a cave, and a single small figure of a woman standing on its shore.",
  "Side-on, the raft tiny at one side, the island small at the far side, a great deal of empty sea between.",
  [C("Hence I was carried along for nine days, till on the tenth night the gods stranded me on the Ogygian island, where dwells the great and powerful goddess Calypso.")]),
]

REFS = [
 ("R1","Odysseus","odyssey-ref-odysseus",True,""),
 ("R3","The crew","odyssey-ref-crew",True,""),
 ("R6","The ship and sea","odyssey-ref-ship",True,""),
 ("R8","The winds and the sack","winds-ref-winds",True,""),
 ("R16","Eurylochus","circe-ref-eurylochus",True,""),
 ("R24","Charybdis and the fig tree","sirens-ref-charybdis",True,""),
 ("R26","The cattle of the sun","cattle-ref-cattle",False,
  "Reference sheet for the cattle of the Sun and their island. Top: three magnificent cattle side-on, in the style of Greek vases: sleek, heavy, with very long curving horns and broad foreheads, far larger and finer than ordinary cattle; add a man beside one for scale, his head no higher than its shoulder. Beside them a few fat sheep. Bottom left: their herder, the nymph Lampetie, a young woman in a long robe with a herding staff and loose hair. Bottom right: the island, with green slopes, a stream, a beach and the mouth of a sea cave. Landscape 3:2."),
 ("R27","The Sun","cattle-ref-sun",False,
  "Reference sheet for the Sun god Helios, as on ancient Greek vases: a beardless young man in a long charioteer's robe, with a crown of straight rays round his head, driving a chariot drawn by four horses. Show him twice: side-on in his chariot with the four horses; and standing on foot, full length, angry, one arm pointing down. The rays are flat painted spikes, with no glow. Landscape 3:2."),
 ("R28","Zeus","cattle-ref-zeus",False,
  "Reference sheet for Zeus, king of the gods, as on ancient Greek vases: a tall, broad, bearded man with long hair bound by a wreath, in a long robe draped over one shoulder. Show him twice, side-on: seated on a throne holding a tall sceptre; and standing with his right arm drawn back to throw a thunderbolt. The thunderbolt is drawn as on vases: a short double-ended bundle of flames gripped in the middle, flat and stylised, with no glow. Landscape 3:2."),
 ("R29","The raft of mast and keel","cattle-ref-raft",False,
  "Reference sheet for Odysseus after the wreck, matching his own reference sheet (strong, compact, short black beard, pointed felt cap). His raft is only two long ship's timbers, a mast and a keel, lashed side by side with a leather rope. Show him three ways, side-on: sitting astride the timbers; lying along them paddling with his hands; and hanging by hands and feet from the branch of a fig tree, like a bat. His tunic is torn and he has no sword. Landscape 3:2."),
]

SETUP = """You are illustrating a wordless comic adapted from Homer's Odyssey, Book XII: the cattle of the Sun and the wreck of the last ship. I will ask for one image at a time. Follow these rules for every image in this chat:

1. One image per message. I will give the shape: landscape 3:2, square 1:1 or portrait 2:3.
2. Style: ancient Greek red-figure vase painting. Figures in terracotta orange with fine black detail lines, set against a deep black ground; rocks and ships may be solid black with scratched-in detail. Figures are flat and shown side-on, in profile, in the poses of Greek vase art. A faint aged-pottery texture is fine. No 3D shading, no perspective tricks, no photographic light.
3. Colour: terracotta orange, black, and a little cream or dark red for detail. Nothing else.
4. Period: Bronze Age Greece. Men in short tunics with beards. Odysseus always wears his pointed felt cap.
5. The cattle of the Sun are huge, sleek and long-horned, much finer than ordinary cattle.
6. Gods are drawn like people, a little taller than mortals. The Sun wears a crown of flat rays. Zeus's thunderbolt is a flat, stylised bundle of flames. Nothing glows: no light rays, no halos, no lightning effects beyond flat jagged shapes.
7. The winds are small winged men with puffed cheeks, as on the winds reference sheet. Never clouds with faces.
8. The sea is drawn as vase painters drew it: rows of stylised curling waves. Night is shown only by a thin crescent moon and a few small stars. Storm is shown by one black cloud with a scalloped edge.
9. Animals are never shown being killed. Violence is flat and stylised, with no blood and no gore.
10. Absolutely no text of any kind: no letters, Greek inscriptions, numbers, signatures, captions, speech bubbles, borders or panel frames. No Greek key pattern bands either.
11. Every panel needs a calm, empty area where I will add words later. I will say where. Keep that area plain black or plain terracotta, with nothing important in it.
12. When I attach reference sheets, keep those characters and places exactly as they look there.

Reply "Ready" and wait for my first request."""

EP = {
 "slug": "odyssey-cattle", "prefix": "cattle", "title": "The Cattle of the Sun", "series": "The Odyssey, Book XII", "order": 60,
 "blurb": ("One island, one rule, and a month of hunger. Odysseus falls asleep, and wakes to the smell of roast meat."),
 "speakers": {"odysseus": "Odysseus", "eurylochus": "Eurylochus", "sun": "The Sun", "zeus": "Zeus"},
 "parts": PARTS, "panels": PANELS, "refs": REFS, "setup": SETUP,
}

if __name__ == "__main__":
    build(EP, HERE)

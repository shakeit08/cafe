STYLE = ("Cute cozy kawaii mobile game art in the exact style of the reference image: thick dark brown outlines (#5b3a32), "
         "soft pastel colors, flat cel shading with one soft shade per color and small soft highlights, clean simple rounded shapes, no texture, no grain.")
BG = ("Background, identical in all four panels: a bright, cozy pastel sea cave village (not dark, not scary). Big smooth rounded cave walls in soft lilac and pale blue stone, "
      "a wide round cave opening far behind the building showing a sliver of calm blue sea and soft daylight, a few rounded pastel stalactites hanging from the top edge, "
      "small patches of softly glowing mint moss and a few pink seashells set into the walls, a calm glowing aqua water pool at the far left and right edges, "
      "and a pale warm sand strip with a row of pale pink rounded paving stones running horizontally across the bottom of every panel.")

NOTXT = "No text, no letters, no numbers, no logos, no watermark, no frame or border."
TRANS = "Transparent background (PNG with a real alpha channel), no background color, no white box behind the objects."

shops = [
 dict(no=1, k='jelly', wratio='about 7 to 2 (three and a half times as wide as tall, a long low strip)', strip='1200 by 340', ratio='about 5 to 2 (two and a half times as wide as tall)', mount='two short rope loops on top only', name='둥실 바다 젤리 가게', who='해파리 둥실',
  extra=" This is an open-front stall like a street food stand: the whole front below the roof is one wide open counter opening (this is the window), with no door and no other window. The counter opening starts a little above the ground, with a low solid counter wall under it.",
  bld="a small open-front jelly stall under a big soft rounded jelly dome roof with a wavy scalloped edge, the whole front open as one wide counter opening with a flat counter top and a low solid counter wall below, two short round posts at the sides holding up the dome",
  ruin="faded grey cracked counter wall and posts, a dull deflated-looking dome roof with cracks and a torn scalloped edge, a dusty broken empty counter opening, a fallen broken shutter board, dry seaweed piled at the counter wall",
  plain="a clean pale cream counter wall and posts, a neat plain smooth dome roof, the counter opening empty and dark",
  paint="a soft pastel pink counter wall and posts with pale aqua trim, a glossy light pink dome roof with a row of small round pearl dots along the scalloped edge, a small jellyfish emblem on the front of the counter wall, the counter opening still empty and dark",
  win1="a simple counter with three plain round cups of clear jelly",
  win2="the same counter full of round jelly cups in pink, aqua and lemon with little shell spoons, a tall jelly tower on a stand and a string of tiny round bubble lights along the top",
  sign_pos="hanging under the dome edge at the top center, above the counter opening",
  sign1="a plain long wooden board with the Korean word \"젤리\" in dark brown",
  sign2="the same long board painted pale aqua with a pink scalloped border, the same Korean word, and a tiny round jelly cup on the right end",
  g=[("a jelly cart","a plain small wooden push cart with one closed lid","the same cart painted pink with an open lid showing jelly cups and a small striped aqua canopy"),
     ("a jelly table","a plain small round wooden table with one stool","the same table with an aqua cloth, two jelly cups with shell spoons and a tiny pink flower vase"),
     ("a bubble lamp","a plain short post with one round clear glass globe, unlit","the same post painted pink with three round globes glowing soft aqua")]),
 dict(no=2, k='pearl', wratio='about 2 to 1 (exactly twice as wide as tall)', ratio='about 3 to 2 (a little wider than tall)', mount='a single short rope loop on top only', name='방울 진주 공방', who='해마 방울',
  bld="a small workshop shaped like a half-open giant clam shell standing upright, the upper shell forming a ridged curved roof, with a rectangular window in the middle and a small door on the right",
  ruin="faded grey cracked shell walls, a chipped dull ridged roof, a cracked empty window, a toppled broken stool and loose sand on the step",
  plain="clean pale cream shell walls, a neat plain ridged roof, the window empty and dark",
  paint="pastel lemon yellow walls with cream trim, a pearly pale pink ridged roof, a small pearl emblem above the door, the window still empty and dark",
  win1="a simple work table with one open shell holding a single big white pearl",
  win2="the same table with open shells full of pearls in white, pink and lavender, a pearl necklace on a small stand and a row of hanging pearl strings at the top",
  sign_pos="hanging from the roof edge at the top right, beside the door",
  sign1="a plain round wooden board with the Korean word \"진주\" in dark brown",
  sign2="the same round board painted lemon yellow with a cream border, the same Korean word, and a tiny pearl on top",
  g=[("a pearl stand","a plain small wooden stand with one plain pearl necklace","the same stand painted yellow with three pastel pearl necklaces and a small bow"),
     ("a clam basket","a plain small woven basket with two closed shells","the same basket full of open clams showing white and pink pearls"),
     ("a seahorse post","a plain short curly wooden post","the same curly post painted lemon and cream with a tiny pearl hanging from it")]),
 dict(no=3, k='shellbun', wratio='about 3 to 1 (almost three times as wide as tall, a long low strip)', strip='1200 by 420', ratio='about 2 to 1 (twice as wide as tall)', mount='no hanging tabs, no hooks, no rings, no chains, no bracket: a flat plate mounted directly on the wall', name='빵빵 조개빵 가게', who='복어 빵빵',
  bld="a small chubby round bakery with a big round puffy roof like a bun, a short round chimney, a wide rectangular display window in the middle and a small round door on the right",
  ruin="faded grey cracked walls, a sagging dull roof with holes, a broken cold chimney, a cracked empty display window, an empty overturned bread tray",
  plain="clean pale cream walls, a neat plain round roof, a whole plain chimney, the display window empty and dark",
  paint="pastel sky blue walls with cream polka-dot trim, a warm golden-brown bun roof, a little puff of white steam from the chimney, a small shell-shaped bun emblem above the door, the display window still empty and dark",
  win1="a simple shelf with one tray of three plain shell-shaped buns",
  win2="the same shelf full of golden shell-shaped buns and madeleines, a basket of round buns, a small cake stand and a row of tiny bunting flags at the top",
  sign_pos="mounted flat on the wall at the top center, above the display window",
  sign1="a plain long cream board with the Korean word \"조개빵\" in dark brown",
  sign2="the same long board painted sky blue with cream letters, a tiny shell bun on the left and a tiny wisp of steam on the right",
  g=[("a bread rack","a plain small wooden rack with one empty tray","the same rack with trays of golden shell buns and a small striped cloth"),
     ("a flour sack","one plain small cloth sack","the same sack with a sky blue ribbon, a wooden scoop and two round buns on top"),
     ("a tasting barrel","a plain wooden barrel","the same barrel with a cream cloth on top and a plate of sample buns")]),
 dict(no=4, k='moss', ratio='about 2 to 1 (twice as wide as tall)', mount='two short rope loops on top only', name='프릴 빛이끼 온실', who='아홀로틀 프릴',
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view.",
  bld="a small round glass greenhouse with a rounded white frame dome roof and a solid low stone base, a round-topped glass door in the exact center, and two identical low wide rectangular planter windows, one on the left and one on the right of the door",
  ruin="cracked dusty grey glass panes, a bent faded frame, two cracked empty windows, a cracked glass door, wilted grey moss pots tipped over at the door",
  plain="a clean white frame, clear clean glass panes, a plain glass door, both windows empty and dark",
  paint="a soft pastel pink frame with mint trim, clear glass panes with a faint mint shine, a mint glass door, a small leaf emblem above the door, both windows still empty and dark",
  win1="a simple shelf with two plain pots of green moss",
  win2="the same shelf with many pots of softly glowing mint and aqua moss, a little watering can, glowing mushrooms and a few hanging moss balls at the top",
  sign_pos="hanging under the dome edge at the top center, above the door and the leaf emblem",
  sign1="a plain wooden board shaped like a small leaf with the Korean word \"온실\" in dark brown",
  sign2="the same leaf-shaped board painted mint with a pink border, the same Korean word, and a tiny glowing moss ball on the tip",
  g=[("a moss planter","a plain small stone pot with plain green moss","the same pot with glowing mint moss and a tiny pink mushroom"),
     ("a watering can","a plain small tin watering can","the same can painted pink with a mint leaf pattern and a little bow"),
     ("a mushroom lamp","a plain short mushroom-shaped lamp, unlit","the same lamp glowing soft aqua with small glowing moss at the base")]),
 dict(no=5, k='lantern', wratio='about 7 to 5 (a little wider than tall)', ratio='about 6 to 5 (almost square, only a little wider than tall)', mount='no hanging tabs, no hooks, no rings, no chains: a flat plate mounted directly on the wall', name='총총 별 등불 가게', who='불가사리 총총',
  bld="a small tall round tower shop with a pointed star-tipped roof, a rectangular window on the left, a small arched door on the right and a round lantern hook on the roof tip",
  ruin="faded grey cracked walls, a broken bent star tip, a cracked empty window, a fallen broken lantern and spilled sand at the door",
  plain="clean pale cream walls, a whole plain star tip, the window empty and dark",
  paint="pastel apricot walls with lavender trim, a soft lavender pointed roof with a little gold star tip, a small star emblem above the door, the window still empty and dark",
  win1="a simple shelf with one plain round lantern and one plain candle",
  win2="the same shelf full of glowing lanterns shaped like stars, shells and moons in warm yellow and soft pink, and a string of tiny star lights at the top",
  sign_pos="mounted flat on the wall at the top center, above the window and the door",
  sign1="a plain wooden board with the Korean word \"등불\" in dark brown",
  sign2="the same board painted lavender with cream letters, a tiny star on the left and a tiny lantern on the right",
  g=[("a lantern stand","a plain wooden stand with one unlit lantern","the same stand painted apricot with three glowing star lanterns"),
     ("a candle crate","one plain wooden crate","the same crate full of pastel candles and a small glowing shell"),
     ("a star post","a plain short post with a plain wooden star on top","the same post painted lavender with a glowing gold star on top")]),
 dict(no=6, k='sub', ratio='about 6 to 5 (almost square, only a little wider than tall)', mount='two short rope loops on top only', name='고글 조개 잠수정 정거장', who='돌고래 고글',
  bld="a small round station hut on a short stone dock at the edge of a glowing water pool, with a rectangular map window on the left, a wide entrance in the middle and a small round porthole on the right, and the top of a little round shell-shaped submarine with a small periscope peeking up from the water behind the hut",
  ruin="grey weathered walls, a cracked empty map window, a cracked porthole, a dull dented submarine behind, loose stones on the dock",
  plain="clean pale cream walls, a whole plain porthole, a plain clean submarine behind, the map window empty and dark",
  paint="pastel sky blue walls with coral trim, a soft teal round roof, a small wave emblem above the entrance, a glossy pink shell-shaped submarine with a gold periscope behind, the map window still empty and dark",
  win1="a simple wall with one plain rolled map and a small brass steering wheel",
  win2="the same wall with an open map pinned up showing an underwater tunnel leading to a warm hot spring, a coil of rope, a little lantern and a small potted sea fern",
  sign_pos="hanging over the entrance at the top center",
  sign1="a plain oval wooden board framed with rope, with the Korean word \"잠수정\" in dark brown",
  sign2="the same rope-framed oval board painted sky blue with coral letters and two tiny bubbles at the sides; no wave on the sign (the building already has a wave emblem right above it)",
  g=[("a diving helmet","a plain old brass diving helmet on the ground","the same helmet polished gold with a small sea fern growing out of the top"),
     ("a buoy rack","a plain wooden rack with one plain round buoy","the same rack with three striped pastel buoys and a small flag"),
     ("a periscope post","a plain short brass periscope on a stand","the same periscope polished gold on a coral stand with a tiny pennant")]),
]

OWL = "built like the round owl in the second reference image (round body, no separate neck, face toward the viewer in three-quarter view)"
LEGWALK = ("a walk cycle seen from the side, walking to the right. The two {legs} must be two different shades so they are easy to tell apart: the NEAR {leg} (closest to the viewer) is the normal bright {c}, the FAR {leg} is clearly darker {c} and partly hidden behind the body. "
           "Frame (1): the bright near {leg} is stepping FORWARD (on the right, toward the walking direction) and the dark far {leg} is BEHIND (on the left). "
           "Frame (2): both {legs} together under the body, mid-step. "
           "Frame (3): the exact opposite of frame (1): the dark far {leg} is stepping FORWARD (on the right) and the bright near {leg} is BEHIND (on the left). "
           "Frames (1) and (3) must clearly look different, like left-right-left steps, never the same pose twice. The {arm} swing opposite to the {legs}")
PASTEL = "Very cute, round and soft, with big sparkly eyes and rosy cheeks, in gentle pastel colors."
HOPWALK = ("a hop cycle seen from the side, moving to the right, with no legs: "
           "frame (1) squashed down low on the ground, getting ready to hop, {part} pulled close; "
           "frame (2) springing up in the air a little to the right, the body stretched taller, {part} trailing down behind; "
           "frame (3) landing further to the right, the body slightly squashed, {part} swinging forward. "
           "All three frames must clearly look different, never the same pose twice")
walkers = [
 dict(n='둥실', k='jellyfish', d="a round chubby little jellyfish, a big round soft dome head that is also the body, in soft pastel pink with a lighter pink inner dome (flat solid colors, not see-through), big round sparkly eyes and rosy cheeks on the front of the dome, four short soft wavy ribbon tentacles underneath, a tiny pearl hair clip on top. No arms, no legs, no human body.",
      walk=HOPWALK.format(part='the ribbon tentacles') + ". It floats and bobs softly instead of walking",
      wave="waving two ribbon tentacles up happily", think="tapping one ribbon tentacle on its cheek, looking curious"),
 dict(n='방울', k='seahorse', d="a round chubby little seahorse standing upright on its curled tail, soft pastel lemon yellow with a pale cream belly, a short rounded snout, big round sparkly eyes, rosy cheeks, a small soft frilly fin on the back, two tiny soft side fins that act as hands, a small curly crest on the head and a tiny pearl necklace. No arms, no legs, no human body.",
      walk=HOPWALK.format(part='the curled tail') + ". It bounces on its curled tail like a little spring",
      wave="holding up a small pearl in one side fin and waving the other", think="tilting its head with one side fin on its snout, thinking"),
 dict(n='빵빵', k='pufferfish', d="a round chubby little pufferfish shaped like a ball, soft pastel sky blue with a cream belly and a few soft round pale blue spots, tiny soft round bumps instead of spikes (nothing sharp), big round sparkly eyes, rosy cheeks, a small round pouty mouth, two small side fins that act as hands, a little tail fin at the back, a tiny white baker's cap. No arms, no legs, no human body.",
      walk=HOPWALK.format(part='the tail fin') + ". It bounces like a little ball",
      wave="puffing up extra round with happy closed eyes and waving one side fin", think="holding a small shell bun to its mouth with both fins, thinking"),
 dict(n='프릴', k='axolotl', d="a round chubby little axolotl standing upright on two short legs, soft pastel pink skin with a pale cream belly, a wide round head with a gentle smile, small round dark eyes, rosy cheeks, three soft frilly gill fronds on each side of the head in a deeper pink, a short soft tail, short arms with round fingertips, a little mint gardening apron. Simple animal anatomy, no human hands.",
      walk=LEGWALK.format(c='pink', arm='arms', leg='leg', legs='legs') + ". It walks a little shyly",
      wave="peeking out with a small shy wave of one hand", think="holding a tiny pot of glowing moss to its chin, thinking"),
 dict(n='총총', k='starfish', d="a chubby little starfish shaped like a soft puffy star cookie, soft pastel apricot with small pale cream dots, a small lavender bow on the top point. The body is ONE star shape with EXACTLY FIVE short, thick, rounded points and nothing else: the top point is the head tip, the two side points are its arms, and the two bottom points are its legs. The points themselves are the limbs: do not add any extra arms, legs, hands, feet, fingers or toes onto the star, and no human body. Big round sparkly eyes, rosy cheeks and a small smile in the middle of the star. The flat star body always faces the viewer, even while walking.",
      raw='A character sprite sheet of one cute kawaii character: a chubby five-pointed starfish, soft pastel apricot with small pale cream dots, big round sparkly eyes, rosy cheeks, a small smiling mouth, and a small lavender bow on the uppermost tip.\nIMPORTANT CHARACTER ANATOMY: The entire character is ONE continuous, soft, rounded five-pointed star shape with one single smooth outline. The uppermost point is its head, the two side points are its arms, and the two bottom points are its legs. The face is in the upper central area of the star. The five existing points bend and move to express each pose. Count them in every pose: 1 head point + 2 arm points + 2 leg points = exactly 5 points.\nNo additional arms, no separate hands, no fingers, no extra legs, no separate feet, no separate head, no neck, no separate torso. Never attach extra limbs, bumps, stubs or nubs to the star, and never draw lines on the body that look like an arm.\nUse the reference image only for the art style, line weight and grid layout, not for the body shape.\nSix poses of the same character in a grid of 3 columns and 2 rows, all facing right in a slight three-quarter side view, all at the same scale and on the same baseline, with clear space between them, none cut off.\nTop row, a three-frame walk cycle moving to the right. The two bottom points are the legs. The near bottom point is bright apricot and the far bottom point is clearly darker apricot.\nFrame (1): the bright near bottom point steps forward to the right, while the darker far bottom point stretches backward to the left. The two side points swing a little in opposition.\nFrame (2): both bottom points close together under the body, the side points relaxed.\nFrame (3): the darker far bottom point steps forward to the right, while the bright near bottom point stretches backward to the left. The exact opposite step of frame (1).\nFrames (1) and (3) must clearly look different, never the same pose twice.\nBottom row:\nFrame (4): standing still with a gentle closed smile, open round eyes and relaxed side points.\nFrame (5): happily holding up a small glowing star lantern with the curved tip of one existing side point, while raising the other side point in a cheerful wave. Closed happy eyes, open smiling mouth and three small yellow sparkle marks.\nFrame (6): one existing side point bends inward so its rounded tip rests against its cheek, drawn as part of the same single outline, with open round eyes and a small curious O-shaped mouth. The other side point stays relaxed. Do not draw a separate arm, hand or extra line touching the cheek.\nKeep the same five-pointed body, proportions, face, lavender bow, cream dots and colors in all six poses.',
      face="the star body facing the viewer in every pose",
      walk="a waddle walk cycle moving to the right. The star body stays facing the viewer the whole time (it is flat like a cookie and never turns sideways), only tilting a little from side to side. Frame (1): the star tilts to the right, the right bottom point is lifted a little off the ground stepping forward and the left bottom point stands on the ground. Frame (2): both bottom points stand on the ground, the star upright. Frame (3): the exact opposite of frame (1): the star tilts to the left, the left bottom point is lifted a little and the right bottom point stands on the ground. Frames (1) and (3) must clearly look different. The two side points swing a little opposite to the bottom points. Always exactly five points in every frame",
      wave="holding up a small glowing star lantern with one side point and waving the other side point", think="tapping one side point on its cheek, looking curious"),
 dict(n='고글', k='dolphin', d="a round chubby little dolphin standing upright on its tail fluke, soft pastel sky blue with a cream belly, a short rounded snout with a gentle smile, big round sparkly eyes, rosy cheeks, a small rounded back fin, two small flippers that act as hands, a pair of small round pilot goggles pushed up on the head and a little yellow scarf. No arms, no legs, no human body.",
      walk=HOPWALK.format(part='the tail fluke') + ". It hops on its tail fluke",
      wave="saluting with one flipper next to its goggles", think="looking through a small brass spyglass with one flipper, looking far away"),
]

OWLREF = set()

out = []
P = out.append
P("# 8장 물빛 조개 동굴 — 그림 프롬프트\n")
P("레퍼런스는 5장 때 쓴 ref_A~H 그대로입니다(ch5/refs). 프롬프트마다 넣을 레퍼런스를 적어 두었습니다.\n")
P("크기: 지도 풍경 띠·바닥 타일을 빼고 모두 1536×1024 (가로 3:2). 메뉴 Lv.13은 이미 받아서 이번엔 없습니다.\n")
P("가게 바탕 시트·이벤트 일러스트·풍경 띠·바닥 타일은 배경이 있는 그림이고, 나머지(창문·간판·바닥 소품·이웃·얼굴·거리 소품·지도 장식)는 모두 투명 배경으로 요청합니다.\n")
P("\n## 1. 가게 바탕 시트 (시트 6장, 레퍼런스: ref_A)\n")
for s in shops:
    P(f"\n### 1-{s['no']}. {s['name']}\n```")
    P(f"{STYLE}\nA 2x2 grid sheet of four equal panels. All four panels show the exact same building, {s['bld']}, "
      "from the exact same straight front view, at the exact same position and size, with the same camera, centered and filling about 60% of the panel width, "
      "standing on the sand path. Only the building changes between panels.\n"
      f"Panel 1 (top left): abandoned and ruined: {s['ruin']}.\n"
      f"Panel 2 (top right): repaired: {s['plain']}. No sign, no decorations, no props.\n"
      f"Panel 3 (bottom left): finished: {s['paint']}. No sign, no decorations, no props.\n"
      f"Panel 4 (bottom right): the same as panel 3, plus {'both windows' if 'TWO windows' in s.get('extra', '') else 'the window'} filled with its decorated version ({s['win2'].replace('the same ','a ',1)}), and a sign {s['sign_pos']}: {s['sign2'].replace('the same ','a ',1)}.\n"
      f"IMPORTANT: the window opening is a plain straight rectangle, {s['ratio']}, with a simple frame and a flat sill, and it has the exact same shape, size and position in every panel.{s.get('extra', '')}\n{BG}\n"
      "No characters, no animals, no extra objects in front of the building. The sign in panel 4 shows exactly the same Korean word as written above and no other letters. No watermark, no frame lines between panels other than the clean split of the grid.\n```")
P("\n## 2. 창문·간판 시트 (시트 6장, 레퍼런스: 방금 뽑은 그 가게의 바탕 시트 + ref_B)\n")
for s in shops:
    P(f"\n### 2-{s['no']}. {s['name']}\n```")
    ST = s.get('strip')
    L1, L2, L3, L4 = (("Row 1", "Row 2", "Row 3 left", "Row 3 right") if ST else ("Top left", "Top right", "Bottom left", "Bottom right"))
    P(f"{STYLE}\nUse the attached base sheet of this shop as the exact reference. Draw four separate parts, "
      + ("arranged in three rows with clear space between them, each part complete and not cut off: row 1 and row 2 are each one long low window picture spanning almost the full width of the image, and row 3 has the two signs side by side.\n" if ST else "arranged in a 2x2 grid with clear space between them, each part complete and not cut off.\n") +
      f"{L1}: window level 1 inside view. Draw only what is seen through the empty window opening of panel 3, as a flat rectangular picture with no window frame, no sill, no posts and no outline border around it, filled edge to edge, with the same width-to-height ratio as that opening. "
      f"IMPORTANT: this picture must be {s.get('wratio', s['ratio'])}, exactly matching the window opening of this building in the base sheet{(', for example about ' + ST + ' pixels') if ST else ''}.{' This one picture is used for both windows of this building.' if 'TWO windows' in s.get('extra', '') else ''} "
      f"It will be shown very small, so use only two or three large simple objects with big clear shapes, a plain flat dark back wall and no small details: {s['win1']}.\n"
      f"{L2}: window level 2 inside view, the exact same size and ratio as {L1.lower()} ({s.get('wratio', s['ratio'])}), also with no frame and no border, the same large simple shapes plus a few more decorations: {s['win2']}.\n"
      f"{L3}: sign level 1, {s['sign1']}, with {s['mount']}. It goes {s['sign_pos']}, so it must fit that spot on the building in the base sheet and must not repeat any emblem the building already has.\n"
      f"{L4}: sign level 2, the exact same outline, size and mounting as {L3.lower()} ({s['mount']}): {s['sign2']}.\n"
      f"Front view, no shadows on the ground, no background scenery. {TRANS} The signs show exactly the Korean word given above and no other letters. No watermark, no frame or border.\n```")
P("\n## 3. 바닥 소품 시트 (시트 6장, 레퍼런스: 그 가게의 바탕 시트 + ref_B)\n")
for s in shops:
    a, b, c = s['g']
    P(f"\n### 3-{s['no']}. {s['name']}\n```")
    P(f"{STYLE}\nThree small ground props for the front of this shop, matching its colors in the attached base sheet. Draw six separate objects, "
      "in a grid of 3 columns and 2 rows with clear space between them, each object complete and not cut off, all seen from the same slight front view and at a consistent scale.\n"
      f"Top row, level 1 (plain): 1) {a[1]}; 2) {b[1]}; 3) {c[1]}.\n"
      f"Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: 1) {a[2]}; 2) {b[2]}; 3) {c[2]}.\n"
      f"Each object sits on a tiny patch of pale sand. No characters. {TRANS} " + NOTXT + "\n```")
P("\n## 4. 이웃 걷기 시트 (시트 6장, 레퍼런스: ref_C — 화풍과 칸 배치만 참고, 몸 구조는 프롬프트대로)\n")
for w in walkers:
    P(f"\n### 4. {w['n']} ({w['k']})\n```")
    if 'raw' in w:
        P(f"{STYLE}\n{w['raw']}\n{TRANS} No shadows, no props other than the star lantern, no background objects. " + NOTXT + "\n```"); continue
    P(f"{STYLE}\nA character sprite sheet of one cute kawaii character: {w['d']} {PASTEL} "
      "Use the first reference image only for the art style, line weight and the grid layout, not for the body shape. "
      f"Six poses of the same character in a grid of 3 columns and 2 rows, {w.get('face','all facing right')}, all at the same size and on the same baseline, with clear space between them, none cut off:\n"
      f"Top row, {w['walk']}.\n"
      f"Bottom row: standing still with a gentle smile; {w['wave']}, with closed happy eyes and three small yellow sparkle marks; {w['think']}.\n"
      + ("This is a bird: show every expression only with the beak (closed, or slightly open when happy or surprised). Never draw a separate mouth under the beak or on the face.\n" if w['n'] in OWLREF else "") +
      f"{TRANS} No shadows, no props, no background objects. " + NOTXT + "\n```")
P("\n## 5. 이웃 얼굴 시트 (시트 1장, 레퍼런스: ref_D + 걷기 시트 6장)\n```")
P(f"{STYLE}\nSix round face icons of six different animal characters, matching the attached character sheets exactly, in a grid of 3 columns and 2 rows with clear space between them. "
  "Each is only the head, front view, closed happy eyes, a small open smiling mouth and rosy cheeks.\n"
  "Top row: " + "; ".join(f"{i+1}) {w['d']}" for i, w in enumerate(walkers[:3])) + "\n"
  "Bottom row: " + "; ".join(f"{i+4}) {w['d']}" for i, w in enumerate(walkers[3:])) + "\n"
  f"{TRANS} " + NOTXT + "\n```")
street = [
 ('stalag', '종유석 기둥', 'a short plain rounded pale stone column', 'the same column in soft lilac with glowing mint moss rings and a tiny pink shell'),
 ('mossrock', '빛이끼 바위', 'a plain round grey rock', 'the same rock covered with softly glowing mint and aqua moss'),
 ('shellrock', '분홍 조개 바위', 'a plain round pale rock', 'the same rock with pink seashells set into it and a tiny pearl'),
 ('mushroom', '물빛 버섯', 'a small cluster of three plain cream mushrooms', 'the same mushrooms glowing soft aqua and pink with tiny dots'),
 ('pearlbench', '진주 조개 벤치', 'a plain stone bench', 'the same bench shaped like an open clam shell in pearly pink with a small cushion'),
 ('conchlamp', '소라 등불', 'a plain conch shell on a short stand', 'the same conch glowing warm like a little lamp from inside'),
 ('seaweed', '해초 덤불', 'a small plain green clump of seaweed', 'the same seaweed in soft mint and teal with tiny round bubbles'),
 ('coralpot', '산호 화분', 'a small plain pot with one plain coral branch', 'the same pot painted aqua with pink and lavender coral branches'),
 ('shellwell', '조개 우물', 'a plain small round stone well with no water', 'the same well with clear glowing aqua water and pink shells on the rim'),
 ('rockarch', '바위 아치', 'a plain small rounded stone arch', 'the same arch covered with glowing moss and hanging strings of tiny shells'),
 ('puddle', '작은 물웅덩이', 'a small round plain dip ringed with stones, with no water', 'the same dip filled with glowing aqua water and a tiny floating shell'),
 ('cavesign', '동굴 이정표', 'a plain wooden arrow sign post with no words', 'the same sign post painted lilac and aqua with a tiny starfish and a shell charm, no words'),
 ('weedcurtain', '해초 커튼', 'a plain short wooden frame with a few plain strings', 'the same frame hung with soft wavy mint seaweed strands and tiny pearls'),
 ('bubblebell', '물방울 종', 'a plain small bell hanging from a short post', 'the same bell made of pale aqua glass with tiny round bubble charms'),
 ('shellsteps', '조개 계단', 'three plain flat stepping stones in a short row', 'the same steps shaped like pink and cream scallop shells'),
 ('crystal', '수정 무더기', 'a small plain pile of rounded grey stones', 'the same pile turned into soft rounded pastel crystals in aqua, lilac and pink'),
 ('helmetpot', '잠수 헬멧 화분', 'a plain old brass diving helmet with no plant', 'the same helmet polished with sea ferns and small flowers growing out of the top'),
 ('chest', '보물 상자', 'a plain closed small wooden chest', 'the same chest painted with an open lid showing pearls and shells'),
 ('anchor', '닻 장식', 'a plain small anchor leaning on a stone', 'the same anchor painted coral wrapped with rope and a flower garland'),
 ('pearlfountain', '진주 분수', 'a plain small stone basin with no water', 'the same basin with clear water bubbling up and a big pearl in the middle'),
 ('starrock', '별 불가사리 바위', 'a plain flat rock', 'the same rock with two pastel starfish and a tiny shell resting on it'),
 ('jellylamp', '젤리 등불 기둥', 'a plain short lamp post, unlit', 'the same post with a round lamp shaped like a soft pink jellyfish glowing gently'),
 ('stonepile', '둥근 돌 더미', 'a small pile of plain round stones', 'the same pile stacked neatly into a little tower with glowing moss and a shell on top'),
 ('subbed', '작은 잠수정 화단', 'a plain small round wooden tub', 'the same tub shaped like a tiny pink shell submarine filled with flowers and sea ferns'),
]

P("\n## 6. 거리 소품 시트 (시트 6장, 레퍼런스: ref_E)\n")
for i in range(6):
    part = street[i*4:(i+1)*4]
    P(f"\n### 6-{i+1}. " + ", ".join(x[1] for x in part) + "\n```")
    P(f"{STYLE}\nSmall street props for a bright pastel sea cave village. Draw eight separate objects, in a grid of 4 columns and 2 rows with clear space between them, "
      "each complete and not cut off, all seen from the same slight front view at a consistent scale, each sitting on a tiny patch of pale sand.\n"
      "Top row, level 1 (plain): " + "; ".join(f"{j+1}) {x[2]}" for j, x in enumerate(part)) + ".\n"
      "Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: " + "; ".join(f"{j+1}) {x[3]}" for j, x in enumerate(part)) + ".\n"
      f"No characters. {TRANS} " + NOTXT + "\n```")
P("\n## 7. 마을 지도 소품 (시트 3장, 레퍼런스: ref_F)\n")
SEC7 = [
 ("7-1. 지도 장식 16개",
  "Sixteen small decoration sprites for a bright pastel sea cave village map, in a grid of 4 columns and 4 rows with clear space between them, each complete and not cut off, all at a consistent small scale, seen from a slight front view, each sitting on a tiny patch of pale sand:\n"
  "1) a tall rounded stalagmite, 2) a short round stalagmite pair, 3) a clump of glowing mint moss, 4) a pink coral bush, 5) a tiny round shell hut, 6) a tiny dome hut, 7) a short rope fence piece, 8) a few flat stepping stones, "
  "9) a small glowing water pool, 10) a pile of pink seashells, 11) a cluster of glowing mushrooms, 12) a small conch lamp, 13) a clump of seaweed, 14) a small mossy rock pair, 15) a big open clam with a pearl, 16) a starfish and two small shells."),
 ("7-2. 지도 위쪽 풍경 띠",
  "A wide horizontal scenery strip for the top edge of a bright pastel sea cave village map, very wide panoramic format about 3:1. The inside of a big airy sea cave: a smooth rounded cave ceiling in soft lilac and pale blue with a few rounded pastel stalactites, "
  "a wide round cave opening in the middle showing a calm blue sea and soft daylight with a small bamboo raft with a leaf sail far away, patches of softly glowing mint moss and pink shells on the walls, and on one side a small tunnel glowing warm sunset orange. "
  "Along the bottom edge a row of rounded rocks, glowing mushrooms and tiny shell huts, the bottom edge fading into plain pale warm sand so it can blend into a sand ground. Simple and flat, bright and cheerful, not dark."),
 ("7-3. 동굴 모래길 바닥 타일",
  "A seamless tileable square ground texture of a pale warm sand path in a sea cave, 1:1, viewed from straight above. Very subtle and flat: soft pale sand with a few very faint small flat round pale aqua pebbles and tiny faint shell dots, "
  "low contrast so it stays calm behind map objects. It must tile seamlessly on all four edges. No objects, no strong outlines."),
]

for t, body in SEC7:
    P(f"\n### {t}\n```")
    P(f"{STYLE}\n{body}" + ("" if t.startswith("7-1") else " ") + ("\nNo characters. " + TRANS + " " if t.startswith("7-1") else "") + NOTXT + "\n```")
ILL = ("Simple cute flat illustration in the exact style of the first reference image (a kawaii mobile game): chubby chibi animal characters with big heads and small bodies, thick dark brown outlines (#5b3a32), soft pastel colors, flat coloring with only one soft shade per color, no texture, no grain. "
       "The background is very simple and minimal like a sticker or a children's picture book: big flat color areas, a plain sky with a few round puffy clouds, round lollipop-shaped trees, smooth rounded shapes, only a few large background elements, no small clutter, no tiny details, no complex perspective. "
       "The characters are large in the foreground and clearly the focus. Wide landscape composition, 3:2 (1536x1024).")
END = "Seen from the viewpoint of the unseen cafe owner: the characters look toward the viewer. No humans, no text, no letters, no numbers, no logos, no watermark, no frame or border."
P("\n## 8. 이벤트 일러스트 (시트 3장, 레퍼런스는 장면마다 적은 순서대로. 첫 번째는 항상 ref_G)\n")
ROCK = "The round rock island is only a plain rounded grey rock island with a small green tuft of grass on top: no face, no eyes, no head, no legs, no flippers, no tail, nothing animal-like."
ev = [
 ('ev20 · 물빛 조개 동굴 도착', 'ref_G → walk_frog(폴짝 걷기 시트) → walk_jellyfish(둥실 걷기 시트) → jelly_base → pearl_base',
  "The second and third reference images are the character sheets of the tree frog and the jellyfish: draw them exactly like that. The fourth and fifth reference images are shop sheets: draw those two shops exactly like their abandoned version in the top left panel (faded, cracked, empty), small in the background. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "the inside of a big airy sea cave in soft pastel lilac and pale blue, with a wide cave opening behind showing the blue sea and daylight. The cave is a little dim because the moss on the walls has faded to grey, with only a few faint mint glows left, but it is still soft and cozy, not scary. A calm aqua water pool glows gently in the middle, and behind the characters along a sand path stand the two abandoned shops from the shop sheets, a faded jelly dome shop and a faded clam shell workshop. In the foreground, the bamboo raft with a green leaf sail is pulled up at the edge of the pool; a round pastel mint tree frog in a yellow explorer hat waves goodbye from the raft; a chubby brown bear with a cream muzzle, holding the honey-pot notebook, steps onto the sand with wide amazed eyes looking at the glowing water; a white bunny with long upright ears holds a small lantern up; a round pastel pink jellyfish with a pearl hair clip floats in the air beside them, waving a ribbon tentacle hello."),
 ('ev21 · 동굴 벽화', 'ref_G → walk_starfish(총총 걷기 시트) → ev11(초대장 장면)',
  "The second reference image is the character sheet of the starfish: draw it exactly like that. The third reference image shows the pink-shell-sealed invitation letter: draw the same letter in the bear's paw. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "deep inside the sea cave, in front of a big smooth rounded cave wall lit warmly by glowing star lanterns. On the wall is a simple old mural painted in soft faded pastel lines like a child's picture: a big round rock island carrying a pile of pink seashells, traveling across waves in a long dotted line past tiny simple villages: a hill with a little train station, a river with a boat, an autumn forest, a snowy hill, a sunny beach, a white harbor and a palm tree island. " + ROCK + " Next to the mural there are a few lines of small decorative squiggles in the same faded pink, like handwriting but not readable, with no real letters. Pink seashells are set into the wall around the mural. In the foreground, a round pastel apricot starfish with a lavender bow holds up a glowing star lantern toward the wall; a chubby brown bear with a cream muzzle holds the cream invitation letter sealed with a pink shell up next to the squiggles, comparing them with wide surprised eyes, the honey-pot notebook tucked under his arm; a white bunny with long upright ears points at the mural with sparkling eyes."),
 ('ev22 · 잠수정 출발', 'ref_G → walk_dolphin(고글 걷기 시트) → sub_base',
  "The second reference image is the character sheet of the dolphin: draw it exactly like that. The third reference image is the submarine station sheet: draw the station hut exactly like its finished version in the bottom left panel (pastel sky blue walls, coral trim, teal roof, wave emblem) and the glossy pink shell-shaped submarine with the gold periscope. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "a bright glowing aqua pool inside the sea cave, now full of softly glowing mint moss on the walls, with the finished station hut on a short stone dock. The round pink shell-shaped submarine floats at the dock with its round hatch open. A round pastel sky blue dolphin with pilot goggles and a yellow scarf stands on the dock pointing one flipper ahead; a chubby brown bear with a cream muzzle climbs into the hatch holding the honey-pot notebook; a white bunny with long upright ears waves from the hatch, cheering. Ahead of the submarine, an underwater tunnel opening at the far side of the pool glows warm sunset orange and pink, with a few soft wisps of steam rising from the water near it."),
]

for t, refs, rl, sc in ev:
    P(f"\n### {t}\n레퍼런스 순서: {refs}\n```")
    P(f"{ILL}\n{rl}\nScene: {sc}\n{END}\n```")

txt = "\n".join(out)
open('/home/claude/work/ch8/ch8_prompts.md', 'w').write(txt)
print(len(txt), "chars", txt.count('```') // 2, "blocks")

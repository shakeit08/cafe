STYLE = ("Cute cozy kawaii mobile game art in the exact style of the reference image: thick dark brown outlines (#5b3a32), "
         "soft pastel colors, flat cel shading with one soft shade per color and small soft highlights, clean simple rounded shapes, no texture, no grain.")
BG = ("Background, identical in all four panels: a bright, cozy pastel Korean hot spring garden village at sunset (warm and soft, not dark). A gentle peach, apricot and lavender sunset sky with a few round puffy pink clouds, "
      "a calm sea far behind softly reflecting the sunset, a low Korean stone wall with a few soft grey giwa tiled roofs of small hanok houses peeking over it, "
      "and in front of the wall a lovely Korean garden on both sides of the building: flower beds of pink camellias, round lavender and blue hydrangea bushes and pink and white cosmos, a small round pine tree, "
      "and a small round stone-ringed hot spring pool with clear pale aqua water and a few soft wisps of white steam at the left and right edges (no lotus, no flowers or leaves in the water). "
      "A pale warm stone path with a row of pale peach rounded paving stones runs horizontally across the bottom of every panel.")

NOTXT = "No text, no letters, no numbers, no logos, no watermark, no frame or border."
TRANS = "Transparent background (PNG with a real alpha channel), no background color, no white box behind the objects."

shops = [
 dict(no=1, k='footbath', ratio='about 5 to 2 (two and a half times as wide as tall)', mount='two short rope loops on top only', name='느긋 족욕 찻집', who='카피바라 느긋',
  extra=" This is an open pavilion with no walls: the wide open space between the two front posts, above the low wooden railing and under the roof beam, is the window. There is no door and no other window. The back of the pavilion is closed by a solid plain wooden back wall, so the inside under the roof looks dark and the background is never seen through the pavilion.",
  bld="a small open Korean hanok pavilion (jeongja), a wide grey giwa tiled roof with gently curved-up corners resting on four round wooden posts, a low wooden railing between the front posts with a short wooden step in the middle, and a round stone foot bath set in the wooden floor inside",
  ruin="grey weathered cracked posts, a sagging roof with missing and broken tiles, a broken railing, a dry cracked empty foot bath with dead leaves inside, a fallen broken tea tray on the step",
  plain="clean pale cream wooden posts and railing, a neat plain roof, the open space under the roof empty and dark",
  paint="warm honey brown posts and railing with peach trim, a soft blue-grey giwa tiled roof with a simple pastel dancheong-style pattern painted on the front roof beam under the eaves (keep the dancheong very simple and bold so it stays clear when shown small: only a few large clean shapes such as one row of big rounded petal or cloud shapes and two or three wide color bands in mint, coral and cream, no tiny lines, no fine details, no busy patterns), with a small yuzu fruit motif painted flat into the middle of the dancheong pattern as part of it (no separate round plaque or badge, nothing sticking out from the beam), the open space under the roof still empty and dark",
  win1="a simple round stone foot bath with plain warm water and one wisp of steam",
  win2="the same foot bath with steaming water and a few floating yuzu fruits, two flat Korean floor cushions, a low wooden tray with a teapot and two cups of yuzu tea and jujube tea, and a row of small red-and-blue Korean silk lanterns (cheongsachorong) at the top",
  sign_pos="hanging from the roof eaves at the top center, above the dancheong beam",
  sign1="a plain long wooden board with the Korean word \"족욕\" in dark brown",
  sign2="the same long board painted peach with a cream border, the same Korean word, and a tiny round yuzu on the right end",
  g=[("a tea bench","a plain small wooden bench","the same bench painted honey brown with a flat peach Korean floor cushion and a small teacup on it"),
     ("a yuzu crate","one plain small wooden crate","the same crate full of round yellow yuzu fruits with green leaves"),
     ("a silk lantern post","a plain short wooden post with an empty hook","the same post with a red-and-blue Korean silk lantern (cheongsachorong) glowing softly")]),
 dict(no=2, k='egg', ratio='about 2 to 1 (twice as wide as tall)', mount='no hanging tabs, no hooks, no rings, no chains, no bracket: a flat plate mounted directly on the wall', name='뚜루 구운 달걀 가게', who='두루미 뚜루',
  extra=" This is a takeout hut with no door: the only opening is one wide serving hatch in the front wall (this is the window), with a wooden flap propped open above it like an awning.",
  bld="a small round Korean yellow clay (hwangto) charcoal kiln hut built against a big rounded rock, with a low rounded clay dome roof, a stubby clay chimney puffing steam, and one wide rectangular serving hatch in the middle of the front wall with a hinged wooden flap propped open above it and a small flat counter shelf under it",
  ruin="grey cracked clay walls, a crumbling dome roof, a cold broken chimney, the hatch flap hanging broken from one hinge, a cracked empty hatch, broken eggshells and an overturned basket at the wall",
  plain="clean pale cream clay walls, a neat plain dome roof, a whole plain chimney, a plain wooden flap, the hatch empty and dark",
  paint="soft warm pastel ochre yellow clay walls with cream trim, a warm terracotta dome roof with a little puff of white steam from the chimney, a red-and-white wooden flap, a small egg emblem on the wall at the right of the hatch, the hatch still empty and dark",
  win1="a simple counter with one plain bowl of three brown baked eggs",
  win2="the same counter with woven baskets full of brown baked eggs from the stone oven, a little dish of salt, small cups of sweet rice drink (sikhye) with floating rice grains and a row of tiny hanging dried pepper and garlic strings at the top",
  sign_pos="mounted flat on the wall at the top center, above the hatch flap",
  sign1="a plain long cream board with the Korean word \"달걀\" in dark brown",
  sign2="the same long board painted soft red-orange with cream letters, a tiny egg on the left and a tiny wisp of steam on the right",
  g=[("an egg basket","a plain empty woven basket on the ground","the same basket full of brown baked eggs with soft steam rising and a red ribbon"),
     ("a stone oven","a small plain round pile of grey stones","the same pile of smooth hot stones with brown eggs nestled in it and soft steam rising"),
     ("a sikhye jar","a plain small brown onggi jar with a lid","the same onggi jar with the lid off showing sweet rice drink, a wooden ladle and a small cloth")]),
 dict(no=3, k='milk', ratio='about 3 to 2 (a little wider than tall)', mount='two short rope loops on top only', name='보송 목욕 우유 가게', who='친칠라 보송',
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view.",
  bld="a small square shop with a flat roof edged by a short row of rounded tiles, a glass sliding door with a wooden frame in the exact center, and two identical rectangular windows, one on the left and one on the right of the door",
  ruin="faded grey cracked walls, a broken tile edge with missing tiles, two cracked empty windows, a cracked glass sliding door, a broken empty milk crate and broken bottles at the door",
  plain="clean pale cream walls, a neat plain tile edge, a plain glass sliding door, both windows empty and dark",
  paint="soft pastel sky blue walls with white trim, a soft white tile edge, a sky blue framed glass sliding door, a small milk bottle emblem above the door, both windows still empty and dark",
  win1="a simple glass fridge shelf with two plain glass bottles of milk",
  win2="the same glass fridge shelf full of small round chubby bottles of yellow banana milk and pink strawberry milk and glass bottles of white milk, a small tray of round cups and a row of tiny bunting flags at the top",
  sign_pos="hanging under the tile edge at the top center, above the door and the milk bottle emblem",
  sign1="a plain wooden board shaped like a small milk bottle with the Korean word \"우유\" in dark brown",
  sign2="the same bottle-shaped board painted white with a sky blue cap, the same Korean word, and a tiny pink strawberry on the side",
  g=[("a milk crate","one plain small plastic crate","the same crate painted sky blue full of small round yellow banana milk and pink strawberry milk bottles"),
     ("a round stool","a plain small round wooden stool","the same stool painted sky blue with a fluffy grey cushion"),
     ("a cold box","a plain small wooden ice box with a closed lid","the same ice box painted white and blue with an open lid showing bottles in ice")]),
 dict(no=4, k='towel', ratio='about 6 to 5 (almost square, only a little wider than tall)', mount='a single short rope loop on top only', name='메메 수건 빨래방', who='염소 메메',
  extra=" This is a narrow two-story building: the door is on the ground floor and the only window is on the second floor, right above the door.",
  bld="a narrow tall two-story wooden laundry house with a small pointed roof, a small door on the ground floor, one rectangular window on the second floor right above the door with a tiny balcony rail under it, and two thin poles on the roof holding a clothesline",
  ruin="grey weathered cracked wooden walls, a sagging roof with holes, a broken balcony rail, a cracked empty window, a snapped clothesline on the roof, a broken washtub at the door",
  plain="clean pale cream wooden walls, a neat plain roof, a plain balcony rail, an empty clothesline on the roof, the window empty and dark",
  paint="soft pastel mint walls with white trim, a warm lavender roof, a white balcony rail, a clothesline on the roof hung with fluffy pastel towels in pink, yellow and white, a small towel emblem above the door, the window still empty and dark",
  win1="a simple shelf with one stack of plain white folded towels",
  win2="the same shelf full of fluffy folded towels in pink, mint, yellow and lavender tied with ribbons, a few towels rolled into cute round sheep-head shapes, a small basket of soaps and a row of tiny hanging socks at the top",
  sign_pos="hanging from a short bracket beside the door at the left",
  sign1="a plain round wooden board with the Korean word \"수건\" in dark brown",
  sign2="the same round board painted lavender with a white border, the same Korean word, and a tiny folded towel on top",
  g=[("a washtub","a plain round wooden washtub","the same tub with soap bubbles and a mint towel hanging over the rim"),
     ("a laundry basket","a plain empty woven basket","the same basket piled with fluffy pastel towels and a little bow"),
     ("a drying rack","a plain small wooden drying rack","the same rack painted white with two pastel towels and a striped bath robe hanging on it")]),
 dict(no=5, k='yuzu', ratio='about 3 to 2 (a little wider than tall)', mount='two short rope loops on top only', name='만두 유자 귤 가게', who='판다 만두',
  bld="a small round shop shaped like a giant round yuzu fruit, with two big green leaves on top as the roof and a short stem, a rectangular window on the left and a small round-topped door on the right, and a small wooden eave over the window",
  ruin="a faded grey wrinkled fruit shell with cracks, two wilted brown leaves on top, a broken eave, a cracked empty window, a squashed empty fruit box at the door",
  plain="a clean pale cream round fruit shell, two neat plain leaves on top, a plain eave, the window empty and dark",
  paint="a bright soft yellow round fruit shell with tiny pale dots like citrus skin, two glossy green leaves on top, a mint green eave, a small orange emblem above the door, the window still empty and dark",
  win1="a simple shelf with one plain bowl of three yellow yuzu fruits",
  win2="the same shelf full of yellow yuzu and orange tangerines in baskets, a jar of yuzu tea, a small stack of steamed buns in a bamboo steamer and a row of small red-and-blue Korean silk lanterns at the top",
  sign_pos="hanging under the eave at the top center, above the window",
  sign1="a plain long wooden board with the Korean word \"유자\" in dark brown",
  sign2="the same long board painted soft yellow with a green border, the same Korean word, and a tiny green leaf on the right end",
  g=[("a fruit box stack","two plain small wooden boxes stacked","the same boxes full of yuzu and tangerines with green leaves"),
     ("a tea jar","one plain big glass jar with a lid","the same jar full of golden yuzu tea with a cloth lid tied with a red string"),
     ("a bamboo steamer","a plain closed round bamboo steamer on a stand","the same steamer open with round white buns and soft steam rising")]),
 dict(no=6, k='bathhouse', ratio='about 2 to 1 (twice as wide as tall)', mount='two short rope loops on top only', name='노을 목욕탕', who='원앙 노을',
  extra=" This building has TWO windows, one on each side of the entrance, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view.",
  bld="a big wide old-fashioned Korean neighborhood public bathhouse (mogyoktang), wider than the other shops, with a flat roof edged by a row of grey giwa tiles, a tall round red brick chimney at the back right with a big hot spring symbol (a round bowl with three wavy steam lines) painted on it, a wide glass sliding door entrance in the exact center, and two identical wide rectangular windows, one on the left and one on the right of the entrance",
  ruin="faded grey cracked walls, a sagging broken roof with missing tiles, a cold cracked brick chimney with a faded symbol, two cracked empty windows, a cracked glass sliding door, broken plastic basins at the entrance",
  plain="clean pale cream walls, a neat plain roof, a whole plain brick chimney, a plain glass sliding door, both windows empty and dark",
  paint="soft pastel coral pink walls with a band of sky blue square tiles, cream trim, a soft dusty blue giwa tile edge, a fluffy puff of white steam from the brick chimney with a bright peach hot spring symbol, a sky blue framed glass sliding door, a small round sun emblem above the entrance, both windows still empty and dark",
  win1="a simple sky blue tiled wall with two plain round plastic basins on a shelf",
  win2="the same tiled wall with a big steaming bath and a tile mural of a sunset over the sea behind it, stacked pastel plastic basins and water dippers, folded towels, a small green scrub mitt and a little potted plant at the top",
  sign_pos="hanging under the roof edge at the top center, above the glass door and the sun emblem",
  sign1="a plain long wooden board with the Korean word \"목욕탕\" in dark brown",
  sign2="the same long board painted dusty blue with cream letters, a tiny sun on the left and a tiny wisp of steam on the right",
  g=[("a basin stack","a small stack of plain round plastic basins","the same stack in pastel colors with a water dipper, a folded towel and a rubber duck on top"),
     ("a shoe locker","a plain small wooden shoe locker with empty cubbies","the same locker painted cream with small wooden key tags and pairs of pastel bath slippers"),
     ("a sunset bench","a plain small wooden bench","the same bench painted dusty blue with a peach cushion and a small fan")]),
]

OWL = "built like the round owl in the second reference image (round body, no separate neck, face toward the viewer in three-quarter view)"
LEGWALK = ("a walk cycle seen from the side, walking to the right. The two {legs} must be two different shades so they are easy to tell apart: the NEAR {leg} (closest to the viewer) is the normal bright {c}, the FAR {leg} is clearly darker {c} and partly hidden behind the body. "
           "Frame (1): the bright near {leg} is stepping FORWARD (on the right, toward the walking direction) and the dark far {leg} is BEHIND (on the left). "
           "Frame (2): both {legs} together under the body, mid-step. "
           "Frame (3): the exact opposite of frame (1): the dark far {leg} is stepping FORWARD (on the right) and the bright near {leg} is BEHIND (on the left). "
           "Frames (1) and (3) must clearly look different, like left-right-left steps, never the same pose twice. The {arm} swing opposite to the {legs}")
NOSP = "Very cute, round and soft, with rosy cheeks, in gentle pastel colors. Keep the eyes exactly as described above (not big round sparkly anime eyes), but the whole face must still look sweet, friendly and adorable."
PASTEL = "Very cute, round and soft, with big sparkly eyes and rosy cheeks, in gentle pastel colors."
HOPWALK = ("a hop cycle seen from the side, moving to the right, with no legs: "
           "frame (1) squashed down low on the ground, getting ready to hop, {part} pulled close; "
           "frame (2) springing up in the air a little to the right, the body stretched taller, {part} trailing down behind; "
           "frame (3) landing further to the right, the body slightly squashed, {part} swinging forward. "
           "All three frames must clearly look different, never the same pose twice")
walkers = [
 dict(n='느긋', k='capybara', d="a chubby capybara standing upright on two short stubby legs, with a tall rounded barrel-shaped body like a bean. Soft pastel warm caramel brown fur with a big pale cream oval belly. A large boxy head with a long, flat-topped, blunt square muzzle sticking forward, and a big darker brown patch covering the muzzle, with a small Y-shaped nose line and a tiny calm smile at the bottom of the muzzle. One small eye placed high on the side of the head, drawn as a half-closed eye with a heavy relaxed eyelid, giving a calm, deadpan, totally unbothered look. Two small round ears set far back on the head, a soft pink blush oval on the cheek, short thin arms drawn with simple lines ending in small round darker brown paws, and one small round yellow yuzu fruit with a green leaf balanced on top of its head. Simple animal anatomy, no human hands.",
      pastel="Very cute, round and soft, with rosy cheeks, in gentle pastel colors. The charm comes from the sleepy, relaxed, deadpan half-closed eye, not from sparkly eyes.",
      walk=LEGWALK.format(c='caramel brown', arm='arms', leg='leg', legs='legs') + ". It walks slowly and calmly",
      wave="holding up a small teacup in one paw and waving the other", think="resting one paw on its round belly, eyes half closed in a cozy daydream"),
 dict(n='뚜루', k='crane', d="a round chubby little red-crowned crane standing upright on two thin legs, a soft fluffy white body like a round mochi, a short curved neck, a small round red cap patch on the top of the head, soft black-tipped tail feathers like a little skirt, a short pointed yellow-grey beak, gentle narrow almond-shaped dark eyes with one small white highlight and one tiny upturned eyelash at the outer corner of each eye (a neat, graceful look), rosy cheeks, two soft white wings that act as hands, and a small red-and-white striped neckerchief.",
      pastel=NOSP,
      walk=LEGWALK.format(c='grey', arm='wings', leg='leg', legs='legs') + ". It walks with neat little graceful steps",
      wave="holding up a small woven basket of brown baked eggs in one wing and waving the other", think="tapping one wing tip on its beak, looking curious"),
 dict(n='보송', k='chinchilla', d="a round chubby little chinchilla standing upright on two short legs, very fluffy soft pastel silver grey fur like a round cotton ball, a pale cream belly, two big round soft ears with pink insides, very big round glossy black eyes with one big white highlight each (a sweet, slightly shy look), rosy cheeks, a tiny pink nose with short whiskers, a fluffy curled tail, short arms with tiny round paws, and a little sky blue apron. Simple animal anatomy, no human hands.",
      walk=LEGWALK.format(c='grey', arm='arms', leg='leg', legs='legs') + ". It walks with small bouncy fluffy steps",
      wave="holding up a small glass bottle of strawberry milk and waving the other paw", think="hugging its fluffy tail with both paws, thinking"),
 dict(n='메메', k='goat', d="a round chubby little goat standing upright on two short legs with tiny round hooves, soft pastel cream white wool, two small curved pale tan horns, floppy ears, a small tuft of beard on the chin, goat eyes with soft cream irises and a short horizontal rounded pupil like a real goat under small arched playful eyebrows, drawn soft and simple so they look funny and cute, never creepy (a mischievous look), rosy cheeks, short arms with round hoof hands, and a small mint towel draped around the neck. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='cream', arm='arms', leg='leg', legs='legs') + ". It walks with cheerful bouncy steps",
      wave="holding up a fluffy folded towel in one hand and waving the other", think="stroking its little beard with one hand, thinking"),
 dict(n='만두', k='panda', d="a very round, plump, fluffy little giant panda standing upright on two short legs, like a soft round rice cake: a big round head with chubby full cheeks, soft creamy white fur, small round black ears, black round eye patches, black arms and black legs, small round dark dot eyes with one tiny white highlight set inside the black eye patches (a sweet, dreamy, slightly clumsy look), rosy cheeks, a small black nose and a tiny smile, short arms with round paws, a small white folded towel on top of its head, and a small Korean norigae ornament worn like a necklace: it hangs from a thin pastel pink cord around its neck and rests on the upper chest, with a little pastel jade butterfly charm at the top, a small simple Korean knot under it, and a short soft silk tassel in pastel pink and mint below. Soft pastel colors only, not a red Chinese knot. No other clothes. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='black', arm='arms', leg='leg', legs='legs').replace("the NEAR leg (closest to the viewer) is the normal bright black, the FAR leg is clearly darker black and partly hidden behind the body", "the NEAR leg (closest to the viewer) is solid black, the FAR leg is a clearly lighter medium grey and partly hidden behind the body").replace("bright near leg", "black near leg").replace("dark far leg", "grey far leg") + ". It walks with a happy, slightly clumsy waddle",
      wave="holding up a round yellow yuzu in one paw and waving the other", think="holding a small round steamed bun to its mouth with both paws, thinking"),
 dict(n='노을', k='mandarinduck', d="a round chubby little mandarin duck standing upright on two short orange legs with webbed feet, a soft round body in gentle pastel colors: a cream face with a soft white stripe that sweeps back from each eye and curls upward at the end like a little eyebrow, a peach orange fluffy cheek ruff, a soft lavender chest, two small upright peach orange sail-shaped feathers on the back, a short rounded pink-red beak, round dark eyes with one white highlight each sitting at the front of the white stripe (a proud, sassy look), rosy cheeks, two soft wings that act as hands, and a tiny peach scarf.",
      pastel=NOSP,
      walk=LEGWALK.format(c='orange', arm='wings', leg='leg', legs='legs') + ". It waddles proudly",
      wave="holding up a small pastel plastic basin in one wing and waving the other", think="tapping one wing tip on its beak, looking at the sunset dreamily"),
]

OWLREF = {'뚜루', '노을'}

out = []
P = out.append
P("# 9장 노을 온천 — 그림 프롬프트\n")
P("레퍼런스는 5장 때 쓴 ref_A~H 그대로입니다(ch5/refs). 프롬프트마다 넣을 레퍼런스를 적어 두었습니다.\n")
P("크기: 지도 풍경 띠·바닥 타일을 빼고 모두 1536×1024 (가로 3:2). 메뉴 Lv.14는 이번 장에서 열지 않아서 없습니다.\n")
P("가게 바탕 시트·이벤트 일러스트·풍경 띠·바닥 타일은 배경이 있는 그림이고, 나머지(창문·간판·바닥 소품·이웃·얼굴·거리 소품·지도 장식)는 모두 투명 배경으로 요청합니다.\n")
P("\n## 1. 가게 바탕 시트 (시트 6장, 레퍼런스: ref_A)\n")
import re as _re
for s in shops:
    s['word'] = _re.search(r'"([^"]+)"', s['sign1']).group(1)
    s['sign2'] = _re.sub(r'(the same|with) Korean word|the same Korean word', 'the Korean word "' + s['word'] + '"', s['sign2'])
    s['sign2'] = s['sign2'].replace('the same Korean word', 'the Korean word "' + s['word'] + '"')
for s in shops:
    P(f"\n### 1-{s['no']}. {s['name']}\n```")
    P(f"{STYLE}\nA 2x2 grid sheet of four equal panels. All four panels show the exact same building, {s['bld']}, "
      "from the exact same straight front view, at the exact same position and size, with the same camera, centered and filling about 60% of the panel width, "
      "standing on the stone path. Only the building changes between panels.\n"
      f"Panel 1 (top left): abandoned and ruined: {s['ruin']}.\n"
      f"Panel 2 (top right): repaired: {s['plain']}. No sign, no decorations, no props.\n"
      f"Panel 3 (bottom left): finished: {s['paint']}. No sign, no decorations, no props.\n"
      f"Panel 4 (bottom right): the same as panel 3, plus {'both windows' if 'TWO windows' in s.get('extra', '') else 'the window'} filled with its decorated version ({s['win2'].replace('the same ','a ',1)}), and a sign {s['sign_pos']}: {s['sign2'].replace('the same ','a ',1)}.\n"
      f"IMPORTANT: the window opening is a plain straight rectangle, {s['ratio']}, with a simple frame and a flat sill, and it has the exact same shape, size and position in every panel.{s.get('extra', '')}\n{BG}\n"
      f"No characters, no animals, no extra objects in front of the building. The sign in panel 4 shows exactly the Korean word \"{s['word']}\" written clearly in dark brown, spelled exactly like that, with no other letters, words or numbers. Do not leave the sign blank. No watermark, no frame lines between panels other than the clean split of the grid.\n```")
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
      f"Front view, no shadows on the ground, no background scenery. {TRANS} Both signs show exactly the Korean word \"{s['word']}\" written clearly, spelled exactly like that, with no other letters, words or numbers. Do not leave the signs blank. No watermark, no frame or border.\n```")
P("\n## 3. 바닥 소품 시트 (시트 6장, 레퍼런스: 그 가게의 바탕 시트 + ref_B)\n")
for s in shops:
    a, b, c = s['g']
    P(f"\n### 3-{s['no']}. {s['name']}\n```")
    P(f"{STYLE}\nThree small ground props for the front of this shop, matching its colors in the attached base sheet. Draw six separate objects, "
      "in a grid of 3 columns and 2 rows with clear space between them, each object complete and not cut off, all seen from the same slight front view and at a consistent scale.\n"
      f"Top row, level 1 (plain): 1) {a[1]}; 2) {b[1]}; 3) {c[1]}.\n"
      f"Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: 1) {a[2]}; 2) {b[2]}; 3) {c[2]}.\n"
      f"Each object sits on a tiny patch of pale warm stone path. No characters. {TRANS} " + NOTXT + "\n```")
P("\n## 4. 이웃 걷기 시트 (시트 6장, 레퍼런스: ref_C — 화풍과 칸 배치만 참고, 몸 구조는 프롬프트대로)\n")
for w in walkers:
    P(f"\n### 4. {w['n']} ({w['k']})\n```")
    if 'raw' in w:
        P(f"{STYLE}\n{w['raw']}\n{TRANS} No shadows, no props other than the star lantern, no background objects. " + NOTXT + "\n```"); continue
    P(f"{STYLE}\nA character sprite sheet of one cute kawaii character: {w['d']} {w.get('pastel', PASTEL)} "
      "Use the first reference image only for the art style, line weight and the grid layout, not for the body shape. "
      f"Six poses of the same character in a grid of 3 columns and 2 rows, {w.get('face','all facing right')}, all at the same size and on the same baseline, with clear space between them, none cut off:\n"
      f"Top row, {w['walk']}.\n"
      f"Bottom row: standing still with a gentle smile; {w['wave']}, with closed happy eyes and three small yellow sparkle marks; {w['think']}.\n"
      + ("This is a bird: show every expression only with the beak (closed, or slightly open when happy or surprised). Never draw a separate mouth under the beak or on the face.\n" if w['n'] in OWLREF else "") +
      f"{TRANS} No shadows, no props, no background objects. " + NOTXT + "\n```")
P("\n## 5. 이웃 얼굴 시트 (시트 2장, 레퍼런스: ref_D + 걷기 시트 6장)\n")
P("\n### 5-1. 웃는 얼굴 (눈 감고 웃음)\n```")
P(f"{STYLE}\nSix round face icons of the six animal characters in the attached character sheets, drawn exactly like those sheets (same face, colors, ears, horns, head decorations), in a grid of 3 columns and 2 rows with clear space between them, in this order: "
  "top row: 1) the capybara with the yuzu on its head, 2) the red-crowned crane, 3) the chinchilla; bottom row: 4) the goat, 5) the panda with the towel on its head, 6) the mandarin duck. "
  "Each is only the head, front view, closed happy eyes, a small open smiling mouth and rosy cheeks. The two birds (crane and mandarin duck) show the smile only with the beak, with no separate mouth.\n"
  f"{TRANS} " + NOTXT + "\n```")
P("\n### 5-2. 눈 뜬 얼굴 (5-1을 뽑은 뒤, 5-1 그림도 레퍼런스로 넣기)\n```")
P(f"{STYLE}\nThe exact same six face icons as the attached face sheet, in the same order and the same grid, with the same heads, colors and decorations, only with the eyes open, each character with exactly the same eye shape as in its own walk sheet: 1) the capybara's half-closed deadpan eye, 2) the crane's narrow almond eyes with a tiny upturned eyelash, 3) the chinchilla's very big round glossy black eyes, 4) the goat's cream eyes with a short horizontal pupil under playful arched eyebrows, 5) the panda's small dot eyes inside its black eye patches, 6) the mandarin duck's round eyes at the front of its upward-curling white stripes. A calm gentle smile, rosy cheeks, still very cute and friendly. "
  "The two birds keep only the beak, with no separate mouth.\n"
  f"{TRANS} " + NOTXT + "\n```")
street = [
 ('minibath', '작은 노천탕', 'a small round dip ringed with plain stones, with no water', 'the same stone ring filled with steaming warm water and one floating yuzu'),
 ('jangdok', '장독대', 'two plain small brown onggi jars on a low stone base', 'the same jars glossy brown with lids, a small pine twig and a tiny red pepper string'),
 ('stonewall', '돌담', 'a short plain piece of low stone wall', 'the same stone wall with soft green ivy and a few small pink flowers on top'),
 ('waterjar', '옹기 물항아리', 'a plain big brown onggi water jar', 'the same jar full of water with a gourd dipper floating on top and a lotus leaf'),
 ('towelrack', '수건 걸이', 'a plain small wooden rack with one bar', 'the same rack painted white with three fluffy pastel towels hanging on it'),
 ('engawa', '평상 툇마루', 'a plain low wooden platform bench', 'the same platform with two floor cushions and a small tray of tea'),
 ('silklanterns', '청사초롱 줄', 'two plain short wooden posts with an empty string between them', 'the same posts with a string of small red-and-blue Korean silk lanterns (cheongsachorong) glowing softly'),
 ('yuzubasket', '유자 바구니', 'a plain empty woven basket', 'the same basket full of round yellow yuzu with green leaves'),
 ('steamrock', '김 나는 바위', 'a plain round grey rock', 'the same rock with soft white steam curling out of a small crack and a tiny flower beside it'),
 ('basin', '대야와 바가지', 'one plain round plastic basin', 'the same basin in pastel pink with a gourd water dipper and a small green scrub mitt'),
 ('sotdae', '솟대', 'a plain tall thin wooden pole', 'the same pole topped with a small carved wooden bird, painted in soft pastel colors'),
 ('signpost', '온천 이정표', 'a plain wooden arrow sign post with no words', 'the same sign post painted peach and dusty blue with a tiny steam swirl charm, no words'),
 ('pinebonsai', '소나무 분재', 'a small plain pot with a plain bare little tree', 'the same pot painted cream with a little curvy pine tree with soft green needles'),
 ('milkcrate', '우유병 상자', 'one plain small plastic crate', 'the same crate full of small round yellow banana milk and pink strawberry milk bottles'),
 ('gomusin', '고무신 신발장', 'a plain small wooden shoe shelf with empty cubbies', 'the same shelf with pairs of small white Korean rubber shoes (gomusin) and pastel ones in the cubbies'),
 ('pebblepath', '조약돌 길', 'three plain flat stepping stones in a short row', 'the same stepping stones with smooth pastel pebbles and tiny moss between them'),
 ('waterwheel', '물레방아', 'a small plain wooden water wheel on a stand, dry', 'the same water wheel turning with a little wooden trough pouring water into a small stone basin'),
 ('towelstack', '수건 탑', 'a small stack of plain white folded towels', 'the same stack of fluffy pastel towels tied with a ribbon and a tiny rubber duck on top'),
 ('sunbench', '노을 벤치', 'a plain small wooden bench', 'the same bench painted dusty blue with a peach cushion and a small round fan'),
 ('eggbasket', '맥반석 달걀 바구니', 'a plain empty woven basket on a short stand', 'the same basket full of brown baked eggs with soft steam rising and a red ribbon'),
 ('steppingstones', '징검다리', 'four plain flat stones in a short row over a little strip of water', 'the same stepping stones with clear sparkling water, tiny moss and a small flower beside them'),
 ('stonetower', '돌탑', 'a small pile of plain round stones', 'the same stones stacked neatly into a little tower with a tiny moss tuft and a flower on top'),
 ('flowerpot', '꽃 화분', 'a small plain clay pot with green leaves', 'the same pot painted peach with soft pink and white camellia flowers'),
 ('spaflag', '온천 깃발', 'a plain short wooden pole with an empty flag', 'the same pole with a peach flag showing a simple hot spring symbol (a round bowl with three wavy steam lines), no letters'),
]

P("\n## 6. 거리 소품 시트 (시트 6장, 레퍼런스: ref_E)\n")
for i in range(6):
    part = street[i*4:(i+1)*4]
    P(f"\n### 6-{i+1}. " + ", ".join(x[1] for x in part) + "\n```")
    P(f"{STYLE}\nSmall street props for a bright pastel seaside hot spring village. Draw eight separate objects, in a grid of 4 columns and 2 rows with clear space between them, "
      "each complete and not cut off, all seen from the same slight front view at a consistent scale, each sitting on a tiny patch of pale warm stone path.\n"
      "Top row, level 1 (plain): " + "; ".join(f"{j+1}) {x[2]}" for j, x in enumerate(part)) + ".\n"
      "Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: " + "; ".join(f"{j+1}) {x[3]}" for j, x in enumerate(part)) + ".\n"
      f"No characters. {TRANS} " + NOTXT + "\n```")
P("\n## 7. 마을 지도 소품 (시트 3장, 레퍼런스: ref_F)\n")
SEC7 = [
 ("7-1. 지도 장식 16개",
  "Sixteen small decoration sprites for a bright pastel seaside hot spring village map, in a grid of 4 columns and 4 rows with clear space between them, each complete and not cut off, all at a consistent small scale, seen from a slight front view, each sitting on a tiny patch of pale warm stone:\n"
  "1) a round tree with soft red and orange autumn leaves, 2) a small round pine tree, 3) a clump of soft pampas grass, 4) a camellia bush with pink flowers, 5) a tiny hanok house with a grey giwa tiled roof, 6) a tiny bathhouse with a brick chimney and a puff of steam, 7) a short low stone wall piece, 8) a few flat stepping stones, "
  "9) a small steaming hot spring pool ringed with stones, 10) a pile of round yuzu, 11) a pair of brown onggi jars, 12) a plastic basin with a gourd dipper, 13) a sotdae pole with a small wooden bird, 14) a small mossy rock pair, 15) a steaming rock with soft white steam, 16) a little stack of round stones."),
 ("7-2. 지도 위쪽 풍경 띠",
  "A wide horizontal scenery strip for the top edge of a bright pastel seaside hot spring village map, very wide panoramic format about 3:1. A gentle peach, apricot and lavender sunset sky with round puffy pink clouds and a big soft setting sun low over a calm sea, "
  "the sea glittering with the sunset; far away on the horizon a tiny pale lighthouse on a small island with a few tiny stars just appearing above it; on both sides smooth rounded pale rocky hills with pine trees and autumn trees, soft wisps of white steam rising from small hot spring pools, a few tiny hanok houses with grey giwa tiled roofs and one tiny brick bathhouse chimney with a hot spring symbol. "
  "Along the bottom edge a row of rounded rocks, low stone walls and onggi jars, the bottom edge fading into plain pale warm stone so it can blend into a stone ground. Simple and flat, bright and cheerful, warm, not dark."),
 ("7-3. 온천 돌길 바닥 타일",
  "A seamless tileable square ground texture of a pale warm stone path in a hot spring village, 1:1, viewed from straight above. Very subtle and flat: soft pale peach-beige ground with a few very faint small flat round pale stones and tiny faint pebble dots, "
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
 ('ev23 · 노을 온천 도착', 'ref_G → walk_dolphin(고글 걷기 시트) → walk_capybara(느긋 걷기 시트) → footbath_base → egg_base',
  "The second and third reference images are the character sheets of the dolphin and the capybara: draw them exactly like that. The fourth and fifth reference images are shop sheets: draw those two shops exactly like their abandoned version in the top left panel (faded, cracked, empty), small in the background. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "a small rocky seaside cove at sunset, with a soft peach, apricot and lavender sky and a calm sea glowing with the setting sun. The hot spring pools along the shore are only lukewarm, with just a few thin wisps of steam, and behind the characters on a stone path stand the two abandoned shops from the shop sheets, a faded open hanok pavilion and a faded clay kiln hut. In the foreground, the round pink shell-shaped submarine with a gold periscope has surfaced at the edge of the water with its round hatch open; a round pastel sky blue dolphin with pilot goggles and a yellow scarf waves from the hatch; a chubby brown bear with a cream muzzle, holding the honey-pot notebook, steps onto the warm stones with wide amazed eyes looking at the sunset; a white bunny with long upright ears dips one paw into a pool, surprised it is only a little warm; a round caramel brown capybara with a yuzu on its head sits in a pool up to its chest, waving hello sleepily."),
 ('ev24 · 노을 속 바위섬', 'ref_G → walk_panda(만두 걷기 시트) → yuzu_base',
  "The second reference image is the character sheet of the panda: draw it exactly like that. The third reference image is the yuzu shop sheet: draw the shop exactly like its finished version in the bottom left panel (round yellow yuzu-shaped shop with two green leaves on top), small at one side. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "a high rocky lookout above the sea at sunset, the big soft sun half sunk into the sea, the sky glowing peach, apricot and lavender with round pink clouds. Far out on the glittering sea, a big round rock island is drifting slowly away toward the horizon, leaving a long soft trail of gentle round ripples behind it. " + ROCK + " On the far horizon, very small, a tiny pale lighthouse on a little island, with the first few tiny stars appearing above it. In the foreground, the finished yuzu shop stands at one side; a chubby brown bear with a cream muzzle leans over a low stone railing, pointing at the rock island with wide eyes, the honey-pot notebook under his arm; a white bunny with long upright ears holds a small spyglass up to one eye; a round panda with a white towel on its head holds a basket of yuzu, gazing out to sea."),
 ('ev25 · 목욕탕 벽 타일', 'ref_G → walk_mandarinduck(노을 걷기 시트) → ev11(초대장 장면) → bathhouse_base',
  "The second reference image is the character sheet of the mandarin duck: draw it exactly like that. The third reference image shows the pink-shell-sealed invitation letter: draw the same letter in the bear's paw. The fourth reference image is the bathhouse sheet: use its finished colors (coral pink walls with sky blue tiles) for the inside of the bathhouse. The bear and the bunny look exactly like the bear and the bunny in the first reference image.",
  "inside the finished old-fashioned Korean neighborhood bathhouse, a big warm steaming indoor bath lined with sky blue tiles, soft clouds of white steam, pastel plastic basins and gourd water dippers stacked at the side. Behind the bath, the whole back wall is a big square-tile mural in soft pastel colors like an old Korean bathhouse painting: a calm sea at sunset, a big round rock island carrying pink seashells, and a tall white lighthouse on a small island shining under a sky full of stars. " + ROCK + " In the corner of the mural there are a few lines of small decorative squiggles in soft pink, like handwriting but not readable, with no real letters, and a small pink seashell drawn next to them. In the foreground, a round pastel mandarin duck with a peach scarf points one wing at the mural proudly; a chubby brown bear with a cream muzzle holds the cream invitation letter sealed with a pink shell up next to the squiggles, comparing them with wide surprised eyes, the honey-pot notebook tucked under his arm; a white bunny with long upright ears wearing a Korean jjimjilbang yangmeori towel: one plain pastel pink bath towel wrapped around her head like a headband, with its two ends tightly rolled into two small round curls, one curl on each side of her head just above the cheeks, her long ears sticking up out of the top. It is only a folded towel: no sheep face, no wool, no eyes, no horns, no plush toy, no animal shape on her head, points at the lighthouse with sparkling eyes."),
]

for t, refs, rl, sc in ev:
    P(f"\n### {t}\n레퍼런스 순서: {refs}\n```")
    P(f"{ILL}\n{rl}\nScene: {sc}\n{END}\n```")

txt = "\n".join(out)
open('/home/claude/work/ch9/ch9_prompts.md', 'w').write(txt)
print(len(txt), "chars", txt.count('```') // 2, "blocks")

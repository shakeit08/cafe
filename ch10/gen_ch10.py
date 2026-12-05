STYLE = ("Cute cozy kawaii mobile game art in the exact style of the reference image: thick dark brown outlines (#5b3a32), "
         "soft pastel colors, flat cel shading with one soft shade per color and small soft highlights, clean simple rounded shapes, no texture, no grain.")
BG = ("Background, identical in all four panels and kept very simple: a bright, cozy pastel starry early-evening island (soft and gentle, not dark). The sky is a smooth soft gradient from pale lavender at the top to pale pink-peach near the horizon, with a few small soft yellow stars, one small crescent moon in a top corner and one or two round puffy pale lilac clouds; "
      "a calm pale blue sea line far behind. IMPORTANT for cutting the building out later: directly behind and around the building there is ONLY this plain sky and sea, nothing else touches or overlaps the outline of the building. "
      "Small scenery stands only at the far left edge and the far right edge of each panel, well away from the building: a low round grassy mound with a few pale star-shaped white flowers and one small round bush on each side. "
      "A pale lilac-grey stone path with a row of pale rounded paving stones runs horizontally across the bottom of every panel.")

NOTXT = "No text, no letters, no numbers, no logos, no watermark, no frame or border."
TRANS = "Transparent background (PNG with a real alpha channel), no background color, no white box behind the objects."

shops = [
 dict(no=1, k='starcandy', ratio='about 2 to 1 (twice as wide as tall)', mount='two small plain gold metal hook rings on top only, like the two gold hooks in panel 4 of the base sheet (no rope, no string, no chain)', name='방긋 별사탕 가게', who='쿼카 방긋',
  extra=" This is a takeout stall with no door: the only opening is one wide serving window in the front wall (this is the window), with a small counter shelf under it. The back of the stall is a solid wall, so the inside looks dark and the background is never seen through it.",
  bld="a small candy stall with a roof shaped like one big chubby five-pointed star lying flat on top, a wide rectangular serving window in the middle of the front wall with a small flat counter shelf under it, and a short striped awning over the window",
  ruin="faded grey cracked walls, a chipped dull star roof with one broken point, a torn awning, a cracked empty window, a broken empty candy jar on the counter",
  plain="clean pale cream walls, a neat plain pale star roof, a plain awning, the window empty and dark",
  paint="soft pastel pink walls with cream trim, a soft butter yellow star roof, a pink and white striped awning, a small star emblem on the wall at the right of the window, the window still empty and dark",
  win1="a simple counter with one plain glass jar of small star candies",
  win2="the same counter with three big glass jars full of pastel star candies in pink, yellow and mint, a small scoop, little paper bags tied with ribbons and a row of tiny hanging paper stars at the top",
  sign_pos="hanging under the star roof at the top center, above the awning",
  sign1="a plain long board with rounded corners, painted flat soft lavender-navy, with the Korean word \"별사탕\" made of thick rounded neon tube letters that are switched OFF: the tubes are plain pale grey-white with no glow",
  sign2="the same long lavender-navy board with a thin cream border, the same Korean word made of the same thick rounded neon tube letters now switched ON in pastel neon colors (the letters glowing soft pink, with a small neon tube star at the left end glowing butter yellow and one at the right end glowing mint), each tube with a bright pale center line and a soft pastel glow around it. The glow stays completely inside the board and never spills past its edge, so the outline of the sign stays clean. Soft and pastel, not harsh or dark",
  g=[("a candy jar","one plain big glass jar with a lid on the ground","the same jar full of pastel star candies with a pink ribbon"),
     ("a star crate","one plain small wooden crate","the same crate painted pink full of little paper bags of star candies"),
     ("a star lamp post","a plain short wooden post with an empty hook","the same post with a small glowing yellow star-shaped lantern")]),
 dict(no=2, k='bottle', ratio='about 1 to 1 (a square)', mount='a projecting wall bracket that is part of this drawing: a short horizontal wooden arm with a small curled end, fixed to the wall by a small flat plate at its LEFT end and sticking out to the RIGHT, with the sign board hanging under the arm from two small gold rings (no rope). The bracket arm, the two rings and the board are drawn together as one object', name='모카 유리병 편지 가게', who='라쿤 모카',
  bld="a small shop shaped like a giant chubby glass potion bottle standing upright: a wide flat bottom, straight low sides, softly sloped rounded shoulders, a short wide neck with two thick rounded glass rings around it, and a big cork stopper on top as the roof; one square window on the left and a small round-topped door on the right. The glass wall is only slightly translucent like frosted glass: through it you can faintly see soft pale shapes of things inside the bottle, but never the sky, sea or scenery behind the building",
  ruin="a dull grey cloudy bottle shell with cracks and nothing visible inside, a crumbling cork on top, a cracked empty window, a broken door, crumpled wet paper scraps at the door",
  plain="a clean pale milky cream glass bottle shell, faintly showing an empty inside, a neat plain cork on top, a plain door, the window empty and dark",
  paint="a soft pastel aqua glass bottle shell with a few simple white shine marks, slightly translucent so that the lower half faintly shows a soft pale pile of cream envelopes and rolled letters with a few tiny pink hearts floating above them inside the bottle (very soft and low contrast, like shapes seen through frosted glass), a warm tan cork on top with a big soft red ribbon bow tied around the neck just under the cork, a cream door, a small envelope emblem above the door, the window still empty and dark",
  win1="a simple shelf with two plain empty glass bottles",
  win2="the same shelf with glass bottles holding rolled letters tied with red string, a stack of pastel envelopes, a small pink seashell stamp pad and a row of tiny hanging paper letters at the top",
  sign_pos="sticking out sideways from the wall at the right of the door, like the bracket sign in panel 4 of the base sheet",
  sign1="a plain wooden bracket arm with a plain round wooden board hanging under it, the board showing the Korean word \"편지\" in dark brown",
  sign2="the same bracket arm and the same round board, the board painted aqua with a cream border, the same Korean word, and a tiny cream envelope with a red heart seal under it",
  g=[("a letter box","a plain small wooden post box on a short post","the same post box painted aqua with a cream letter sticking out and a tiny red flag up"),
     ("a bottle basket","a plain empty woven basket","the same basket full of small glass bottles with rolled letters and red strings"),
     ("a writing desk","a plain tiny wooden desk","the same desk with a sheet of paper, a feather pen in a small ink pot and a pink seashell")]),
 dict(no=3, k='moonbread', ratio='about 3 to 2 (a little wider than tall)', mount='a projecting wall bracket that is part of this drawing: an elegant curved metal arm like an old bakery shop sign bracket, fixed to the wall by a small flat plate at its LEFT end and sweeping out to the RIGHT in a gentle arch, with the sign hanging under the arm from two short thin chains with small rings (no rope). The bracket arm, the two chains and the sign are drawn together as one object', name='사하 달빛 빵집', who='사막여우 사하',
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view.",
  bld="a small round-shouldered bakery with a smooth dome roof, one big chubby crescent moon standing on top of the roof, a small round-topped door in the exact center, and two identical rectangular windows, one on the left and one on the right of the door",
  ruin="faded grey cracked walls, a dull chipped crescent moon tilted on a sagging roof, two cracked empty windows, a broken door, a fallen empty bread tray at the door",
  plain="clean pale cream walls, a neat plain dome roof with a plain pale crescent moon, a plain door, both windows empty and dark",
  paint="soft pastel cream-yellow walls with white trim, a soft periwinkle blue dome roof, a butter yellow crescent moon on top, a warm brown door, a small croissant emblem above the door, both windows still empty and dark",
  win1="a simple shelf with one plain tray of three round buns",
  win2="the same shelf full of crescent-shaped croissants, round moon buns and star-shaped cookies in baskets, a small jar of honey and a row of tiny bunting flags at the top",
  sign_pos="sticking out sideways from the upper right corner of the front wall, to the right of the right window, hanging out past the side of the building",
  sign1="a plain dull brass bracket arm with a plain modest brass sign plate hanging under it. The plate is shaped like a chubby crescent moon that is also a croissant (a fat crescent with rounded tips), flat and plain, in a soft matte brass-brown color with no decoration and no shine, with the Korean word \"빵\" in dark brown in the middle",
  sign2="the same bracket arm now polished gold, and the same crescent-croissant sign plate now a shiny golden crescent moon croissant: bright warm gold with a few soft curved croissant segment lines across it, a thin pale cream rim and two small white shine marks, with the same Korean word in dark brown in the middle. No star, no other decoration",
  g=[("a bread basket","a plain empty woven basket on a short stand","the same basket full of crescent croissants and round buns with a checked cloth"),
     ("a flour sack","one plain small cloth sack","the same sack tied with a blue ribbon with a small wooden scoop and a rolling pin leaning on it"),
     ("a menu easel","a plain small wooden easel board with nothing on it","the same easel painted periwinkle with a simple drawing of a crescent bread and a star, no letters")]),
 dict(no=4, k='compass', ratio='about 6 to 5 (almost square, only a little wider than tall)', mount='a projecting wall bracket that is part of this drawing: a short horizontal wooden arm with a small curled end, fixed to the wall by a small flat plate at its RIGHT end and sticking out to the LEFT, with the sign board hanging under the arm from two small gold rings (no rope). The bracket arm, the two rings and the board are drawn together as one object', name='비단 나침반 지도 가게', who='백조 비단',
  extra=" This is a narrow two-story building: the door is on the ground floor and the only window is on the second floor, right above the door.",
  bld="a narrow tall two-story wooden map shop with a small pointed roof, a weather vane with an arrow and a tiny pennant flag on the roof, a small door on the ground floor, and one rectangular window on the second floor right above the door with a small flower box under it",
  ruin="grey weathered cracked wooden walls, a sagging roof with holes, a bent broken weather vane, a cracked empty window, an empty broken flower box, torn old paper rolls at the door",
  plain="clean pale cream wooden walls, a neat plain roof, a plain straight weather vane, a plain flower box, the window empty and dark",
  paint="soft pastel teal-blue walls with cream trim, a warm coral roof, a gold weather vane with a cream pennant, a flower box with small white flowers, a small compass rose emblem above the door, the window still empty and dark",
  win1="a simple shelf with two plain rolled paper maps",
  win2="the same shelf with rolled maps tied with ribbons, a small round globe, a brass compass, a little toy sailing ship and one open map with a dotted route and a red X pinned at the back",
  sign_pos="sticking out sideways from the wall at the left of the door, like the bracket sign in panel 4 of the base sheet",
  sign1="a plain wooden bracket arm with a plain round wooden board hanging under it, the board showing the Korean word \"지도\" in dark brown",
  sign2="the same bracket arm and the same round board, the board painted cream with a coral border, the same Korean word, and four tiny compass points around the edge",
  g=[("a map barrel","a plain small wooden barrel","the same barrel full of rolled maps tied with pastel ribbons"),
     ("a globe stand","a plain small wooden stand with a plain grey ball","the same stand with a pastel blue and green globe"),
     ("a travel trunk","a plain small closed wooden trunk","the same trunk painted teal with travel stickers shaped like a star, a sun and a wave, and a small folded map on top")]),
 dict(no=5, k='observatory', ratio='about 1 to 2 (twice as tall as wide)', mount='two small plain gold metal hook rings on top only (no rope)', name='호두 별 보는 천문대', who='날다람쥐 호두',
  wshape='a tall narrow window with straight sides and a rounded arch top',
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same tall narrow arched shape, the same size and the same height, mirrored left and right. There are no other windows, slits or openings in the wall. In panel 4 both windows are filled with the same decorated view.",
  bld="a small round observatory in a cute simplified Art Deco style like a classic 1930s hilltop observatory: a big half-sphere dome roof divided into wide vertical panels by a few bold rib lines, sitting on a round drum wall; on the front of the drum there are ONLY TWO chubby flat pillars (pilasters), one at the far left edge and one at the far right edge of the wall, each with a small stepped block cap, and no other pillars in between; the wall between them is smooth; a wide flat band runs around the wall under the dome; a short chubby telescope sticks out of a slot in the dome and points up to the right; on the wall a round-topped door with a stepped frame in the exact center, and two identical tall narrow arched windows, one on the left and one on the right of the door, each about as tall as the door",
  ruin="faded grey cracked round walls, the two pillars chipped with broken caps, a dented dull dome with missing panels and a hole, a bent broken telescope, two cracked empty windows, a broken door, a fallen cracked lens at the door",
  plain="clean pale cream round walls and two plain pillars, a plain empty band under the dome, a neat plain pale grey dome with its rib lines, a plain straight telescope, a plain door, both windows empty and dark",
  paint="warm cream-white walls with the two pillars in soft pastel lavender with gold caps, the band under the dome painted lavender with a simple bold row of gold five-pointed stars and gold round dots, alternating star, dot, star, dot (keep them big and clear: only about seven shapes across the front, no tiny details), a soft pale silver-blue dome with gold rib lines and a small gold ball on its top, a brass-yellow telescope, a lavender door with a gold stepped frame and a small gold ringed planet emblem on the door, gold frames around the two arched windows, both windows still empty and dark",
  win1="one plain small telescope on a tall thin stand",
  win2="the same brass telescope on its tall thin stand, a little model of a ringed planet on a small shelf above it, and a hanging crescent moon and two stars at the top",
  sign_pos="hanging at the top center of the wall, right under the star band and above the door",
  sign1="a plain long wooden board with the Korean word \"천문대\" in dark brown",
  sign2="the same long board painted lavender with a cream border, the same Korean word, and a tiny ringed planet on the right end",
  g=[("a small telescope","a plain small wooden tripod with nothing on it","the same tripod with a short brass telescope pointing up"),
     ("a star chart board","a plain small wooden notice board on two legs","the same board painted navy-lavender with a simple constellation of yellow stars joined by lines, no letters"),
     ("a cushion stack","one plain flat cushion on the ground","a stack of two soft pastel cushions with a folded blanket and a small thermos")]),
 dict(no=6, k='lighthouse', ratio='about 1 to 1 (a square)', mount='no hanging tabs, no hooks, no rings, no chains, no bracket: a flat plate mounted directly on the wall with one small round nail head at the top and one at the bottom', name='별빛 등대', who='바다코끼리 북실',
  extra=" This is a tall tower: the door is at the bottom and the only window is one square window in the middle of the tower, right above the door. The glass lamp room at the very top is part of the building, not the window.",
  bld="a tall chubby round lighthouse tower, taller than the other buildings, standing on a low round stone base, with a small balcony rail near the top, a glass lamp room with a small pointed cap roof on top, a small round-topped door at the bottom, and one square window in the middle of the tower right above the door",
  ruin="faded grey cracked tower walls with peeling paint, a broken balcony rail, a dark lamp room with cracked glass and a tilted cap, a cracked empty window, a broken door, fallen stones at the base",
  plain="clean pale cream tower walls, a neat plain balcony rail, a whole plain lamp room with a dark unlit lamp, a plain door, the window empty and dark",
  paint="white tower walls with two wide soft coral-red bands, cream trim, a white balcony rail, a periwinkle blue cap roof with a tiny gold star on its tip, the lamp room glowing with a warm soft yellow light and two short soft light beams to the left and right, a periwinkle door, a small star emblem above the door, the window still empty and dark",
  win1="a simple shelf with one plain unlit oil lantern",
  win2="the same shelf with a warm glowing lantern, a brass ship's bell, a coiled rope, a framed picture of a round island and a row of tiny pink seashells on the sill",
  sign_pos="mounted flat on the tower wall right beside the door, at the right of the door, about as tall as the door",
  sign1="a plain tall narrow vertical wooden nameplate (about three times as tall as wide, with softly rounded corners) with the Korean word \"등대\" written vertically in dark brown, the letter \"등\" on top and the letter \"대\" under it",
  sign2="the same tall narrow vertical nameplate painted periwinkle with a thin gold border and cream letters written vertically (\"등\" on top, \"대\" under it), with a tiny gold star at the very top and at the very bottom",
  g=[("a ship's lantern","a plain unlit lantern on a short post","the same lantern glowing warm yellow with a small bow"),
     ("a rope and buoy","a plain coil of rope on the ground","the same rope with a coral-red and white ring buoy leaning on it and a pink seashell"),
     ("a keeper's bench","a plain small wooden bench","the same bench painted periwinkle with a knitted blanket and a mug of cocoa")]),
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
 dict(n='방긋', k='quokka', d="a round chubby little quokka standing upright on two short legs, soft pastel warm sandy brown fur with a pale cream belly and muzzle, small round ears, a small dark nose, and the famous quokka smile: a wide gentle upturned smiling mouth. Its eyes are two happy upward-curved arcs like little rainbows (always smiling eyes), rosy cheeks, short arms with tiny round paws, a short thick tail, and a small pink apron with one yellow star on it. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='sandy brown', arm='arms', leg='leg', legs='legs') + ". It walks with happy little hops",
      wave="holding up a small paper bag of star candies in one paw and waving the other", think="resting its chin on both paws, smiling dreamily"),
 dict(n='모카', k='raccoon', d="a round chubby little raccoon standing upright on two short legs, soft pastel grey-brown fur with a pale cream belly, a darker mocha-brown mask patch across the eyes, small round ears with cream insides, a fluffy tail with wide mocha-brown and cream rings, oval dark eyes with one white highlight each and slightly lowered straight upper eyelids (a calm, clever, a little sleepy look), rosy cheeks, a small dark nose, short arms with tiny dark paws, and a small tan postman's shoulder bag with an envelope sticking out. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='grey-brown', arm='arms', leg='leg', legs='legs') + ". It walks with quiet careful steps",
      wave="holding up a small glass bottle with a rolled letter inside in one paw and waving the other", think="tapping a feather pen on its chin, thinking"),
 dict(n='사하', k='fennec', d="a round chubby little fennec fox standing upright on two short legs, soft pastel sandy cream fur with a white belly and white cheeks, two VERY big tall pointed ears with soft pink insides (the ears are almost as tall as the head), a fluffy tail with a darker tip, a tiny dark nose, fairly big simple solid dark brown eyes shaped like a slightly upturned almond (slanting up a little at the outer corner), about as big as the eyes of the other round cute mascot characters in this game, each with one clear round white highlight: flat solid dark shapes like the eyes of a simple mascot character, with NO colored iris, NO pupil, NO gradient, NO eyelashes and NO eyeliner (a bright, lively, slightly sly fox look, never an anime eye), rosy cheeks, short arms with tiny round paws, and a small white baker's hat between the ears and a periwinkle neckerchief. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='sandy cream', arm='arms', leg='leg', legs='legs') + ". It walks with light quick steps, the big ears bouncing a little",
      wave="holding up a crescent croissant in one paw and waving the other", think="one big ear tilted to the side, a paw on its cheek, thinking"),
 dict(n='비단', k='swan', d="a round chubby little white swan standing upright on two short dark grey legs with webbed feet, a soft smooth white body like a round mochi, a gracefully curved S-shaped neck (short and chubby, not long and thin), a small orange beak with a small black knob at its base, long gentle downcast eyes drawn as soft curved lines with three short lashes each, half closed (an elegant, calm, kind look), rosy cheeks, two soft white wings that act as hands, a small coral ribbon bow at the neck and a tiny brass compass hanging from it.",
      pastel=NOSP,
      walk=LEGWALK.format(c='dark grey', arm='wings', leg='leg', legs='legs') + ". It walks with slow elegant steps",
      wave="holding up a rolled map in one wing and waving the other", think="touching one wing tip to its beak, looking far away"),
 dict(n='호두', k='flyingsquirrel', d="a round chubby little flying squirrel standing upright on two short legs, soft pastel hazelnut brown fur with a white belly and white cheeks, a soft furry gliding membrane like a little cape stretching from each wrist down to each ankle, small round ears, a flat fluffy tail, HUGE perfectly round shiny black eyes with two white highlights each, set wide apart (a wide-eyed, amazed, curious look), rosy cheeks, a tiny pink nose, short arms with tiny round paws, and a small pair of round brass star-gazing goggles pushed up on its forehead. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='hazelnut brown', arm='arms', leg='leg', legs='legs') + ". It walks with tiny quick scurrying steps, the cape membrane fluttering a little",
      wave="holding up a small brass telescope in one paw and waving the other", think="both paws on its cheeks, looking up in wonder"),
 dict(n='북실', k='walrus', d="a round, big, chubby old walrus standing upright like a soft pear-shaped beanbag, resting on two short flat back flippers that act as feet, soft pastel warm cocoa-brown skin with a paler cream belly, a broad muzzle covered by a big bushy white moustache, two short rounded cream tusks pointing down from under the moustache, small kind eyes almost hidden under big bushy white eyebrows, drawn as small dark dots with a soft crinkle line at the outer corner (a gentle grandfatherly look), rosy cheeks, two short front flippers that act as hands, a navy-blue lighthouse keeper's cap with a tiny gold star and a short knitted cream scarf. Simple animal anatomy, no human hands.",
      pastel=NOSP,
      walk=LEGWALK.format(c='cocoa brown', arm='front flippers', leg='back flipper', legs='back flippers') + ". It walks with a slow heavy friendly waddle",
      wave="holding up a small glowing lantern in one flipper and waving the other", think="stroking its bushy moustache with one flipper, thinking"),
]

OWLREF = {'비단'}

out = []
P = out.append
P("# 10장 별빛 등대섬 — 그림 프롬프트\n")
P("레퍼런스는 새로 정리한 refs/ 폴더의 ref_A~H를 씁니다(예전 5장 것은 쓰지 않음). 같은 종류끼리 모은 모음 시트(ref_A, B1, B2, C, D, E)와 한 장짜리(F1, F2, F3, G, H)이고, 프롬프트마다 넣을 레퍼런스를 적어 두었습니다.\n")
P("크기: 지도 풍경 띠·바닥 타일을 빼고 모두 1536×1024 (가로 3:2). 메뉴 새 단계는 이번 장에 없습니다.\n")
P("가게 바탕 시트·이벤트 일러스트·풍경 띠·바닥 타일은 배경이 있는 그림이고, 나머지(창문·간판·바닥 소품·이웃·얼굴·거리 소품·지도 장식)는 모두 투명 배경으로 요청합니다.\n")
P("\n## 1. 가게 바탕 시트 (시트 6장, 레퍼런스: ref_A)\n")
import re, re as _re
for s in shops:
    s['word'] = _re.search(r'"([^"]+)"', s['sign1']).group(1)
    s['sign2'] = _re.sub(r'(the same|with) Korean word|the same Korean word', 'the Korean word "' + s['word'] + '"', s['sign2'])
    s['sign2'] = s['sign2'].replace('the same Korean word', 'the Korean word "' + s['word'] + '"')
for s in shops:
    P(f"\n### 1-{s['no']}. {s['name']}\n```")
    blank = re.sub(r' with the Korean word "[^"]+" in dark brown', '', s['sign1']).replace('a plain ', 'a ', 1)
    P(f"{STYLE}\nA 2x2 grid sheet of four equal panels. All four panels show the exact same building, {s['bld']}, "
      "from the exact same straight front view, at the exact same position and size, with the same camera, centered and filling about 55% of the panel width, "
      "standing on the stone path, with clear empty sky around its whole outline. Only the building changes between panels.\n"
      f"Panel 1 (top left): abandoned and ruined: {s['ruin']}.\n"
      f"Panel 2 (top right): repaired: {s['plain']}. No sign, no decorations, no props.\n"
      f"Panel 3 (bottom left): finished: {s['paint']}. No sign, no decorations, no props.\n"
      f"Panel 4 (bottom right): exactly the same as panel 3, plus {'both windows' if 'TWO windows' in s.get('extra', '') else 'the window'} filled with its decorated version ({s['win2'].replace('the same ','a ',1)}), and a sign {s['sign_pos']}: {blank}, painted in a soft color that matches the building. The sign is BLANK: do not write anything on it.\n"
      f"IMPORTANT: the window opening is {s.get('wshape', 'a plain straight rectangle')}, {s['ratio']}, with a simple frame and a flat sill, and it has the exact same shape, size and position in every panel.{s.get('extra', '')}\n{BG}\n"
      "No characters, no animals, no extra objects in front of the building. " + NOTXT.replace(', no frame or border', '') + " No frame lines between panels other than the clean split of the grid.\n```")
P("\n## 2. 창문·간판 시트 (시트 6장, 레퍼런스: 방금 뽑은 그 가게의 바탕 시트 + ref_B1)\n")
for s in shops:
    P(f"\n### 2-{s['no']}. {s['name']}\n```")
    if s['k'] == 'observatory':
        P(f"{STYLE}\nUse the attached base sheet of this shop as the exact reference. Draw six separate parts, arranged in a grid of 3 columns and 2 rows with clear space between them, each part complete and not cut off. "
          "The top row is level 1 (plain) and the bottom row is level 2 (decorated); each bottom part sits directly under its level 1 version.\n"
          "This building has two tall narrow arched windows, and each window shows a DIFFERENT inside view. Each window picture is drawn as a flat tall rectangle with no window frame, no sill, no arch and no outline border around it, filled edge to edge, about 1 to 2 (twice as tall as wide), with a plain flat dark back wall. All four window pictures are exactly the same size. They will be shown very small, so use only two or three large simple objects with big clear shapes and no small details.\n"
          "Column 1, the LEFT window. Top (level 1): one plain small telescope on a thin tripod, standing at the bottom. Bottom (level 2): the same brass telescope on its tripod, with a hanging crescent moon and two hanging stars at the top.\n"
          "Column 2, the RIGHT window. Top (level 1): one plain small round globe on a simple stand, standing on a low shelf at the bottom. Bottom (level 2): a lavender ringed planet model on a small gold stand on the same low shelf, with a short stack of two books beside it, and a round star chart with a simple constellation hanging at the top.\n"
          f"Column 3, the sign. Top (level 1): {s['sign1']}, with {s['mount']}. It goes {s['sign_pos']}, so it must fit that spot on the building in the base sheet. Bottom (level 2): the exact same outline, size and mounting: {s['sign2']}.\n"
          f"Front view, no shadows on the ground, no background scenery. {TRANS} Both signs show exactly the Korean word \"{s['word']}\" written clearly, spelled exactly like that, with no other letters, words or numbers. Do not leave the signs blank. No watermark, no frame or border.\n```")
        continue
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
P("\n## 3. 바닥 소품 시트 (시트 6장, 레퍼런스: 그 가게의 바탕 시트 + ref_B2)\n")
for s in shops:
    a, b, c = s['g']
    P(f"\n### 3-{s['no']}. {s['name']}\n```")
    P(f"{STYLE}\nThree small ground props for the front of this shop, matching its colors in the attached base sheet. Draw six separate objects, "
      "in a grid of 3 columns and 2 rows with clear space between them, each object complete and not cut off, all seen from the same slight front view and at a consistent scale.\n"
      f"Top row, level 1 (plain): 1) {a[1]}; 2) {b[1]}; 3) {c[1]}.\n"
      f"Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: 1) {a[2]}; 2) {b[2]}; 3) {c[2]}.\n"
      f"Each object sits on a tiny patch of pale lilac-grey stone path. No characters. {TRANS} " + NOTXT + "\n```")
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
ORDER = "top row: 1) the quokka, 2) the raccoon with the mocha-brown eye mask, 3) the fennec fox with the very big ears and the baker's hat; bottom row: 4) the white swan, 5) the flying squirrel with the goggles on its forehead, 6) the old walrus with the bushy white moustache and the keeper's cap"
P("\n### 5-1. 웃는 얼굴 (눈 감고 웃음)\n```")
P(f"{STYLE}\nSix round face icons of the six animal characters in the attached character sheets, drawn exactly like those sheets (same face, colors, ears, head decorations), in a grid of 3 columns and 2 rows with clear space between them, in this order: {ORDER}. "
  "Each is only the head, front view, closed happy eyes, a small open smiling mouth and rosy cheeks. The swan shows the smile only with the beak, with no separate mouth. The walrus smiles under its moustache.\n"
  f"{TRANS} " + NOTXT + "\n```")
P("\n### 5-2. 눈 뜬 얼굴 (5-1을 뽑은 뒤, 5-1 그림도 레퍼런스로 넣기)\n```")
P(f"{STYLE}\nThe exact same six face icons as the attached face sheet, in the same order and the same grid, with the same heads, colors and decorations, only with the eyes open and a small gentle closed smile, each character with exactly the same eye shape as in its own walk sheet: 1) the quokka's happy upward-curved arc eyes, 2) the raccoon's calm oval eyes with slightly lowered straight eyelids inside the mocha mask, 3) the fennec fox's fairly big solid dark slightly upturned almond eyes with one round highlight, 4) the swan's long gentle half-closed eyes with three short lashes, 5) the flying squirrel's huge perfectly round shiny black eyes, 6) the walrus's small kind dot eyes under bushy white eyebrows. "
  "The swan keeps only the beak, with no separate mouth.\n"
  f"{TRANS} " + NOTXT + "\n```")
street = [
 ('starlamp', '별 가로등', 'a plain short lamp post with an unlit plain lamp', 'the same lamp post painted periwinkle with a glowing yellow star-shaped lamp'),
 ('shellpath', '조개 디딤돌', 'three plain flat stepping stones in a short row', 'the same stepping stones with small pink and white seashells and tiny star flowers between them'),
 ('bottlepile', '유리병 더미', 'two plain empty glass bottles lying on the ground', 'the same bottles standing upright with rolled letters inside and red strings'),
 ('moonbench', '초승달 벤치', 'a plain small wooden bench', 'the same bench painted butter yellow with a crescent-moon-shaped backrest and a star cushion'),
 ('buoy', '부표', 'a plain grey round buoy on the ground', 'the same buoy painted coral-red and white with a small rope and a starfish'),
 ('anchor', '닻', 'a plain rusty small anchor leaning on a stone', 'the same anchor painted navy with a gold rope and a pink seashell'),
 ('telescope', '망원경', 'a plain small wooden tripod with nothing on it', 'the same tripod with a short brass telescope pointing up at a tiny star'),
 ('starflowers', '별꽃 화단', 'a small plain round flower bed with green leaves', 'the same flower bed full of white and pale yellow star-shaped flowers'),
 ('signpost', '등대 이정표', 'a plain wooden arrow sign post with no words', 'the same sign post painted cream and periwinkle with a tiny lighthouse charm, no words'),
 ('lanternrow', '등불 줄', 'two plain short wooden posts with an empty string between them', 'the same posts with a string of small round paper lanterns glowing in soft yellow, pink and blue'),
 ('windvane', '바람개비', 'a plain short wooden pole', 'the same pole with a pastel pinwheel and a tiny pennant flag'),
 ('fishnet', '그물 건조대', 'a plain small wooden drying frame', 'the same frame with a draped fishing net, two glass floats and a starfish'),
 ('cocoacart', '코코아 수레', 'a plain small wooden hand cart, empty', 'the same cart painted lavender with a pot of cocoa, three mugs and a small striped awning'),
 ('mapboard', '섬 지도판', 'a plain small wooden notice board on two legs', 'the same board painted cream with a simple picture map of a round island with a lighthouse, no letters'),
 ('rowboat', '작은 나룻배', 'a plain small grey rowboat pulled up on the ground', 'the same rowboat painted periwinkle and white with two oars and a small lantern at the bow'),
 ('stonepile', '조약돌 탑', 'a small pile of plain round stones', 'the same stones stacked neatly into a little tower with a tiny star flower on top'),
 ('starjar', '별 담은 병', 'one plain big empty glass jar', 'the same jar glowing softly with little yellow stars inside and a ribbon on the lid'),
 ('blanket', '별 보기 돗자리', 'a plain folded cloth on the ground', 'a spread pastel picnic blanket with two cushions, a small basket and a thermos'),
 ('bell', '뱃종', 'a plain short wooden post with an empty hook', 'the same post painted white with a shiny brass ship bell and a short rope'),
 ('mailbox', '조개 우체통', 'a plain small wooden post box on a post', 'the same post box painted pink and shaped like a scallop shell with a tiny flag'),
 ('cratestack', '여행 가방 더미', 'two plain small wooden crates stacked', 'a neat stack of a pastel suitcase, a round hat box and a rolled map on top'),
 ('seagrass', '갯풀 덤불', 'a small plain clump of dry grass', 'the same clump as soft green sea grass with tiny white flowers and one firefly light'),
 ('fence', '하얀 울타리', 'a short piece of plain grey wooden fence', 'the same fence painted white with a climbing vine of star flowers'),
 ('flag', '별 깃발', 'a plain short wooden pole with an empty flag', 'the same pole with a periwinkle flag showing one big yellow star, no letters'),
]

P("\n## 6. 거리 소품 시트 (시트 6장, 레퍼런스: ref_E)\n")
for i in range(6):
    part = street[i*4:(i+1)*4]
    P(f"\n### 6-{i+1}. " + ", ".join(x[1] for x in part) + "\n```")
    P(f"{STYLE}\nSmall street props for a bright pastel starry lighthouse island. Draw eight separate objects, in a grid of 4 columns and 2 rows with clear space between them, "
      "each complete and not cut off, all seen from the same slight front view at a consistent scale, each sitting on a tiny patch of pale lilac-grey stone path.\n"
      "Top row, level 1 (plain): " + "; ".join(f"{j+1}) {x[2]}" for j, x in enumerate(part)) + ".\n"
      "Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: " + "; ".join(f"{j+1}) {x[3]}" for j, x in enumerate(part)) + ".\n"
      f"No snow on anything. No characters. {TRANS} " + NOTXT + "\n```")
P("\n## 7. 마을 지도 소품 (시트 3장, 레퍼런스: 7-1은 ref_F1, 7-2는 ref_F2, 7-3은 ref_F3 — 한 장씩만)\n")
SEC7 = [
 ("7-1. 지도 장식 16개",
  "Sixteen small decoration sprites for a bright pastel starry lighthouse island map, in a grid of 4 columns and 4 rows with clear space between them, each complete and not cut off, all at a consistent small scale, seen from a slight front view, each sitting on a tiny patch of pale lilac-grey stone:\n"
  "1) a round tree with soft blue-green leaves and tiny yellow star lights, 2) a small round pine tree, 3) a clump of soft sea grass, 4) a bush with white star-shaped flowers, 5) a tiny white cottage with a periwinkle roof, 6) a tiny lighthouse with a coral-red band and a glowing top, 7) a short white fence piece, 8) a few flat stepping stones, "
  "9) a small round tide pool with clear pale blue water and one starfish, 10) a pile of pink and white seashells, 11) a pair of glass bottles with rolled letters, 12) a coral-red and white ring buoy, 13) a short star lamp post, 14) a small mossy rock pair, 15) a small anchor leaning on a rock, 16) a little stack of round stones. No snow on anything."),
 ("7-2. 지도 위쪽 풍경 띠",
  "A wide horizontal scenery strip for the top edge of a bright pastel starry lighthouse island map, very wide panoramic format about 3:1. A soft early-evening sky, a smooth gradient from pale lavender at the top to pale pink-peach at the horizon, with many small soft yellow stars, one crescent moon and a few round puffy pale lilac clouds, over a calm pale blue sea that softly reflects the stars; "
  "in the middle distance a white lighthouse with a coral-red band on a small rocky point, its lamp glowing warm yellow with two soft light beams; on both sides smooth rounded pale grassy hills with a few round trees, tiny white cottages with periwinkle roofs and warm yellow windows, and one small observatory dome. "
  "Along the bottom edge a row of rounded rocks, sea grass and white star flowers, the bottom edge fading into plain pale lilac-grey stone so it can blend into a stone ground. Simple and flat, bright and gentle, not dark, no snow."),
 ("7-3. 등대섬 돌길 바닥 타일",
  "A seamless tileable square ground texture of a pale stone path on a starry island, 1:1, viewed from straight above. Very subtle and flat: soft pale lilac-grey ground with a few very faint small flat round pale stones and tiny faint pebble dots, "
  "low contrast so it stays calm behind map objects. It must tile seamlessly on all four edges. No objects, no strong outlines, no snow."),
]

for t, body in SEC7:
    P(f"\n### {t}\n```")
    P(f"{STYLE}\n{body}" + ("" if t.startswith("7-1") else " ") + ("\nNo characters. " + TRANS + " " if t.startswith("7-1") else "") + NOTXT + "\n```")
ILL = ("Simple cute flat illustration in the exact style of the first reference image (a kawaii mobile game): chubby chibi animal characters with big heads and small bodies, thick dark brown outlines (#5b3a32), soft pastel colors, flat coloring with only one soft shade per color, no texture, no grain. "
       "The background is very simple and minimal like a sticker or a children's picture book: big flat color areas, a plain sky with a few round puffy clouds, round lollipop-shaped trees, smooth rounded shapes, only a few large background elements, no small clutter, no tiny details, no complex perspective. "
       "The characters are large in the foreground and clearly the focus. Wide landscape composition, 3:2 (1536x1024).")
END = "Seen from the viewpoint of the unseen cafe owner: the characters look toward the viewer. No humans, no text, no letters, no numbers, no logos, no watermark, no frame or border."
P("\n## 8. 꿀단 할머니·바다 할미 거북 (시트 2장) — 이벤트 일러스트보다 먼저 뽑기\n")
GRAN = ("an old grandmother bear, the same kind of bear as the bear in the reference image but older: soft pastel honey-brown fur a little paler than the young bear, with soft cream-white fur on the muzzle and a fluffy cream-white tuft on the forehead, a round chubby body, small round gold-rimmed glasses, gentle smiling eyes drawn as soft downward-curved lines with small smile wrinkles at the corners, rosy cheeks, "
        "a straw travel hat with a yellow ribbon, a soft cream shawl, and a small shoulder bag with a simple honey pot picture on it. She wears a straw travel hat with a yellow ribbon, worn properly and snugly on top of her head (not floating, not tilted off, not held in her paw), and her two round bear ears clearly stick up above the hat brim, one on each side of the hat crown, fully visible and not hidden by the hat. The hat and ears look the same in both poses. She looks warm, cheerful and adventurous.")
TURT = ("a giant, very old, gentle sea turtle grandmother, many times bigger than the other characters: a soft pastel sage green head, neck and four big round flippers, a kind wrinkled face with sleepy gentle half-closed eyes drawn as simple soft curved lines with NO eyelashes, rosy cheeks and a calm smile. "
        "Her shell is a big smooth rounded grey dome that looks exactly like a small round rock island: plain rounded grey rock with a small green tuft of grass and two tiny white flowers on top and a few pink seashells resting on it. She is the same kind of turtle as the small turtle in the reference image, but very old and very big.")
P("\n### 8-1. 캐릭터 참고 시트 (레퍼런스 순서대로: ref_C_걷기_모음 → ref_보리_걷기 → ref_느릿_걷기)\n```")
P(f"{STYLE}\nA character reference sheet with two characters, drawn large with clear space between them, none cut off.\n"
  f"Left half: {GRAN} Two poses of her side by side: standing in three-quarter view with a gentle smile, and waving one paw with closed happy eyes.\n"
  f"Right half: {TURT} One pose: floating in three-quarter view with the head raised, the whole body and shell visible.\n"
  "Use the first reference image only for the art style and line weight. The second reference image is the young bear and the third is the small turtle: keep the family likeness.\n"
  f"{TRANS} No shadows, no water, no background objects. " + NOTXT + "\n```")
P("\n### 8-2. 얼굴 4개 (레퍼런스: ref_D + 방금 뽑은 8-1 참고 시트)\n```")
P(f"{STYLE}\nFour round face icons in a grid of 2 columns and 2 rows with clear space between them, drawn exactly like the two characters in the attached reference sheet (same face, colors, glasses, hat). "
  "Top row: the grandmother bear, 1) with closed happy eyes and a small open smiling mouth, 2) with her gentle eyes open and a small closed smile. "
  "Bottom row: the old sea turtle grandmother, 3) with closed happy eyes and a small open smiling mouth, 4) with her sleepy gentle half-closed eyes open and a small closed smile. "
  "The bear wears her straw hat properly on top of her head with both round ears sticking up above the hat brim. The turtle has NO eyelashes. Each is only the head, front view, with rosy cheeks, all four the same size.\n"
  f"{TRANS} " + NOTXT + "\n```")
P("\n## 9. 이벤트 일러스트 (4장, 레퍼런스는 장면마다 적은 순서대로. 첫 번째는 항상 ref_G)\n")
ROCK = "The round rock island is only a plain rounded grey rock island with a small green tuft of grass on top: no face, no eyes, no head, no legs, no flippers, no tail, nothing animal-like."
SKY = "a soft early-evening sky, pale lavender at the top fading to pale pink-peach at the horizon, with small soft yellow stars and a crescent moon (bright and gentle, not dark)"
BB = "The bear and the bunny look exactly like the bear and the bunny in the first reference image."
ev = [
 ('ev26 · 불 꺼진 등대', 'ref_G → walk_dolphin(고글 걷기 시트) → walk_walrus(북실 걷기 시트) → lighthouse_base(등대 바탕 시트)',
  "The second and third reference images are the character sheets of the dolphin and the walrus: draw them exactly like that. The fourth reference image is the lighthouse sheet: draw the lighthouse exactly like its abandoned version in the top left panel (faded, cracked, the lamp dark). " + BB,
  "a small quiet island shore under " + SKY + ". On a low rocky point stands the tall abandoned lighthouse with its lamp dark and no light at all. In the foreground, the round pink shell-shaped submarine with a gold periscope has surfaced at the edge of the water with its round hatch open, and the dolphin with goggles waves from the hatch. The bear and the bunny have just stepped onto the stone path and look up at the dark lighthouse, a little worried. "
  "Beside them the old walrus lighthouse keeper holds up a small lantern, the only warm light in the scene, and points one flipper up at the dark lamp room with a sad, gentle face."),
 ('ev27 · 다시 켜진 등대', 'ref_G → walk_walrus(북실 걷기 시트) → lighthouse_base(등대 바탕 시트)',
  "The second reference image is the character sheet of the walrus: draw it exactly like that. The third reference image is the lighthouse sheet: draw the lighthouse exactly like its finished version in the bottom left panel (white with coral-red bands, the lamp glowing). " + BB,
  "the same island shore under " + SKY + ", now with many more stars. The finished lighthouse stands at one side with its lamp glowing bright warm yellow, and one wide soft beam of light sweeps across the calm sea. In that beam, far out on the water, a big round rock island is slowly coming closer toward the shore, with a long soft trail of gentle round ripples behind it and a few pink seashells resting on it. " + ROCK + " "
  "In the foreground the bear and the bunny stand at the edge of the water and point at it in surprise and joy, and the old walrus lighthouse keeper beside them takes off his cap and smiles with wet happy eyes."),
 ('ev28 · 바다 할미 거북과 꿀단 할머니', 'ref_G → 8-1 참고 시트(꿀단 할머니·바다 할미 거북) → walk_turtle(느릿 걷기 시트) → ev11(초대장 장면)',
  "The second reference image is the reference sheet of the grandmother bear and the giant old sea turtle: draw both exactly like that. The third reference image is the small turtle: draw it exactly like that. The fourth reference image shows the pink-shell-sealed invitation letter and the recipe notebook with a honey pot on its cover: draw the same notebook. " + BB,
  "the island shore under " + SKY + ", lit warmly by the lighthouse beam from behind the viewer. The round rock island has come right up to the shore and raised its head out of the water: it is the giant gentle old sea turtle grandmother, her shell the round grey rock dome with the grass tuft and pink seashells, smiling kindly down at everyone with her big head resting near the stone path. "
  "On top of her shell sits the grandmother bear with her straw travel hat and glasses, waving happily with one paw and holding a pink seashell in the other. In the foreground the bear holds up the recipe notebook with the honey pot on its cover with both paws, eyes shining with happy tears, the bunny jumps with both arms up, and the small turtle hugs the giant turtle's cheek."),
 ('ev29 · 거북 등에 타고 출발', 'ref_G → 8-1 참고 시트(꿀단 할머니·바다 할미 거북) → lighthouse_base(등대 바탕 시트) → 이웃 걷기 시트 6장(있으면)',
  "The second reference image is the reference sheet of the grandmother bear and the giant old sea turtle: draw both exactly like that. The third reference image is the lighthouse sheet: draw the lighthouse like its finished version, small in the background. If character sheets of the island neighbors are attached (quokka, raccoon, fennec fox, swan, flying squirrel, walrus), draw them exactly like those sheets. " + BB,
  "the open sea at dawn, the sky turning from pale lavender to warm pink and gold with a few last stars and a big soft rising sun on the horizon ahead. The giant old sea turtle grandmother swims toward the sunrise, seen from behind and a little above, leaving a wide gentle V-shaped trail. On her round grey rock shell, among the grass tuft and pink seashells, ride the grandmother bear holding an open map, the bear holding the recipe notebook and the bunny holding on to her straw hat, all three looking back over their shoulders toward the viewer and waving goodbye with big smiles. "
  "Far behind them in a lower corner, small, the lighthouse island with the glowing lighthouse, and the six island neighbors as tiny figures on the shore waving. Far ahead on the horizon, very small and pale, the soft silhouette of a faraway land with a few domes and towers."),
]

for t, refs, rl, sc in ev:
    P(f"\n### {t}\n레퍼런스 순서: {refs}\n```")
    P(f"{ILL}\n{rl}\nScene: {sc}\n{END}\n```")

txt = "\n".join(out)
open('/home/claude/work/ch10/ch10_prompts.md', 'w').write(txt)
print(len(txt), "chars", txt.count('```') // 2, "blocks")

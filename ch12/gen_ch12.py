# 12장 영국 그림 프롬프트 + 체크리스트 페이지. python3 ch12/gen_ch12.py
import json, re, os
STYLE = ("The attached images can be in any order. Cute cozy kawaii mobile game art in the exact style of {ref}: thick dark brown outlines (#5b3a32), "
         "soft pastel colors, flat cel shading with one soft shade per color and small soft highlights, clean simple rounded shapes, no texture, no grain.")
PATHC = "soft grey-lavender cobblestone"
BG = ("Background, identical in all four panels and kept very simple: a fresh pastel English street just after the rain. The sky is a smooth soft gradient from pale powder blue at the top to pale cream with a hint of lavender near the horizon, with two round puffy white clouds near the top corners; "
      "far behind, only soft rounded pale sage-green hills, low on the horizon. IMPORTANT for cutting the building out later: directly behind and around the building there is ONLY this plain sky and the far hills, nothing else touches or overlaps the outline of the building. "
      "Small scenery stands only at the far left edge and the far right edge of each panel, well away from the building: one small round sage-green tree and one low trimmed hedge on each side. "
      f"A {PATHC} path with a row of rounded paving stones runs horizontally across the bottom of every panel, slightly shiny as if freshly washed by rain, with one tiny shallow puddle near the far left edge and one near the far right edge.")
NOTXT = "No text, no letters, no numbers, no logos, no watermark."
TRANS = "Transparent background (PNG with a real alpha channel), no background color, no white box behind the objects."
def br(side, arm): return f"{arm}, fixed flat to the wall at its {side} end"
shops = [
 dict(no=1, k='scone', name='코츠월드 스콘 가게', who='생쥐', word='스콘', ratio='about 3 to 2 (a little wider than tall)',
  bld="a small chubby English country cottage bakery built of rounded honey-colored stone blocks, with one steep pointed gable roof of thick soft stone tiles, a short stone chimney on the left side of the roof, one wide rectangular window on the left and a small round-topped wooden door on the right under a tiny pointed porch roof, with one flat doorstep",
  ruin="dull grey cracked stone walls with a few missing blocks, a sagging roof with holes and missing tiles, a broken chimney, a cracked empty window, a broken door hanging crooked, dry bare vine twigs on the wall, a cracked empty baking tray at the door",
  plain="clean pale cream stone walls, a neat plain roof, a whole plain chimney, a plain door, no vines, the window empty and dark",
  paint="warm honey-colored stone walls, a soft brown roof, a small puff of white smoke from the chimney, a sage-green door, white trim around the window, climbing green leaves with small pale pink roses growing around the porch, a small golden scone emblem above the door, the window still empty and dark",
  win="a shelf with a three-tier cake stand full of golden scones, a jar of red strawberry jam, a small bowl of white clotted cream and tiny bunting flags at the top",
  sign="a blank oval board hanging from two small rings under a short curly wrought-iron bracket arm that is fixed to the wall at its left end and sticks out to the right, at the right of the door",
  g=[("one plain small round wooden table","the same table with a lace cloth, a plate of golden scones and a small jar of strawberry jam"),
     ("a plain small wooden tea trolley with two shelves, empty","the same trolley painted sage green with a round white teapot, two teacups and a small cake"),
     ("one plain empty clay flower pot","the same pot painted cream with a small round bush of pale pink roses")]),
 dict(no=2, k='antique', name='노팅힐 골동품 가게', who='까마귀(명탐정)', word='골동품', ratio='about 1 to 1 (a square)',
  bld="a narrow two-story London terraced house shop with a flat roof edged by a neat white cornice and one small chimney, one big square shop window on the left of the ground floor, a small panelled door on the right of the ground floor with two steps, and on the upper floor two pairs of closed wooden shutters side by side",
  extra=" The ONLY window opening is the big square one on the ground floor. The two pairs of shutters upstairs are always closed, so no glass is ever seen there.",
  ruin="dull grey cracked walls with peeling plaster, a chipped cornice, a broken chimney, crooked broken shutters that are still closed, a cracked empty window, a broken door, a broken empty picture frame lying on the steps",
  plain="clean pale cream walls, a neat plain cornice, a whole plain chimney, plain closed shutters, a plain door, the window empty and dark",
  paint="soft lavender walls with crisp white trim, a white cornice, pale mint closed shutters with a small flower box of white and violet flowers under each pair, a deep teal door with a small round gold knocker, white steps, the window still empty and dark",
  win="a wooden shelf with an old brass table clock, a blue and white china vase, a small golden picture frame and a hanging stained-glass lamp at the top",
  sign="a blank long low wooden board fixed flat on the wall directly above the shop window, with no hooks, no rings and no bracket",
  g=[("a plain small wooden armchair with no cushion","the same armchair with a plump deep teal velvet seat and back and small gold buttons"),
     ("two plain old suitcases stacked on each other","the same two suitcases in warm brown and dusty rose with brass corners, and a small brass table clock on top"),
     ("a plain small wooden shelf stand, empty","the same shelf stand painted lavender with three different pastel china teapots and a stack of teacups")]),
 dict(no=3, k='chips', name='브라이턴 피시앤칩스', who='울새(비밀 요원)', word='피시앤칩스', ratio='about 2 to 1 (twice as wide as tall)',
  bld="a wide low seaside pier hut made of vertical wooden planks, with a gently curved roof, a scalloped trim along the roof edge, one wide low takeaway window on the left with a flat wooden counter under it, a short striped awning above the window, and a small door on the right",
  ruin="faded grey cracked planks with some missing, a sagging roof with a hole, broken scalloped trim, a torn awning, a cracked empty window, a broken counter, a broken door, a crumpled empty paper cone on the ground",
  plain="clean pale cream planks, a neat plain roof, whole plain trim, a plain awning, a plain counter, a plain door, the window empty and dark",
  paint="walls in soft white and pale mint vertical stripes, a pale coral roof with white scalloped trim, a coral and white striped awning, a navy blue door with a small round porthole-shaped ornament that has no glass, a small gold fish emblem above the door, the window still empty and dark",
  win="a counter with a big golden battered fish in a paper tray, a paper cone full of thick golden chips, a lemon and a row of tiny round lights at the top",
  sign="a blank long wide board standing upright on the front edge of the roof, centered, on two short white posts",
  g=[("one plain small wooden crate, empty","the same crate painted mint and full of round golden-brown potatoes"),
     ("a plain wooden folding beach deck chair with plain cream cloth","the same deck chair with coral and white striped cloth and a small folded towel"),
     ("a plain short wooden post stand with an empty hook","the same stand painted white with a coral and white life ring hanging on it and a small rope")]),
 dict(no=4, k='bagpipe', name='에든버러 백파이프 악기점', who='하이랜드 소', word='백파이프', ratio='about 2 to 3 (a little taller than wide)',
  bld="a chubby Scottish stone house with a stepped gable (a gable whose two sloping edges are little stair steps), a round turret with a pointed cone roof attached to the RIGHT side of the house, one rectangular window on the left of the front wall, and a small round-topped door in the middle with one stone step",
  extra=" The round turret has no windows at all, only plain stone.",
  ruin="dull dark-grey cracked stone walls with missing blocks, broken gable steps, a turret roof with a hole and missing tiles, a cracked empty window, a broken door, a torn flat empty bag with one broken pipe lying at the door",
  plain="clean pale cream-grey stone walls, whole gable steps, a neat plain turret roof, a plain door, the window empty and dark",
  paint="soft blue-grey stone walls with white gable steps, a heather-purple cone roof on the turret with a tiny gold ball on its tip, a heather-purple door, a short cloth awning over the window in a simple red and green tartan check, small tufts of purple heather at the foot of the walls, a small gold music note emblem above the door, the window still empty and dark",
  win="one big bagpipe with a red and green tartan bag and brown wooden pipes on a stand, a small round drum and a hanging tartan ribbon at the top",
  sign="a blank shield-shaped wooden board hanging from two small rings under a short plain iron bracket arm that is fixed to the wall at its right end and sticks out to the left, high on the left side of the house",
  g=[("a plain small wooden instrument stand, empty","the same stand holding a bagpipe with a red and green tartan bag and brown wooden pipes"),
     ("one plain small round drum","the same drum painted deep red with cream rope lacing and gold rims, with two drumsticks on top"),
     ("one plain empty stone trough planter","the same planter full of purple heather with a tiny tartan ribbon")]),
 dict(no=5, k='toysoldier', name='윈저 장난감 병정 가게', who='셰틀랜드 포니', word='장난감', ratio='about 2 to 3 (a little taller than wide)', two=True,
  bld="a cute little toy castle shop, symmetrical, with a wide middle wall between two short fat round towers, square battlements along the top of the wall and both towers, a round-topped double door in the exact center, two identical rectangular windows in the middle wall, one on the left and one on the right of the door, and one small flagpole with a plain triangular pennant on top of each tower",
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view. The round towers have no windows at all.",
  ruin="dull grey cracked stone walls with missing battlements, bent flagpoles with torn grey pennants, two cracked empty windows, a broken double door, a broken wooden wheel from a toy lying at the door",
  plain="clean pale cream stone walls, whole battlements, straight plain flagpoles with plain cream pennants, a plain double door, both windows empty and dark",
  paint="soft warm light-grey stone walls, white battlements, a rich red double door with gold hinges, navy blue and red pennants with no pattern, a small gold drum emblem above the door, both windows still empty and dark",
  win="a shelf with two toy soldiers in red coats and tall black fur hats, a small wooden toy horse and a row of tiny pennant flags at the top",
  sign="a blank long wooden board hanging from two small gold hook rings on the wall above the door, below the battlements",
  g=[("a plain wooden rocking horse","the same rocking horse painted cream with a chestnut mane, a red saddle and pale blue rockers"),
     ("a small pile of plain wooden toy blocks","the same blocks painted in pastel red, yellow and blue with a small wooden toy train on top"),
     ("a plain small wooden sentry box, empty","the same sentry box painted red and navy with a gold edge, with one wooden toy soldier in a red coat and a tall black fur hat standing inside, empty-handed")]),
 dict(no=6, k='clocktower', name='런던 시계탑 광장', who='웰시코기', word='시계탑', ratio='about 2 to 1 (twice as wide as tall)',
  bld="a chubby, short and wide English clock tower building, symmetrical: a thick square tower in the center with one big round clock face near the top, a pointed four-sided roof with a tiny spire, a small open arched belfry with one bell between the clock and the roof, and a low wing with a row of plain blind arches (flat stone arches with solid wall inside) on each side of the tower. In the tower, below the clock, there is one wide low window, and below the window one round-topped door with two wide steps",
  extra=" The ONLY window opening is the wide low one in the tower, between the clock and the door. The blind arches on the wings are solid stone. The clock face has twelve simple short dashes and NO numbers. The clock face has the exact same size and position in every panel. The whole building, including the spire, fits inside the panel with clear sky above it.",
  ruin="dull grey cracked stone walls, a cracked dark clock face with both bent hands hanging straight down, a dull cracked bell, a roof with missing tiles and a crooked spire, a cracked empty window, a broken door, a fallen small gear on the steps",
  plain="clean pale cream stone walls, a whole plain white clock face with plain hands both pointing straight up, a plain grey bell, a neat plain roof, a plain door, the window empty and dark",
  paint="warm honey-cream stone walls with soft gold trim, a glowing pale yellow clock face with a gold ring and dark hands showing three o'clock, a shiny gold bell, a soft sage-green roof with a gold spire tip, a deep blue door, the window still empty and dark",
  win="three round golden clock gears of different sizes on a dark wall, a small hanging pendulum and a row of warm tiny lights at the top",
  sign="a blank flat stone plaque fixed directly on the wall between the window and the door, with one small round rosette at each end and no hooks, no rings and no bracket",
  g=[("a plain small round stone pedestal","the same pedestal with a shiny brass sundial on top and small white flowers around its foot"),
     ("a plain small wooden frame, empty","the same frame painted deep blue with a shiny gold bell hanging inside it and a short pull rope"),
     ("one plain round stone planter, empty","the same planter full of lavender and small pale yellow roses")]),
]
def base(s):
    return (STYLE.format(ref="the reference sheet of four pastel Italian shop buildings (copy only its drawing style and panel layout, none of its buildings, colors or scenery)") +
      f"\nA 2x2 grid sheet of four equal panels, wide landscape 3:2 (1536x1024). All four panels show the exact same building: {s['bld']}. "
      "It is drawn from the exact same straight front view, at the exact same position and size, with the same camera, centered and filling about 60% of the panel width, "
      "standing on the stone path, with clear empty sky around its whole outline. Only the state of the building changes between panels.\n"
      f"Panel 1 (top left): abandoned and ruined: {s['ruin']}.\n"
      f"Panel 2 (top right): repaired: {s['plain']}. No sign, no decorations, no props.\n"
      f"Panel 3 (bottom left): finished: {s['paint']}. No sign, no props.\n"
      f"Panel 4 (bottom right): exactly the same as panel 3, plus {'both windows' if s.get('two') else 'the window'} filled with a decorated view ({s['win']}), and a sign: {s['sign']}, painted in a soft color that matches the building. The sign is BLANK: do not write anything on it.\n"
      f"IMPORTANT: {'each' if s.get('two') else 'the'} window opening is a plain straight rectangle, {s['ratio']}, with a simple frame and a flat sill, and it has the exact same shape, size and position in every panel.{s.get('extra','')}\n{BG}\n"
      f"No characters, no animals, no extra objects in front of the building. No snow. {NOTXT} No frame lines between panels other than the clean split of the grid.")
def props(s):
    g=s['g']
    return (STYLE.format(ref="the reference sheets of small ground props (copy only their drawing style, layout and size, none of their objects)") +
      "\nThree small ground props for the front of the shop shown in the attached 2x2 building sheet, matching the colors of its bottom panels. Draw six separate objects, "
      "in a grid of 3 columns and 2 rows with clear space between them, each object complete and not cut off, all seen from the same slight front view and at a consistent scale. Wide landscape 3:2 (1536x1024).\n"
      f"Top row, level 1 (plain): 1) {g[0][0]}; 2) {g[1][0]}; 3) {g[2][0]}.\n"
      f"Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: 1) {g[0][1]}; 2) {g[1][1]}; 3) {g[2][1]}.\n"
      f"Each object sits on a tiny patch of {PATHC} path. No characters, no snow, no shadows. {TRANS} {NOTXT} No frame or border.")

# ---- 3. 웹앱판 이웃 걷기 ----
import ast
_src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../ch11/gen_ch11.py')).read()
_ns={n.targets[0].id:ast.literal_eval(n.value) for n in ast.parse(_src).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','') in ('LEGWALK','FEET')}
LEGWALK,FEET=_ns['LEGWALK'],_ns['FEET']
def LW(c,extra,arm='arms'): return LEGWALK.format(c=c,arm=arm,leg='leg',legs='legs')+'. '+extra
NOSP=("Very cute, round and soft, with rosy cheeks, in gentle pastel colors. Keep the eyes exactly as described above (not big sparkly anime eyes, no eyelashes, no colored iris rings), but the whole face must still look sweet, friendly and adorable.")
app=[
 dict(n='콩알', a='생쥐', k='mouse', ft='paw', d="a tiny round chubby little mouse standing upright on two very short legs, soft pastel warm beige-brown fur with a cream belly and muzzle, very large round ears with soft pink insides, a long thin pink tail, a small pink nose, round shiny dark bead eyes set a little wide apart with one white highlight each (an eager, curious look), rosy cheeks. It wears a small cream baker's apron with a sage-green edge and a small sage-green kerchief tied on its head between the ears",
  walk=LW('beige-brown',"It walks with tiny quick busy steps, the long tail swinging behind"), wave="holding up one golden scone that looks big next to it in one paw and waving the other paw", think="both paws holding a scone close to its face, cheeks puffed out, looking thoughtful"),
 dict(n='탐조', a='까마귀, 명탐정', k='crow', ft='bird', d="a round chubby little crow standing on two short thin dark grey legs, a soft round body like a ball in deep blue-charcoal feathers (clearly lighter than the outlines), a slightly lighter grey-blue belly, small wings like little arms, a short tail, a short sturdy dark grey beak, almond-shaped dark eyes with one white highlight each, one upper lid slightly lowered and the other small eyebrow raised (a sharp, clever, suspicious detective look), rosy cheeks. It wears a classic brown checked detective hat with a small brim at the front and back and its ear flaps tied up on top, and a short matching brown checked cape over the shoulders",
  walk=LW('dark grey',"It walks slowly and importantly, leaning a little forward as if following footprints, the cape swinging",'wings'), wave="holding up a round magnifying glass with a wooden handle in one wing and waving the other", think="one wing tip under its beak, looking down through the magnifying glass held in the other wing, one eyebrow raised"),
 dict(n='살금', a='울새, 비밀 요원', k='robin', ft='bird', d="a round chubby little European robin standing on two short thin brown legs, a soft round body like a ball, warm brown feathers on the back, wings and top of the head, a bright orange-red face and chest and a cream white belly, small wings like little arms, a short tail, a tiny thin dark beak, small round black eyes with one white highlight each, glancing a little sideways under short flat eyebrows (a cool, serious look that is trying hard not to be noticed), rosy cheeks. It wears a neat small black tuxedo jacket, open at the front so that its orange-red chest shows like a dress shirt, and a small black bow tie. No weapons",
  walk=LW('brown',"It walks like a sneaking secret agent on tiptoe, with careful, exaggerated smooth steps, the body leaning slightly forward",'wings'), wave="holding up a small paper cone of golden chips in one wing and waving the other", think="holding an open plain cream newspaper with no writing in front of its body and peeking over the top edge, the eyes glancing sideways"),
 dict(n='덥수룩', a='하이랜드 소', k='highland', ft='hoof', d="a round chubby little Scottish Highland cow standing upright on two short sturdy legs, long shaggy soft ginger-orange fur all over, a very long thick straight fringe of ginger fur that falls over the forehead and COMPLETELY covers both eyes (no eyes are visible in any pose), a wide soft cream-pink muzzle with two nostrils and a gentle smile, two wide cream horns that curve outward and up, floppy furry ears under the horns, a thin tail with a fluffy tuft, rosy cheeks. It wears a short pleated kilt in a simple red and green tartan with a small brown leather pouch at the front",
  walk=LW('ginger-orange',"It walks with slow, heavy, calm steps, the long fringe and fur swaying"), wave="hugging a bagpipe with a red and green tartan bag and brown wooden pipes under one arm and waving the other hoof", think="lifting one side of its fringe a little with one hoof but the eyes are still hidden in the shadow of the fur, head tilted"),
 dict(n='또각', a='셰틀랜드 포니', k='pony', ft='pony', d="a round chubby little Shetland pony standing upright on two very short legs, soft pastel cream-chestnut fur with a cream muzzle and belly, a very thick fluffy pale cream mane that sticks up between the ears and falls to one side without covering the eyes, small pointed ears, a long thick fluffy pale cream tail, tall oval dark eyes with one white highlight each under short straight serious eyebrows (an earnest, proud little soldier look), rosy cheeks. It wears a red toy-soldier jacket with gold buttons, a white belt and small gold shoulder pads",
  walk=LW('cream-chestnut',"It marches like a proud toy soldier with stiff, neat, high steps, the back very straight and the thick tail swinging"), wave="holding up a small wooden toy soldier in a red coat in one hoof and waving the other", think="standing very straight, saluting with one hoof at its forehead, looking up seriously"),
 dict(n='땡땡', a='웰시코기', k='corgi', ft='paw', d="a round chubby little Welsh corgi standing upright on two extremely short legs, soft pastel golden-orange fur with a white muzzle, a white stripe up the forehead, a white chest and belly and white paws, large upright rounded-triangle ears, a very round fluffy bottom with a tiny stubby tail, wide-open round dark brown eyes with one white highlight each and tiny raised eyebrow spots (a cheerful, energetic look), a happy open smile with a small pink tongue, rosy cheeks. It wears a deep blue tail-less waistcoat with gold buttons and a gold pocket watch on a short chain at the waist",
  walk=LW('white',"It walks with quick, bouncy, waddling steps, the round fluffy bottom wiggling"), wave="ringing a small shiny gold hand bell in one paw and waving the other", think="holding the open gold pocket watch in one paw and looking down at it with a small worried frown"),
]
FEET['pony']="Hands and feet are cute rounded little hooves like a mascot: each hand and each foot is one single small round dark hoof with no split, no toes and no fingers. Never draw human hands or human fingers."
def walk(w):
    bird=w['ft']=='bird'
    ref="the reference sheets of cute walking animal characters (use them only for the drawing style, line weight and grid layout, never for the body, colors or clothes)"
    return (STYLE.format(ref=ref)+f"\nA character sprite sheet of one new cute kawaii character: {w['d']}. {NOSP} {FEET[w['ft']]}\n"
      "It is an ANIMAL, not a human: a real animal face, no human hairstyle. The head is big and the body is small and round, with the same proportions as the characters in the reference sheets. Its clothes stay exactly the same in all six poses.\n"
      "Six poses of the same character in a grid of 3 columns and 2 rows, wide landscape 3:2 (1536x1024), all facing right in the same side three-quarter view, all at the same size and on the same baseline, with clear space between them, none cut off:\n"
      f"Top row, {w['walk']}.\n"
      f"Bottom row: (4) standing still with its normal calm face; (5) {w['wave']}, "+("with a happy smile" if w['k']=='highland' else "with closed happy eyes")+f" and three small yellow sparkle marks; (6) {w['think']}.\n"
      +("This is a bird: show every expression only with the beak (closed, or slightly open when happy). Never draw a separate mouth under the beak or on the face.\n" if bird else "")
      +f"{TRANS} No shadows, no props other than the ones named above, no background objects. {NOTXT} No frame or grid lines.")
D=dict(title='12장 영국 — 그림 프롬프트', key='ch12', secs=[
 dict(h='1. 가게 바탕 시트 (6장)', items=[dict(t=f"1-{s['no']}. {s['name']}", n=['레퍼런스: ref_shop_bases'], p=base(s), d=False) for s in shops]),
 dict(h='2. 바닥 소품 시트 (6장, 가게 바탕이 나온 뒤)', items=[dict(t=f"2-{s['no']}. {s['name']}", n=['레퍼런스: ref_floor_props + 방금 뽑은 이 가게의 바탕 시트'], p=props(s), d=False) for s in shops]),
 dict(h='3. 웹앱판 이웃 걷기 시트 (6장)', items=[dict(t=f"3-{i+1}. {w['n']} ({w['a']})", n=['레퍼런스: '+('ref_walk_birds' if w['ft']=='bird' else 'ref_walk_animals')], p=walk(w), d=False) for i,w in enumerate(app)])])
here=os.path.dirname(os.path.abspath(__file__))
t=open('/home/claude/seol/page/index.html').read()
t=t.replace('설맞이 시즌 — 그림 프롬프트',D['title']).replace('달콤 머지 카페 설맞이 시즌 그림','달콤 머지 카페 12장 영국 그림')
a=t.index('<script id="d"'); a=t.index('>',a)+1; b=t.index('</script>',a)
t=t[:a]+json.dumps(D,ensure_ascii=False).replace('</','<\\/')+t[b:]
os.makedirs('/home/claude/ch12page',exist_ok=True); open('/home/claude/ch12page/index.html','w').write(t)
md='# '+D['title']+'\n'+''.join('\n## '+x['h']+'\n'+''.join(f"\n### {i['t']}\n{i['n'][0]}\n```\n{i['p']}\n```\n" for i in x['items']) for x in D['secs'])
open(here+'/ch12_prompts.md','w').write(md); print(md.count('```')//2)

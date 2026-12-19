STYLE = ("Cute cozy kawaii mobile game art in the exact style of the reference image: thick dark brown outlines (#5b3a32), "
         "soft pastel colors, flat cel shading with one soft shade per color and small soft highlights, clean simple rounded shapes, no texture, no grain.")
PATHC = "warm sandy-beige cobblestone"
PLACE = "a bright sunny pastel Italian town"
BG = ("Background, identical in all four panels and kept very simple: a bright, warm, sunny pastel Italian afternoon. The sky is a smooth soft gradient from clear pale sky blue at the top to warm pale cream near the horizon, with one or two round puffy white clouds and a small soft sun in a top corner; "
      "far behind, a calm pale turquoise sea line on one side and soft rounded pale green hills on the other. IMPORTANT for cutting the building out later: directly behind and around the building there is ONLY this plain sky, sea and far hills, nothing else touches or overlaps the outline of the building. "
      "Small scenery stands only at the far left edge and the far right edge of each panel, well away from the building: one slim dark green cypress tree and one small round olive bush on each side. "
      f"A {PATHC} path with a row of rounded paving stones runs horizontally across the bottom of every panel.")
NOTXT = "No text, no letters, no numbers, no logos, no watermark, no frame or border."
TRANS = "Transparent background (PNG with a real alpha channel), no background color, no white box behind the objects."

shops = [
 dict(no=1, k='lemon', ratio='about 3 to 2 (a little wider than tall)', mount='a projecting wall bracket that is part of this drawing: a short curly wrought-iron arm fixed to the wall by a small flat plate at its LEFT end and sticking out to the RIGHT, with the sign hanging under the arm from two small rings (no rope). The bracket arm, the two rings and the sign are drawn together as one object', name='레몬 나무 가게', who='다포 / 새콤',
  bld="a small cube-shaped Amalfi coast shop with thick rounded walls, a flat roof with a low white parapet, a wooden pergola on the roof with a lemon tree vine growing over it, one rectangular window on the left and a small arched door on the right with two steps",
  ruin="faded grey cracked walls with peeling plaster, a broken sagging pergola with a dry bare vine and no lemons, a cracked empty window, a broken door, a smashed empty crate at the door",
  plain="clean pale cream walls, a neat plain wooden pergola with a few green leaves and no fruit, a plain door, the window empty and dark",
  paint="soft white walls with butter-yellow trim around the door and window, a pale blue door, the pergola covered in glossy green leaves and many bright yellow lemons, a few blue and yellow patterned ceramic tiles around the door, a small lemon emblem above the door, the window still empty and dark",
  win1="a simple shelf with one plain glass pitcher and two lemons",
  win2="the same shelf with a big glass jar of lemonade with lemon slices, a bowl of lemons, little bags of lemon candies tied with yellow ribbons and a row of tiny hanging lemon-shaped lanterns at the top",
  sign_pos="sticking out sideways from the wall at the right of the door, like the bracket sign in panel 4 of the base sheet",
  sign1="a plain wrought-iron bracket arm with a plain oval wooden board hanging under it, the board showing the Korean word \"레몬\" in dark brown",
  sign2="the same bracket arm painted white and the same oval board painted butter yellow with a pale blue border, the same Korean word, and two tiny green leaves at the top",
  g=[("a lemon crate","one plain small wooden crate","the same crate painted pale blue and full of bright lemons with leaves"),
     ("a lemonade stand","a plain tiny wooden table","the same table with a glass pitcher of lemonade, two glasses and a small striped cloth"),
     ("a ceramic pot","one plain empty clay pot","the same pot painted with blue and yellow lemon patterns holding a small lemon tree")]),
 dict(no=2, k='pizza', ratio='about 3 to 2 (a little wider than tall)', mount='a projecting wall bracket that is part of this drawing: a short horizontal wooden arm with a small curled end, fixed to the wall by a small flat plate at its RIGHT end and sticking out to the LEFT, with the sign board hanging under the arm from two small gold rings (no rope). The bracket arm, the two rings and the board are drawn together as one object', name='화덕 피자집', who='줄리아 / 쭉쭉',
  bld="a small cozy Naples pizzeria with a gently sloped terracotta tile roof, a round brick pizza oven dome built into the right side of the building with a short brick chimney on top of the dome, one wide rectangular window on the left, a small door in the middle, and a short striped awning over the window",
  ruin="faded grey cracked walls, a broken roof with missing tiles, a cracked cold oven dome with fallen bricks and no smoke, a torn awning, a cracked empty window, a broken door, a scattered broken plate at the door",
  plain="clean pale cream walls, a neat plain roof, a whole plain brick oven dome with no fire, a plain awning, a plain door, the window empty and dark",
  paint="warm peach-cream walls, a soft terracotta-red roof, the brick oven dome in warm red-brown bricks with a soft glowing orange opening and a small puff of white smoke from the chimney, a red and white striped awning, a dark green door, a small pizza slice emblem above the door, the window still empty and dark",
  win1="a simple counter with one plain round wooden pizza board",
  win2="the same counter with a big round pizza with red tomato, white cheese and green basil, a jar of tomatoes, a bundle of basil and a small string of garlic hanging at the top",
  sign_pos="sticking out sideways from the wall at the left of the window, like the bracket sign in panel 4 of the base sheet",
  sign1="a plain wooden bracket arm with a plain round wooden board hanging under it, the board showing the Korean word \"피자\" in dark brown",
  sign2="the same bracket arm and the same round board painted cream with a red and green border, the same Korean word, and a tiny basil leaf",
  g=[("a firewood pile","a small plain pile of logs","the same logs stacked neatly in a little wooden rack with a small axe-free log basket"),
     ("a tomato basket","one plain empty woven basket","the same basket full of round red tomatoes with green stems and a basil sprig"),
     ("a pizza peel stand","a plain small wooden stand","the same stand holding a long wooden pizza peel and a checked red cloth")]),
 dict(no=3, k='tower', ratio='about 1 to 1 (a square)', mount='a projecting wall bracket that is part of this drawing: a short curly wrought-iron arm fixed to the wall by a small flat plate at its RIGHT end and sticking out to the LEFT, with the sign hanging under the arm from two small rings (no rope). The bracket arm, the two rings and the sign are drawn together as one object', name='기울어진 탑 에스프레소 바', who='데니스 / 아슬',
  extra=" This is a round tower that is clearly LEANING a little to the right, like the Leaning Tower of Pisa, but steady and cute. The door is at the bottom and the only window is one square window in the middle of the tower, right above the door. IMPORTANT: the window leans together with the tower. It is drawn as a tilted square (a slanted parallelogram) rotated by exactly the same angle as the tower, with its left and right sides parallel to the leaning walls of the tower and its top and bottom edges parallel to the slanted floor bands. It must never be an upright square with vertical sides. The door at the bottom leans the same way too.",
  bld="a chubby round white marble tower espresso bar leaning slightly to the right, made of three short stacked round floors, each floor ringed with a row of small rounded arches like a little colonnade, a small round bell room with a dome cap on the very top, a small arched door at the bottom and one square window in the middle of the tower right above the door",
  ruin="dull grey cracked tower walls with chipped arches and a broken top, a cracked empty window, a broken door, a fallen cracked coffee tray at the door",
  plain="clean pale cream tower walls with plain neat arches and a whole plain top, a plain door, the window empty and dark",
  paint="soft warm white marble walls with pale peach shading, the rows of little arches outlined in soft gold, a soft terracotta dome cap with a tiny gold bell, a soft green door, the window still empty and dark",
  win1="a simple counter with one plain small white espresso cup on a saucer",
  win2="the same counter with a shiny little espresso machine, a tilted tower-shaped stack of small white cups, a jar of coffee beans and a row of tiny bunting flags at the top",
  sign_pos="sticking out sideways from the tower at the left of the door",
  sign1="a plain wrought-iron bracket arm with a flat wooden board hanging under it, the board cut in the simple flat silhouette of a wide, low coffee cup seen from the side: a flat straight top edge, a wide shallow rounded bowl, and one simple C-shaped handle on the right. It is a flat cut-out shape like a wooden plaque, NOT a 3D cup: no saucer, no steam, no coffee inside, no rim ellipse, no shading that makes it look round. The Korean words \"커피 바\" are written big in dark brown across the middle of the cup shape, fully inside the bowl and not touching the handle",
  sign2="the same bracket arm painted gold and the exact same flat cup-shaped board painted warm cream with one thin soft gold line just inside its edge, the same Korean words in dark brown in the same place, and one small brown coffee bean under the words. Still a flat cut-out plaque: no saucer, no steam, no coffee inside, no 3D",
  g=[("a coffee bean barrel","one plain small wooden barrel","the same barrel full of dark roasted coffee beans with a small wooden scoop and a striped ribbon"),
     ("a coffee cart","a plain small wooden hand cart, empty","the same cart painted soft green with a small coffee grinder, two burlap sacks of coffee beans and a checked cloth"),
     ("a tiny tower model","a plain small stone block","a tiny leaning white tower model on the block with a gold bell, like a toy")]),
 dict(no=4, k='duomo', ratio='about 2 to 3 (a little taller than wide)', mount='two small plain gold metal hook rings on top only (no rope)', name='둥근 지붕 과자점', who='이사벨라 / 몽실',
  extra=" This building has TWO windows, one on each side of the door, and both windows are exactly the same: the same shape, the same size and the same height, mirrored left and right. In panel 4 both windows are filled with the same decorated view.",
  bld="a small Florence-style pastry shop with a big round ribbed dome roof like the Florence cathedral dome (an egg-shaped dome divided by bold white rib lines, with a small white lantern turret on top), a front wall decorated with simple geometric marble panels in stripes, a round rose window high above the door, a small arched door in the exact center, and two identical tall arched windows, one on the left and one on the right of the door",
  ruin="faded grey cracked walls with broken marble panels, a dull dented dome with missing tiles, a cracked dark rose window, two cracked empty windows, a broken door, a crumbled empty cake stand at the door",
  plain="clean pale cream walls with plain panel lines, a neat plain pale dome with its rib lines, a plain rose window, a plain door, both windows empty and dark",
  paint="soft white walls with soft mint green and pale pink marble panel stripes, a warm soft terracotta-orange dome with white rib lines and a white lantern turret, a rose window in soft pastel colors, a pale pink door, a small cookie emblem above the door, both windows still empty and dark",
  win1="a simple shelf with one plain round cake stand",
  win2="the same shelf with a tower of pastel macarons, a round dome-shaped cake, little almond cookies in a jar and a hanging garland of tiny paper flowers at the top",
  sign_pos="hanging at the top center of the front wall, under the rose window and above the door",
  sign1="a plain long wooden board with the Korean word \"과자\" in dark brown",
  sign2="the same long board painted pale pink with a mint border, the same Korean word, and a tiny macaron at each end",
  g=[("a macaron stand","a plain small round tiered stand, empty","the same stand painted white with pastel macarons on each tier"),
     ("a pastry trolley","a plain small wooden trolley","the same trolley painted mint with a domed cake under a glass cover and a jar of cookies"),
     ("a flower urn","one plain stone urn","the same urn painted pale pink full of soft pink roses")]),
 dict(no=5, k='mask', ratio='about 1 to 2 (twice as tall as wide)', wshape='a tall narrow pointed Venetian gothic arch window with straight sides and a pointed arch top', mount='a projecting wall bracket that is part of this drawing: a short horizontal wooden arm with a small curled end, fixed to the wall by a small flat plate at its LEFT end and sticking out to the RIGHT, with the sign board hanging under the arm from two small gold rings (no rope). The bracket arm, the two rings and the board are drawn together as one object', name='곤돌라 가면 공방', who='레이니에르 / 알록',
  extra=" This is a narrow two-story Venetian house: the door is on the ground floor and the only window is one tall pointed arch window on the second floor, right above the door, with a tiny balcony under it.",
  bld="a narrow tall two-story Venetian canal house with a flat roof and a small chimney, a small arched door on the ground floor with a short stone step, a tall pointed gothic arch window on the second floor right above the door with a tiny stone balcony under it, and a striped wooden mooring pole standing close beside the right side of the house",
  ruin="faded grey cracked walls with peeling plaster, a broken chimney, a cracked empty window, a broken balcony, a broken door, a tilted faded mooring pole, a broken empty mask on the step",
  plain="clean pale cream walls, a neat plain chimney, a plain balcony, a plain door, a plain grey mooring pole, the window empty and dark",
  paint="soft rose-pink walls with white stone trim around the window and door, a white balcony, a teal door, the mooring pole painted with white and teal spiral stripes and a small gold ball on top, a small mask emblem above the door, the window still empty and dark",
  win1="one plain white mask hanging on a hook on a plain wall",
  win2="the same wall with three colorful Venetian masks (one gold, one teal with feathers, one pink with little gems), a ribbon and a small hanging lantern at the top",
  sign_pos="sticking out sideways from the wall at the right of the door, on the ground floor",
  sign1="a plain wooden bracket arm with a plain round wooden board hanging under it, the board showing the Korean word \"가면\" in dark brown",
  sign2="the same bracket arm and the same round board painted teal with a gold border, the same Korean word, and a tiny gold mask under it",
  g=[("a little gondola","a plain small grey rowing boat with a pointed front","the same boat painted glossy black as a little gondola with a gold curly front piece and a red cushion"),
     ("a mask stand","a plain small wooden stand with an empty hook","the same stand with two colorful masks and a feather"),
     ("a costume trunk","a plain small closed wooden trunk","the same trunk painted teal and gold, open, with a velvet cape and a ribbon spilling out")]),
 dict(no=6, k='fountain', ratio='about 2 to 1 (twice as wide as tall)', mount='no hanging tabs, no hooks, no rings, no chains, no bracket: a flat stone plaque mounted directly on the wall with one small round rosette at each end', name='소원 분수 광장', who='카라 / 짤랑',
  extra=" This is not a shop with a door: it is a big fountain built against a palace wall, like the Trevi fountain in Rome. The only window is one wide window on the palace wall above the big arch. Below everything there is a wide low basin of water in front.",
  bld="a cute chubby Baroque fountain built against a wide two-story palace wall: in the center of the wall a big round arch niche holding a giant scallop shell, four chubby flat columns on the wall (two on each side of the arch), one wide window on the upper floor above the arch, a curved rounded roof line on top with a small round decoration in the middle, rounded rocks under the arch, and a wide low oval basin in front",
  ruin="dull grey cracked palace wall with chipped columns, a broken dull shell in the niche, a cracked empty window, cracked rocks, and a dry empty basin with dry leaves and no water",
  plain="clean pale cream palace wall and columns, a whole plain shell in the niche, a plain window, plain rocks, and the basin with a little still water",
  paint="warm soft white and pale honey stone wall with soft gold trim, the giant scallop shell in soft pearl pink, water flowing down over the rocks in three soft waterfalls into a basin of bright clear turquoise water with a few sparkles and a few small gold coins shining at the bottom, a small soft rainbow in the spray, the window still empty and dark",
  win1="a simple plain curtain half open",
  win2="the same window with soft gold curtains tied back, a flower box of red geraniums on the sill and a small hanging lantern",
  sign_pos="mounted flat on the wall right above the big arch and under the window",
  sign1="a plain wide stone plaque with the Korean word \"소원\" in dark brown",
  sign2="the same wide plaque in pale honey stone with a gold border, the same Korean word in gold, and a tiny gold coin at each end",
  g=[("a coin well","a plain small round stone well with no water","the same well with clear turquoise water, a few gold coins and a little gold bucket"),
     ("a flower bench","a plain small stone bench","the same bench with a cushion and a pot of red geraniums at one end"),
     ("a street lamp","a plain short iron lamp post with an unlit lamp","the same lamp post painted dark green with a glowing warm lamp and a hanging flower basket")]),
]

OWL = "built like the round owl in the second reference image (round body, no separate neck, face toward the viewer in three-quarter view)"
LEGWALK = ("a walk cycle seen from the side, walking to the right, drawn like a classic 3-frame game sprite walk. Both {legs} have the SAME color, the same shape and the same size ({c}); the far {leg} is only a tiny bit darker in shade, never a different color. In every frame the far {leg} is drawn BEHIND the near {leg} and behind the belly, never in front of them. "
           "Frame (1): a wide step. The NEAR {leg} (the one closest to the viewer, fully visible) swings FORWARD to the right, and the far {leg} trails BACK to the left, partly hidden behind the body. "
           "Frame (2): both {legs} straight down, side by side under the body, like the standing pose. "
           "Frame (3): a wide step the other way. The NEAR {leg} (still fully visible, still in front) now swings BACK to the left, pushing off the ground, and the far {leg} reaches FORWARD to the right, with only its lower half showing in front of the belly, behind the near {leg}. "
           "A quick test: in frame (1) the fully visible front {leg} points to the right, and in frame (3) the fully visible front {leg} points to the left. Frames (1) and (3) must never be the same pose. In every frame the feet are the same normal feet as in the standing pose: the same shape, size and color, no boots, no shoes and no odd shapes. The {arm} swing opposite to the {legs}")
NOSP = "Very cute, round and soft, with rosy cheeks, in gentle pastel colors. Keep the eyes exactly as described above (not big round sparkly anime eyes), but the whole face must still look sweet, friendly and adorable."
PASTEL = "Very cute, round and soft, with big sparkly eyes and rosy cheeks, in gentle pastel colors."
HOPWALK = ("a hop cycle seen from the side, moving to the right, with no legs: "
           "frame (1) squashed down low on the ground, getting ready to hop, {part} pulled close; "
           "frame (2) springing up in the air a little to the right, the body stretched taller, {part} trailing down behind; "
           "frame (3) landing further to the right, the body slightly squashed, {part} swinging forward. "
           "All three frames must clearly look different, never the same pose twice")

LW = lambda c, extra='': LEGWALK.format(c=c, arm='arms', leg='leg', legs='legs') + extra
risu = [
 dict(n='카라', k='fox', d="a round chubby little fox standing upright on two short legs, soft pastel warm orange fur with a cream white belly and muzzle, tall pointed ears with dark tips, a big fluffy tail, a soft side-swept fringe of orange fur that falls over and COVERS her left eye (only the right eye is visible; the fringe is a soft animal fur tuft, not a human hairstyle) and one long thick BRAID of orange fur hanging down over the front of one shoulder, a sharp upturned fox eye: a warm amber almond-shaped eye whose outer corner slants clearly UPWARD toward the temple (a classic fox-eye / cat-eye shape), with a relaxed half-lidded upper lid (a cool, sly, in-charge look), NO eyelashes, a bright open confident smile, rosy cheeks. She wears a dark charcoal shirt with thin white vertical pinstripes, a red necktie, slim dark charcoal trousers, and a black long coat draped over her shoulders like a cape",
  walk=LW('dark charcoal trousers', ". She walks with slow, smooth, confident steps, the coat swinging and the braid swaying"), wave="holding up a shiny gold coin in one paw and waving the other paw", think="arms crossed, the tail curled around her, one eyebrow raised with a knowing smile"),
 dict(n='데니스', k='panther', d="a round chubby little black panther standing upright on two short legs, soft deep charcoal-black fur with a slightly lighter soft grey muzzle and belly, a very faint pattern of darker rosettes on the arms, small round ears, a long thin tail, messy spiky black fur on top of the head falling over the forehead, warm brown almond-shaped eyes, NO eyelashes, a big wide open laughing grin showing one small fang, rosy cheeks. He wears a white shirt with the sleeves rolled up, a red necktie, a dark charcoal-grey vest, a black long coat draped over his shoulders, dark charcoal trousers, and a black barista-style waist apron tied around the waist over the vest",
  walk=LW('dark charcoal trousers', ". He walks with calm, relaxed, easy long steps like a friendly neighbor"), wave="holding up a tiny white espresso cup on a saucer and waving the other paw, laughing with closed eyes and a big open mouth showing the small fang", think="resting his chin on one paw with a soft, slightly mysterious smile"),
 dict(n='이사벨라', k='ermine', d="a round chubby little ermine (stoat) standing upright on two short legs, soft pure snow-white fur with a small black tip on its short tail, dark brown fur on top of the head neatly gathered into a low elegant updo bun at the back, small round ears, gentle calm warm brown eyes with a kind soft smile, NO eyelashes, rosy cheeks. She wears an elegant deep navy satin dress that reaches down to her ankles (only her small white feet peek out under the hem), a big soft beige shawl wrapped over her shoulders like a cape, a necklace with one blue sapphire, small pearl drop earrings, and small black lace gloves",
  walk=LW('snow white', ". She walks with small graceful steps"), wave="holding up a small pastel macaron and waving the other paw in a black lace glove", think="both paws holding a teacup near her face, looking thoughtful and a little wistful"),
 dict(n='줄리아', k='cat', d="a round chubby little cat standing upright on two short legs, soft pastel pale golden-blonde cream fur with a white belly and muzzle, small pointed ears, a long tail, a long high PONYTAIL of pale golden-blonde fur on top of the head that falls down the back, one little curl of fur sticking up on top of the head (an ahoge), a small side tuft of fur on the forehead that only touches the edge of one eye (both eyes stay visible), clear bright sky-blue eyes with a soft, slightly sly gentle smile, NO eyelashes, rosy cheeks. She wears a black high-neck turtleneck, slim dark charcoal trousers and a long open beige trench coat",
  walk=LW('dark charcoal trousers', ". She walks with easy, laid-back, swinging steps, the ponytail bouncing"), wave="holding up a round pizza on a small wooden peel and waving the other paw with a playful grin", think="hands in the coat pockets, head tilted, smiling slyly"),
 dict(n='다포', k='chihuahua', d="a round chubby little chihuahua standing upright on two short legs, soft pastel red-orange fur with a cream muzzle and belly, messy tousled red fur on top of the head, very big pointed ears, a small curled tail, golden-yellow half-lidded eyes with a grumpy, haughty, unimpressed look, NO eyelashes, rosy cheeks. On HIS OWN RIGHT cheek (on the LEFT side of the picture as we look at him) there is a very faint, softly darker reddish patch of fur shaped like a gentle wavy cloud around the eye and cheek (very subtle and soft, only a slightly different tone, no marks, no lines, no wounds). He wears a cozy red ribbed high-neck turtleneck knit sweater and light grey trousers",
  walk=LW('light grey trousers', ". He walks with proud, stiff little strutting steps, chin up"), wave="holding up a glass of lemonade with a lemon slice and waving the other paw like a movie star", think="arms crossed, looking away with a grumpy pout"),
 dict(n='레이니에르', k='lion', d="a round chubby little young lion standing upright on two short legs, soft warm golden-tan fur with a cream muzzle and belly, a fluffy mane of dark chocolate-brown fur that is tousled and softly wavy like wind-swept hair, small round ears, a tail with a dark tuft, hazel-green eyes with a confident sparkle, NO eyelashes, a sly, charming lopsided grin, rosy cheeks. He wears a padded grey-blue tunic like a medieval sailor's jacket, a silver chainmail collar around the neck, a brown leather belt strap across the chest, a soft beige hooded cloak over his shoulders, brown trousers and short brown leather boots",
  walk=LW('brown trousers', ". He walks with big, cheerful, swaggering steps, the cloak fluttering"), wave="holding up a colorful Venetian mask in one paw and waving the other with a dramatic flourish", think="one paw on his hip and the other shading his eyes, looking far out to sea"),
]
app = [
 dict(n='새콤', k='canary', ft='bird', d="a round chubby little canary standing on two short thin orange legs, a soft round lemon-yellow body like a ball with a slightly paler belly, small yellow wings like little arms, a tiny fluffy tuft on top of the head, a small round orange beak, tiny black dot eyes with one white highlight each (small cute dot eyes), rosy cheeks. It wears a tiny green leaf-shaped scarf",
  walk=LEGWALK.format(c='orange', arm='wings', leg='leg', legs='legs') + ". It walks with tiny quick hopping steps", wave="holding up a lemon with a green leaf in one wing and waving the other", think="head tilted, one wing tip touching its beak"),
 dict(n='쭉쭉', k='beaver', d="a round chubby little beaver standing upright on two short legs, soft pastel warm chestnut-brown fur with a cream belly and muzzle, small round ears, two big cute front teeth, a flat wide paddle tail with a soft criss-cross pattern, sleepy content eyes drawn as gently curved closed lines (always looking relaxed and happy), NO eyelashes, rosy cheeks. It wears a small white chef hat and a red checked neckerchief",
  walk=LW('chestnut brown', ". It walks with steady, waddling steps, the flat tail swinging"), wave="holding up a slice of pizza with a long stretchy cheese string and waving the other paw", think="holding a small log under one arm, scratching its head"),
 dict(n='아슬', k='chamois', ft='hoof', d="a round chubby little Apennine chamois (a small mountain goat-antelope) standing upright on two short legs, soft pastel warm reddish-tan fur with a cream belly, a cream face with two soft dark brown stripes running from the short horns down past the eyes to the muzzle, a cream patch on the throat, two short black horns that curve backward into little hooks at the tips, small pointed ears, a tiny tail, neat oval dark eyes with one white highlight each and a slightly worried, careful look, NO eyelashes, rosy cheeks. It wears a small cream apron with a tiny brown coffee bean symbol on the pocket and a bow tied at the back, and has a fluffy ruff of cream fur under the chin",
  walk=LW('reddish tan', ". It walks with light, careful little steps, the short arms hanging relaxed at its sides and swinging only a little, never raised in front of the chest"), wave="balancing a stack of three small white espresso cups on saucers on one hoof and waving the other", think="standing on one leg with arms out for balance, looking a little nervous"),
 dict(n='몽실', k='bolognese', d="a round chubby little Bolognese dog standing upright on two short legs, covered in very fluffy, soft, curly pure white fur so the whole body looks like a round cloud or a meringue, floppy fluffy ears, a small black nose, small round shiny black button eyes peeking out from the fluffy fur, NO eyelashes, rosy cheeks, a small pink tongue in a happy smile. It wears a small pastel pink bow on top of the head",
  walk=LW('white fluffy', ". It walks with soft bouncy steps, the fluffy fur bouncing"), wave="holding up a pastel macaron in one paw and waving the other", think="sitting with both paws on its round tummy, looking at a cake dreamily"),
 dict(n='알록', k='peacock', ft='bird', d="a round chubby little peacock standing on two short grey legs, a soft round body in pastel blue and teal, a small round head with a little fan-shaped crest of three feathers on top, small wings like little arms, a long tail of soft green feathers with round pastel eye spots that trails behind and can open into a fan, a small cream beak, almond-shaped eyes with a soft white eye patch around each (proud and artistic look), NO eyelashes, rosy cheeks. It wears a tiny gold mask pushed up on top of its head",
  walk=LEGWALK.format(c='grey', arm='wings', leg='leg', legs='legs') + ". It walks with proud, elegant steps, the tail trailing behind", wave="holding up a colorful Venetian mask in one wing and waving the other, the tail fanned open", think="one wing tip on its chin, studying a feather"),
 dict(n='짤랑', k='wolf', d="a cool, handsome little wolf standing upright on two short legs, still chubby and cute but with a proud, confident look: darker slate-grey fur on the back, head and tail with a clear cream white mask on the muzzle, cheeks, chest and belly, a slightly longer pointed wolf muzzle, tall sharp pointed ears with cream insides, a tuft of longer shaggy fur on each cheek and a messy tuft on top of the head, a big bushy tail with a darker tip, sharp narrow amber-gold eyes that are OPEN in the walking and standing poses (never drawn as closed smiling curves there), with slightly lowered upper lids and outer corners slanting upward, under short straight dark eyebrows, NO eyelashes, a calm closed-mouth smirk with one tiny fang showing, only a faint blush. It wears a long crimson scarf tied at the neck with one end trailing behind like a traveler's scarf, and carries a little leather coin pouch on a strap across its chest",
  walk=LW('silver grey', ". It walks with calm, cool, confident steps, chest out, the scarf end trailing behind"), wave="flipping a shiny gold coin up in the air with one paw, the other paw on its hip, grinning proudly", think="standing with arms crossed, one eye closed in a cool wink, head slightly tilted"),
]
OWLREF = {'새콤', '알록'}

ORDER_R = "top row: 1) the orange fox with the fur fringe over one eye, the long side braid, the pinstripe shirt and the red tie, 2) the black panther with the red tie, the grey vest and the messy black fur, 3) the white ermine with the dark brown updo, the sapphire necklace and the pearl earrings; bottom row: 4) the pale golden cat with the long high ponytail, the black turtleneck and the beige trench coat, 5) the red-orange chihuahua with the red turtleneck sweater, 6) the young lion with the wavy dark brown mane, the chainmail collar and the beige hooded cloak"
EYES_R = "1) the fox's single visible sharp upturned amber fox eye (the other eye stays covered by the fur fringe), 2) the panther's warm brown almond-shaped eyes, 3) the ermine's gentle calm warm brown eyes, 4) the cat's clear sky-blue eyes, 5) the chihuahua's grumpy half-lidded golden-yellow eyes, 6) the lion's hazel-green eyes with a confident sparkle. The chihuahua keeps the very faint darker reddish fur patch on his own right cheek (the left side of the picture)"
ORDER_A = "top row: 1) the round yellow canary, 2) the brown beaver with the chef hat, 3) the reddish-tan chamois with the striped face and hooked horns; bottom row: 4) the fluffy white Bolognese dog with the pink bow, 5) the blue and teal peacock with the gold mask on its head, 6) the silver-grey wolf with the crimson scarf"
EYES_A = "1) the canary's tiny black dot eyes, 2) the beaver's sleepy content curved eyes (they stay curved, slightly open), 3) the chamois' neat oval eyes with a slightly worried look, 4) the Bolognese dog's small round shiny black button eyes, 5) the peacock's almond-shaped eyes with soft white eye patches, 6) the wolf's sharp narrow amber-gold eyes with upward-slanting outer corners under straight dark eyebrows"
BIRDS = "The canary and the peacock smile only with the beak, with no separate mouth."

street = [
 ('lamp', '로마 가로등', 'a plain short iron lamp post with an unlit lamp', 'the same lamp post painted dark green with a glowing warm lamp and a small flower basket'),
 ('cafetable', '카페 테이블', 'a plain small round table and one chair', 'the same table with a red checked cloth, two tiny espresso cups and a small striped parasol'),
 ('olivepot', '올리브 화분', 'one plain empty clay pot', 'the same pot holding a small round olive tree with silver-green leaves and tiny olives'),
 ('cypress', '사이프러스 나무', 'a small plain bare sapling', 'a slim tall dark green cypress tree'),
 ('scooter', '스쿠터', 'a plain grey small scooter', 'the same scooter painted mint green with a basket of lemons and a cream seat'),
 ('laundry', '빨랫줄', 'two plain short wooden poles with an empty line between them', 'the same poles with a line of small pastel shirts, a striped towel and a lace cloth'),
 ('nasone', '물 마시는 식수대', 'a plain short grey iron water post', 'the same post painted dark green with a thin stream of water falling into a small stone basin'),
 ('column', '옛 기둥', 'a plain broken short stone column', 'the same column with green ivy and small pink flowers growing on it'),
 ('tomato', '토마토 상자', 'one plain small wooden crate', 'the same crate full of red tomatoes and a basil bunch'),
 ('amphora', '올리브유 항아리', 'one plain clay jar', 'the same jar painted with a simple olive branch pattern and a small cork'),
 ('pastarack', '파스타 건조대', 'a plain small wooden drying rack', 'the same rack hung with long golden pasta ribbons'),
 ('flowercart', '꽃 수레', 'a plain small wooden cart, empty', 'the same cart painted pale blue full of red geraniums and white daisies'),
 ('easel', '풍경화 이젤', 'a plain small easel with a blank canvas', 'the same easel with a simple painting of green hills and a cypress tree, a palette at its foot, no letters'),
 ('postcards', '엽서 판매대', 'a plain small wooden stand, empty', 'the same stand painted yellow with little picture postcards of a leaning tower, a dome and a fountain, no letters'),
 ('postbox', '빨간 우체통', 'a plain grey small post box on a post', 'the same post box painted bright red with a tiny envelope sticking out, no letters, no logo'),
 ('bench', '벤치', 'a plain small wooden bench', 'the same bench painted dark green with a striped cushion'),
 ('plates', '도자기 접시 진열대', 'a plain small wooden shelf, empty', 'the same shelf with round painted ceramic plates with blue and yellow lemon patterns'),
 ('geranium', '제라늄 화단', 'a small plain round flower bed with green leaves', 'the same bed full of bright red and pink geraniums'),
 ('signpost', '이정표', 'a plain wooden arrow sign post with no words', 'the same sign post painted cream and green with tiny pictures of a lemon, a pizza and a mask on the arrows, no words'),
 ('bunting', '삼색 깃발 줄', 'two plain short poles with an empty string between them', 'the same poles with a string of small triangle flags in green, white and red, no letters'),
 ('well', '돌 우물', 'a small plain round stone well', 'the same well with a little wooden roof, a bucket and flowers around it'),
 ('bicycle', '자전거', 'a plain grey small bicycle', 'the same bicycle painted cream with a front basket of bread and flowers'),
 ('steps', '돌계단 화분', 'three plain stone steps', 'the same steps lined with small potted flowers in pastel colors'),
 ('gramophone', '축음기', 'a plain small wooden box on a little table', 'a cute gramophone with a gold horn on the same little table and a few musical notes floating up'),
]

SEC7 = [
 ("7-1. 지도 장식 16개",
  "Sixteen small decoration sprites for a bright sunny pastel Italian town map, in a grid of 4 columns and 4 rows with clear space between them, each complete and not cut off, all at a consistent small scale, seen from a slight front view, each sitting on a tiny patch of " + PATHC + ":\n"
  "1) a slim dark green cypress tree, 2) a round olive tree with silver-green leaves, 3) a small lemon tree with yellow lemons, 4) a bush with pink bougainvillea flowers, 5) a tiny pastel house with a terracotta roof and green shutters, 6) a tiny bell tower, 7) a short stone wall piece with ivy, 8) a few flat stepping stones, "
  "9) a small round stone fountain with clear water, 10) a pile of terracotta pots, 11) a pair of red geranium pots, 12) a small vineyard row with green grape leaves (no grapes), 13) a short dark green lamp post, 14) a small mossy rock pair, 15) a small stone arch ruin piece, 16) a little stack of round stones. No snow on anything."),
 ("7-2. 지도 위쪽 풍경 띠",
  "A wide horizontal scenery strip for the top edge of a bright sunny pastel Italian town map, very wide panoramic format about 3:1. A clear bright sky, a smooth gradient from soft sky blue at the top to warm pale cream at the horizon, with a few round puffy white clouds; "
  "in the middle distance, small and cute, a round Colosseum-like ruin, a white leaning tower, a terracotta dome like the Florence cathedral and a soft blue-grey volcano mountain far away, with soft rolling green Tuscan hills dotted with slim cypress trees and olive trees, tiny pastel houses with terracotta roofs, and a calm pale turquoise sea on one side. "
  "Along the bottom edge a row of rounded bushes, cypress trees and red flowers, the bottom edge fading into plain " + PATHC + " so it can blend into a stone ground. Simple and flat, bright and gentle, no snow."),
 ("7-3. 이탈리아 돌길 바닥 타일",
  "A seamless tileable square ground texture of a sunny Italian cobblestone street, 1:1, viewed from straight above. Very subtle and flat: soft " + PATHC + " ground with a few very faint rounded paving stones and tiny faint pebble dots, "
  "low contrast so it stays calm behind map objects. It must tile seamlessly on all four edges. No objects, no strong outlines, no snow."),
 ("7-4. 마을 길 바닥 타일 (옅은 회색 벽돌길)",
  "A seamless tileable square texture of a pale grey brick-paved road for a cute pastel town map, 1:1, viewed from straight above (flat top-down, no perspective). "
  "Rectangular paving bricks with softly rounded corners, laid in a simple running-bond pattern (each row offset by half a brick), about 6 rows of bricks from top to bottom of the tile. "
  "The bricks are light warm grey with gentle variation between a few close shades (pale grey, a slightly warmer grey, a slightly lighter grey), each brick with one soft flat highlight; the narrow joints between bricks are a slightly darker warm grey-brown. "
  "Flat cel-style coloring with soft clean outlines, in the same drawing style as the attached beige round-cobblestone road tile (that image is only a style reference: do not copy its round stones or its beige color). "
  "It must tile seamlessly on all four edges: bricks cut by an edge must continue exactly on the opposite edge. No objects, no moss, no cracks, no shadows, no text, no snow."),
]

BB = "The little brown bear and the little white bunny look exactly like the bear and the bunny in the style reference image."
SKYI = "a bright sunny sky, clear soft blue with a few round puffy white clouds"
GMT = "One attached image is the reference sheet of the grandmother bear (a bear with glasses and a yellow hat) and the giant old sea turtle: draw both exactly like that. "
GM = "One attached image is the reference sheet of the grandmother bear (a bear with glasses and a yellow hat) and a sea turtle: draw the grandmother bear exactly like that (the turtle is not in this scene). "
NBR = ("One attached image shows the six neighbor characters of this town standing in a 3 by 2 grid: every neighbor in the scene must look exactly like its character there (same face, eyes, fur, hair, markings, clothes and colors). "
       "In that image they are: top row, the orange fox with a fringe over one eye and a black coat on the shoulders; the black jaguar in a suit vest and red tie; the white lady ermine with a brown updo, pearl earrings, a beige shawl and a navy dress. "
       "Bottom row, the blonde cat with a ponytail and a beige trench coat; the red dog with very big ears and a red turtleneck; the lion with a wavy brown mane and a beige hooded cloak. ")
NBA = ("One attached image shows the six neighbor characters of this town standing in a 3 by 2 grid: every neighbor in the scene must look exactly like its character there (same face, eyes, fur or feathers, markings, accessories and colors). "
       "In that image they are: top row, the round yellow canary with a green leaf collar; the brown beaver with a chef hat and a red checked scarf; the reddish-tan chamois with a striped face, short hooked horns and a cream apron. "
       "Bottom row, the fluffy white dog with a pink bow; the blue and teal peacock with a gold mask on its head; the grey wolf with a crimson scarf and a small leather pouch. The canary and the peacock have beaks and no separate mouth. ")
S30 = "One attached image is a 2 by 2 sheet of four panels of the lemon shop: draw the little shop exactly like its abandoned version in the top left panel, small in the scene. "
S31 = "One attached image is a 2 by 2 sheet of four panels of the Venetian mask workshop: draw the house exactly like its finished version in the bottom left panel. "
S32 = "One attached image is a 2 by 2 sheet of four panels of the wish fountain: draw the fountain exactly like its finished version in the bottom left panel. "
RR = 'ref_G, ref_J_꿀단할머니_바다랑, {b}, 「리스판 이웃 여섯 명 참고용」'
RA = 'ref_G, ref_J_꿀단할머니_바다랑, {b}, 「웹앱판 이웃 여섯 명 참고용」'
B30, B31, B32 = 'base_lemon(레몬 나무 가게 바탕 시트)', 'base_mask(곤돌라 가면 공방 바탕 시트)', 'base_fountain(소원 분수 광장 바탕 시트)'
COAST = ("a sunny Italian coast under " + SKYI + ". The giant old sea turtle grandmother has just reached a small stone pier at the foot of a cliff covered with terraces of lemon trees and tiny pastel houses with terracotta roofs. "
         "The grandmother bear stands on the turtle's round rock shell holding up an open map and pointing at the town with a big smile. The bear and the bunny have hopped onto the pier and look up at the town in wonder. The bunny wears no hat. "
         "At the top of the steps the small abandoned lemon shop stands faded and quiet, and the lemon trees around it are bare. ")
CANAL = ("a calm little canal in a pastel Venetian town at golden late afternoon, the sky warm cream and soft peach with a few round clouds. A long glossy black gondola with a gold curly front piece glides on soft turquoise water. "
         "Behind it the rose-pink mask workshop with its teal door and striped mooring pole, a small arched stone bridge and a few pastel houses with flower boxes. "
         "The grandmother bear stands on the little landing in front of the workshop, wearing a small colorful Venetian mask pushed up on her forehead, laughing and waving. ")
SQUARE = ("a sunny Roman square under " + SKYI + ". The finished wish fountain sparkles in the background with clear turquoise water, three soft waterfalls and a small rainbow in the spray, and a round Colosseum-like ruin far behind it. ")
ev = [
 ('ev30-R · 햇살 이탈리아 도착 (리스판)', RR.format(b=B30), GMT + S30 + NBR + BB,
  COAST +
  "Three neighbors are in the scene. On the pier the lion stands with his feet apart, laughing heartily with his mouth wide open and waving one big paw high in welcome, his cloak fluttering. "
  "Beside the abandoned lemon shop the red dog stands with his arms crossed and his chin up, his head turned away, but one eye peeking sideways toward the newcomers. "
  "Far to one side, two heads peek out from behind a tall cypress tree, one above the other: the black jaguar and the orange fox, both staring straight toward the viewer with wide, fascinated eyes. Only their heads and paws show from behind the tree."),
 ('ev31-R · 곤돌라 산책 (리스판)', RR.format(b=B31), GM + S31 + NBR + BB,
  "a calm little canal in a pastel Venetian town at golden late afternoon, the sky warm cream and soft peach with a few round clouds. The picture is seen from the low stone edge of the canal, as if the unseen cafe owner is standing at the water and watching the gondola glide past. Exactly seven characters, no others (the white lady ermine and the red dog are not in this scene). "
  "LAYOUT, background (upper half of the picture): "
  "On the left, the rose-pink mask workshop with its teal door stands on a pale stone quay, with a striped mooring pole in the water in front of it. "
  "In the center, between the workshop and the bridge, the canal opens out to a far lagoon with a low golden sun just above the water and a faint pastel skyline. "
  "On the right, a small arched stone bridge with a stone railing crosses the canal. Its left end rests on the same pale stone quay as the workshop, and its right end runs out of the picture at the right edge onto another quay. The bridge touches solid ground at both ends; no part of it stands alone in the water. "
  "LAYOUT, foreground (lower half of the picture): a long glossy black gondola with red cushioned seats and a gold curly front piece glides on soft turquoise water from left to right, seen exactly from the side, its front piece at the right. There is open water between the gondola and the quay behind it, so the gondola does not overlap the workshop or the bridge. "
  "IN THE GONDOLA, four characters, evenly spaced from left to right with a little room between each, all INSIDE the boat: their bodies show only from the waist or chest up above the side of the boat, and no legs or feet hang over the side. "
  "1) At the far left, at the back of the boat, the lion stands and rows with a long wooden oar held in both paws, the oar blade dipping into the water behind the boat. He laughs heartily with his mouth open and his beige cloak fluttering behind him. "
  "2) Next, the bunny sits on a seat. She wears no hat. One short arm comes out of her shoulder and is raised beside her own head in a small happy wave; the other arm rests at her side. Her arm does not cross her face and does not cover anyone else. "
  "3) In the middle, the bear sits holding the honey-pot recipe notebook open on his lap and writing in it with a pencil, smiling. "
  "4) At the front, the blonde cat lounges against the seat with one arm resting along the side of the boat, eating a slice of pizza, her eyes glancing up toward the bridge with a small knowing smirk. "
  "ON THE QUAY at the left, in front of the pink workshop, the grandmother bear stands behind a low stone railing that hides her from the waist down. She laughs and waves one paw toward the gondola. Her yellow hat sits properly on top of her head exactly as in her reference sheet, and a small colorful Venetian mask is pushed up onto the front of the hat brim. "
  "ON THE BRIDGE, the black jaguar and the orange fox stand behind the railing, visible from the chest up, one on the left half and one on the right half of the bridge with a clear gap between them. Each leans lightly on the railing and gazes down toward the viewer with a soft, dreamy, fascinated look, as if they just happened to be passing by. The jaguar holds a tiny white espresso cup on a saucer; the fox holds a small bouquet of red flowers. They do not look at each other and do not touch. The fox's long fringe covers one of her eyes, so only one of her eyes is visible."),
 ('ev32-R · 소원 분수에 동전 하나 (리스판)', RR.format(b=B32), GM + S32 + NBR + BB,
  SQUARE +
  "The picture is seen at the eye level of the unseen cafe owner, who stands on the square facing the fountain. Exactly six characters, no others (the blonde cat, the red dog and the lion are not in this scene). This is not a group photo: nobody is lined up in a row. "
  "Middle distance, center, at the front edge of the fountain basin: the bear, the bunny and the grandmother bear stand side by side with their backs to us, facing the fountain, seen in a three-quarter back view (we see their backs, the backs of their heads and a little of one cheek). Each tosses one shiny gold coin forward into the water with a raised arm; the three coins fly in small arcs toward the fountain and sparkle. Their poses are happy and bouncy. "
  "Middle distance, left: the white lady ermine sits alone on the round stone rim of the fountain basin, small in the distance, in side view, one gloved paw on her cheek, looking over at the two characters in the foreground with a small tired sigh. Nobody is near her. "
  "Foreground: the black jaguar and the orange fox have both rushed up to the viewer at the same moment, from opposite sides. The jaguar steps in from the lower LEFT edge of the picture, the fox steps in from the lower RIGHT edge. Both are drawn at the same small chubby chibi proportions as everyone else (not giant close-up heads) and are cut off at the waist by the bottom edge. "
  "Each one's body is turned toward the viewer, and each holds a gift out toward the viewer, into the empty lower middle of the picture: the jaguar a tiny white espresso cup on a saucer, the fox a single red rose. The lower middle between them is empty: that is where the viewer stands. "
  "Each has just noticed the other one doing the same thing. Neither of them smiles: each has a small displeased, downturned mouth and furrowed eyebrows, and turns only the eyes sideways to glare across the picture at the rival. Sour and annoyed: no bared teeth, no shouting, no anger marks or sparks. The fox's long fringe covers one of her eyes, so only one of her eyes is visible. Pigeons are not needed; keep it simple."),
 ('ev30-A · 햇살 이탈리아 도착 (웹앱판)', RA.format(b=B30), GMT + S30 + NBA + BB,
  COAST +
  "Two neighbors are in the scene. The little yellow canary flutters in the air in front of the bear and the bunny, wings spread in a cheerful welcome, pointing one wing worriedly up at the bare lemon trees. "
  "The brown beaver stands on the pier in his chef hat, waving one paw slowly with a relaxed, easygoing smile."),
 ('ev31-A · 곤돌라 산책 (웹앱판)', RA.format(b=B31), GM + S31 + NBA + BB,
  CANAL +
  "Five characters ride in the gondola. The peacock stands at the back as the gondolier with his tail opened into a wide fan, chest out and beak up, showing off, holding the long oar loosely in one wing and barely rowing. "
  "The bear sits in the middle holding the honey-pot recipe notebook open and writing in it with a pencil, and the bunny sits next to him looking up at the peacock's tail with a happy surprised face. "
  "The chamois stands carefully with his knees bent, balancing a tall wobbling stack of white espresso cups on a small tray with both hooves, eyebrows raised in worry. "
  "The fluffy white dog sits at the front like a soft cloud, holding a pastel macaron in both paws with a sweet smile."),
 ('ev32-A · 소원 분수에 동전 하나 (웹앱판)', RA.format(b=B32), GM + S32 + NBA + BB,
  SQUARE +
  "This is NOT a group photo: the characters are not lined up in rows and most of them do NOT face the camera. They are spread through the square at different distances and sizes, each busy with their own action. Exactly six characters, no others. "
  "Middle distance, right at the edge of the fountain basin: the bear, the bunny and the grandmother bear stand side by side FACING THE FOUNTAIN, seen from behind in a three-quarter back view, so we see their backs, the backs of their heads and a little of one cheek. Each has just thrown one shiny gold coin forward into the water with a raised arm; the three coins fly in small arcs toward the fountain and sparkle. Their poses are happy and bouncy. "
  "Foreground, close to the viewer at the lower right: the grey wolf stands in a three-quarter view, drawn at the same small chubby chibi proportions as everyone else (not a giant close-up head), flipping a gold coin high off one paw with a cool, confident smirk, his other paw on his hip, glancing at the viewer. He is cut off at the knees by the bottom edge of the picture. "
  "Middle distance, at the right of the fountain: the chamois has thrown his coin the wrong way: it flies off toward the side of the picture, away from the fountain, and he looks after it with wide worried eyes and both hooves at his cheeks. The little yellow canary flutters in the air above the fountain, dropping a coin from her beak with her wings spread. Pigeons are not needed; keep it simple."),
]

out = []
P = out.append
P("# 11장 햇살 이탈리아 — 그림 프롬프트\n")
P("새 마을 「두근두근 세계 여행」의 첫 장입니다. 레퍼런스는 refs/ 폴더의 ref_A~J를 씁니다. 같은 종류끼리 모은 모음 시트(ref_A, B1, B2, C, D, E)와 한 장짜리(F1, F2, F3, G, J)이고, 프롬프트마다 넣을 레퍼런스를 적어 두었습니다.\n")
P("크기: 지도 풍경 띠·바닥 타일을 빼고 모두 1536×1024 (가로 3:2). 메뉴 새 단계는 이번 장에 없습니다.\n")
P("이웃은 리스판(4-R, 5-R)과 웹앱판(4-A, 5-A) 두 벌입니다. 이벤트 일러스트도 리스판 3장·웹앱판 3장으로 따로 뽑습니다(이웃이 나옵니다).\n")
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
      f"Each object sits on a tiny patch of " + PATHC + f" path. No characters. {TRANS} " + NOTXT + "\n```")

AF = ("IMPORTANT: this is an ANIMAL, not a human: the face must be a real animal face like the animals in the reference image, with a clear short rounded animal muzzle (snout) and a small dark nose at its tip, the mouth under the nose, fur all over the face and animal ears. "
      "Any hair is drawn only as soft tufts of animal fur, never as a human hairstyle, and it never hides the eyes unless the description above says so. Its clothes are cute doll-like clothes over the animal body, and it always wears trousers or a long dress, never bare legs with a shirt.")
FEET = {
 'paw': "Hands and feet are cute animal paws like a classic mascot: the hands are round mitten-shaped paws with NO separate fingers and no thumb, only two or three short curved lines at the tip to show the toes; the feet are round chunky paws with the same short toe lines, and when a foot is lifted in the walk the sole shows a soft pink paw pad. Never draw human hands or human fingers.",
 'hoof': "Hands and feet are cute rounded little hooves like a mascot: each hand and each foot is a small round dark hoof split into two rounded toes by one short line down the middle, with no fingers. Never draw human hands or human fingers.",
 'bird': "It is a bird: it has no hands, the wings are used like little arms, and each wing tip shows two or three short curved feather lines like tiny fingers. The legs are short and thin, and each foot is a cute simple bird foot with three short rounded toes pointing forward and one small toe pointing back, like a chick's foot, in the same color as the legs. Never draw human hands or human fingers.",
}
def walk_sec(tag, title, group, ORDER, EYES):
    P(f"\n## 4-{tag}. {title} 이웃 걷기 시트 (시트 6장, 레퍼런스: ref_C — 화풍과 칸 배치만 참고, 몸 구조는 프롬프트대로)\n")
    for w in group:
        P(f"\n### 4-{tag}. {w['n']} ({w['k']})\n```")
        P(f"{STYLE}\nA character sprite sheet of one cute kawaii character: {w['d']}. {NOSP} " + (AF + " " if tag == 'R' else "") + FEET[w.get('ft', 'paw')] + " " + 
          "Use the first reference image only for the art style, line weight and the grid layout, not for the body shape. "
          f"Six poses of the same character in a grid of 3 columns and 2 rows, all facing right, all at the same size and on the same baseline, with clear space between them, none cut off:\n"
          f"Top row, {w['walk']}.\n"
          f"Bottom row: standing still with a gentle smile; {w['wave']}, with closed happy eyes and three small yellow sparkle marks; {w['think']}.\n"
          + ("This is a bird: show every expression only with the beak (closed, or slightly open when happy or surprised). Never draw a separate mouth under the beak or on the face.\n" if w['n'] in OWLREF else "") +
          f"{TRANS} No shadows, no props other than the ones held, no background objects. " + NOTXT + "\n```")
SMILE_R = ["Top left fox (cool, sly): closed eye, the same small smile as now but turned up a little more at one corner. Eyebrow as it is.",
 "Top middle black jaguar (calm, quiet): closed eyes, a small soft closed-mouth smile. Relax his eyebrows: instead of slanting steeply down toward the nose, draw two short eyebrows that are almost level, with a very slight upward curve, a little above the closed eyes, in the same dark line color and thickness. He should look calm and content, not angry.",
 "Top right white lady (elegant, kind): closed eyes, a small gentle closed-mouth smile. Eyebrows as they are.",
 "Bottom left blonde cat (laid-back, playful): closed eyes, the mouth just slightly open in a small smile. Eyebrows as they are.",
 "Bottom middle red dog in a red turtleneck (grumpy, proud): closed eyes, a tiny closed-mouth smile, barely bigger than now. Eyebrows as they are. Keep the darker reddish fur patch exactly as it is: only on the left side of the picture, the same shape and color.",
 "Bottom right lion (confident, charming): closed eyes, a small lopsided closed-mouth smile. Eyebrows as they are."]
SMILE_A = ["Top left yellow canary (bright, lively): closed eyes, the beak just slightly open.",
 "Top middle brown beaver with the chef hat (easygoing, content): his eyes are already closed curves, so keep them exactly as they are; only make the smile a little wider, with the two front teeth showing as they do now.",
 "Top right chamois with the striped face (careful, a little worried): closed eyes, a small relieved closed-mouth smile. The face stripes stay exactly as they are.",
 "Bottom left fluffy white dog with the pink bow (soft, sweet): closed eyes, the mouth just slightly open in a small smile.",
 "Bottom middle blue peacock with the gold mask on its head (proud, artistic): closed eyes, the beak closed, a calm proud look. The white eye patches stay exactly as they are.",
 "Bottom right grey wolf with the crimson scarf (cool, confident): closed eyes, the same small closed-mouth smirk as now with the one tiny fang."]
def face_sec(tag, title, ORDER, EYES, SMILE, extra="", extra2=""):
    P(f"\n## 5-{tag}. {title} 이웃 얼굴 시트 (시트 2장, 눈 뜬 기본 얼굴 먼저 → 그 그림에서 웃는 얼굴)\n")
    P(f"\n### 5-{tag}1. 눈 뜬 기본 얼굴 (레퍼런스: 「{title} 이웃 여섯 명 참고용」 한 장만 첨부)\n```")
    P("The attached image shows six cute animal characters in a 3 by 2 grid. Draw a new sheet of six face icons, one for each character, in the same grid order.\n\n"
      "Each icon is the character's head seen from the front, with only the collar and top of the shoulders below it. No body, no arms, no tail.\n\n"
      "Each face must match its character in the attached image exactly: the same eye shape, eyelid lines, eyebrows and eye color, the same hair and fur shapes and colors, the same markings, ears, head decorations, accessories and clothes. Because the reference is a three-quarter view, redraw the same face turned to the front with both eyes visible. Do not redesign or simplify any face. "
      f"{extra}\n\n"
      "Expression for all six: calm and neutral, eyes open, the same look each character has in the attached image, with a small closed-mouth smile.\n\n"
      "Same art style as the attached image: thick dark brown outlines, flat pastel colors, simple rounded chibi shapes.\n"
      "All six heads about the same size, each centered in its own cell with clear empty space between them, nothing overlapping.\n"
      "Plain flat pure white background, no checkerboard pattern. No shadows, no text, no frame or border.\n```")
    P(f"\n### 5-{tag}2. 웃는 얼굴 (나노바나나, 5-{tag}1 결과 한 장만 첨부)\n```")
    P("Edit the attached sheet of six animal face icons. Make each face only a LITTLE happier than it is now. This is a small, subtle change: the faces must still look like the same calm characters, not laughing, not exaggerated.\n\n"
      "For all six: close the eyes into gentle, shallow curved lines placed exactly where the eyes are now, the same width as the eyes are now. Make the mouth a slightly bigger smile than now. No wide open mouths, no tongues, no new blush, no sparkles or effect marks. "
      f"{extra2}\n\n"
      "Small differences to fit each personality:\n" + "\n".join(f"{i+1}. {t}" for i,t in enumerate(SMILE)) + "\n\n"
      "Do not change anything else: the same head shapes, hair, fur, markings, ears, head decorations, accessories, blush, clothes, colors, outlines, sizes and positions. Every head must stay exactly where it is.\n"
      "Keep the layout of 3 columns and 2 rows.\n"
      "Plain flat pure white background, no checkerboard pattern. No shadows, no text, no frame or border.\n```")
walk_sec('R', '리스판', risu, ORDER_R, EYES_R)
walk_sec('A', '웹앱판', app, ORDER_A, EYES_A)
face_sec('R', '리스판', ORDER_R, EYES_R, SMILE_R, "Each face is a real animal face with a clear animal muzzle and nose, not a human face; fur tufts never hide the eyes, except the fox's fringe that covers one eye.", "No visible teeth.")
face_sec('A', '웹앱판', ORDER_A, EYES_A, SMILE_A, "The canary and the peacock have a beak and no separate mouth. NO eyelashes on any face.", "The canary and the peacock show the smile only with the beak; never draw a separate mouth on them.")
P("\n## 6. 거리 소품 시트 (시트 6장, 레퍼런스: ref_E)\n")
for i in range(6):
    part = street[i*4:(i+1)*4]
    P(f"\n### 6-{i+1}. " + ", ".join(x[1] for x in part) + "\n```")
    P(f"{STYLE}\nSmall street props for " + PLACE + ". Draw eight separate objects, in a grid of 4 columns and 2 rows with clear space between them, "
      "each complete and not cut off, all seen from the same slight front view at a consistent scale, each sitting on a tiny patch of " + PATHC + " path.\n"
      "Top row, level 1 (plain): " + "; ".join(f"{j+1}) {x[2]}" for j, x in enumerate(part)) + ".\n"
      "Bottom row, level 2 (decorated), each directly under its level 1 version with the same base shape and size: " + "; ".join(f"{j+1}) {x[3]}" for j, x in enumerate(part)) + ".\n"
      f"No snow on anything. No characters. {TRANS} " + NOTXT + "\n```")

P("\n## 7. 마을 지도 소품 (시트 3장, 레퍼런스: 7-1은 ref_F1, 7-2는 ref_F2, 7-3은 ref_F3 — 한 장씩만)\n")
for t, body in SEC7:
    P(f"\n### {t}\n```")
    P(f"{STYLE}\n{body}" + ("" if t.startswith("7-1") else " ") + ("\nNo characters. " + TRANS + " " if t.startswith("7-1") else "") + NOTXT + "\n```")
ILL = ("The attached images can be in any order; each one is described below by what it shows. "
       "Simple cute flat illustration in the exact style of the style reference image (the kawaii mobile game picture with a little brown bear and a little white bunny): chubby chibi animal characters with big heads and small bodies, thick dark brown outlines (#5b3a32), soft pastel colors, flat coloring with only one soft shade per color, no texture, no grain. "
       "The background is very simple and minimal like a sticker or a children's picture book: big flat color areas, a plain sky with a few round puffy clouds, round lollipop-shaped trees, smooth rounded shapes, only a few large background elements, no small clutter, no tiny details, no complex perspective. "
       "The characters are large in the foreground and clearly the focus. Wide landscape composition, 3:2 (1536x1024).")
END = "Seen from the viewpoint of the unseen cafe owner: the characters look toward the viewer. No humans, no text, no letters, no numbers, no logos, no watermark, no frame or border."

P("\n## 8. 이벤트 일러스트 (6장: 리스판 3 + 웹앱판 3. 그림 4장을 순서 상관없이 첨부)\n")
for t, refs, rl, sc in ev:
    P(f"\n### {t}\n첨부할 그림 4장 (순서 상관없음): {refs}\n```")
    e2 = END.replace("the characters look toward the viewer", "the characters do not have to look toward the viewer") if "ev32" in t else END
    P(f"{ILL}\n{rl}\nScene: {sc}\n{e2}\n```")
txt = "\n".join(out)
open('/home/claude/work/ch11/ch11_prompts.md', 'w').write(txt)
print(len(txt), "chars", txt.count('```') // 2, "blocks")

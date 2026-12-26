#!/bin/sh
# web app (PWA) build -> /home/claude/webapp
set -e
python3 paintio.py join  # 장별 paint/ -> paint.json
python3 ovrio.py join  # 묶음별 ovr/ -> ovr.json
VER=$(grep '^VER=' build.sh | cut -d= -f2)
O=/home/claude/webapp
# 마을·가게 그림은 게임 파일에서 빼서 img/ 묶음 파일로 (게임 파일이 너무 커서 폰에서 무거움)
rm -rf $O/img; mkdir -p $O/img
{
echo "(async () => {"
echo "const ART = (() => {"
MC_ED=app MC_RAW=1 MC_EXT=1 MC_NO_STORY=1 MC_EXT_DIR=$O/img MC_FACE_OUT=$O/face.js python3 embed.py
echo "return { CHAINS, CHAIN_KEYS, XMAS_CHAINS, XMAS_ART, SEOL_CHAINS, SEASON_CHAINS, SEASON_GEN1, SEASON_GEN_LV, SEASON_ART, PAINT_KEYS, SKIN_FACE, ART_ITEMS, ART_GENS, ANIMALS, UI, iconItem, iconGen, genName, hasGenArt, iconBag, iconAnimal, cafeScene, areaScene, lockedScene, SPOT_BOX, CAFE_BOX, paintBox, spotPos, HOUSE, townLot, townFence, TOWN_BG, TOWN_BG2, WALK, ST_IMG, DEB_IMG, ST_DIM, MAP, ART_TOOLS, WHEEL, EXT_FILES, extFill, STORY_IMG, iconRes, iconChest };"
echo "})();"
echo "const VER = '$VER';"
python3 font.py
echo "})();"
} > $O/game.js
FS=$(stat -c %s $O/face.js); GS=$(stat -c %s $O/game.js); TM=$(( (FS + GS + 524288) / 1048576 ))
sed -e "s/__VER__/$VER/g" -e "s/__FACE_SZ__/$FS/" -e "s/__GAME_SZ__/$GS/" -e "s/__TOTMB__/$TM/" app_index.html > $O/index.html
# 시작 화면 (처음 온 사람용): 그림 + 쓰는 글자만 뽑은 주아체
mkdir -p $O/start && cp start/start.webp $O/start/ && python3 start_font.py $O/start/jua_s.woff2
sed "s/__VER__/$VER/g" app_sw.js > $O/sw.js
cp app_manifest.webmanifest $O/manifest.webmanifest
mkdir -p $O/story && cp story/ev*.webp story/t_ev*.webp $O/story/ 2>/dev/null || true
# 판마다 다른 이야기 그림(evNa = 웹앱판): 웹앱에는 리스판 쪽(evN)을 넣지 않음
for f in $O/story/ev*a.webp; do [ -e "$f" ] || continue; b=$(basename "$f" a.webp); rm -f "$O/story/$b.webp" "$O/story/t_$b.webp"; done
mkdir -p $O/bgm && cp bgm/*.mp3 $O/bgm/
ls -la $O

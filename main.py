"""Fridge Raid Breakfast entry program.

Writes one complete recipe for a 10-minute, high-protein student
breakfast to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The recipe is baked into this file as a single deterministic string:
a crispy-edged egg-and-oat pancake built only from basic-fridge
ingredients (eggs, oats, Greek yogurt, frozen veg, bread, cheese).
Protein arithmetic, kept honest (per item: 2 eggs ~12 g, 100 g Greek
yogurt ~10 g, 40 g oats ~5 g, 1 cheese slice ~7 g):
  12 + 10 + 5 + 7 = ~34 g protein per serving.
No trailing newline: the gate counts characters (1-1000) and the
tie-break favours fewer bytes.
"""

import os
from pathlib import Path

ENTRY = """金黃酥邊蛋燕麥餅——10分鐘，約34克蛋白質

平底鍋一熱，蛋香就衝出來：外圈煎到金黃微焦、邊緣脆得輕輕一碰就碎，裡面是燕麥吸飽蛋液的軟嫩，咬下去先脆後綿，起司還在中間拉絲，配一口冰涼的優格，熱香和酸爽在嘴裡撞在一起。這是學生冰箱裡永遠湊得齊的一餐，十分鐘就能吃到像早餐店現做的味道，成本不到一杯手搖飲，洗碗也只要一個鍋。咬下去的瞬間，先是脆殼的焦香，接著是蛋的濃郁，最後是優格的清爽收尾。

食材（1人份）
雞蛋2顆、即食燕麥40克、希臘優格100克、冷凍什錦蔬菜80克、起司片1片、吐司1片、鹽半小匙、黑胡椒少許、油1小匙。沒有什錦蔬菜，冷凍菠菜、玉米粒或切碎的火腿丁都能直接代，份量一樣。

時間表：0分鐘燕麥泡水、2分鐘炒蔬菜、4分鐘倒蛋液、6分鐘蓋鍋蓋煎、8分鐘放起司關火、10分鐘上桌。

步驟
1. 燕麥加2大匙熱水拌勻，靜置2分鐘吸水變軟；雞蛋打散到起小泡，加半小匙鹽和少許黑胡椒，蛋液打勻才煎得均勻。
2. 平底鍋中火熱油，冷凍蔬菜直接下鍋不用解凍，炒1分鐘到水氣收乾、邊緣微微焦黃，聞到蔬菜的甜香就好。
3. 倒入蛋液，立刻鋪上泡軟的燕麥，轉小火，蓋上鍋蓋煎2分鐘，看到蛋面凝固、邊緣翹起金黃色，輕輕搖鍋，整片會滑動就是熟了。
4. 用鍋鏟沿邊緣鏟一圈，確認底部沒有沾黏；鋪上起司片，關火，用餘溫燜30秒，起司融化成拉絲狀。
5. 關火後立刻把吐司放進鍋裡，用餘溫烤30秒，表面金黃微脆，趁熱抹上希臘優格。
6. 蛋餅盛盤對切，吐司切成條，優格的酸剛好解蛋餅的油香，一口脆、一口滑，趁熱吃。

蛋白質：約34克（蛋12克、優格10克、燕麥5克、起司7克）

為什麼這樣配：燕麥的澱粉香托住蛋香，起司的鹹鮮拉高層次，優格的酸切開油膩，蔬菜的甜補上清爽——四種味道互相接力，十分鐘的早餐吃起來像認真做的。
變化：想吃辣，步驟2加一匙辣椒醬，整道變成川味；想吃甜，燕麥改拌蜂蜜、優格加香蕉，蛋餅改煎成甜版。
訣竅：燕麥先泡水再下鍋，蛋液才不會被吸乾變柴；起司關火後才放，餘溫融化才會拉絲，火上直接煎會出油結塊；鍋不夠熱就下蛋會沾，油冒細煙再下鍋。；蛋餅一次煎兩份放冰箱，隔天微波30秒就能吃，蛋白質一樣不少。"""

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = ENTRY.strip("\n")
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside 1-1000"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")

if __name__ == "__main__":
    main()

import os

LINES = [
    "SAME-FACE FORMULA: paste verbatim, swap {slots}.",
    "FACE=Mara Voss,34,long oval/narrow jaw/cleft chin;wide-set almond hazel eyes;L brow higher/straighter;straight nose,L nostril flared;thin upper/full lower lip;3mm scar R brow;mole L cheek;freckled olive pores;auburn centre-part hairline,widow's peak.",
    "STYLE+LIGHT=35mm editorial photo,muted teal-rust,matte skin,fine grain;soft key left 45deg,cool rim R,low contrast,5200K,soft deep shadows;repeat verbatim.",
    "TEMPLATE='Mara Voss [FACE],{SCENE},{POSE},{WARDROBE},{CAMERA},[STYLE+LIGHT],same woman,not lookalike' DEFAULTS rainy cafe;3/4 gaze;rust coat;85mm f/2. Reuse:swap FACE block for character.",
    "SCENES 1 rainy cafe/rust coat/85mm 2 dawn rooftop/denim/35mm,wind hair 3 neon market/black turtleneck/50mm;locks unchanged.",
    "CHECK pass/fail: scar/mole/brow asymmetry visible? eye shape/spacing same? hands 5 fingers? key left,5200K? no palette creep/plastic skin/noise? No=regenerate,fix slot not locks. NEG:other face,filter,extra fingers,flash.",
]


def build():
    return "\n".join(LINES) + "\n"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build())


if __name__ == "__main__":
    main()

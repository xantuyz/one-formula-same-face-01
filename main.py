import os
import sys

ENTRY = """FACE verbatim:Mara Voss,34;long oval,square jaw;wide-set almond hazel-green eyes;straight brows;narrow bridge,upturned tip;thin upper/full lower lip;tooth gap;mole 1cm under left eye corner;center-part chestnut bob to jaw;olive,pores,nose freckles.
STYLE+LIGHT verbatim:editorial 85mm,fine grain;ivory #F2E8D8,sage,terracotta,charcoal;soft key 10 o'clock,right fill 4:1,right rim,5200K,shadow right-down;no plastic.
TEMPLATE:[FACE][STYLE+LIGHT]{POSE=stand,eyes camera}{WARDROBE=sage knit}{CAMERA=waist-up,eye level}{SCENE=ivory wall}Slots only;new character=swap FACE.
SCENES:1 Mara,mole+hazel eyes,cafe close,seated,key left.2 Mara,mole+hazel eyes,wet street full-body,walking,coat,open shade,key left.3 Mara,mole+hazel eyes,library wide,shelf reach,key left.
CHECK pass/fail:likeness mole,eye gap,teeth/drift;light shadow right-down,5200K/mismatch;palette 4 hues/creep;eyes almond,round iris/reshaped;hands 5 fingers/extra joint;texture pores+grain/plastic.Fail:rerender,never edit locks.
"""


def output_dir():
    if len(sys.argv) > 1 and sys.argv[1]:
        return sys.argv[1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    if not 950 <= len(ENTRY) <= 995:
        raise ValueError("entry length out of target range")
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("entry read-back mismatch")


if __name__ == "__main__":
    main()

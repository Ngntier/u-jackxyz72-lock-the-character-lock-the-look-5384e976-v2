"""Emit the locked-look formula entry."""
import os
from pathlib import Path

ANCHOR = (
    "LOCKED-LOOK LOOP: Pippa Volt-teal bob, copper zigzag streak, amber "
    "glasses, 3-star freckles, mustard raincoat, red scarf, 3-head chibi, "
    "palette #0E7C7B/#F2B705/#C0392B.\n"
)
STEPS = [
    "1 REF: front/side/back/6 expressions on white, seed 4177; save "
    "PIPPA_REF.png; regenerate pose only, never identity.",
    "2 SHOT: '[PIPPA_REF] Pippa + [action] + [50mm eye-level slow push-in] "
    "+ [soft window light, cel-shade, clean lines]; NEG: new face, hair "
    "drift, extra fingers, logo, blur.'",
    "3 CONTINUITY: seed locked, ref 0.85, LoRA/adapter 0.7 if supported; "
    "frozen wardrobe/props/background plate; cut on motion, match "
    "eyeline, 6-frame dissolve for time jumps.",
    "4 SOUND: one voice (bright alto, 150wpm, -14 LUFS); dialogue first, "
    "0.3s pause/line, viseme lip-sync, room tone -35dB, music ducked "
    "-18dB, SFX on action frame.",
    "5 QC: 2x upscale, interpolate 24fps, deflicker, inpaint hands/eyes; "
    "export 1080x1920 H.264 CRF18, AAC 48kHz.",
    "FIX: drift>raise ref; flicker>motion -0.2; mushy lips>shorten line; "
    "color shift>palette LUT.",
]


def build_entry():
    return ANCHOR + "\n".join(STEPS)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(build_entry(), encoding="utf-8")


if __name__ == "__main__":
    main()

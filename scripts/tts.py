"""Narration: one Kokoro call per script line, so every line has an exact start/end time.
Writes build/<episode>/narration.wav and build/<episode>/timeline.json for the renderer.

usage: python3 scripts/tts.py episodes/demo-day1/script.json
"""
import json, sys, pathlib, hashlib
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEAD, GAP, TAIL = 0.4, 0.35, 1.2          # seconds: before first line, between lines, after the last shot

def main(script_path):
    script = json.loads(pathlib.Path(script_path).read_text())
    ep = pathlib.Path(script_path).parent.name
    out = ROOT / 'build' / ep; out.mkdir(parents=True, exist_ok=True)
    fps = script.get('fps', 24)
    cache = ROOT / 'build' / 'tts-cache'; cache.mkdir(parents=True, exist_ok=True)
    kok = None
    voice, speed = script.get('voice', 'bm_george'), script.get('speed', 0.95)
    lang = 'en-gb' if voice.startswith('b') else 'en-us'
    sr, pieces, t, scenes = 24000, [], 0.0, []
    shots = script.get('shots') or script['scenes']
    synth = 0
    for n, sc in enumerate(shots):
        s_start = t; lines = []
        lead = sc.get('lead', LEAD if n == 0 else 0.15)
        pieces.append(np.zeros(int(lead * sr))); t += lead
        for ln in sc.get('lines', []):
            key = cache / (hashlib.sha1(f"{voice}|{speed}|{ln['text']}".encode()).hexdigest()[:16] + '.wav')
            if key.exists(): audio, sr = sf.read(key, dtype='float32')       # unchanged line: reuse, no re-synthesis
            else:
                kok = kok or Kokoro(str(ROOT / 'models/kokoro-v1.0.int8.onnx'), str(ROOT / 'models/voices-v1.0.bin'))
                audio, sr = kok.create(ln['text'], voice=voice, speed=speed, lang=lang); sf.write(key, audio, sr); synth += 1
            d = len(audio) / sr
            lines.append({**ln, 'start': round(t, 3), 'end': round(t + d, 3)})
            pieces += [audio, np.zeros(int(GAP * sr))]; t += d + GAP
        hold = sc.get('hold', TAIL if n == len(shots) - 1 else 0.25)
        pieces.append(np.zeros(int(hold * sr))); t += hold
        if sc.get('duration') and t - s_start < sc['duration']:          # line-less shots (intro sting, end screen)
            pad = sc['duration'] - (t - s_start); pieces.append(np.zeros(int(pad * sr))); t += pad
        scenes.append({k: v for k, v in sc.items() if k != 'lines'} | {'lines': lines, 'start': round(s_start, 3), 'end': round(t, 3)})
    wav = np.concatenate(pieces).astype(np.float32)
    sf.write(out / 'narration.wav', wav, sr)
    hop = sr // fps
    amps = np.array([np.sqrt(np.mean(wav[i:i + hop] ** 2)) for i in range(0, len(wav), hop)])
    amps = np.clip(amps / (amps.max() + 1e-9) * 1.6, 0, 1); amps[amps < 0.12] = 0
    # mouth shape per frame from the spectral centroid: low → round (O/U), high → wide (E/S), else open (A)
    vis = []
    freqs = np.fft.rfftfreq(hop, 1 / sr)
    for n, i in enumerate(range(0, len(wav), hop)):
        seg = wav[i:i + hop]
        if len(seg) < hop or amps[n] == 0: vis.append(0); continue
        mag = np.abs(np.fft.rfft(seg * np.hanning(hop)))
        cen = float((freqs * mag).sum() / (mag.sum() + 1e-9))
        vis.append(2 if cen < 900 else 3 if cen > 2200 else 1)
    tl = {'title': script.get('title', ep), 'vertical': script.get('vertical', False), 'hook': script.get('hook', ''), 'vstyle': script.get('vstyle', ''), 'fps': fps, 'size': script.get('size', [1920, 1080]),
          'duration': round(t, 3), 'shots': scenes, 'amps': [round(float(a), 3) for a in amps], 'visemes': vis}
    (out / 'timeline.json').write_text(json.dumps(tl))
    print(f'{ep}: {t:.1f}s narration, {sum(len(s["lines"]) for s in scenes)} lines, {len(scenes)} shots, {synth} lines synthesised')

if __name__ == '__main__':
    main(sys.argv[1])

# Audio — الصوت

## الأدوات
- **faster-whisper** (MIT) — كلام → نص + SRT. `pip install faster-whisper`
- **Piper** (GPL-3.0) — نطق محلي. `pip install piper-tts` + تحميل صوت عربي من `rhasspy/piper-voices` (`ar/ar_JO/kareem`).
- **sherpa-onnx** (Apache-2.0) — نفس الشغل بدون إنترنت، بيشتغل على موبايل كمان.
- **DeepFilterNet** (MIT) — تنضيف ضوضاء التسجيل.
- **FFmpeg** — ظبط مستوى الصوت.

## الملفات الجاهزة
| الملف | بيعمل إيه | أمر |
|---|---|---|
| `transcribe.py` | تفريغ صوت/فيديو + SRT | `python Audio/transcribe.py clip.mp3 --lang ar` |
| `tts_piper.py` | نطق نص بصوت محلي | `python Audio/tts_piper.py "النص" --voice ar_JO-kareem-medium.onnx` |
| `audio_clean.sh` | تنضيف + ظبط مستوى | `bash Audio/audio_clean.sh in.wav out.wav` |

## قواعد
- تفريغ واحد لكل حلقة، ونستخدم نفس SRT لكل النسخ (توفير وقت ورصيد).
- الصوت دايمًا **قبل** الفيديو: نعرف مدة كل جملة، والمشهد يتبني على الكلام.
- مستوى الصوت النهائي: `-16 LUFS` (يوتيوب بيحبه كده).

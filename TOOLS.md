# قائمة الأدوات — متحقّق منها ٢٢ ديسمبر ٢٠٢٦

كل أداة هنا: موجودة على جيت هوب، رخصتها مجانية/مفتوحة المصدر، وفيها تحديث حديث.
الأرقام (النجوم وآخر تحديث) من GitHub API في التاريخ أعلاه.

## Scripts — الأفكار والبحث والكتابة

| الأداة | الرخصة | نجوم | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|---|
| [ollama/ollama](https://github.com/ollama/ollama) | MIT | 191k | 2026-12-22 | موديل ذكاء اصطناعي على جهازك: أفكار، عناوين، سكريبتات — بدون فلوس ولا إنترنت |
| [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | Unlicense | 217k | 2026-12-22 | تحميل فيديوهات/ترجمات للمراجع (بحث وأسلوب) |
| [searxng/searxng](https://github.com/searxng/searxng) | AGPL-3.0 | 40k | 2026-12-22 | بحث على النت بدون مفتاح API ولا حساب |

## Audio — الصوت

| الأداة | الرخصة | نجوم | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|---|
| [SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper) | MIT | 27k | 2026-12-21 | تفريغ أي صوت/فيديو لنص + SRT (أسرع ٤ مرات من whisper العادي) |
| [m-bain/whisperX](https://github.com/m-bain/whisperX) | BSD-2 | 27k | 2026-11-21 | توقيت كل كلمة على حدة — للمزامنة بين الكلام وحركة البق |
| [OHF-Voice/piper1-gpl](https://github.com/OHF-Voice/piper1-gpl) | GPL-3.0 | 6.7k | 2026-12-21 | نطق محلي سريع؛ فيه أصوات عربية (`ar_JO` kareem) |
| [k2-fsa/sherpa-onnx](https://github.com/k2-fsa/sherpa-onnx) | Apache-2.0 | 16k | 2026-12-22 | نطق وتفريغ بدون إنترنت، بيشتغل على موبايل كمان |
| [Rikorose/DeepFilterNet](https://github.com/Rikorose/DeepFilterNet) | MIT | 5.3k | 2026-11-06 | تنضيف ضوضاء الصوت والصدى |
| FFmpeg (فلاتر الصوت) | LGPL-2.1+ | — | — | ظبط مستوى الصوت (loudnorm) وتنعيم |

## Visuals — الصور

| الأداة | الرخصة | نجوم | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|---|
| [Comfy-Org/ComfyUI](https://github.com/Comfy-Org/ComfyUI) | GPL-3.0 | 152k | 2026-12-22 | توليد صور (وفيديو) بنظام العُقد — بديل محلي لـ Flow |
| [huggingface/diffusers](https://github.com/huggingface/diffusers) | Apache-2.0 | 35k | 2026-12-22 | مكتبة بايثون للتوليد لو حبينا نكتب كود بنفسنا |
| [black-forest-labs/flux](https://github.com/black-forest-labs/flux) | Apache-2.0 (schnell) | 26k | 2025-07-31 | موديل صور مفتوح بجودة عالية |
| [danielgatis/rembg](https://github.com/danielgatis/rembg) | MIT | 26k | 2026-12-22 | إزالة خلفية الصورة (شخصيات، منتجات) |
| [xinntao/Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | BSD-3 | 38k | 2024-08-06 | تكبير الصور وتنقيتها (مستقر، بس قديم شوية) |
| [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | HPND | 14k | 2026-12-22 | كتابة على الصور، ثامبنيل، تصغير/تكبير |
| [Wan-Video/Wan2.1](https://github.com/Wan-Video/Wan2.1) | Apache-2.0 | 17k | 2026-03-05 | توليد فيديو مفتوح المصدر (محتاج GPU قوي → كولاب) |

## Video_Automation — الفيديو

| الأداة | الرخصة | نجوم | آخر تحديث | بنستخدمها في إيه |
|---|---|---|---|---|
| [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | LGPL-2.1+ / GPL | 70k | 2026-12-22 | التركيب، القص، 9:16، الترجمة المحروقة، ظبط الصوت |
| [Zulko/moviepy](https://github.com/Zulko/moviepy) | MIT | 15k | 2026-08-26 | مونتاج ببايثون: صور + صوت + مؤثرات → فيديو |
| [WyattBlue/auto-editor](https://github.com/WyattBlue/auto-editor) | Unlicense | 6.5k | 2026-12-18 | قص فترات السكوت تلقائي |
| [m1guelpf/auto-subtitle](https://github.com/m1guelpf/auto-subtitle) | MIT | 2.3k | 2024-07-12 | ترجمة محروقة تلقائي (بديل أبسط: سكربت التفريغ + burn_subs.sh بتاعنا) |
| [blender/blender](https://github.com/blender/blender) | GPL | 24k | 2026-12-22 | موشن/تايتلات ثلاثية الأبعاد (اختياري، للجديد) |

## أدوات اتشالت من القائمة (ليه)

- **coqui-ai/TTS** — مفيش تحديث من أغسطس ٢٠٢٤، وموديل XTTS-2 رخصته **غير تجارية** → ماينفعش لقناة هدفها الربح.
- **rhasspy/piper** — المستودع اتعمل له أرشيف؛ البديل الحيّ هو `OHF-Voice/piper1-gpl`.
- **facebookresearch/demucs** — أرشيف (فصل الغنا عن الكلام؛ مش محتاجينه حاليًا).

## ملاحظات مهمة

- **FFmpeg وBlender** جيت هوب بيقول عليهم "Other/NOASSERTION" لأن الرخص مكتوبة بصيغة مختلفة (LGPL/GPL) — كلهم مجانيين ومفتوحين.
- **Wan 2.1 وComfyUI** تقيلين على لابتوب عادي → كولاب مجاني.
- أي أداة جديدة تدخل القائمة لازم: رخصة مجانية + تحديث في آخر سنة + موجودة على جيت هوب.

# Video_Automation — التركيب والإنتاج

## الأدوات
- **FFmpeg** (LGPL/GPL) — العمود الفقري: قص، تركيب، 9:16، ترجمة محروقة، ظبط صوت.
- **MoviePy** (MIT) — مونتاج ببايثون لما نحتاج منطق (مدد مختلفة، انتقالات).
- **auto-editor** (Unlicense) — يقص السكوت تلقائي: `auto-editor in.mp4 --edit audio:threshold=-30dB`
- **Blender** (GPL) — تايتلات وموشن (اختياري).

## الملفات الجاهزة
| الملف | بيعمل إيه | أمر |
|---|---|---|
| `assemble.py` | صور + صوت → فيديو بمدد محسوبة | `python Video_Automation/assemble.py plan.json` |
| `make_short.sh` | فيديو أفقي → شورت 9:16 مع ظبط صوت | `bash Video_Automation/make_short.sh in.mp4 out.mp4` |
| `burn_subs.sh` | يحرق الترجمة على الفيديو | `bash Video_Automation/burn_subs.sh in.mp4 in.srt out.mp4` |

## قواعد
- ٧٢٠p كفاية للمرحلة الحالية (أسرع وأخف).
- الصوت دايمًا `-16 LUFS`، والفيديو `H.264 + AAC` علشان يوتيوب يقبله فورًا.
- الترجمة المحروقة بتتحرق بعد التركيب، مش قبله.

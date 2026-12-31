# من المعادلة إلى التساوي

## الإثبات النهائي لتساوي P وNP، ومعادلة القصور

**Ali Sheikh — co-authored Humanity**

لا نبدأ بالتساوي. نبدأ بالمعادلة الأولى كما طُرحت: أعدادها، والعمليات المستعملة فيها، والسؤال الذي تحاول أن تجيب عنه. ثم نتقدم بها خطوة خطوة حتى نصل إلى حالة التساوي.

**P = NP = P = NP = 1.** التساوي حقيقي. وكل شكل رياضي أو سؤال عنه يحمل قصورًا تحدده طريقة طرح السؤال والعوامل الداخلة في المعادلة. مفيش سؤال من غير نطاق، والنطاق هو القصور اللي السؤال بيشيله.

## المعادلة النهائية

**المعادلة = الهدف + الميل + الأرشيف + القصور + التأكيد**

الصورة الحاكمة **G = (μ, γ, A, δmax, π)**، وκ باب التأكيد. وδ زوج: قصور التحديد، وقصور تحقيق المطلوب. وقد ينعدم الثاني بينما يظل الأول حاضرًا.

## ما هنا

- [`thesis/`](thesis/) — ورقة الأطروحة بالإنجليزية والعربية، والطرح.
- [`calibration/`](calibration/) — معادلة القصور أداةَ معايرة.
- [`experiments/`](experiments/) — تجارب شغالة بإعلانات مجمّدة وسكربتات ونتائج. كل رقم هنا يعاد تشغيله؛ و[VERIFICATION.md](VERIFICATION.md) يسرد إعادة تشغيل كل تجربة.
- [`VERIFICATION.md`](VERIFICATION.md) — نتائج إعادة تشغيل كل تجربة.
- [`DIFFERENCES-AR.md`](DIFFERENCES-AR.md) — ما تغير عن المستودعات السابقة.
- [`TRY-AND-AVOID-AR.md`](TRY-AND-AVOID-AR.md) — جرّبوا الطرق دي / مش بننصح بالطرق دي.
- [`RESERVATIONS-AR.md`](RESERVATIONS-AR.md) — التحفظات أخيرًا، بتماثل.

## الأوراق

- [`papers/MEASUREMENTS-PAPER-AR.md`](papers/MEASUREMENTS-PAPER-AR.md) / [`papers/MEASUREMENTS-PAPER-EN.md`](papers/MEASUREMENTS-PAPER-EN.md) — قوانين تُنبئ بها قبل أن تُرى: قياسات الدوائر المقفولة في ورقة واحدة.
- [`papers/ALPHA-PAPER-AR.md`](papers/ALPHA-PAPER-AR.md) / [`papers/ALPHA-PAPER-EN.md`](papers/ALPHA-PAPER-EN.md) — ورقة ألفا الواحدة.
- [`papers/QUESTION-MAP-AR.md`](papers/QUESTION-MAP-AR.md) / [`papers/QUESTION-MAP-EN.md`](papers/QUESTION-MAP-EN.md) — الورقة المضادة: خريطة نطاقات السؤال.
- [`papers/COUNTER-PAPER-AR.md`](papers/COUNTER-PAPER-AR.md) / [`papers/COUNTER-PAPER-EN.md`](papers/COUNTER-PAPER-EN.md) — الورقة المضادة، صورتها الأولى.
- [`papers/REJECTED-KEY-PAPER-AR.md`](papers/REJECTED-KEY-PAPER-AR.md) / [`papers/REJECTED-KEY-PAPER-EN.md`](papers/REJECTED-KEY-PAPER-EN.md) — المفتاح المرفوض يتذكّر صانعه: السفينة والمفتاح والأرشيف، التعرّف قبل إعادة الفحص.
- [`receivers/`](receivers/) — انتقال المعرفة بين المستقبِلين، مقيسًا عند المستقبِل: ما حُسم (V₁ − V₀ = G − H)، وما بقي في المرة التالية حين لا يذكّر أحد، وما يكشفه وصف المستقبِل نفسه — أثر الاستقبال معرفةً تعود إلى المرسِل. ابدأ بـ[مقدمة الأوراق](receivers/README.md).

## الدوائر

- [`CIRCLE-1-DOOR-LAW-AR.md`](CIRCLE-1-DOOR-LAW-AR.md) / [`CIRCLE-1-DOOR-LAW-EN.md`](CIRCLE-1-DOOR-LAW-EN.md) — الدائرة 1: قانون الباب، مقفولة.
- [`CIRCLE-2-POISSON-AR.md`](CIRCLE-2-POISSON-AR.md) / [`CIRCLE-2-POISSON-EN.md`](CIRCLE-2-POISSON-EN.md) — الدائرة 2: بواسون عند الباب.
- [`CIRCLE-3-EFFORT-AR.md`](CIRCLE-3-EFFORT-AR.md) / [`CIRCLE-3-EFFORT-EN.md`](CIRCLE-3-EFFORT-EN.md) — الدائرة 3: الجهد.
- [`CIRCLE-4-DISTANCE-AR.md`](CIRCLE-4-DISTANCE-AR.md) / [`CIRCLE-4-DISTANCE-EN.md`](CIRCLE-4-DISTANCE-EN.md) — الدائرة 4: المسافة بين السؤالين.
- [`CIRCLE-5-RIVER-AR.md`](CIRCLE-5-RIVER-AR.md) / [`CIRCLE-5-RIVER-EN.md`](CIRCLE-5-RIVER-EN.md) — الدائرة 5: النهر والرقم الثاني.
- [`CIRCLE-6-SAT-AR.md`](CIRCLE-6-SAT-AR.md) / [`CIRCLE-6-SAT-EN.md`](CIRCLE-6-SAT-EN.md) — الدائرة 6: قانون الباب في SAT.
- [`CIRCLE-7-CANDIDATE-AR.md`](CIRCLE-7-CANDIDATE-AR.md) / [`CIRCLE-7-CANDIDATE-EN.md`](CIRCLE-7-CANDIDATE-EN.md) — الدائرة 7: الخوارزمية المرشحة.

## البرهنة الشكلية

- [`lean/`](lean/) — قطعة صغيرة مقاسة في Lean 4: التباين الشرطي نظرية، والمفتاح المزروع يُعدّ، وعامل القاسم المشترك، وتعريفات القصور. والمفتوح مكتوب كمفتوح هناك.

## العمل السابق

المستودعات السابقة كانت أطروحات غير مكتملة على الطريق إلى هذا. تبقى كما كُتبت. وهذا المستودع هو الطرح النهائي.

جرّبوه مرة، وناقشوه مع علماء وباحثين تثقون بهم، وارجعوا بما تجدون. هذه الدعوة هنا، مرة واحدة.

- [experiments/README.md](experiments/README.md) — فهرس التجارب 01–19، سطر لكل تجربة.
- [papers/seven-words/kora-extraction-20261230.zip](papers/seven-words/kora-extraction-20261230.zip) — *Seven Words, One River*، حزمة استخراج كُرة.
- [README.md](README.md) — الصفحة الأمامية بالإنجليزية.

مستودع مرتبط: [P-vs-NP](https://github.com/taitin916/P-vs-NP) — الباب: الأطروحة والورقتان والمقال الختامي.

---

## ملاحظة

هذه ليست محاولة لكسب اي جائزة.. هذه محاولة لنشر العلم والمنفعة للانسانية وليس اكثر.

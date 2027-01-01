# Phase 3: base model before training (measured 2026-12-31)

Model: Qwen/Qwen3.5-2B, revision 15852e8c16360a2fea060d615a32b45270f8a8fc, GGUF Q8_0, Ollama 0.40.26 on the laptop CPU.
Temperature 0, thinking off, no JSON forcing. Invalid JSON counts as wrong.

## Prompt choice (validation, 200 messages)

| Prompt | Accuracy | Macro F1 | Valid JSON |
|---|---|---|---|
| a_short | 51.0% | 50.4% | 100.0% |
| b_rules | 73.0% | 73.0% | 100.0% |
| c_rules_examples | 78.0% | 78.0% | 100.0% |

Chosen: c_rules_examples (best macro F1). The test set was run once, with this prompt.

## Test result (400 messages)

- Accuracy 74.5% (95% range about 70.0% to 78.5%)
- Macro F1 74.8%
- Valid JSON 100.0%
- Tricky messages 63.0%, normal 78.3%
- Arabic in Latin letters only: 12 of 28 correct
- Median time 0.76 s per message

| Action | F1 |
|---|---|
| order | 80.8% |
| cancel | 72.9% |
| track | 82.6% |
| ask_human | 73.4% |
| other | 64.3% |

| Language | Accuracy |
|---|---|
| gulf | 70.0% |
| egy | 68.8% |
| msa | 80.0% |
| en | 87.5% |
| mix | 66.2% |

## All 102 mistakes

These are for reporting only. They must not be used to change the training data or the prompt.

| Message | Correct | Model said | Language |
|---|---|---|---|
| غيرت my mind | cancel | ask_human | mix |
| مرحبا الغيت طلبي بالغلط ابي اطلبة من جديد | order | ask_human | gulf |
| هل ينااسب البنطلون طفلاً عمره خمس سنوات؟ | other | ask_human | msa |
| لقد غيرت رأيي مع الشكر | cancel | other | msa |
| مساء الخير، العررض بتاع القطعتين ده، انا هاخده شكرا | order | other | egy |
| الطيار قرب ولا لسه بعيد | track | other | egy |
| ودي بمصباح هدية لاختي جهزوه لي | order | ask_human | gulf |
| كم الثمن؟ لا بأس، سآخذ ثلاثة | order | other | msa |
| el mandoob kan rude awy ma3aya | ask_human | cancel | mix |
| هبقى اطلب حاجة تانية بعدين، دلوقتي الغي ده بس | cancel | order | egy |
| how to cancel؟ ابي الغيه اليحن شكرا | cancel | ask_human | mix |
| ghayart rayi la tersloon el talab | cancel | other | mix |
| زي بتاع صاحبتي بالظبط، عايزه منه | order | ask_human | egy |
| غلطان بالرقم اسف | other | ask_human | gulf |
| ابي ال bundle offer حق القطعتين | order | other | mix |
| خُصم المبلغ من بطاقتي مرتين | ask_human | cancel | msa |
| سلام عليكم، غالي بس عاجبني، ماشي نزله | order | other | egy |
| khalas ma abeeh | cancel | other | mix |
| طلبت بالغلط ابي الغيه قبل لا ينشحن | cancel | ask_human | gulf |
| hafakar w arod 3alek | other | order | mix |
| 3ayez azaewd 7aga 3ala order 629617 abl ma yetshe7en | ask_human | track | mix |
| ماتتعبوش نفسكم وتوصلوه | cancel | ask_human | egy |
| كم سعره؟ مو مهم خلاص ابي ثلاث حبات | order | other | gulf |
| that's expensvie thank you | other | ask_human | en |
| mabi shirt wagfo el talab | cancel | order | mix |
| القوا الغوه قبل ما يخرج من المخزن | cancel | other | egy |
| لو طلبت ورجعت في كلامي ينفع الغي | other | cancel | egy |
| غالي شوي بس يستاهل، نزلوه باسسمي | order | ask_human | gulf |
| يعطيكم العافية، هل المعطف قطن اصلي | other | ask_human | gulf |
| void order 542429 | cancel | order | en |
| هلا، في اخبار عن اغراضي؟ | track | other | gulf |
| مفيش اخببار عن حاجتي | track | other | egy |
| يا فندم الشن للقاهرة بكام | other | cancel | egy |
| بلاش تجهزوا طلبي | cancel | other | egy |
| salam tax invoice باسم الشركة لطلب 658092 please | ask_human | other | mix |
| sign me up for the 2 for 1 deal | order | other | en |
| ما اسم شركة الشحن التي تنقل طلبي | track | ask_human | msa |
| الححذاء ينفع لطفل خمس سنين؟ | other | ask_human | egy |
| السلام عليكم سأطلب شيئاً آخر لاحقاً، أما هذا فألوغه | cancel | other | msa |
| تحية طيبة، أريد الاستفادة من عرض القطعتين، سلوني فيه | order | other | msa |
| غيرت رايي | cancel | ask_human | gulf |
| salam، driver قريب مني ولا بعيد شكرا | track | other | mix |
| هذا باهظ المن | other | ask_human | msa |
| dafa3t w el order mesh zaher | ask_human | order | mix |
| ناقص قطعة من طلبي 544429 | ask_human | track | gulf |
| 3andy shakwa 3ala el driver | ask_human | track | mix |
| بعد اذنك، طلبت بالغلط، الغيه قبل ما يتشحن | cancel | ask_human | egy |
| هونت عن الشراء شيلوا طلبي | cancel | track | gulf |
| emta haywsal perfume elly talabto | track | order | mix |
| موافق على السعر توكلوا على الله | order | other | gulf |
| talabt youm Monday w lesa magash thanks | track | other | mix |
| hello، fe akhbar 3an my stuff? | track | other | mix |
| el mnadoob gay emta | track | other | mix |
| وقفلي توصيل القاهرة مش عايز الحاجة | cancel | other | egy |
| يا فندم بكام؟ مش مهم هاخد تلاتة | order | cancel | egy |
| no bot please، ابي انساان | ask_human | cancel | mix |
| ازاي الغي الاوردر؟ عايز الغية دلوقتي | cancel | track | egy |
| انا قررت خلاص هشتريه | order | cancel | egy |
| اي شركة توصيل معها طلبي وكم رقم البوليصة | track | ask_human | gulf |
| abgha alghy el talab 806647 thanks | cancel | order | mix |
| سلام عليكم، غيرت رأيي | cancel | ask_human | egy |
| مستني الريفند من اسبوعين | ask_human | track | egy |
| نفس طلبي اللي قبل عيدوه لي | order | cancel | gulf |
| أريد مثل الذي اشترته صديقتي تماماً | order | ask_human | msa |
| تحية طيبة أعيدوا إرسال نفس الطلب السابق كطلب جديد | order | other | msa |
| ما المقاسات المتوفرة من الحذاء | other | ask_human | msa |
| no need توصصلونه | cancel | track | mix |
| do you have the teapot in black | other | ask_human | en |
| وش مقاسات المعطف الموجوده | other | ask_human | gulf |
| معلش النمره غلط | other | ask_human | egy |
| مرحبا، مو فاهم علي، في احد حقيقى هنا؟ | ask_human | other | gulf |
| مابي اكمل اطلب اللي مسوينه باسمي | cancel | ask_human | gulf |
| سلام، can't pay دلوقتي، الغي الاوردر | cancel | ask_human | mix |
| ordered بالغلط، الغوة before shipping | cancel | ask_human | mix |
| اذا طلبت وغيرت رايي اقدر الغي؟ | other | ask_human | gulf |
| لا تتعبون عمركم وتوصلونه | cancel | other | gulf |
| مرحباً كيف أتعني بالحذاء وأغسله؟ | other | ask_human | msa |
| if i order and change my mind, can i cancel? | other | ask_human | en |
| طالب من يوم السبت ولسه ماجاش | track | other | egy |
| السايق قريب مني ولا بعيد | track | other | gulf |
| متى يصدر الطارز الجديد؟ | other | track | msa |
| هل من اخبار عن أغراضي؟ | track | other | msa |
| يعطيكم العافية باقي قيد التجيهز ولا تحرك | track | ask_human | gulf |
| don't botheer delivering it | cancel | other | en |
| يعطيكم العافية، الحذاء يناب عمر سنتين؟ | other | ask_human | gulf |
| salam kam el se3r? mesh mohem hakhod talata 🙏 | order | other | mix |
| الجاكيت خامته ايه | other | ask_human | egy |
| يا فندم ده غالي قوي 🙏 | other | cancel | egy |
| Hello how much? whatever, give me three thanks | order | other | en |
| hello law mawaslesh Sunday hal3'eeh, howa feen | track | other | mix |
| Is the coat real cotton | other | ask_human | en |
| khalas ettafa2na, eb3ato 3ala Jeddah | order | track | mix |
| Which sizes does the sweatter come in | other | ask_human | en |
| new modle متى ينزل | other | track | mix |
| el modeer mawgood? 3ayez akalmo | ask_human | other | mix |
| هل تقبلون الدفع بالتقسيط؟ | other | ask_human | msa |
| تكفون الغوه قبل لا يطلع المندوب | cancel | ask_human | gulf |
| هيجي النهاردة ولا بكرة | track | other | egy |
| خلاص ما ابيه | cancel | other | gulf |
| Hi as soon as my size is back, buy it for me | order | ask_human | en |
| إذا طلبت ثم غيرت رأيي، هل يُسمح بالإلغاء | other | ask_human | msa |
| الاوردر اتسسجل مرتين شيل واحد تسلموا | cancel | track | egy |

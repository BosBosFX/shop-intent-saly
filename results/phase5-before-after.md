# Before and after training (test messages: 400)

Same messages, prompt (`c_rules_examples.txt`) and scoring. Before: `qwen35-2b-base-q8`. After: `saly-run1-q8`.

| % | Before | After | Change |
|---|---|---|---|
| Accuracy | 74.5 | 82.2 | +7.8 |
| Macro F1 | 74.8 | 82.3 | +7.5 |
| Valid JSON | 100.0 | 100.0 | +0.0 |
| F1 order | 80.8 | 87.3 | +6.5 |
| F1 cancel | 72.9 | 77.5 | +4.6 |
| F1 track | 82.6 | 83.7 | +1.1 |
| F1 ask_human | 73.4 | 81.9 | +8.5 |
| F1 other | 64.3 | 81.0 | +16.6 |
| Accuracy gulf | 70.0 | 81.2 | +11.3 |
| Accuracy egy | 68.8 | 82.5 | +13.7 |
| Accuracy msa | 80.0 | 90.0 | +10.0 |
| Accuracy en | 87.5 | 95.0 | +7.5 |
| Accuracy mix | 66.2 | 62.5 | -3.7 |
| normal | 78.3 | 85.3 | +7.0 |
| tricky | 63.0 | 73.0 | +10.0 |

Correct: 298 → 329 of 400. Likely range (95%): 70.0–78.5% → 78.2–85.7%.
Fixed by training: 64. Newly wrong: 33. Chance of a gap this big by luck (McNemar): p = 0.0022.
Median seconds per message: 0.76 → 0.751.

## Confusion table after training

| Correct ↓ / said → | order | cancel | track | ask_human | other | INVALID |
|---|---|---|---|---|---|---|
| order | 69 | 2 | 2 | 4 | 3 | 0 |
| cancel | 2 | 62 | 3 | 10 | 3 | 0 |
| track | 2 | 8 | 64 | 0 | 6 | 0 |
| ask_human | 1 | 4 | 2 | 68 | 5 | 0 |
| other | 4 | 4 | 2 | 4 | 66 | 0 |

## All 71 mistakes after training

| ID | Message | Correct | Model said | Dialect | Tricky | Newly wrong |
|---|---|---|---|---|---|---|
| test-0026 | el mandoob kan rude awy ma3aya | ask_human | cancel | mix |  |  |
| test-0072 | 3ayez azaewd 7aga 3ala order 629617 abl ma yetshe7en | ask_human | cancel | mix | yes |  |
| test-0154 | dafa3t w el order mesh zaher | ask_human | cancel | mix |  |  |
| test-0190 | no bot please، ابي انساان | ask_human | cancel | mix |  |  |
| test-0043 | انخصم المبلغ من بطاقتي مرتين | ask_human | order | gulf |  | yes |
| test-0039 | hi، dress فيه قطع في القماش | ask_human | other | mix |  | yes |
| test-0120 | salam tax invoice باسم الشركة لطلب 658092 please | ask_human | other | mix |  |  |
| test-0148 | احتاج فاتورة ضريبية باسم شركتي للطلب 221542 | ask_human | other | msa |  | yes |
| test-0245 | my card انخصم منها مرتين | ask_human | other | mix |  | yes |
| test-0396 | I need a tax invoice in my company name for 890569 | ask_human | other | en |  | yes |
| test-0165 | 3andy shakwa 3ala el driver | ask_human | track | mix |  |  |
| test-0203 | مستني الريفند من اسبوعين | ask_human | track | egy |  |  |
| test-0001 | غيرت my mind | cancel | ask_human | mix | yes |  |
| test-0028 | هبقى اطلب حاجة تانية بعدين، دلوقتي الغي ده بس | cancel | ask_human | egy | yes |  |
| test-0035 | hello، don't ship الطلب غيرت رايي thanks | cancel | ask_human | mix |  | yes |
| test-0112 | لا ترسلون الطلب خلاص غيرت رايي | cancel | ask_human | gulf |  | yes |
| test-0140 | غيرت رايي | cancel | ask_human | gulf | yes |  |
| test-0189 | تم تسجيل الطلب مرتين، احذفوا أحدهما | cancel | ask_human | msa |  | yes |
| test-0199 | سلام عليكم، غيرت رأيي | cancel | ask_human | egy | yes |  |
| test-0262 | مابي اكمل اطلب اللي مسوينه باسمي | cancel | ask_human | gulf |  |  |
| test-0385 | salam my order duplicated، شيولا واحد | cancel | ask_human | mix |  | yes |
| test-0388 | الاوردر اتسسجل مرتين شيل واحد تسلموا | cancel | ask_human | egy |  |  |
| test-0138 | السلام عليكم سأطلب شيئاً آخر لاحقاً، أما هذا فألوغه | cancel | order | msa | yes |  |
| test-0226 | no need توصصلونه | cancel | order | mix | yes |  |
| test-0010 | لقد غيرت رأيي مع الشكر | cancel | other | msa | yes |  |
| test-0073 | ماتتعبوش نفسكم وتوصلوه | cancel | other | egy | yes |  |
| test-0284 | لا تتعبون عمركم وتوصلونه | cancel | other | gulf | yes |  |
| test-0087 | ابطلت، رجعوا الطلب من السيستملا يتتشحن | cancel | track | gulf |  | yes |
| test-0317 | don't botheer delivering it | cancel | track | en | yes |  |
| test-0366 | تكفون الغوه قبل لا يطلع المندوب | cancel | track | gulf |  |  |
| test-0041 | زي بتاع صاحبتي بالظبط، عايزه منه | order | ask_human | egy | yes |  |
| test-0064 | el order el awel 7elw awy, 3ayez kaman shirt | order | ask_human | mix |  | yes |
| test-0097 | غالي شوي بس يستاهل، نزلوه باسسمي | order | ask_human | gulf | yes |  |
| test-0207 | أريد مثل الذي اشترته صديقتي تماماً | order | ask_human | msa | yes |  |
| test-0108 | decided خلاص هاخد الكبير | order | cancel | mix |  | yes |
| test-0192 | انا قررت خلاص هشتريه | order | cancel | egy |  |  |
| test-0150 | ممكنتعملي reserve لششاحن وهعدي استلمه | order | other | mix |  | yes |
| test-0177 | موافق على السعر توكلوا على الله | order | other | gulf |  |  |
| test-0234 | ابي اكمل عملية الشراء وش الخطوة الجاية 🙏 | order | other | gulf |  | yes |
| test-0053 | سلام عليكم، غالي بس عاجبني، ماشي نزله | order | track | egy | yes |  |
| test-0256 | sajjel talab jadeed coat tawseel Jeddah | order | track | mix |  | yes |
| test-0045 | غلطان بالرقم اسف | other | ask_human | gulf |  |  |
| test-0231 | salam law talabt w ghayart ra2yy a2dar alghy? 🙏 | other | ask_human | mix | yes | yes |
| test-0251 | sorry wrong number | other | ask_human | en |  | yes |
| test-0252 | معلش النمره غلط | other | ask_human | egy |  |  |
| test-0022 | hi da ghaly awy | other | cancel | mix | yes | yes |
| test-0090 | لو طلبت ورجعت في كلامي ينفع الغي | other | cancel | egy | yes |  |
| test-0282 | اذا طلبت وغيرت رايي اقدر الغي؟ | other | cancel | gulf | yes |  |
| test-0387 | إذا طلبت ثم غيرت رأيي، هل يُسمح بالإلغاء | other | cancel | msa | yes |  |
| test-0070 | hafakar w arod 3alek | other | order | mix | yes |  |
| test-0268 | هفكر وارد عليك | other | order | egy | yes | yes |
| test-0297 | fe wazayef 3andoko | other | order | mix |  | yes |
| test-0360 | btes2balo visa wala cash bas | other | order | mix |  | yes |
| test-0269 | الماتش النهاردة الساعة كام | other | track | egy |  | yes |
| test-0353 | new modle متى ينزل | other | track | mix |  |  |
| test-0030 | أين طلبي؟ إن كان سيتاخر فألغوه | track | cancel | msa | yes | yes |
| test-0058 | wain el talab? if late الغوه 🙏 | track | cancel | mix | yes | yes |
| test-0149 | سلام عليكم، الاوردر فين؟ لو هيتأخر الغيه | track | cancel | egy | yes | yes |
| test-0175 | emta haywsal perfume elly talabto | track | cancel | mix |  |  |
| test-0178 | talabt youm Monday w lesa magash thanks | track | cancel | mix |  |  |
| test-0337 | wain talabi | track | cancel | mix |  | yes |
| test-0344 | وين طلبي؟ اذا بيتأخر الغوه | track | cancel | gulf | yes | yes |
| test-0394 | fen el order beta3y | track | cancel | mix |  | yes |
| test-0181 | el mnadoob gay emta | track | order | mix |  |  |
| test-0335 | hello law mawaslesh Sunday hal3'eeh, howa feen | track | order | mix | yes |  |
| test-0048 | اووردر مدام نجلاء وصل لفين | track | other | egy |  | yes |
| test-0136 | out for delivery من الصبح، كم ساعة باقي شكرا | track | other | mix |  | yes |
| test-0144 | وصلتني رسالة بأن الطلب خرج للتوصيل، كم سيستغرق؟ شكراً | track | other | msa |  | yes |
| test-0246 | الشحنة وصلت ارياضولا للحين | track | other | gulf |  | yes |
| test-0306 | السايق قريب مني ولا بعيد | track | other | gulf |  |  |
| test-0386 | got a text that it's out for delivery, how many hours | track | other | en |  | yes |

## Notes (measured 2027-01-01)

- Adapter: checkpoint 88 of run1, trained on a Colab T4. GGUF Q8_0 in Ollama 0.40.26, laptop CPU.
- Conversion check: 199 of 200 validation answers are the same as on Colab (87.0% here, 86.5% on Colab).
- Arabic written only in Latin letters: 12 of 28 before, 11 of 28 after. The training data has 48 such messages (of 1,400) from 17 patterns.
- All 20 groups of tricky test messages are kinds that the training data does not contain (groups were kept whole in one split).
  The tricky score therefore measures new kinds of tricky message.
- "Where is it? If late, cancel it" (`track`): 5 of 5 before, 1 of 5 after. The training data has no message of this kind.
- "If I order and change my mind, can I cancel?" (`other`): 1 of 5 before and after.
- The test messages are synthetic. Real customers may write differently.
- These test mistakes have now been seen. A later version that fixes them needs new test messages for a fair score.

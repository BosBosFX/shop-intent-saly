# Before and after training (test messages: 400)

Same messages, prompt (`c_rules_examples.txt`) and scoring. Before: `qwen35-2b-base-q8`. After: `saly-Q5_K_M`.

| % | Before | After | Change |
|---|---|---|---|
| Accuracy | 74.5 | 82.0 | +7.5 |
| Macro F1 | 74.8 | 82.0 | +7.2 |
| Valid JSON | 100.0 | 100.0 | +0.0 |
| F1 order | 80.8 | 88.2 | +7.4 |
| F1 cancel | 72.9 | 78.2 | +5.3 |
| F1 track | 82.6 | 83.1 | +0.5 |
| F1 ask_human | 73.4 | 80.7 | +7.3 |
| F1 other | 64.3 | 79.8 | +15.4 |
| Accuracy gulf | 70.0 | 81.2 | +11.3 |
| Accuracy egy | 68.8 | 80.0 | +11.3 |
| Accuracy msa | 80.0 | 90.0 | +10.0 |
| Accuracy en | 87.5 | 92.5 | +5.0 |
| Accuracy mix | 66.2 | 66.2 | +0.0 |
| normal | 78.3 | 86.7 | +8.3 |
| tricky | 63.0 | 68.0 | +5.0 |

Correct: 298 → 328 of 400. Likely range (95%): 70.0–78.5% → 77.9–85.5%.
Fixed by training: 60. Newly wrong: 30. Chance of a gap this big by luck (McNemar): p = 0.0021.
Median seconds per message: 0.76 → 0.644.

## Confusion table after training

| Correct ↓ / said → | order | cancel | track | ask_human | other | INVALID |
|---|---|---|---|---|---|---|
| order | 71 | 1 | 1 | 5 | 2 | 0 |
| cancel | 3 | 61 | 4 | 10 | 2 | 0 |
| track | 1 | 7 | 64 | 2 | 6 | 0 |
| ask_human | 0 | 3 | 3 | 69 | 5 | 0 |
| other | 6 | 4 | 2 | 5 | 63 | 0 |

## All 72 mistakes after training

| ID | Message | Correct | Model said | Dialect | Tricky | Newly wrong |
|---|---|---|---|---|---|---|
| test-0026 | el mandoob kan rude awy ma3aya | ask_human | cancel | mix |  |  |
| test-0154 | dafa3t w el order mesh zaher | ask_human | cancel | mix |  |  |
| test-0190 | no bot please، ابي انساان | ask_human | cancel | mix |  |  |
| test-0039 | hi، dress فيه قطع في القماش | ask_human | other | mix |  | yes |
| test-0120 | salam tax invoice باسم الشركة لطلب 658092 please | ask_human | other | mix |  |  |
| test-0148 | احتاج فاتورة ضريبية باسم شركتي للطلب 221542 | ask_human | other | msa |  | yes |
| test-0245 | my card انخصم منها مرتين | ask_human | other | mix |  | yes |
| test-0396 | I need a tax invoice in my company name for 890569 | ask_human | other | en |  | yes |
| test-0072 | 3ayez azaewd 7aga 3ala order 629617 abl ma yetshe7en | ask_human | track | mix | yes |  |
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
| test-0388 | الاوردر اتسسجل مرتين شيل واحد تسلموا | cancel | ask_human | egy |  |  |
| test-0391 | changed my mind | cancel | ask_human | en | yes | yes |
| test-0138 | السلام عليكم سأطلب شيئاً آخر لاحقاً، أما هذا فألوغه | cancel | order | msa | yes |  |
| test-0226 | no need توصصلونه | cancel | order | mix | yes |  |
| test-0385 | salam my order duplicated، شيولا واحد | cancel | order | mix |  | yes |
| test-0010 | لقد غيرت رأيي مع الشكر | cancel | other | msa | yes |  |
| test-0284 | لا تتعبون عمركم وتوصلونه | cancel | other | gulf | yes |  |
| test-0073 | ماتتعبوش نفسكم وتوصلوه | cancel | track | egy | yes |  |
| test-0087 | ابطلت، رجعوا الطلب من السيستملا يتتشحن | cancel | track | gulf |  | yes |
| test-0317 | don't botheer delivering it | cancel | track | en | yes |  |
| test-0366 | تكفون الغوه قبل لا يطلع المندوب | cancel | track | gulf |  |  |
| test-0041 | زي بتاع صاحبتي بالظبط، عايزه منه | order | ask_human | egy | yes |  |
| test-0064 | el order el awel 7elw awy, 3ayez kaman shirt | order | ask_human | mix |  | yes |
| test-0097 | غالي شوي بس يستاهل، نزلوه باسسمي | order | ask_human | gulf | yes |  |
| test-0204 | نفس طلبي اللي قبل عيدوه لي | order | ask_human | gulf |  |  |
| test-0207 | أريد مثل الذي اشترته صديقتي تماماً | order | ask_human | msa | yes |  |
| test-0192 | انا قررت خلاص هشتريه | order | cancel | egy |  |  |
| test-0177 | موافق على السعر توكلوا على الله | order | other | gulf |  |  |
| test-0234 | ابي اكمل عملية الشراء وش الخطوة الجاية 🙏 | order | other | gulf |  | yes |
| test-0053 | سلام عليكم، غالي بس عاجبني، ماشي نزله | order | track | egy | yes |  |
| test-0045 | غلطان بالرقم اسف | other | ask_human | gulf |  |  |
| test-0079 | that's expensvie thank you | other | ask_human | en | yes |  |
| test-0231 | salam law talabt w ghayart ra2yy a2dar alghy? 🙏 | other | ask_human | mix | yes | yes |
| test-0251 | sorry wrong number | other | ask_human | en |  | yes |
| test-0252 | معلش النمره غلط | other | ask_human | egy |  |  |
| test-0022 | hi da ghaly awy | other | cancel | mix | yes | yes |
| test-0090 | لو طلبت ورجعت في كلامي ينفع الغي | other | cancel | egy | yes |  |
| test-0282 | اذا طلبت وغيرت رايي اقدر الغي؟ | other | cancel | gulf | yes |  |
| test-0387 | إذا طلبت ثم غيرت رأيي، هل يُسمح بالإلغاء | other | cancel | msa | yes |  |
| test-0070 | hafakar w arod 3alek | other | order | mix | yes |  |
| test-0187 | ok تمام | other | order | mix | yes | yes |
| test-0268 | هفكر وارد عليك | other | order | egy | yes | yes |
| test-0297 | fe wazayef 3andoko | other | order | mix |  | yes |
| test-0327 | الجاكيت خامته ايه | other | order | egy |  |  |
| test-0360 | btes2balo visa wala cash bas | other | order | mix |  | yes |
| test-0269 | الماتش النهاردة الساعة كام | other | track | egy |  | yes |
| test-0353 | new modle متى ينزل | other | track | mix |  |  |
| test-0111 | مفيش اخببار عن حاجتي | track | ask_human | egy | yes |  |
| test-0134 | stiill packing ولا طلع من المستودع | track | ask_human | mix |  | yes |
| test-0030 | أين طلبي؟ إن كان سيتاخر فألغوه | track | cancel | msa | yes | yes |
| test-0058 | wain el talab? if late الغوه 🙏 | track | cancel | mix | yes | yes |
| test-0149 | سلام عليكم، الاوردر فين؟ لو هيتأخر الغيه | track | cancel | egy | yes | yes |
| test-0175 | emta haywsal perfume elly talabto | track | cancel | mix |  |  |
| test-0180 | hello، fe akhbar 3an my stuff? | track | cancel | mix | yes |  |
| test-0344 | وين طلبي؟ اذا بيتأخر الغوه | track | cancel | gulf | yes | yes |
| test-0394 | fen el order beta3y | track | cancel | mix |  | yes |
| test-0335 | hello law mawaslesh Sunday hal3'eeh, howa feen | track | order | mix | yes |  |
| test-0048 | اووردر مدام نجلاء وصل لفين | track | other | egy |  | yes |
| test-0144 | وصلتني رسالة بأن الطلب خرج للتوصيل، كم سيستغرق؟ شكراً | track | other | msa |  | yes |
| test-0181 | el mnadoob gay emta | track | other | mix |  |  |
| test-0246 | الشحنة وصلت ارياضولا للحين | track | other | gulf |  | yes |
| test-0306 | السايق قريب مني ولا بعيد | track | other | gulf |  |  |
| test-0386 | got a text that it's out for delivery, how many hours | track | other | en |  | yes |

## Notes (measured 2027-01-01)

- This is the official score of the version we use (Q5_K_M, chosen on validation): 82.0%. Q8_0 got 82.3% on the same messages.
- "Seconds per message" in this file was measured while other work was running. Use `phase6-cpu.md` for speed.
- API check: Java gave the same answer as Python on 50 of 50 validation messages with the real model.
- Known mistake, seen again through the API: "وين طلبي؟ اذا بيتأخر الغوه" should be `track`, the model says `cancel`.
  The API marks every `cancel` with `needsConfirmation: true`.

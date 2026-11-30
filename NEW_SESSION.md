# नए session के लिए (copy करके नए session में भेजें)

नीचे वाला पूरा ब्लॉक नए session की पहली message में चिपकाइए, फिर आख़िर में अपना topic लिख दीजिए।

```
इस repo (cinematic-skill) में पहले HANDOFF.md और CLAUDE.md पूरा पढ़ो। उनमें मेरे सारे order लिखे हैं, उन्हीं के हिसाब से काम करो।
saanp/, tut/ (तूतनख़ामुन) और area51/ (एरिया 51, सबसे नया) तैयार reference projects हैं, उनके patterns copy करो।

मैं सिर्फ़ topic दूँगा। उसका मतलब है पूरा package:
1. Research + fact-check (sources fact_notes में), फिर दो अलग स्क्रिप्ट:
   - YouTube फ़िल्म (script.json): पहले YouTube इंट्रो T00_intro ("नमस्कार दोस्तों, आपका स्वागत है" → topic की 1-2 लाइन → "तो चलिए, शुरू करते हैं"), फिर कहानी की 50 लाइनें, 9 टेक, ~3,700-3,900 अक्षर (Viraj की नैचुरल स्पीड पर ~5:18 से 5:30)।
   - रील (reel/script.json): अलग स्क्रिप्ट, अलग रिकॉर्डिंग, 9-11 लाइनें, ~720 अक्षर (~60 सेकंड), सवाल से शुरू, "आप क्या सोचते हैं?" पर ख़त्म।
2. एक ही बार रुको: beats.md भेजो और पूछो कि स्क्रिप्ट मंज़ूर है या नहीं। मैं आवाज़ ख़ुद ElevenLabs पर Viraj से बनाऊँगा।
   इसलिए हर फ़ाइल का एक अलग copy करने लायक ब्लॉक दो (v3 emotion tags के साथ): T00_intro, T01 से T09, और REEL।
3. आवाज़ आने तक बाक़ी सब बना लो: Commons फ़ोटो (15-20), 3D ग्लोब, 2D नक्शा, कम से कम 3-4 3D मॉडल, HyperFrames hero graphics (इंट्रो welcome/topic/go, शुरुआती सवाल, 1-2 quote card, आख़िरी सवाल, रील का सवाल), थंबनेल।
   ज़रूरत हो तो उसी scene का असली वीडियो फ़ुटेज भी (free licence, credit के साथ)।
4. मैं आवाज़ इस तरह भेज सकता हूँ: Greeting (इंट्रो), पूरी कहानी एक ही फ़ाइल में, और Reel। तब पूरी कहानी को एक टेक मानकर split करो (tut/audio/_split जैसे)।
   आवाज़ कभी तेज़ मत करना (1.0x)। फ़िल्म लंबी हो तो पूरी लाइनें हटाओ (film_cut), gap 0.45 से 0.6 सेकंड।
5. Scene (हर लाइन पर उसी को समझाने वाला visual, शांत documentary camera, बोले गए शब्द पर नई चीज़, mood background), हर लाइन का still check करो, 20 सेकंड के test हिस्से render करके देखो, फिर sound, render, captions (फ़िल्म clean, रील highlighter), SRT, share copies, थंबनेल।
6. भेजो: फ़िल्म (captions के साथ), caption-free copy, SRT, रील + SRT, दोनों थंबनेल। फिर commit + push करो (100 MB से बड़ी फ़ाइलें git में नहीं)।
मेरा हर नया order HANDOFF.md और CLAUDE.md में सेव करते जाओ।

Topic: <यहाँ अपना topic लिखें>
```

## बिना आवाज़ वाला MP4 पूरा करने के लिए (30 Nov 2026)

```
पहले ये चलाओ: git fetch origin ccr-961c9e25-hkgvpl && git merge --no-edit FETCH_HEAD
फिर HANDOFF.md का "NOW" हिस्सा पढ़ो ("Silent MP4 render in progress")।
पाँच पल (mod/) की फ़िल्म और रील का बिना आवाज़ वाला MP4 बनाना है, आवाज़ मैं ख़ुद लगाऊँगा।
HANDOFF में लिखे क्रम से चलाओ: berlin 3D recording → HyperFrames render → prep_clips → film render (1920x1080) → reel render (1080x1920)।
फिर मुझे भेजो: film_silent.mp4, reel_silent.mp4, और दोनों timing_sheet.md। फिर commit + push।
1989 का footage न मिले तो इंतज़ार मत करना।
```

## अधूरा काम आगे बढ़ाने के लिए (Turning Points, 30 Nov 2026)

```
पहले ये चलाओ: git fetch origin ccr-961c9e25-hkgvpl && git merge --no-edit FETCH_HEAD
(पिछला सारा काम branch ccr-961c9e25-hkgvpl पर है: mod/ फ़ोल्डर, नए order।)
फिर HANDOFF.md और CLAUDE.md पूरा पढ़ो, ख़ास कर CLAUDE.md का "Visual orders" और HANDOFF.md का 18d, 18e, 18f।

चल रहा topic: "पाँच पल, जिन्होंने दुनिया बदल दी" (World-Changing Turning Points), फ़ोल्डर mod/।
पाँच पल: साराजेवो 1914, पेनिसिलिन 1928, B-59/आर्खिपोव 1962, पेत्रोव 1983, बर्लिन 1989।
स्क्रिप्ट मंज़ूर है (फ़िल्म 38 लाइनें ~4:15, रील 10 लाइनें ~64 s), mod/tools/gen_script.py से बनती है।

अब ये करो:
1. mod/ को CLAUDE.md के "Visual orders" के हिसाब से दोबारा बनाओ:
   - हर अलग लाइन/बात के लिए अलग 3D मॉडल (एक ही 3D clip कई लाइनों पर नहीं, सिर्फ़ उसी जगह/चीज़ की बात हो तब दोबारा)।
   - 3D globe की जगह immersive animated 2D map (globe.json वाले shots हटाओ); सीमा के लिए 2D map, जगह समझाने के लिए 3D।
   - समझाने वाली हर चीज़ (पनडुब्बी, टॉरपीडो, पेट्री डिश, बंकर, कार, दीवार) का high-poly, अच्छे texture वाला 3D मॉडल।
   - हर शब्द पर नया visual, सिर्फ़ text वाला frame नहीं; presentation, background, text style area51/tut से अलग और नया।
2. मेरी आवाज़ आने पर Whisper (open-source, container में) से शब्द-दर-शब्द timing निकालो और उसी पर visual बिठाओ, ताकि आवाज़, text और scene एक साथ चलें।
3. अगर मैं कहूँ "बिना आवाज़ render करो": mod/tools/est_timing.py से अनुमानित timing, फिर film (1920x1080) और reel (1080x1920) का silent MP4 और timing_sheet.md दो।
4. फिर sound, render, captions, SRT, share copies, thumbnails, भेजो, commit + push।
हर नया order HANDOFF.md और CLAUDE.md में सेव करो।
```

## सबसे छोटा version (अब यही काफ़ी है)

```
HANDOFF.md और CLAUDE.md पढ़ो। area51/ सबसे नया reference है। पिछला काम अधूरा हो तो पहले उसे पूरा करो (bash area51/tools/finish.sh)।
Topic: <यहाँ अपना topic लिखें>
```

## छोटा version (अगर बस topic भेजना हो)

`CLAUDE.md` हर session में अपने-आप पढ़ी जाती है, इसलिए नए session में सिर्फ़ topic भेजना भी काफ़ी है।
ऊपर वाला ब्लॉक बस पक्का करने के लिए है कि कोई बात छूटे नहीं।

# -*- coding: utf-8 -*-
import random

# Emergency keywords to trigger warning box
EMERGENCY_KEYWORDS = {
    'en': [
        'chest pain', 'difficulty breathing', 'unconscious', 'heavy bleeding', 
        'stroke', 'heart attack', 'seizure', 'not breathing', 'pregnancy emergency',
        'breathless', 'seizures', 'bleeding heavily', 'heartattack', 'chestpain'
    ],
    'hi': [
        'छाती में दर्द', 'सीने में दर्द', 'सांस लेने में कठिनाई', 'सांस फूलना', 'बेहोश', 
        'बेहोशी', 'खून बहना', 'रक्तस्राव', 'तेज खून बहना', 'लकवा', 'स्ट्रोक', 
        'दिल का दौरा', 'हार्ट अटैक', 'दौरा', 'मिर्गी', 'सांस नहीं', 'गर्भावस्था'
    ],
    'hinglish': [
        'chest pain', 'chestpain', 'seene me dard', 'seene mein dard', 'chhati me dard', 'chhati mein dard',
        'saas lene me dikkat', 'saas lene mein dikkat', 'saas phulna', 'saans lene me takleef', 'saans phulna',
        'behoshi', 'behosh', 'khoon bahna', 'blood bahna', 'blood nikalna', 'lakwa', 'stroke',
        'dil ka daura', 'heart attack', 'heartattack', 'fits', 'mirgi', 'daura',
        'saas nahi aa rahi', 'saans nahi aa rhi', 'pregnancy emergency', 'pregnancy dard'
    ]
}

# Health Tips
HEALTH_TIPS = {
    'en': [
        "Drink clean and safe drinking water. Boil it if municipal water is not available.",
        "Always wash your hands with soap and clean water before meals and after using the toilet.",
        "Sleep for 7-8 hours every night to boost your immunity and overall energy.",
        "Eat a balanced diet with seasonal local fruits, green leafy vegetables, and pulses.",
        "Ensure children and pregnant women complete their routine immunization/vaccination schedule.",
        "Maintain personal and surrounding hygiene to keep mosquitoes and flies away.",
        "Exercise or walk for at least 30 minutes daily to keep your heart healthy.",
        "Avoid self-medication, especially with antibiotics. Always consult a healthcare professional."
    ],
    'hi': [
        "साफ और सुरक्षित पीने का पानी पिएं। यदि सरकारी नल का पानी साफ न हो तो उसे उबाल लें।",
        "भोजन करने से पहले और शौचालय का उपयोग करने के बाद हमेशा साबुन और साफ पानी से हाथ धोएं।",
        "अपनी रोग प्रतिरोधक क्षमता और ऊर्जा बढ़ाने के लिए हर रात 7-8 घंटे की नींद लें।",
        "स्थानीय मौसमी फलों, हरी पत्तेदार सब्जियों और दालों से युक्त संतुलित आहार लें।",
        "सुनिश्चित करें कि बच्चे और गर्भवती महिलाएं अपना नियमित टीकाकरण कार्यक्रम पूरा करें।",
        "मच्छरों और मक्खियों को दूर रखने के लिए व्यक्तिगत और आसपास की स्वच्छता बनाए रखें।",
        "अपने दिल को स्वस्थ रखने के लिए रोजाना कम से कम 30 मिनट व्यायाम करें या टहलें।",
        "बिना डॉक्टर की सलाह के दवाएं (विशेषकर एंटीबायोटिक्स) न लें। हमेशा डॉक्टर से संपर्क करें।"
    ],
    'hinglish': [
        "Saaf pani pijiye. Agar municipal water saaf na ho to ubaal kar pijiye.",
        "Khana khane se pehle aur toilet use karne ke baad sabun aur saaf pani se haath zaroor dhoyein.",
        "Immunity badhane aur active rehne ke liye daily 7-8 ghante ki neend lein.",
        "Apne khane me local seasonal fruits, hari sabziyan aur daalein zaroor shamil karein.",
        "Bachho aur pregnant ladies ka routine vaccination schedule poora karwayein.",
        "Machhar aur makhhiyo ko door rakhne ke liye ghar ke aas-paas safai rakhein.",
        "Heart ko healthy rakhne ke liye daily kam se kam 30 minutes walk ya exercise karein.",
        "Bina doctor ki salah ke khud koi dawa (antibiotics) na lein. Hamesha doctor ko dikhayein."
    ]
}

# Symptom advice dictionary for direct responses
DIRECT_ADVICE = {
    'diarrhea': {
        'en': (
            "### 💧 Guidance for Diarrhea (Loose Motions)\n\n"
            "1. **Rehydration is Critical**: Start taking **ORS (Oral Rehydration Salts)** immediately. "
            "Mix 1 packet of ORS in 1 litre of clean water. Drink after every loose motion.\n"
            "2. **Homemade Fluids**: If ORS is unavailable, drink salted rice water (Kanji), buttermilk, or coconut water.\n"
            "3. **Eat Light Foods**: Have easily digestible foods like bananas, curd-rice, porridge (Khichdi), and apples.\n"
            "4. **Avoid**: Milk products, oily/spicy foods, and sugary drinks.\n"
            "5. **Monitor Signs**: If there is blood in stool, high fever, or severe dehydration (dry mouth, no urine for 6 hours), "
            "visit the nearest Primary Health Centre (PHC) immediately."
        ),
        'hi': (
            "### 💧 दस्त (लूज मोशन) के लिए सलाह\n\n"
            "1. **ओआरएस (ORS) सबसे जरूरी है**: तुरंत **ओआरएस घोल** लेना शुरू करें। "
            "1 लीटर साफ पानी में 1 पैकेट ओआरएस मिलाएं। हर दस्त के बाद थोड़ा-थोड़ा पिएं।\n"
            "2. **घरेलू पेय**: यदि ओआरएस उपलब्ध न हो, तो नमक मिला हुआ मांड (चावल का पानी), छाछ, या नारियल पानी पिएं।\n"
            "3. **हल्का भोजन लें**: आसानी से पचने वाला भोजन जैसे केला, दही-चावल, खिचड़ी या दलिया खाएं।\n"
            "4. **इनसे बचें**: दूध से बने उत्पाद, तैलीय/तीखा भोजन और अत्यधिक मीठे पेय पदार्थों से परहेज करें।\n"
            "5. **लक्षणों पर नजर रखें**: यदि दस्त में खून आए, तेज बुखार हो, या अत्यधिक कमजोरी (प्यास लगना, 6 घंटे से पेशाब न आना) हो, "
            "तो तुरंत नजदीकी प्राथमिक स्वास्थ्य केंद्र (PHC) जाएं।"
        ),
        'hinglish': (
            "### 💧 Diarrhea (Dast / Loose Motions) ke liye Advice\n\n"
            "1. **ORS Sabse Zaroori Hai**: Turant **ORS (Oral Rehydration Salts)** lena shuru karein. "
            "1 packet ORS ko 1 litre saaf pani me milayein. Har dast ke baad thoda-thoda pijiye.\n"
            "2. **Gharelu drinks**: Agar ORS na ho, to namkeen chawal ka pani (mand), chhaach, ya nariyal pani pijiye.\n"
            "3. **Halka khana**: Aaram se pachne wala khana jaise kela, dahi-chawal, khichdi aur daliya khayein.\n"
            "4. **Inse bachein**: Dudh se bani cheezein, oily/teekha khana aur jyada meethe drinks se parhez karein.\n"
            "5. **Doctor se kab milein**: Agar dast me khoon aaye, tej bukhar ho, ya dehydration ho (muh sookhna, 6 ghante se peshab na aana), "
            "to turant nazdiki Primary Health Centre (PHC) ya hospital jayein."
        )
    },
    'vomiting': {
        'en': (
            "### 🤢 Guidance for Vomiting\n\n"
            "1. **Keep Hydrated**: Do not drink a large volume of water at once. Take small, frequent sips of water, ORS, or ginger tea.\n"
            "2. **Stomach Rest**: Avoid eating solid foods for at least 2-3 hours after vomiting. Let your stomach rest.\n"
            "3. **Reintroduce Bland Foods**: Start with small amounts of plain rice, dry toast, crackers, or bananas once vomiting stops.\n"
            "4. **Home Remedies**: Sucking on lemon or ginger can help reduce the feeling of nausea.\n"
            "5. **Medical Help**: If you cannot keep fluids down for over 12-24 hours, or notice blood, visit the PHC immediately."
        ),
        'hi': (
            "### 🤢 उल्टी (वॉमिटिंग) के लिए सलाह\n\n"
            "1. **हाइड्रेटेड रहें**: एक बार में बहुत अधिक पानी न पिएं। पानी, ओआरएस या अदरक की चाय की छोटी-छोटी चुस्कियां लें।\n"
            "2. **पेट को आराम दें**: उल्टी होने के बाद कम से कम 2-3 घंटे तक ठोस भोजन न करें।\n"
            "3. **हल्का भोजन शुरू करें**: उल्टी रुकने पर चावल, सूखी टोस्ट, या केला जैसी हल्की चीजें थोड़ी मात्रा में खाना शुरू करें।\n"
            "4. **घरेलू उपाय**: नींबू चूसने या अदरक का टुकड़ा मुंह में रखने से जी मिचलाना कम हो सकता है।\n"
            "5. **डॉक्टर से कब मिलें**: यदि आप 12-24 घंटों से पानी भी नहीं पचा पा रहे हैं, या उल्टी में खून दिखाई दे, तो तुरंत पीएचसी (PHC) जाएं।"
        ),
        'hinglish': (
            "### 🤢 Vomiting (Ulti) ke liye Advice\n\n"
            "1. **Hydration banaye rakhein**: Ek baar me dher saara pani na pijiye. ORS, pani, ya adrak ki chai ki choti-choti chuskiyan lein.\n"
            "2. **Pet ko aaram dein**: Ulti ke baad kam se kam 2-3 ghante tak thos khana (solid food) na khayein.\n"
            "3. **Halka khana shuru karein**: Ulti rukne par chawal, dry toast, ya kela thodi matra me khana shuru karein.\n"
            "4. **Gharelu Upay**: Nimbu chusne ya adrak ka tukda muh me rakhne se ulti aana band hone me madad milti hai.\n"
            "5. **Doctor se kab milein**: Agar aap 12-24 ghante se pani bhi na pacha pa rahe hon, ya ulti me khoon dikhe, to turant PHC jayein."
        )
    },
    'skin allergy': {
        'en': (
            "### 🔴 Guidance for Skin Allergy / Itching\n\n"
            "1. **Cleanliness**: Wash the affected area gently with clean cool water and mild soap.\n"
            "2. **Soothing**: Apply virgin coconut oil or aloe vera gel to reduce itching and dryness.\n"
            "3. **Cool Compress**: Place a clean, cold damp cloth over the itchy skin for 5-10 minutes.\n"
            "4. **Avoid Scratching**: Keep fingernails short. Scratching can break the skin and cause bacterial infection.\n"
            "5. **Consult Doctor**: If the allergy is spreading rapidly, accompanied by fever, or causes swelling of the lips/eyes, visit the PHC immediately."
        ),
        'hi': (
            "### 🔴 त्वचा की एलर्जी / खुजली के लिए सलाह\n\n"
            "1. **साफ-सफाई**: प्रभावित हिस्से को ठंडे साफ पानी और हल्के साबुन से धीरे से धोएं।\n"
            "2. **राहत के लिए**: खुजली और सूखापन कम करने के लिए शुद्ध नारियल तेल या एलोवेरा जेल लगाएं।\n"
            "3. **ठंडी पट्टी**: खुजली वाली त्वचा पर 5-10 मिनट के लिए साफ, ठंडी गीली पट्टी रखें।\n"
            "4. **खुजलाने से बचें**: नाखूनों को छोटा रखें। खुजलाने से त्वचा छिल सकती है और संक्रमण फैल सकता है।\n"
            "5. **डॉक्टर से मिलें**: यदि एलर्जी तेजी से फैल रही हो, साथ में बुखार हो, या होठों/आंकड़ों में सूजन आ जाए, तो तुरंत अस्पताल जाएं।"
        ),
        'hinglish': (
            "### 🔴 Skin Allergy / Khujli ke liye Advice\n\n"
            "1. **Safai**: Allergy wali jagah ko thande saaf pani aur halke sabun se dhoyein.\n"
            "2. **Aaram ke liye**: Khujli aur dryness kam karne ke liye nariyal tel (coconut oil) ya aloe vera gel lagayein.\n"
            "3. **Thandi patti**: Khujli wale hisse par 5-10 minutes tak thanda gila kapda rakhein.\n"
            "4. **Khujlane se bachein**: Nails chhote rakhein. Khujlane se skin chhil sakti hai aur infection badh sakta hai.\n"
            "5. **Doctor se milein**: Agar allergy bohot tezi se faile, saath me bukhar ho, ya chehre aur hooth par sujan aaye, to turant hospital jayein."
        )
    },
    'weakness': {
        'en': (
            "### 🔋 Guidance for General Weakness / Fatigue\n\n"
            "1. **Nutritious Diet**: Eat iron-rich and protein-rich foods like green leafy vegetables, jaggery, roasted chana, pulses, and milk.\n"
            "2. **Hydration**: Drink sufficient fluids like buttermilk, coconut water, lemon water, or clean water.\n"
            "3. **Proper Rest**: Sleep at least 7-8 hours. Avoid heavy physical work for a few days.\n"
            "4. **Electrolyte balance**: Try drinking a glass of ORS water or lemonade to recover energy.\n"
            "5. **Checkup**: Weakness can be due to anemia (low hemoglobin), low blood pressure, or low sugar. If it persists, get tested at the PHC."
        ),
        'hi': (
            "### 🔋 सामान्य कमजोरी और थकान के लिए सलाह\n\n"
            "1. **पौष्टिक आहार**: आयरन और प्रोटीन से भरपूर चीजें जैसे हरी पत्तेदार सब्जियां, गुड़, भुना चना, दालें और दूध लें।\n"
            "2. **तरल पदार्थ**: छाछ, नारियल पानी, नींबू पानी या साफ पानी पर्याप्त मात्रा में पिएं।\n"
            "3. **पर्याप्त आराम**: कम से कम 7-8 घंटे सोएं। कुछ दिनों के लिए भारी शारीरिक काम से बचें।\n"
            "4. **ताकत के लिए**: ऊर्जा वापस पाने के लिए एक गिलास ओआरएस (ORS) या शिकंजी पीकर देखें।\n"
            "5. **जांच कराएं**: कमजोरी खून की कमी (एनीमिया), निम्न रक्तचाप या शुगर कम होने से हो सकती है। लंबे समय तक रहने पर अस्पताल में जांच कराएं।"
        ),
        'hinglish': (
            "### 🔋 Weakness (Kamzori aur Thakan) ke liye Advice\n\n"
            "1. **Paushtik Aahar**: Iron aur protein rich khana khayein jaise hari sabziyan, gud, bhuna chana, daal aur dudh.\n"
            "2. **Taral Padarth**: Chhaach, nariyal pani, nimbu pani ya saaf pani khoob pijiye.\n"
            "3. **Pura Aaram**: Daily kam se kam 7-8 ghante soyein. Kuch dino ke liye bhaari kaam na karein.\n"
            "4. **Taqat ke liye**: Energy wapas paane ke liye ek glass ORS ya nimbu pani pijiye.\n"
            "5. **Checkup**: Kamzori anemia (khoon ki kami), low BP ya sugar kam hone se ho sakti hai. Agar thik na ho, to PHC me checkup karwayein."
        )
    },
    'body pain': {
        'en': (
            "### 💪 Guidance for Body Pain / Muscle Ache\n\n"
            "1. **Rest**: Allow your muscles to heal by avoiding strenuous tasks.\n"
            "2. **Warm Compress**: Take a warm bath or use a hot water bag on the aching muscles.\n"
            "3. **Hydration**: Drink warm liquids and plenty of water to help flush out toxins.\n"
            "4. **Stretching**: Perform very light and gentle stretching exercises if it doesn't cause pain.\n"
            "5. **Consultation**: If the body pain is accompanied by high fever, joint swelling, or makes it hard to walk, visit the clinic."
        ),
        'hi': (
            "### 💪 बदन दर्द / मांसपेशियों में दर्द के लिए सलाह\n\n"
            "1. **आराम**: थका देने वाले काम बंद कर मांसपेशियों को ठीक होने का समय दें।\n"
            "2. **गर्म सिकाई**: गुनगुने पानी से नहाएं या दर्द वाले स्थान पर गर्म पानी की थैली से सिकाई करें।\n"
            "3. **हाइड्रेशन**: शरीर को स्वस्थ रखने के लिए गुनगुना पानी और पर्याप्त तरल पदार्थ पिएं।\n"
            "4. **हल्का स्ट्रेचिंग**: यदि दर्द ज्यादा न हो तो शरीर को थोड़ा हिलाएं-डुलाएं और हल्की स्ट्रेचिंग करें।\n"
            "5. **डॉक्टर से मिलें**: यदि बदन दर्द के साथ तेज बुखार हो, जोड़ों में सूजन हो, या चलने-फिरने में कठिनाई हो, तो डॉक्टर को दिखाएं।"
        ),
        'hinglish': (
            "### 💪 Body Pain (Badan Dard) ke liye Advice\n\n"
            "1. **Aaram karein**: Bhaari physical work band karke muscles ko recover hone ka time dein.\n"
            "2. **Garam Sikaai**: Garm pani se nahayein ya dard wali jagah par garm pani ki bottle se sikaai karein.\n"
            "3. **Hydration**: Garm taral padarth (liquid) aur saaf pani pijiye.\n"
            "4. **Light stretching**: Agar dard kam ho to halki stretching karein.\n"
            "5. **Doctor se milein**: Agar badan dard ke saath tej bukhar ho, joints me sujan ho, ya chalne me takleef ho, to doctor ko dikhayein."
        )
    },
    'cold': {
        'en': (
            "### 🤧 Guidance for Cold & Nasal Congestion\n\n"
            "1. **Steam Inhalation**: Inhale steam from a bowl of hot water 2-3 times a day to open blocked nose.\n"
            "2. **Warm Fluids**: Sip warm water, herbal teas, or warm vegetable soup frequently.\n"
            "3. **Salt Water Gargles**: Gargle with warm salt water if you have a sore throat.\n"
            "4. **Keep Warm**: Cover your chest and ears, especially during cold weather or nights.\n"
            "5. **Doctor Consultation**: If symptoms do not improve after 7 days, or if there is ear pain, seek medical advice."
        ),
        'hi': (
            "### 🤧 सर्दी-जुकाम और बंद नाक के लिए सलाह\n\n"
            "1. **भाप लें**: बंद नाक खोलने के लिए दिन में 2-3 बार गर्म पानी के बर्तन से भाप लें।\n"
            "2. **गर्म तरल पदार्थ**: बार-बार गुनगुना पानी, हर्बल काढ़ा या गर्म सूप पिएं।\n"
            "3. **नमक-पानी के गरारे**: यदि गले में खराश या दर्द हो, तो गुनगुने पानी में थोड़ा नमक डालकर गरारे करें।\n"
            "4. **शरीर को गर्म रखें**: विशेष रूप से ठंड के मौसम में या रात को छाती और कानों को ढककर रखें।\n"
            "5. **डॉक्टर की सलाह**: यदि 7 दिनों के बाद भी लक्षणों में सुधार न हो, या कान में दर्द होने लगे, तो डॉक्टर को दिखाएं।"
        ),
        'hinglish': (
            "### 🤧 Cold (Sardi-Zukam) aur Band Naak ke liye Advice\n\n"
            "1. **Bhaap lein (Steam)**: Band naak kholne ke liye din me 2-3 baar garm pani ki bhaap lein.\n"
            "2. **Garm taral padarth**: Bar-bar garm pani, herbal kadha ya garm soup pijiye.\n"
            "3. **Namak ke garare**: Agar gale me dard ya kharash ho, to garm paani me thoda namak daal kar kulla karein.\n"
            "4. **Garmi banaye rakhein**: Thand se bachein. Apni chest aur kaan ko dhak kar rakhein.\n"
            "5. **Doctor se kab milein**: Agar sardi 7 din se thik na ho, ya kaan me dard ho, to doctor se salah lein."
        )
    }
}

# Welcome & Help text
GREETINGS = {
    'en': (
        "Hello! I am your **Rural Health Assistant**.\n\n"
        "I can help you understand common symptoms and provide basic home guidance. "
        "Please select a symptom from the sidebar or type how you are feeling (e.g., 'I have fever' or 'cough').\n\n"
        "⚠️ *Disclaimer: I am an automated assistant and NOT a doctor. I cannot provide medical diagnosis.*"
    ),
    'hi': (
        "नमस्ते! मैं आपका **ग्रामीण स्वास्थ्य सहायक** हूँ।\n\n"
        "मैं आपको सामान्य लक्षणों को समझने और बुनियादी घरेलू सलाह प्रदान करने में मदद कर सकता हूँ। "
        "कृपया साइडबार से कोई लक्षण चुनें या लिखें कि आप कैसा महसूस कर रहे हैं (जैसे, 'मुझे बुखार है' या 'खांसी')।\n\n"
        "⚠️ *अस्वीकरण: मैं एक स्वचालित सहायक हूँ और डॉक्टर नहीं हूँ। मैं चिकित्सा निदान प्रदान नहीं कर सकता।*"
    ),
    'hinglish': (
        "Hello! Main aapka **Rural Health Assistant** hoon.\n\n"
        "Main aapko aam bimariyon ke lakshano ko samajhne aur basic gharelu advice dene me madad kar sakta hoon. "
        "Kripya sidebar se koi lakshan chunein ya type karein ki aap kaisa mehsoos kar rahe hain (jaise, 'mujhe bukhar hai' ya 'cough').\n\n"
        "⚠️ *Disclaimer: Main ek automated assistant hoon aur doctor nahi hoon. Main medical diagnosis nahi de sakta.*"
    )
}

HELP_TEXT = {
    'en': (
        "You can click on any of the **Quick Symptoms** in the sidebar, or simply type your symptom directly (e.g., 'fever', 'headache').\n\n"
        "I will ask a few follow-up questions to understand your condition and provide standard health guidelines.\n\n"
        "🚨 For severe emergencies, please visit the nearest hospital or Primary Health Centre (PHC) immediately."
    ),
    'hi': (
        "आप साइडबार में दिए गए किसी भी **त्वरित लक्षण** पर क्लिक कर सकते हैं, या सीधे अपना लक्षण टाइप कर सकते हैं (जैसे, 'बुखार', 'सिरदर्द')।\n\n"
        "आपकी स्थिति को समझने और सामान्य स्वास्थ्य दिशानिर्देश प्रदान करने के लिए मैं कुछ अनुवर्ती प्रश्न पूछूंगा।\n\n"
        "🚨 गंभीर आपातकालीन स्थिति में, कृपया तुरंत नजदीकी अस्पताल या प्राथमिक स्वास्थ्य केंद्र (PHC) जाएं।"
    ),
    'hinglish': (
        "Aap sidebar me diye gaye kisi bhi **Quick Symptoms** par click kar sakte hain, ya apna lakshan seedhe type kar sakte hain (jaise, 'fever', 'headache').\n\n"
        "Main aapse kuch sawal poochunga taaki aapki condition samajh saku aur basic health advice de saku.\n\n"
        "🚨 Kisi bhi badi emergency ke liye, turant nazdiki hospital ya Primary Health Centre (PHC) jayein."
    )
}

# State management follow-up configurations
FLOWS = {
    'fever': {
        'steps': [
            {
                'key': 'days',
                'q': {
                    'en': "How many days have you had the fever? (e.g., 2 days, 1 week)",
                    'hi': "आपको कितने दिनों से बुखार है? (जैसे, 2 दिन, 1 हफ्ता)",
                    'hinglish': "Aapko kitne dino se bukhar hai? (जैसे, 2 din, 1 week)"
                }
            },
            {
                'key': 'temp',
                'q': {
                    'en': "What is your approximate temperature? (e.g., Normal, 100°F, 103°F/High)",
                    'hi': "आपका अनुमानित तापमान कितना है? (जैसे, सामान्य, 100°F, 103°F/तेज)",
                    'hinglish': "Aapka temperature lagbhag kitna hai? (e.g., Normal, 100°F, 103°F/Tez)"
                }
            },
            {
                'key': 'cough',
                'q': {
                    'en': "Do you also have a cough? (Yes / No)",
                    'hi': "क्या आपको खांसी भी है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko khansi bhi hai? (Haan / Nahi)"
                }
            },
            {
                'key': 'breathing',
                'q': {
                    'en': "Are you experiencing any difficulty breathing? (Yes / No)",
                    'hi': "क्या आपको सांस लेने में कोई तकलीफ हो रही है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko saas lene me koi takleef ho rahi hai? (Haan / Nahi)"
                }
            }
        ]
    },
    'cough': {
        'steps': [
            {
                'key': 'type',
                'q': {
                    'en': "Is it a dry cough or a wet cough (with mucus/phlegm)?",
                    'hi': "यह सूखी खांसी है या बलगम वाली गीली खांसी?",
                    'hinglish': "Dry cough (sookhi khansi) hai ya wet cough (balgam wali)?"
                }
            },
            {
                'key': 'fever',
                'q': {
                    'en': "Do you also have a fever? (Yes / No)",
                    'hi': "क्या आपको बुखार भी है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko bukhar bhi hai? (Haan / Nahi)"
                }
            },
            {
                'key': 'duration',
                'q': {
                    'en': "How long have you had this cough? (e.g., 3 days, 2 weeks)",
                    'hi': "आपको यह खांसी कितने समय से है? (जैसे, 3 दिन, 2 हफ्ते)",
                    'hinglish': "Aapko yeh khansi kitne time se hai? (e.g., 3 din, 2 weeks)"
                }
            }
        ]
    },
    'headache': {
        'steps': [
            {
                'key': 'severity',
                'q': {
                    'en': "Is the headache severe, moderate, or mild?",
                    'hi': "सिरदर्द तेज (गंभीर) है, मध्यम है, या हल्का है?",
                    'hinglish': "Headache bohot tez (severe) hai, normal hai, ya halka hai?"
                }
            },
            {
                'key': 'duration',
                'q': {
                    'en': "Since when have you been experiencing it? (e.g., morning, 2 days)",
                    'hi': "आप इसे कब से महसूस कर रहे हैं? (जैसे, सुबह से, 2 दिनों से)",
                    'hinglish': "Aap ise kab se mehsoos kar rahe hain? (e.g., subah se, 2 din se)"
                }
            },
            {
                'key': 'fever',
                'q': {
                    'en': "Do you also have a fever or neck stiffness? (Yes / No)",
                    'hi': "क्या आपको बुखार या गर्दन में अकड़न भी है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko bukhar ya gardan me akdan bhi hai? (Haan / Nahi)"
                }
            }
        ]
    },
    'stomach_pain': {
        'steps': [
            {
                'key': 'location',
                'q': {
                    'en': "Where is the pain located? (e.g., upper, lower, right side, left side, or whole stomach)",
                    'hi': "दर्द कहाँ पर हो रहा है? (जैसे, ऊपरी पेट, निचला पेट, दाहिनी ओर, बाईं ओर, या पूरे पेट में)",
                    'hinglish': "Dard pet me kis jagah ho raha hai? (e.g., upper stomach, lower, right side, left side, ya pure pet me)"
                }
            },
            {
                'key': 'vomiting',
                'q': {
                    'en': "Are you experiencing any vomiting? (Yes / No)",
                    'hi': "क्या आपको उल्टी भी हो रही है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko ulti bhi ho rahi hai? (Haan / Nahi)"
                }
            },
            {
                'key': 'loose_motion',
                'q': {
                    'en': "Do you have loose motions or diarrhea? (Yes / No)",
                    'hi': "क्या आपको दस्त या लूज मोशन की शिकायत है? (हाँ / नहीं)",
                    'hinglish': "Kya aapko dast ya loose motions ki shikayat hai? (Haan / Nahi)"
                }
            }
        ]
    }
}


def normalize_text(text):
    """Normalize input text by lowercasing and stripping whitespace."""
    if not text:
        return ""
    import string
    t = text.lower().strip()
    for char in string.punctuation:
        t = t.replace(char, ' ')
    return " ".join(t.split())


def detect_language(text):
    """
    Detect if the text is English ('en'), Hindi Devanagari ('hi'), or Hinglish ('hinglish').
    """
    if not text:
        return 'en'
        
    # Check for Devanagari range: \u0900 to \u097f
    for char in text:
        if '\u0900' <= char <= '\u097f':
            return 'hi'
            
    norm = normalize_text(text)
    hinglish_words = {
        'hai', 'me', 'se', 'ho', 'raha', 'ha', 'nahi', 'ko', 'ki', 'tha', 'ek', 'kya',
        'kuch', 'hua', 'dard', 'bukhar', 'khansi', 'sardi', 'pet', 'sir', 'sirdard',
        'badan', 'kamzori', 'ulti', 'dast', 'mujhe', 'mera', 'meri', 'hu', 'hoon',
        'dikkat', 'pareshani', 'bimari', 'kripya', 'thik', 'theek', 'acha', 'achha',
        'karo', 'karne', 'gaya', 'gayi', 'rhe', 'rahe', 'rha', 'hoga', 'hogi', 'saas',
        'saans', 'takleef', 'taklif', 'zaroorat', 'zarurat', 'aaram', 'akdan', 'khujli'
    }
    
    words = set(norm.split())
    if words.intersection(hinglish_words):
        return 'hinglish'
        
    return 'en'


def check_emergency(user_msg, lang='en'):
    """Check if the user message contains any emergency keywords."""
    norm_msg = normalize_text(user_msg)
    
    # Check emergency in all languages to maximize safety detection
    for l in ['en', 'hi', 'hinglish']:
        for keyword in EMERGENCY_KEYWORDS[l]:
            if keyword in norm_msg:
                return True
    return False


def get_emergency_response(lang='en'):
    """Return the formatted red alert warning response."""
    if lang == 'hi':
        return {
            'message': (
                "🚨 **आपातकालीन स्थिति का पता चला**\n\n"
                "कृपया तुरंत नजदीकी प्राथमिक स्वास्थ्य केंद्र (PHC) या अस्पताल जाएं।\n\n"
                "**यह चैटबॉट आपातकालीन स्थितियों में सहायता नहीं कर सकता।**"
            ),
            'emergency': True,
            'state': None,
            'lang': lang
        }
    elif lang == 'hinglish':
        return {
            'message': (
                "🚨 **EMERGENCY DETECTED**\n\n"
                "Kripya turant nazdiki Primary Health Centre (PHC) ya hospital jayein.\n\n"
                "**Yeh chatbot emergency me madad nahi kar sakta.**"
            ),
            'emergency': True,
            'state': None,
            'lang': lang
        }
    else:
        return {
            'message': (
                "🚨 **EMERGENCY DETECTED**\n\n"
                "Please visit the nearest Primary Health Centre (PHC) or hospital immediately.\n\n"
                "**This chatbot cannot assist in emergencies.**"
            ),
            'emergency': True,
            'state': None,
            'lang': lang
        }


def get_random_tip(lang='en'):
    """Get a random health tip."""
    lang_key = lang if lang in HEALTH_TIPS else 'en'
    return random.choice(HEALTH_TIPS[lang_key])


def generate_advice(flow_name, answers, lang='en'):
    """Generate final advice based on collected answers for a state flow."""
    if flow_name == 'fever':
        days = answers.get('days', 'N/A')
        temp = answers.get('temp', 'N/A')
        cough = answers.get('cough', 'N/A')
        breathing = answers.get('breathing', 'N/A')
        
        is_breathing_issue = any(word in normalize_text(breathing) for word in ['yes', 'yeah', 'ha', 'haa', 'हाँ', 'हा', 'haan'])
        
        if lang == 'hi':
            advice = (
                f"### 🌡️ बुखार के लिए मार्गदर्शन\n\n"
                f"**आपके दर्ज लक्षण**:\n"
                f"- बुखार की अवधि: {days}\n"
                f"- शरीर का तापमान: {temp}\n"
                f"- खांसी: {cough}\n"
                f"- सांस लेने में कठिनाई: {breathing}\n\n"
                f"**बुनियादी देखभाल सलाह**:\n"
                f"1. **खूब आराम करें**: आपके शरीर को संक्रमण से ठीक होने के लिए आराम की आवश्यकता है।\n"
                f"2. **तरल पदार्थ लें**: पानी, गुनगुना पानी, नारियल पानी, या दाल का पानी पर्याप्त मात्रा में पिएं ताकि शरीर में पानी की कमी न हो।\n"
                f"3. **ठंडे पानी की पट्टी**: माथे और गर्दन पर ठंडी पट्टी रखें। इससे तापमान नियंत्रण में मदद मिलती है।\n"
                f"4. **तापमान रिकॉर्ड करें**: दिन में 2-3 बार शरीर का तापमान नापें।\n"
            )
            if is_breathing_issue:
                advice += (
                    f"\n⚠️ **महत्वपूर्ण चेतावनी**: आपने सांस लेने में तकलीफ की शिकायत की है। "
                    f"कृपया बिना देरी किए नजदीकी डॉक्टर या प्राथमिक स्वास्थ्य केंद्र (PHC) से संपर्क करें।"
                )
            else:
                advice += (
                    f"5. **डॉक्टर से कब मिलें**: यदि बुखार 3 दिनों से अधिक रहे, तापमान 102°F से अधिक बना रहे, "
                    f"या अत्यधिक कमजोरी महसूस हो, तो नजदीकी पीएचसी (PHC) में डॉक्टर को दिखाएं।"
                )
            return advice
        elif lang == 'hinglish':
            advice = (
                f"### 🌡️ Fever ke liye Advice\n\n"
                f"**Aapke Symptoms**:\n"
                f"- Bukhar ki duration: {days}\n"
                f"- Temperature level: {temp}\n"
                f"- Khansi: {cough}\n"
                f"- Saas lene me takleef: {breathing}\n\n"
                f"**Basic Care Advice**:\n"
                f"1. **Aaram karein**: Sharir ko recovery ke liye rest ki zaroorat hoti hai.\n"
                f"2. **Paani peete rahein**: Paani ki kami se bachne ke liye saaf pani, ORS ghol, ya nariyal pani pijiye.\n"
                f"3. **Thandi patti**: Mathe par gile kapde ki patti rakhein taaki temperature kam ho sake.\n"
                f"4. **Temperature check karein**: Din me 2-3 baar check karte rahein.\n"
            )
            if is_breathing_issue:
                advice += (
                    f"\n⚠️ **WARNING**: Aapne saas lene me takleef batayi hai. "
                    f"Kripya bina kisi deri ke doctor ya nazdiki PHC jayein."
                )
            else:
                advice += (
                    f"5. **Doctor se kab milein**: Agar bukhar 3 din se jyada rahe ya temperature 102°F se upar jaye, "
                    f"to doctor ko dikhayein."
                )
            return advice
        else:
            advice = (
                f"### 🌡️ Guidance for Fever\n\n"
                f"**Your Symptoms Log**:\n"
                f"- Duration of fever: {days}\n"
                f"- Temperature level: {temp}\n"
                f"- Cough: {cough}\n"
                f"- Difficulty breathing: {breathing}\n\n"
                f"**Basic Care Instructions**:\n"
                f"1. **Rest**: Complete rest is essential for your body to fight the infection.\n"
                f"2. **Hydration**: Drink plenty of clean water, ORS, or warm broths to prevent dehydration.\n"
                f"3. **Cool Sponge**: Sponge your forehead and limbs with tap water to reduce high temperature.\n"
                f"4. **Monitor**: Log temperature 2-3 times daily.\n"
            )
            if is_breathing_issue:
                advice += (
                    f"\n⚠️ **IMPORTANT WARNING**: You reported difficulty in breathing. "
                    f"Please visit the nearest doctor or Primary Health Centre (PHC) immediately."
                )
            else:
                advice += (
                    f"5. **When to see a doctor**: If the fever lasts more than 3 days, remains above 102°F, "
                    f"or if you feel extremely weak, please consult a healthcare professional."
                )
            return advice

    elif flow_name == 'cough':
        ctype = answers.get('type', 'N/A')
        fever = answers.get('fever', 'N/A')
        duration = answers.get('duration', 'N/A')
        
        is_fever_present = any(word in normalize_text(fever) for word in ['yes', 'yeah', 'ha', 'haa', 'हाँ', 'हा', 'haan'])
        
        if lang == 'hi':
            advice = (
                f"### 🤧 खांसी के लिए मार्गदर्शन\n\n"
                f"**आपके दर्ज लक्षण**:\n"
                f"- खांसी का प्रकार: {ctype}\n"
                f"- साथ में बुखार: {fever}\n"
                f"- खांसी की अवधि: {duration}\n\n"
                f"**बुनियादी देखभाल सलाह**:\n"
                f"1. **गुनगुना पानी और गरारे**: दिन में 2-3 बार गर्म पानी में एक चुटकी नमक डालकर गरारे करें।\n"
                f"2. **भाप लेना**: यदि बंद नाक या छाती में भारीपन है, तो गर्म पानी से भाप लें।\n"
                f"3. **घरेलू नुस्खा**: अदरक के रस में थोड़ा शहद मिलाकर (केवल वयस्कों के लिए) दिन में 1-2 बार लें।\n"
            )
            if is_fever_present:
                advice += "4. **बुखार की निगरानी**: चूंकि आपको खांसी के साथ बुखार भी है, इसलिए आराम करें और यदि यह 3 दिन से अधिक रहे तो जांच कराएं।\n"
            
            advice += (
                f"5. **विशेष सावधानी**: यदि खांसी 2 सप्ताह से अधिक रहे (टीबी की जांच आवश्यक हो सकती है), "
                f"या बलगम में खून आए, तो तुरंत डॉक्टर से मिलें।"
            )
            return advice
        elif lang == 'hinglish':
            advice = (
                f"### 🤧 Cough (Khansi) ke liye Advice\n\n"
                f"**Aapke Symptoms**:\n"
                f"- Cough type: {ctype}\n"
                f"- Bukhar: {fever}\n"
                f"- Kab se hai: {duration}\n\n"
                f"**Basic Care Advice**:\n"
                f"1. **Namak paani ke kulla/gargle**: Din me 2-3 baar garm paani me thoda namak daal kar kulla karein.\n"
                f"2. **Bhaap lein**: Blocked nose ya sine me bhari-pan ke liye garm paani ki bhaap lein.\n"
                f"3. **Gharelu Nuskha**: Adrak ke ras me shehad (honey) milakar lein (1 saal se kam umar ke bachho ko shehad na dein).\n"
            )
            if is_fever_present:
                advice += "4. **Fever monitoring**: Agar khansi ke saath bukhar hai to fully rest karein aur temperature check karte rahein.\n"
            
            advice += (
                f"5. **Doctor se kab milein**: Agar khansi 2 hafte se zyada rahe (TB ki jaanch zaroori ho sakti hai), "
                f"ya balgam me khoon aaye, to turant doctor ko dikhayein."
            )
            return advice
        else:
            advice = (
                f"### 🤧 Guidance for Cough\n\n"
                f"**Your Symptoms Log**:\n"
                f"- Cough type: {ctype}\n"
                f"- Fever present: {fever}\n"
                f"- Duration: {duration}\n\n"
                f"**Basic Care Instructions**:\n"
                f"1. **Warm Gargles**: Gargle with warm salt water 2-3 times a day to relieve throat irritation.\n"
                f"2. **Steam Inhalation**: Inhale steam if you have chest congestion or a blocked nose.\n"
                f"3. **Soothing Agent**: A teaspoon of honey with ginger juice can help soothe a sore throat (avoid honey for infants under 1 year).\n"
            )
            if is_fever_present:
                advice += "4. **Fever monitoring**: Since cough is accompanied by fever, get adequate rest and monitor temperature.\n"
            
            advice += (
                f"5. **When to see a doctor**: If the cough persists for more than 2 weeks (requires testing for TB), "
                f"or if you cough up blood/experience chest pain, consult the PHC immediately."
            )
            return advice

    elif flow_name == 'headache':
        severity = answers.get('severity', 'N/A')
        duration = answers.get('duration', 'N/A')
        fever = answers.get('fever', 'N/A')
        
        is_fever_or_stiff = any(word in normalize_text(fever) for word in ['yes', 'yeah', 'ha', 'haa', 'हाँ', 'हा', 'haan'])
        
        if lang == 'hi':
            advice = (
                f"### 🤕 सिरदर्द के लिए मार्गदर्शन\n\n"
                f"**आपके दर्ज लक्षण**:\n"
                f"- सिरदर्द की तीव्रता: {severity}\n"
                f"- कब से है: {duration}\n"
                f"- बुखार/गर्दन में अकड़न: {fever}\n\n"
                f"**बुनियादी देखभाल सलाह**:\n"
                f"1. **शांत वातावरण में आराम**: एक शांत, अंधेरे कमरे में लेटें और अपनी आँखें बंद करें।\n"
                f"2. **पर्याप्त पानी पिएं**: कभी-कभी डिहाइड्रेशन (पानी की कमी) सिरदर्द का कारण बनता है।\n"
                f"3. **ठंडी/गर्म सिकाई**: माथे पर ठंडा या गुनगुना गीला कपड़ा रखने से आराम मिल सकता है।\n"
            )
            if is_fever_or_stiff:
                advice += (
                    f"\n⚠️ **चेतावनी**: यदि सिरदर्द के साथ तेज बुखार या गर्दन में गंभीर अकड़न हो, "
                    f"तो यह किसी गंभीर संक्रमण (जैसे मेनिनजाइटिस) का संकेत हो सकता है। तुरंत अस्पताल जाएं।"
                )
            else:
                advice += (
                    f"4. **डॉक्टर से सलाह**: यदि सिरदर्द बार-बार होता हो, बेहद गंभीर हो या आंखों की रोशनी में बदलाव आए, तो चिकित्सक को दिखाएं।"
                )
            return advice
        elif lang == 'hinglish':
            advice = (
                f"### 🤕 Headache (Sir Dard) ke liye Advice\n\n"
                f"**Aapke Symptoms**:\n"
                f"- Intensity: {severity}\n"
                f"- Kab se hai: {duration}\n"
                f"- Fever/Gardan me akdan: {fever}\n\n"
                f"**Basic Care Advice**:\n"
                f"1. **Quiet room me rest karein**: Kisi shaant aur andhere kamre me aaram karein.\n"
                f"2. **Pani pijiye**: Kai baar dehydration (pani ki kami) se sir dard hota hai.\n"
                f"3. **Garm/Thandi sikaai**: Mathe par thanda ya garm kapda rakhne se sukoon milta hai.\n"
            )
            if is_fever_or_stiff:
                advice += (
                    f"\n⚠️ **WARNING**: Agar headache ke saath tej bukhar ya gardan me akdan hai, "
                    f"to ye kisi bade infection ka sign ho sakta hai. Turant hospital jayein."
                )
            else:
                advice += (
                    f"4. **Doctor se kab milein**: Agar sir dard baar-baar hota hai, bohot tez hai ya dizziness lagti hai, to PHC jayein."
                )
            return advice
        else:
            advice = (
                f"### 🤕 Guidance for Headache\n\n"
                f"**Your Symptoms Log**:\n"
                f"- Severity: {severity}\n"
                f"- Since when: {duration}\n"
                f"- Fever or Neck Stiffness: {fever}\n\n"
                f"**Basic Care Instructions**:\n"
                f"1. **Rest in Quiet Room**: Lie down in a quiet, dark room and close your eyes.\n"
                f"2. **Stay Hydrated**: Drink a couple of glasses of clean water. Dehydration is a common cause of headaches.\n"
                f"3. **Compress**: Apply a cool or warm compress to your forehead or neck.\n"
            )
            if is_fever_or_stiff:
                advice += (
                    f"\n⚠️ **WARNING**: Headache with fever and neck stiffness can indicate a serious condition "
                    f"(like meningitis). Please seek medical help immediately."
                )
            else:
                advice += (
                    f"4. **When to see a doctor**: If the headache is severe, recurrent, or accompanied by dizziness "
                    f"or vision changes, consult a physician."
                )
            return advice

    elif flow_name == 'stomach_pain':
        location = answers.get('location', 'N/A')
        vomiting = answers.get('vomiting', 'N/A')
        loose_motion = answers.get('loose_motion', 'N/A')
        
        is_vomiting = any(word in normalize_text(vomiting) for word in ['yes', 'yeah', 'ha', 'haa', 'हाँ', 'हा', 'haan'])
        is_diarrhea = any(word in normalize_text(loose_motion) for word in ['yes', 'yeah', 'ha', 'haa', 'हाँ', 'हा', 'haan'])
        
        if lang == 'hi':
            advice = (
                f"### 🤢 पेट दर्द के लिए मार्गदर्शन\n\n"
                f"**आपके दर्ज लक्षण**:\n"
                f"- दर्द का स्थान: {location}\n"
                f"- उल्टी होना: {vomiting}\n"
                f"- दस्त/लूज मोशन: {loose_motion}\n\n"
                f"**बुनियादी देखभाल सलाह**:\n"
                f"1. **हल्का भोजन**: मसालेदार, वसायुक्त और भारी भोजन से पूरी तरह बचें।\n"
                f"2. **हाइड्रेटेड रहें**: यदि उल्टी या दस्त हैं, तो थोड़ा-थोड़ा करके ओआरएस (ORS) या साफ पानी पीते रहें।\n"
                f"3. **गर्म सिकाई**: पेट पर हीटिंग पैड या गर्म पानी की थैली रखने से ऐंठन में आराम मिलता है।\n"
            )
            if is_vomiting or is_diarrhea:
                advice += (
                    f"4. **उल्टी/दस्त का प्रबंधन**: बार-बार पानी पिएं। यदि ये बंद न हों, तो तुरंत डॉक्टर से मिलें ताकि "
                    f"शरीर में पानी की कमी (निर्जलीकरण) न हो।\n"
                )
            advice += (
                f"5. **तुरंत डॉक्टर को कब दिखाएं**: यदि पेट दर्द अचानक और बहुत तेज हो (विशेष रूप से दाहिनी ओर नीचे), "
                f"या उल्टी में खून आए, या पेट छूने पर बहुत कड़ा महसूस हो, तो आपातकाल समझें और पीएचसी जाएं।"
            )
            return advice
        elif lang == 'hinglish':
            advice = (
                f"### 🤢 Stomach Pain (Pet Dard) ke liye Advice\n\n"
                f"**Aapke Symptoms**:\n"
                f"- Pain location: {location}\n"
                f"- Vomiting: {vomiting}\n"
                f"- Loose motions: {loose_motion}\n\n"
                f"**Basic Care Advice**:\n"
                f"1. **Halka khana khayein**: Spicy aur oily khane se bilkul bachein. Khichdi ya dahi-chawal lein.\n"
                f"2. **ORS/Pani pijiye**: Agar ulti ya dast hai to thoda-thoda karke ORS ghol peete rahein.\n"
                f"3. **Garm sikaai**: Pet par hot water bag rakhne se cramps me aaram milta hai.\n"
            )
            if is_vomiting or is_diarrhea:
                advice += (
                    f"4. **Vomiting/Dast management**: Agar ye band na hon to turant doctor ko dikhayein taaki "
                    f"body me dehydration na ho.\n"
                )
            advice += (
                f"5. **Doctor se kab milein**: Agar pet dard achanak aur bohot tez ho (khaskar lower right side me), "
                f"ya ulti me blood aaye, to turant PHC jayein."
            )
            return advice
        else:
            advice = (
                f"### 🤢 Guidance for Stomach Pain\n\n"
                f"**Your Symptoms Log**:\n"
                f"- Pain location: {location}\n"
                f"- Vomiting present: {vomiting}\n"
                f"- Loose motions: {loose_motion}\n\n"
                f"**Basic Care Instructions**:\n"
                f"1. **Bland Diet**: Eat light, simple foods like rice, porridge, or bananas. Avoid spicy and greasy food.\n"
                f"2. **Hydration**: If vomiting or diarrhea is present, sip ORS or clean fluids slowly.\n"
                f"3. **Warm Compress**: Placing a warm water bottle on your stomach may help soothe abdominal cramps.\n"
            )
            if is_vomiting or is_diarrhea:
                advice += (
                    f"4. **Fluid Recovery**: Sip water/ORS continuously. Dehydration is a major risk when vomiting "
                    f"or loose motions accompany stomach pain.\n"
                )
            advice += (
                f"5. **When to seek immediate help**: If the pain is sudden and severe (especially in the lower right side, "
                f"which could indicate appendicitis), if you vomit blood, or if the abdomen is tender and rigid, visit the PHC immediately."
            )
            return advice

    return "No advice available."


def handle_message(user_msg, state=None, lang='en'):
    """
    Main entry point for processing chatbot messages.
    Returns:
        dict: {
            'message': str (markdown output),
            'state': dict or None (updated conversation state),
            'emergency': bool,
            'lang': str (detected or preserved language)
        }
    """
    # Auto-detect language first
    detected_lang = detect_language(user_msg)
    
    # If the user typed in a language, we use that for the response.
    # Otherwise, we keep the user's selected UI language passed in the request.
    if detected_lang != 'en' or lang not in ['hi', 'hinglish']:
        lang = detected_lang

    # 1. Check for Emergency
    if check_emergency(user_msg, lang):
        res = get_emergency_response(lang)
        res['lang'] = lang
        return res
        
    norm_msg = normalize_text(user_msg)
    
    # 2. Check for Greetings or Help
    greetings_list = [
        'hello', 'hi', 'namaste', 'hey', 'pranam', 'राम राम', 'नमस्ते', 'नमस्कार', 'हेलो',
        'helo', 'ram ram', 'pranaam'
    ]
    if norm_msg in greetings_list:
        return {
            'message': GREETINGS.get(lang, GREETINGS['en']),
            'state': None,
            'emergency': False,
            'lang': lang
        }
        
    if norm_msg in ['help', 'मदद', 'सहायता', 'info', 'madad', 'sahaayata']:
        return {
            'message': HELP_TEXT.get(lang, HELP_TEXT['en']),
            'state': None,
            'emergency': False,
            'lang': lang
        }

    # 3. Check for Quick Direct Symptoms (no flow/follow-ups required)
    direct_symptom_map = {
        'diarrhea': ['diarrhea', 'loose motion', 'loose motions', 'dast', 'दस्त', 'लूज मोशन', 'loosemotion', 'dast aana'],
        'vomiting': ['vomiting', 'vomit', 'ulti', 'उल्टी', 'उल्टियां', 'ultiyan'],
        'skin allergy': ['skin allergy', 'allergy', 'itching', 'khujli', 'त्वचा की एलर्जी', 'खुजली', 'allerji'],
        'weakness': ['weakness', 'kamzori', 'कमजोरी', 'थकान', 'thakan'],
        'body pain': ['body pain', 'body ache', 'badan dard', 'बदन दर्द', 'मांसपेशियों में दर्द', 'bodypain', 'badan-dard'],
        'cold': ['cold', 'sardi', 'जुकाम', 'सर्दी', 'नाक बहना', 'zukam', 'zukaam', 'sardi jukam']
    }
    
    for symptom_key, aliases in direct_symptom_map.items():
        if norm_msg in aliases or any(alias == norm_msg for alias in aliases):
            return {
                'message': DIRECT_ADVICE[symptom_key][lang],
                'state': None,
                'emergency': False,
                'lang': lang
            }

    # 4. Check if message is a flow trigger
    flow_triggers = {
        'fever': ['fever', 'bukhar', 'बुखार', 'tap', 'तापमान', 'feverish', 'b बुखार'],
        'cough': ['cough', 'khansi', 'खांसी', 'khasi', 'कफ', 'kaff'],
        'headache': ['headache', 'sir dard', 'सिर दर्द', 'sirdard', 'sir-dard'],
        'stomach_pain': ['stomach pain', 'stomach ache', 'pet dard', 'पेट दर्द', 'petdard', 'pet-dard']
    }
    
    matched_flow = None
    for flow_k, aliases in flow_triggers.items():
        if norm_msg in aliases or any(alias == norm_msg for alias in aliases):
            matched_flow = flow_k
            break
            
    if not matched_flow and not state:
        for flow_k, aliases in flow_triggers.items():
            if any(alias in norm_msg for alias in aliases):
                matched_flow = flow_k
                break

    if matched_flow:
        flow_config = FLOWS[matched_flow]
        first_step = flow_config['steps'][0]
        return {
            'message': first_step['q'][lang],
            'state': {
                'active_flow': matched_flow,
                'step_index': 0,
                'answers': {}
            },
            'emergency': False,
            'lang': lang
        }

    # 5. Handle ongoing flow
    if state and 'active_flow' in state and state['active_flow'] in FLOWS:
        flow_name = state['active_flow']
        step_idx = state['step_index']
        answers = state.get('answers', {})
        
        flow_config = FLOWS[flow_name]
        current_step = flow_config['steps'][step_idx]
        
        answers[current_step['key']] = user_msg
        
        next_step_idx = step_idx + 1
        if next_step_idx < len(flow_config['steps']):
            next_step = flow_config['steps'][next_step_idx]
            return {
                'message': next_step['q'][lang],
                'state': {
                    'active_flow': flow_name,
                    'step_index': next_step_idx,
                    'answers': answers
                },
                'emergency': False,
                'lang': lang
            }
        else:
            advice = generate_advice(flow_name, answers, lang)
            return {
                'message': advice,
                'state': None,
                'emergency': False,
                'lang': lang
            }

    # 6. Fallback response for unmatched input
    if lang == 'hi':
        return {
            'message': (
                "मैं पूरी तरह से समझ नहीं पाया। क्या आप कृपया अपनी समस्या स्पष्ट रूप से बता सकते हैं "
                "या साइडबार में दिए गए त्वरित लक्षण बटनों (जैसे बुखार, खांसी, सिरदर्द) में से कोई एक चुन सकते हैं?\n\n"
                "⚠️ *ध्यान दें: आपातकालीन स्थिति में तुरंत अस्पताल जाएं।*"
            ),
            'state': None,
            'emergency': False,
            'lang': lang
        }
    elif lang == 'hinglish':
        return {
            'message': (
                "Mujhe poori tarah samajh nahi aaya. Kripya apna lakshan thoda clear likhein "
                "ya sidebar me diye gaye quick buttons (jaise Fever, Cough, Stomach pain) par click karein.\n\n"
                "⚠️ *Note: Emergency me turant hospital ya PHC jayein.*"
            ),
            'state': None,
            'emergency': False,
            'lang': lang
        }
    else:
        return {
            'message': (
                "I didn't quite get that. Could you please specify your symptom more clearly or "
                "select one of the **Quick Symptoms** from the sidebar (e.g., Fever, Cough, Stomach Pain)?\n\n"
                "⚠️ *Reminder: For severe issues, visit a doctor immediately.*"
            ),
            'state': None,
            'emergency': False,
            'lang': lang
        }

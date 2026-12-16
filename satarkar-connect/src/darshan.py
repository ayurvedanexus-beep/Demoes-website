"""Satara district and taluka guide: one hub page plus one blog post per place.

Facts verified 2026-12-15 from Zilla Parishad Satara taluka pages (zpsatara.gov.in),
Wikipedia (Satara district, Satara city, Wai, Mahabaleshwar, Varugad, Bhaurao Patil,
Savitribai Phule) and Incredible India. Numbers are Census 2011 where given.
Photos: Wikimedia Commons, converted to WebP (480w + 960w) and hosted on the site.
"""

IMG_BASE = "https://trusty-aquamarine-turkey-51.hostingersite.com/wp-content/uploads/2026/12/"
ZP = "https://www.zpsatara.gov.in/en/"
WP = "https://en.wikipedia.org/wiki/"

D = "०१२३४५६७८९"


def mr(n):
    return str(n).translate(str.maketrans("0123456789", D))


# key: (title mr, title en, one-line teaser, image w/h of the 960 file, photo credit, licence, commons file, alt)
PLACES = [
    dict(
        key="district", slug="satara-jilha", name="सातारा जिल्हा", en="Satara district",
        kicker="जिल्ह्याची ओळख",
        teaser="सात किल्ल्यांच्या नावाचा, सह्याद्री ते माणदेशापर्यंत पसरलेला जिल्हा.",
        lead="साताऱ्याचे नाव शहराभोवतीच्या सात किल्ल्यांवरून (सात तारा) पडले, असे मानले जाते. पश्चिमेला सह्याद्रीचे घनदाट डोंगर आणि पूर्वेला माणदेशाचे कोरडे पठार: एकाच जिल्ह्यात दोन वेगळी निसर्गरूपे पाहायला मिळतात.",
        body=[
            "कृष्णा आणि तिच्या उपनद्या जिल्ह्याचा मोठा भाग समृद्ध करतात, तर उत्तर आणि ईशान्य भाग भीमा खोऱ्यात येतो. पश्चिमेकडे महाबळेश्वर परिसरात वर्षाला ५०० सेंमीहून अधिक पाऊस पडतो, तर पूर्वेकडील काही भागांत तो ३० सेंमीपेक्षाही कमी असतो.",
            "इतिहासात सातारा मराठा साम्राज्याची राजधानी होती. कास पठारासारखा जागतिक नैसर्गिक वारसा, देशातील पहिली सैनिक शाळा, रयत शिक्षण संस्था आणि सावित्रीबाई फुले यांचे जन्मगाव: साताऱ्याचा अभिमान अनेक रूपांत दिसतो.",
        ],
        facts=[("क्षेत्रफळ", "१०,४८० चौ. किमी"), ("लोकसंख्या (२०११)", "३०,०३,७४१"), ("साक्षरता", "८२.८७%"), ("तालुके", "११")],
        see=["अजिंक्यतारा आणि सज्जनगड", "कास पठार (युनेस्को)", "कोयना धरण आणि शिवसागर", "महाबळेश्वर–प्रतापगड", "प्रीतिसंगम, कराड"],
        en_line="Satara district covers 10,480 km² from the rain-soaked Sahyadri in the west to the dry Mandesh plateau in the east.",
        w=960, h=720, credit="Phadke09", lic="CC BY-SA 4.0", file="View_from_Ajinkyatara_Fort.jpg",
        alt="अजिंक्यताऱ्यावरून दिसणारा सातारा परिसर आणि सह्याद्रीचे डोंगर",
        sources=[("Wikipedia: Satara district", WP + "Satara_district"), ("Incredible India: Kaas plateau", "https://www.incredibleindia.gov.in/en/maharashtra/satara/kaas-plateau")],
    ),
    dict(
        key="satara", slug="satara-taluka", name="सातारा", en="Satara taluka",
        kicker="तालुका",
        teaser="अजिंक्यताऱ्याच्या पायथ्याशी वसलेले, सैनिकांचे आणि पेन्शनर्सचे शहर.",
        lead="सातारा शहर अजिंक्यतारा किल्ल्याच्या उतारावर वसले आहे. १६९८ मध्ये राजाराम महाराजांनी साताऱ्याला मराठा राज्याची राजधानी केले, आणि छत्रपती शाहू महाराजांनी शहरात १३ पेठा वसवल्या.",
        body=[
            "देशसेवेची परंपरा हे साताऱ्याचे खास वैशिष्ट्य. २३ जून १९६१ रोजी सुरू झालेली सैनिक स्कूल, सातारा ही देशातील पहिली सैनिक शाळा आहे. म्हणूनच साताऱ्याला 'सैनिकांचे शहर' म्हटले जाते.",
            "शहराजवळ कृष्णा आणि वेण्णा नद्यांचा संगम आहे. सुमारे १५ किमीवर सज्जनगड, २० किमीवर ठोसेघर धबधबा आणि २५ किमीवर कास पठार आहे. सातारी कंदी पेढे घेतल्याशिवाय भेट पूर्ण होत नाही.",
        ],
        facts=[("ओळख", "जिल्ह्याचे मुख्यालय"), ("राजधानी", "१६९८ पासून"), ("सैनिक स्कूल", "२३ जून १९६१"), ("खास चव", "कंदी पेढे")],
        see=["अजिंक्यतारा किल्ला", "सज्जनगड (सुमारे १५ किमी)", "ठोसेघर धबधबा (सुमारे २० किमी)", "कास पठार (सुमारे २५ किमी)"],
        en_line="The district headquarters, built on the slope of Ajinkyatara; home of India's first Sainik School (1961).",
        w=960, h=640, credit="Pratishkhedekar", lic="CC BY-SA 4.0", file="Chh._Shivaji_Mahadwar,_Sajjangad_02.jpg",
        alt="सज्जनगडावरील छत्रपती शिवाजी महाद्वार",
        sources=[("Wikipedia: Satara (city)", WP + "Satara_(city)"), ("Wikivoyage: Satara", "https://en.wikivoyage.org/wiki/Satara")],
    ),
    dict(
        key="karad", slug="karad-taluka", name="कराड", en="Karad taluka",
        kicker="तालुका",
        teaser="कृष्णा–कोयना संगमावरील प्राचीन कऱ्हाटक आणि शिक्षणाची पंढरी.",
        lead="कराड हे जिल्ह्यातील सर्वात जुने ज्ञात ठिकाण आहे. प्राचीन काळी 'कऱ्हाटक' म्हणून ओळखल्या जाणाऱ्या या गावाचे उल्लेख इ.स.पूर्व सुमारे २०० च्या शिलालेखांत आढळतात.",
        body=[
            "येथे कृष्णा आणि कोयना नद्यांचा संगम होतो. हा प्रीतिसंगम आणि कृष्णा घाट परिसर संध्याकाळी फिरण्यासाठी कराडकरांचे आवडते ठिकाण आहे.",
            "कर्मवीर भाऊराव पाटील यांनी ४ ऑक्टोबर १९१९ रोजी कराडजवळील काले येथे रयत शिक्षण संस्थेची स्थापना केली. ग्रामीण महाराष्ट्रात शिक्षण पोहोचवणाऱ्या या कार्याचा अभिमान आजही कराड परिसरात जाणवतो. सदाशिवगड, वसंतगड आणि आगाशिव येथील प्राचीन लेणी हा तालुक्याचा ऐतिहासिक ठेवा आहे.",
        ],
        facts=[("नद्या", "कृष्णा, कोयना, तारळी"), ("प्राचीन नाव", "कऱ्हाटक"), ("रयत शिक्षण संस्था", "काले, १९१९"), ("किल्ले", "सदाशिवगड, वसंतगड")],
        see=["प्रीतिसंगम आणि कृष्णा घाट", "सदाशिवगड", "वसंतगड", "आगाशिव लेणी"],
        en_line="An ancient town at the Krishna–Koyna confluence; Rayat Shikshan Sanstha was founded nearby at Kale in 1919.",
        w=960, h=869, credit="Basargimahesh", lic="CC BY-SA 4.0", file="Pritisangam1.jpg",
        alt="कराड येथील प्रीतिसंगमावर कृष्णा–कोयना संगमाचा सूर्यास्त",
        sources=[("ZP Satara: Karad", "https://www.zpsatara.gov.in/?p=8132"), ("Wikipedia: Bhaurao Patil", WP + "Bhaurao_Patil")],
    ),
    dict(
        key="wai", slug="wai-taluka", name="वाई", en="Wai taluka",
        kicker="तालुका",
        teaser="कृष्णाकाठचे घाट, धोम धरण आणि चित्रपटांचे आवडते गाव.",
        lead="वाई हे कृष्णा नदीच्या काठावर, साताऱ्याच्या उत्तरेला सुमारे ३५ किमीवर वसलेले सुंदर गाव आहे. नदीकाठचे दगडी घाट आणि जुने वाडे यांमुळे वाईला खास पारंपरिक रूप आहे.",
        body=[
            "जवळच मेणवली येथे नाना फडणवीस यांचा वाडा आणि नदीकाठचा घाट आहे. पश्चिमेला १९८२ मध्ये पूर्ण झालेले धोम धरण असून त्याच्या जलाशयाजवळ कमळगड किल्ला आहे. उत्तरेला पांडवगडाच्या लेण्या आहेत.",
            "वाई आणि परिसरात ३०० हून अधिक हिंदी व मराठी चित्रपटांचे चित्रीकरण झाले आहे. बावधनची बगाड यात्रा ८०० वर्षांहून जुनी लोकपरंपरा म्हणून ओळखली जाते.",
        ],
        facts=[("नदी", "कृष्णा"), ("साताऱ्यापासून", "सुमारे ३५ किमी"), ("धोम धरण", "१९८२"), ("किल्ले", "कमळगड, पांडवगड")],
        see=["कृष्णा नदीचे घाट", "मेणवली घाट आणि वाडा", "धोम धरण", "कमळगड"],
        en_line="A riverside town on the Krishna, 35 km north of Satara, known for its ghats, Dhom dam and film locations.",
        w=960, h=540, credit="Vishwajeet Salunkhe 242", lic="CC BY-SA 4.0", file="Menavali_Ghat,Wai.jpg",
        alt="वाईजवळील मेणवली घाट आणि कृष्णा नदी",
        sources=[("Wikipedia: Wai", WP + "Wai,_Maharashtra"), ("Incredible India: Bagad Yatra", "https://www.incredibleindia.gov.in/en/festivals-and-events/maharashtra/bagad-yatra-bavdhan-satara")],
    ),
    dict(
        key="mahabaleshwar", slug="mahabaleshwar-taluka", name="महाबळेश्वर", en="Mahabaleshwar taluka",
        kicker="तालुका",
        teaser="पाच नद्यांचे उगमस्थान, स्ट्रॉबेरी आणि धुक्यातले सह्याद्री.",
        lead="समुद्रसपाटीपासून सुमारे १,३५३ मीटर उंचीवरील महाबळेश्वर हे महाराष्ट्रातील प्रसिद्ध थंड हवेचे ठिकाण आहे. ब्रिटिश काळात ते मुंबई प्रांताची उन्हाळी राजधानी होते.",
        body=[
            "जुन्या महाबळेश्वरात कृष्णा, कोयना, वेण्णा, सावित्री आणि गायत्री या पाच नद्यांचा उगम मानला जातो. येथे वर्षाला सरासरी सुमारे ५,८८३ मिमी पाऊस पडतो, म्हणून पावसाळ्यात धुके आणि हिरवाई अनुभवण्यासारखी असते.",
            "महाबळेश्वरची स्ट्रॉबेरी देशभर प्रसिद्ध आहे. तिला २०१० मध्ये भौगोलिक मानांकन (GI) मिळाले, आणि भारतातील सुमारे ८५% स्ट्रॉबेरी येथे पिकते. १८४२ मध्ये बांधलेला वेण्णा तलाव, आर्थर सीट, विल्सन पॉइंट (सुमारे १,४३९ मी) हे पॉइंट्स आणि जवळचा प्रतापगड पर्यटकांना खुणावतात.",
        ],
        facts=[("उंची", "सुमारे १,३५३ मी"), ("पाऊस", "सुमारे ५,८८३ मिमी/वर्ष"), ("स्ट्रॉबेरी GI", "२०१०"), ("वेण्णा तलाव", "१८४२")],
        see=["वेण्णा तलाव", "आर्थर सीट", "विल्सन (सनराइज) पॉइंट", "प्रतापगड"],
        en_line="A hill station at about 1,353 m, source of five rivers and home of the GI-tagged Mahabaleshwar strawberry.",
        w=960, h=640, credit="Rishabh Tatiraju", lic="CC BY-SA 3.0", file="Arthur%27s_Seat_Mahabaleshwar.JPG",
        alt="महाबळेश्वरच्या आर्थर सीट पॉइंटवरून धुक्यातील सह्याद्री",
        sources=[("Wikipedia: Mahabaleshwar", WP + "Mahabaleshwar"), ("Wikipedia: Mahabaleshwar strawberry", WP + "Mahabaleshwar_strawberry")],
    ),
    dict(
        key="phaltan", slug="phaltan-taluka", name="फलटण", en="Phaltan taluka",
        kicker="तालुका",
        teaser="'फलस्थान' म्हणजे फळांचे ठिकाण: नीरा काठचा समृद्ध तालुका.",
        lead="फलटणचे जुने नाव 'फलस्थान', म्हणजे फळांचे ठिकाण, असे मानले जाते. नीरा नदी तालुक्याची पुणे जिल्ह्याशी असलेली सीमा आखते.",
        body=[
            "फलटण हे नाईक निंबाळकर घराण्याचे संस्थान होते. छत्रपती संभाजी महाराजांचे आजोळ म्हणूनही फलटणची ओळख आहे. शहराजवळून बाणगंगा नदी वाहते.",
            "फलटण, तरडगाव आणि बरड येथे संत ज्ञानेश्वर महाराजांच्या पालखीचा मुक्काम होतो, ही वारीची परंपरा तालुक्याच्या सांस्कृतिक जीवनाचा भाग आहे. सुरवडी औद्योगिक वसाहतीमुळे फलटण आज उद्योगाचेही केंद्र बनले आहे.",
        ],
        facts=[("क्षेत्रफळ", "१,१७,७५६ हेक्टर"), ("लोकसंख्या (२०११)", "३,४२,६६७"), ("नदी", "नीरा, बाणगंगा"), ("किल्ला", "संतोषगड")],
        see=["फलटण शहरातील जुनी मंदिरे व वास्तू", "बाणगंगा नदी", "संतोषगड", "पालखी मार्ग (आषाढी वारी)"],
        en_line="Once the Naik Nimbalkar princely state, on the Nira river border with Pune district.",
        w=960, h=444, credit="tadnya456", lic="CC BY-SA 4.0", file="Banganga_river_near_phaltan.jpg",
        alt="फलटणजवळ वाहणारी बाणगंगा नदी",
        sources=[("ZP Satara: Phaltan", ZP + "ps-phaltan/"), ("Wikipedia: Phaltan", WP + "Phaltan")],
    ),
    dict(
        key="man", slug="man-taluka", name="माण", en="Man taluka",
        kicker="तालुका",
        teaser="माणगंगेचा माणदेश: कमी पावसातही जिद्दीने उभा राहिलेला प्रदेश.",
        lead="माण तालुक्याचे नाव माण नदीवरून पडले आहे. तालुक्याचे मुख्यालय दहिवडी असून म्हसवड हे सर्वात मोठे शहर आहे.",
        body=[
            "हा प्रदेश माणदेश म्हणून ओळखला जातो. येथे पाऊस कमी पडत असल्याने तालुका कायम दुष्काळप्रवण मानला जातो, आणि म्हणून आंधळी, राजेवाडी धरणे आणि जलसंधारणाला येथे विशेष महत्त्व आहे.",
            "इतिहासात माणदेश राष्ट्रकूट राजा मानांक (सुमारे इ.स. ३७५) याच्या राज्याचा भाग होता. महादेव डोंगररांगेवरील वारुगड आणि शिवकालीन महिमानगड हे किल्ले, तसेच गोंदवले, म्हसवड आणि शिखर शिंगणापूर येथील यात्रा माणच्या सांस्कृतिक ओळखीचा भाग आहेत.",
        ],
        facts=[("लोकसंख्या (२०११)", "२,२५,६३४"), ("मुख्यालय", "दहिवडी"), ("मोठे शहर", "म्हसवड"), ("किल्ले", "वारुगड, महिमानगड")],
        see=["वारुगड किल्ला", "महिमानगड", "गोंदवले", "म्हसवड"],
        en_line="The Mandesh: a drought-prone plateau named after the Man river, with forts on the Mahadeo range.",
        w=960, h=639, credit="rohit gowaikar", lic="CC BY-SA 2.0", file="Varugad.jpg",
        alt="माण तालुक्यातील वारुगड किल्ला आणि महादेव डोंगररांग",
        sources=[("ZP Satara: Man", ZP + "ps-man/"), ("Wikipedia: Varugad", WP + "Varugad")],
    ),
    dict(
        key="khatav", slug="khatav-taluka", name="खटाव", en="Khatav taluka",
        kicker="तालुका",
        teaser="औंधचे संग्रहालय, मायणीचे पक्षी आणि येरळेचे खोरे.",
        lead="खटाव तालुक्याची प्रशासकीय कार्यालये वडूज येथे आहेत. येरळा नदी तालुक्यातून वाहते आणि येरळवाडी, नेर, मायणी ही धरणे शेतीला आधार देतात.",
        body=[
            "१९३८ मध्ये स्थापन झालेल्या औंध संग्रहालयात ८,००० हून अधिक कलावस्तू आहेत. कला आणि इतिहासप्रेमींसाठी हे जिल्ह्यातील महत्त्वाचे ठिकाण आहे.",
            "हिवाळ्यात स्थलांतरित पक्षी मायणी पक्षी अभयारण्यात येतात. भूषणगड आणि वर्धनगड हे किल्ले, १८७३ मध्ये बांधलेला नेर तलाव आणि महात्मा जोतिबा फुले यांचे मूळ गाव कटगुण ही खटावची आणखी काही ओळख.",
        ],
        facts=[("क्षेत्रफळ", "१,३६४ चौ. किमी"), ("लोकसंख्या (२०११)", "२,७५,२७४"), ("नदी", "येरळा"), ("किल्ले", "भूषणगड, वर्धनगड")],
        see=["औंध संग्रहालय (१९३८)", "मायणी पक्षी अभयारण्य", "वर्धनगड", "नेर तलाव (१८७३)"],
        en_line="Home of the Aundh Museum (1938, 8,000+ objects) and the Mayani bird sanctuary.",
        w=800, h=480, credit="Nikhilshinde265", lic="CC BY-SA 4.0", file="Mayani_Bird_Sanctuary.jpg",
        alt="मायणी पक्षी अभयारण्याचा फलक आणि हिरवाई",
        sources=[("ZP Satara: Khatav", ZP + "ps-khatav/")],
    ),
    dict(
        key="koregaon", slug="koregaon-taluka", name="कोरेगाव", en="Koregaon taluka",
        kicker="तालुका",
        teaser="तीन नद्या, चार किल्ले आणि जरंडेश्वराचा डोंगर.",
        lead="कोरेगाव तालुक्यातून तिळगंगा, वसना आणि वांगणा या नद्या वाहतात. सोळशी (नांदवळ) आणि देऊर (तळहिरा) धरणे परिसराला पाणी देतात.",
        body=[
            "कल्याणगड (नांदगिरी), सखरगड आणि चंदन–वंदन हे किल्ले तालुक्याचा ऐतिहासिक वारसा जपतात. कोरेगावजवळचा जरंडेश्वर डोंगर हे परिसरातील ओळखीचे ठिकाण आहे.",
            "कण्हेरखेड हे शिंदे घराण्याचे मूळ गाव मानले जाते. ब्रिटिश काळात तालुक्याचे मुख्यालय रहिमतपूर होते; नंतर ते कोरेगावला आले.",
        ],
        facts=[("क्षेत्रफळ", "९४,८४० हेक्टर"), ("लोकसंख्या (२०११)", "सुमारे २,१५,०००"), ("नद्या", "तिळगंगा, वसना, वांगणा"), ("किल्ले", "कल्याणगड, सखरगड, चंदन–वंदन")],
        see=["जरंडेश्वर डोंगर", "कल्याणगड (नांदगिरी)", "सखरगड, किन्हई", "चंदन–वंदन किल्ले"],
        en_line="Three rivers, four hill forts and Kanherkhed, the ancestral village of the Scindia family.",
        w=960, h=520, credit="Praveen bhosale", lic="CC BY-SA 4.0", file="Kinhai_village_view_from_Sakhargadnivasini_temple.jpg",
        alt="सखरगडावरून दिसणारे किन्हई गाव आणि शेती",
        sources=[("ZP Satara: Koregaon", ZP + "ps-koregaon/")],
    ),
    dict(
        key="patan", slug="patan-taluka", name="पाटण", en="Patan taluka",
        kicker="तालुका",
        teaser="कोयना धरण, शिवसागर आणि सह्याद्रीचे घनदाट जंगल.",
        lead="पाटण तालुका म्हणजे सह्याद्रीचा हिरवा पट्टा. येथील कोयना धरणामुळे शिवसागर हा विशाल जलाशय तयार झाला आहे.",
        body=[
            "कोयना जलविद्युत प्रकल्प हा भारतातील सर्वात मोठा पूर्ण झालेला जलविद्युत प्रकल्प मानला जातो. धरणाच्या आसपासचे कोयना वन्यजीव अभयारण्य सह्याद्री व्याघ्र प्रकल्पाचा भाग आहे.",
            "ओझर्डे आणि कोंडावळे धबधबे, सडा वाघापूरचा उलटा धबधबा, वाल्मिक पठार आणि दातेगड, भैरवगड हे किल्ले पावसाळ्यात पाटणला खास बनवतात. कोयना, केरा, मोरणा, वांग, उत्तरमांड आणि तारळी या नद्या तालुक्यातून वाहतात.",
        ],
        facts=[("क्षेत्रफळ", "१,४०,३६४ हेक्टर"), ("लोकसंख्या (२०११)", "२,९९,५०९"), ("धरणे", "कोयना, मोरणा-गुरेघर, तारळी"), ("किल्ले", "दातेगड, भैरवगड")],
        see=["कोयना धरण आणि शिवसागर", "कोयना वन्यजीव अभयारण्य", "ओझर्डे धबधबा", "सडा वाघापूर उलटा धबधबा"],
        en_line="Home of the Koyna dam and Koyna Wildlife Sanctuary, part of the Sahyadri Tiger Reserve.",
        w=960, h=640, credit="सुबोध कुलकर्णी", lic="CC BY-SA 4.0", file="Koyna_Dam_from_rest_house1-Satara-Maharashtra.jpg",
        alt="हिरवाईतून दिसणारे कोयना धरण",
        sources=[("ZP Satara: Patan", ZP + "ps-patan/"), ("Wikipedia: Koyna Wildlife Sanctuary", WP + "Koyna_Wildlife_Sanctuary")],
    ),
    dict(
        key="jaoli", slug="jaoli-taluka", name="जावळी", en="Jaoli (Jawali) taluka",
        kicker="तालुका",
        teaser="जावळीचे खोरे: वासोटा, बामणोली आणि जंगलातले धबधबे.",
        lead="जावळीचे घनदाट खोरे शिवकाळापासून इतिहासात प्रसिद्ध आहे. सातारा–महाबळेश्वरचा जुना ऐतिहासिक रस्ता याच तालुक्यातून जातो. मेढा येथे नगरपंचायत आहे.",
        body=[
            "वेण्णा आणि कुडाळी नद्या, तसेच महू, हातगेघर, इंदवली धरणे आणि कण्हेर जलाशयाचा भाग जावळीत येतात. बामणोली आणि मुनावळे येथे नौकाविहार करता येतो, आणि बामणोलीहूनच वासोटा किल्ल्याकडे होडीने जाता येते.",
            "पावसाळ्यात एकीव धबधबा, मेरुलिंग परिसर आणि जवळचे कास पठार यांमुळे जावळी निसर्गप्रेमींचे आवडते ठिकाण बनते.",
        ],
        facts=[("क्षेत्रफळ", "५०,१७४ हेक्टर"), ("लोकसंख्या", "१,०६,५०६"), ("नद्या", "वेण्णा, कुडाळी"), ("किल्ला", "वासोटा")],
        see=["वासोटा किल्ला", "बामणोली नौकाविहार", "एकीव धबधबा", "मेरुलिंग"],
        en_line="The forested Jaoli valley: boat rides at Bamnoli, the Vasota fort and monsoon waterfalls.",
        w=960, h=640, credit="सुबोध कुलकर्णी", lic="CC BY-SA 4.0", file="Ekiv_waterfall_in_Satara_district1.jpg",
        alt="जावळीच्या जंगलातील एकीव धबधबा",
        sources=[("ZP Satara: Jawali", ZP + "ps-jawali/")],
    ),
    dict(
        key="khandala", slug="khandala-taluka", name="खंडाळा", en="Khandala taluka",
        kicker="तालुका",
        teaser="सावित्रीबाई फुले यांचे जन्मगाव नायगाव आणि नीरा काठ.",
        lead="खंडाळा तालुका जिल्ह्याच्या उत्तर टोकाला, नीरा नदीच्या काठी आहे. वीर आणि भाटघर धरणांचे पाणी या परिसराला लाभते.",
        body=[
            "क्रांतिज्योती सावित्रीबाई फुले यांचा जन्म ३ जानेवारी १८३१ रोजी याच तालुक्यातील नायगाव येथे झाला. दरवर्षी ३ जानेवारीला येथे त्यांची जयंती साजरी होते, आणि नायगावला 'ब' वर्ग पर्यटनस्थळाचा दर्जा मिळाला आहे.",
            "शिरवळ हे नीरा काठचे गाव असून तेथील प्राचीन लेणी पाहण्यासारखी आहेत. लोणंद येथे संत ज्ञानेश्वर महाराजांच्या पालखीचा अडीच दिवस मुक्काम असतो.",
        ],
        facts=[("क्षेत्रफळ", "५२,७३२ हेक्टर"), ("लोकसंख्या (२०११)", "१,३७,४१८"), ("नदी", "नीरा"), ("धरणे", "वीर, भाटघर")],
        see=["सावित्रीबाई फुले जन्मस्थान, नायगाव", "शिरवळ लेणी", "वीर धरण", "लोणंद"],
        en_line="Birthplace of Savitribai Phule (Naigaon, 1831), on the Nira river at the district's northern edge.",
        w=960, h=540, credit="Kautuk1", lic="CC BY-SA 4.0", file="Veer_Dam_1.jpg",
        alt="खंडाळा तालुक्याजवळील वीर धरणाचा जलाशय",
        sources=[("ZP Satara: Khandala", ZP + "ps-khandala/"), ("Wikipedia: Savitribai Phule", WP + "Savitribai_Phule")],
    ),
]


def picture(p, sizes, eager=False):
    src = f"{IMG_BASE}sc-darshan-{p['key']}"
    w480 = 480
    h480 = round(p["h"] * 480 / p["w"])
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="{src}-960.webp" srcset="{src}-480.webp {w480}w, {src}-960.webp {p["w"]}w" sizes="{sizes}" '
            f'width="{p["w"]}" height="{p["h"]}" alt="{p["alt"]}" {load} decoding="async">')


def credit(p):
    return (f'फोटो: <a href="https://commons.wikimedia.org/wiki/File:{p["file"]}" target="_blank" rel="noopener">{p["credit"]}</a>, '
            f'Wikimedia Commons, {p["lic"]}')


def link(p, links):
    return links[p["key"]]


def post_body(p, links, hub):
    others = "".join(
        f'<li><a href="{links[o["key"]]}"{" aria-current=page" if o is p else ""}>{o["name"]}</a></li>' for o in PLACES)
    facts = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in p["facts"])
    see = "".join(f"<li>{x}</li>" for x in p["see"])
    body = "".join(f"<p>{x}</p>" for x in p["body"])
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in p["sources"] + EXTRA_SOURCES[p["key"]])
    return f"""<section class="page-hero dp-hero">
  <div class="wrap">
    <p class="crumbs"><a href="/">मुख्यपृष्ठ</a> / <a href="{hub}">जिल्हा व तालुके</a> / {p['name']}</p>
    <p class="dp-kicker">{p['kicker']}</p>
    <h1>{p['name']}</h1>
    <p>{p['teaser']}</p>
  </div>
</section>
<section class="section dp-article">
  <div class="wrap dp-layout">
    <article class="dp-main">
      {carousel(p)}
      <p class="dp-lead">{p['lead']}</p>
      {body}
      <h2>विविध क्षेत्रांत</h2>
      <div class="dp-sectors">{sectors(p)}</div>
      <h2>पाहण्यासारखे</h2>
      <ul class="dp-see">{see}</ul>
      <p class="en dp-en">{p['en_line']}</p>
    </article>
    <aside class="dp-aside" aria-label="एका नजरेत">
      <div class="dp-facts"><h2>एका नजरेत</h2><dl>{facts}</dl></div>
      <div class="dp-src"><h2>संदर्भ</h2><ul>{src}</ul><p>भेट देण्यापूर्वी वेळा, रस्ते आणि परवानग्या स्थानिक पातळीवर तपासा.</p></div>
      <p class="dp-credits">फोटो श्रेय (Wikimedia Commons): {photo_credits(p)}</p>
    </aside>
  </div>
</section>
<section class="section section-alt dp-more">
  <div class="wrap">
    <div class="head"><h2>इतर तालुके पाहा</h2><p>Explore the rest of Satara district.</p></div>
    <nav aria-label="तालुके"><ul class="dp-chips">{others}</ul></nav>
  </div>
</section>"""


def hub_body(links):
    d = PLACES[0]
    cards = "".join(f"""<article class="dp-card">
        <a href="{links[p['key']]}">
          <figure class="dp-media">{picture(p, '(max-width:600px) 100vw, (max-width:1000px) 50vw, 380px')}</figure>
          <div class="dp-body"><h3>{p['name']}</h3><p class="en">{p['en']}</p><p>{p['teaser']}</p><span class="dp-more-link">वाचा →</span></div>
        </a>
      </article>""" for p in PLACES[1:])
    credits = ", ".join(f'<a href="https://commons.wikimedia.org/wiki/File:{p["file"]}" target="_blank" rel="noopener">{p["credit"]}</a>' for p in PLACES)
    return f"""<section class="page-hero dp-hero">
  <div class="wrap">
    <p class="crumbs"><a href="/">मुख्यपृष्ठ</a> / जिल्हा व तालुके</p>
    <h1>सातारा जिल्हा आणि ११ तालुके</h1>
    <p>आपल्या जिल्ह्याची ओळख, तालुकानिहाय. प्रत्येक तालुक्याचा इतिहास, निसर्ग, किल्ले आणि पाहण्यासारखी ठिकाणे एका ठिकाणी.</p>
  </div>
</section>
<section class="section">
  <div class="wrap">
    <a class="dp-feature" href="{links['district']}">
      <figure class="dp-media">{picture(d, '(max-width:1000px) 100vw, 640px', eager=True)}</figure>
      <div class="dp-body">
        <p class="dp-kicker">{d['kicker']}</p>
        <h2>{d['name']}</h2><p class="en">{d['en']}</p>
        <p>{d['lead']}</p>
        <span class="dp-more-link">जिल्ह्याची ओळख वाचा →</span>
      </div>
    </a>
    <div class="head dp-head"><h2>तालुके</h2><p>Eleven talukas, from the Sahyadri to the Mandesh.</p></div>
    <div class="dp-grid">{cards}</div>
    <p class="note dp-note">फोटो: Wikimedia Commons ({credits}). माहिती: जिल्हा परिषद सातारा, Wikipedia, Incredible India. आकडे २०११ जनगणनेनुसार, जिथे उपलब्ध.</p>
  </div>
</section>"""


# Photo carousels. Slide 0 is the place's main photo (sc-darshan-{key}); the rest are sc-gal-{key}-{n}.
# (w, h of the 960 file, label mr, tag, photographer, licence, commons file)
GALLERY = {
    "district": [
        (960, 720, "सैनिक स्कूल, सातारा: देशातील पहिली सैनिक शाळा (१९६१)", "शिक्षण", "Phoenixhit", "CC BY-SA 4.0", "Sainik_School_Satara.jpg"),
        (960, 640, "कोयना धरणाचे सांडवे: राज्याच्या विजेचा मोठा स्रोत", "ऊर्जा", "सुबोध कुलकर्णी", "CC BY-SA 4.0", "Spillways_of_Koyna_Dam-Satara-Maharashtra.jpg"),
        (960, 720, "सातारा शहराचे विहंगम दृश्य", "शहर", "Phadke09", "CC BY-SA 4.0", "Satara_City_Arial_View.jpg"),
        (960, 636, "महाबळेश्वरची GI मानांकित स्ट्रॉबेरी", "शेती व व्यवसाय", "Rangan Datta Wiki", "CC BY-SA 4.0", "Strawberry_Stall_2.jpg"),
    ],
    "satara": [
        (960, 640, "अजिंक्यताऱ्यावरून दिसणारे सातारा शहर", "शहर", "Pratishkhedekar", "CC BY-SA 4.0", "Satara_city_from_Ajinkyatara_fort_01.jpg"),
        (960, 720, "सैनिक स्कूल, सातारा (१९६१)", "शिक्षण", "Phoenixhit", "CC BY-SA 4.0", "Sainik_School_Satara.jpg"),
        (720, 540, "यशवंतराव चव्हाण इन्स्टिट्यूट ऑफ सायन्स, सातारा", "शिक्षण", "Mayur642", "CC BY-SA 3.0", "YCISSatara.jpg"),
        (960, 720, "अजिंक्यतारा किल्ला", "किल्ले", "Pratishkhedekar", "CC BY-SA 4.0", "Ajinkyatara_or_Satara_fort_2.jpg"),
    ],
    "karad": [
        (960, 720, "शासकीय अभियांत्रिकी महाविद्यालय, कराड (१९६०)", "शिक्षण", "Phoenixhit", "CC BY-SA 4.0", "Government_College_of_Engineering_Karad_(Satara).jpg"),
        (958, 312, "कृष्णा इन्स्टिट्यूट ऑफ मेडिकल सायन्सेस, कराड", "आरोग्य व शिक्षण", "Sudarshan sc", "CC BY-SA 4.0", "KIMS_Karad.jpg"),
        (960, 559, "कराड नाका", "शहर", "Basargimahesh", "CC BY-SA 4.0", "Karad_Naka.jpg"),
    ],
    "wai": [
        (960, 720, "वाईचे कृष्णाकाठचे घाट", "वारसा", "Pratishkhedekar", "CC BY-SA 4.0", "Ghats_of_Wai_town_01.jpg"),
        (960, 720, "किसन वीर महाविद्यालय, वाई", "शिक्षण", "Tushar Vhankate", "CC BY 3.0", "KISAN_VEER_COLLEGE,WAI_-_panoramio.jpg"),
    ],
    "mahabaleshwar": [
        (960, 636, "स्ट्रॉबेरीची शेती", "शेती व व्यवसाय", "Rangan Datta Wiki", "CC BY-SA 4.0", "Strawberry_Farm,_Mahabaleshwar_2.jpg"),
        (960, 636, "ताज्या स्ट्रॉबेरीची विक्री", "व्यवसाय", "Rangan Datta Wiki", "CC BY-SA 4.0", "Strawberry_Stall_2.jpg"),
        (960, 720, "पाचगणी परिसरातील सह्याद्री", "निसर्ग", "Flickr user", "CC BY 2.0", "View_from_Panchgani,_Maharashtra.jpg"),
        (960, 720, "पाचगणीचे टेबल लँड पठार", "निसर्ग", "Prateek.ashatkar", "CC BY-SA 3.0", "Table_Top_View_from_Panchgani_Pune.jpg"),
    ],
    "phaltan": [
        (960, 585, "मुधोजी महाविद्यालय, फलटण", "शिक्षण", "Kmanoj999", "CC BY-SA 3.0", "Mudhoji_college.jpg"),
        (960, 234, "सुरवडी औद्योगिक वसाहत, फलटण", "उद्योग", "Kmanoj999", "CC BY-SA 3.0", "Phaltan_M_I_D_C_Surawadi_(Cummins).JPG"),
        (763, 1651, "श्रीराम सहकारी साखर कारखाना", "उद्योग", "tadnya456", "CC BY-SA 4.0", "Shriram_sahkari_sakhar_karkhana.jpg"),
        (960, 676, "फलटण संस्थानचा नकाशा (१९१८)", "इतिहास", "अज्ञात", "Public domain", "Phaltan_State,_1918.jpg"),
    ],
    "man": [
        (960, 720, "म्हसवड येथील उद्यान", "शहर", "Phoenixhit", "CC BY-SA 4.0", "Mhaswad_Garden.jpg"),
        (960, 432, "अनभुलेवाडी, माण तालुका", "गाव", "Pranaykisaningale", "CC BY 4.0", "Anbhulewadi-pranay4.jpg"),
    ],
    "khatav": [
        (960, 541, "श्री भवानी संग्रहालय व ग्रंथालय, औंध", "शिक्षण व संस्कृती", "Phoenixhit", "CC BY-SA 4.0", "Shri_Bhavani_Museum_%26_Library,_Aundh_(Satara).jpg"),
        (960, 539, "औंध गावाचे विहंगम दृश्य", "वारसा", "Samir Dhanaji More", "CC BY-SA 4.0", "Top_view_of_aundh_village_from_Temple_on_hill.jpg"),
        (960, 720, "वडूजची मुख्य बाजारपेठ", "व्यवसाय", "Nikhilshinde265", "CC BY-SA 4.0", "Main_Market,Vaduj.jpg"),
        (960, 602, "येरळा नदी, पुसेगाव", "निसर्ग", "सुबोध कुलकर्णी", "CC BY-SA 4.0", "Yerala_Nadi_in_Pusegaon.jpg"),
    ],
    "koregaon": [
        (960, 720, "रहिमतपूर नगरपरिषद (स्थापना १८५३)", "सार्वजनिक जीवन", "Mahesh kashinath gaikwad", "CC BY-SA 3.0", "Muncipal_corp_rahimatpur.JPG"),
        (960, 567, "सखरगडावरील सूर्यास्त", "निसर्ग", "Praveen bhosale", "CC BY-SA 4.0", "Sunset_veiw_for_Sakhargadnivasini_temple.jpg"),
    ],
    "patan": [
        (960, 640, "कोयना धरणाच्या पायथ्याचे वीजगृह", "ऊर्जा", "सुबोध कुलकर्णी", "CC BY-SA 4.0", "Powerhouse_at_the_base_of_Koyna_Dam-Satara-Maharashtra.jpg"),
        (960, 640, "कोयना धरणाचे सांडवे", "ऊर्जा", "सुबोध कुलकर्णी", "CC BY-SA 4.0", "Spillways_of_Koyna_Dam-Satara-Maharashtra.jpg"),
        (960, 1707, "स्वातंत्र्यसैनिक स्मारक, पाटण तहसील कार्यालय", "सार्वजनिक जीवन", "सुबोध कुलकर्णी", "CC BY-SA 4.0", "Freedom_fighters_memorial_at_Patan_Tahsil_office,_Satara_district.jpg"),
        (960, 720, "कोयना नदीकाठ", "निसर्ग", "Witchemx", "CC BY 4.0", "Koyna_riverbanks.jpg"),
    ],
    "jaoli": [
        (960, 720, "कास गाव आणि परिसर", "गाव", "Phadke09", "CC BY-SA 4.0", "Kaas_Villege,_Satara_District.jpg"),
        (960, 720, "कास पठारावरील रानफूल", "निसर्ग", "Phadke09", "CC BY-SA 4.0", "Wild_Flower_at_Kaas_Plateau.jpg"),
        (960, 720, "बामणोली गाव", "पर्यटन व व्यवसाय", "Vinayaraj", "CC BY-SA 4.0", "Bamnoli_-_vrvbsatara102k23iph_(3).jpg"),
    ],
    "khandala": [
        (960, 361, "शिरवळ लेणी", "वारसा", "Partner", "CC BY-SA 3.0", "Shirwal_cave.jpg"),
        (960, 376, "सुभानमंगळ किल्ला, शिरवळ", "किल्ले", "Digigav.in", "CC BY-SA 4.0", "Subhan_Mangal_Killa_Shirwal.jpg"),
        (960, 640, "मुलगी वाचवा जनजागृती दिंडी, लोणंद (२०१८)", "समाज", "संजीव बोंडे", "CC BY-SA 4.0", "March_(dindi)_for_awareness_to_save_girls,_Lonand-Satara,Maharashtra.jpg"),
    ],
}

MAIN_TAG = {"district": "निसर्ग", "satara": "वारसा", "karad": "निसर्ग", "wai": "वारसा", "mahabaleshwar": "निसर्ग",
            "phaltan": "निसर्ग", "man": "किल्ले", "khatav": "निसर्ग", "koregaon": "निसर्ग", "patan": "ऊर्जा",
            "jaoli": "निसर्ग", "khandala": "निसर्ग"}

# Sector highlights: (title, text). Public life = history and civic facts only, no parties or sitting politicians.
SECTORS = {
    "district": [
        ("शिक्षण", "रयत शिक्षण संस्थेचे मुख्यालय साताऱ्यात आहे; १९१९ मध्ये कर्मवीर भाऊराव पाटील यांनी स्थापन केलेली ही संस्था पश्चिम महाराष्ट्रात शिक्षणाचा कणा आहे. देशातील पहिली सैनिक शाळा (१९६१) साताऱ्यात आहे."),
        ("उद्योग व व्यवसाय", "कोयना जलविद्युत प्रकल्पाची स्थापित क्षमता १,९६० मेगावॅट आहे. कराड परिसर साखर कारखान्यांसाठी, महाबळेश्वर GI स्ट्रॉबेरीसाठी, तर फलटण कमिन्सच्या इंजिन प्रकल्पासाठी ओळखले जाते."),
        ("सार्वजनिक जीवन", "१९४३–४६ मधील साताऱ्याचे प्रतिसरकार, १९३८ मधील औंधचा ग्रामस्वराज्य प्रयोग आणि महाराष्ट्राचे पहिले मुख्यमंत्री यशवंतराव चव्हाण: लोकशाहीच्या इतिहासात साताऱ्याचे मोठे योगदान आहे."),
        ("समाज", "म्हसवड येथे १९९७ मध्ये सुरू झालेली माणदेशी महिला सहकारी बँक ही ग्रामीण महिलांसाठी, ग्रामीण महिलांनी चालवलेली देशातील पहिली बँक मानली जाते."),
    ],
    "satara": [
        ("शिक्षण", "रयत शिक्षण संस्थेचे मुख्यालय सातारा शहरात आहे. सैनिक स्कूल, सातारा (२३ जून १९६१) ही देशातील पहिली सैनिक शाळा, तर यशवंतराव चव्हाण इन्स्टिट्यूट ऑफ सायन्ससारखी महाविद्यालये शहराला शिक्षणाचे केंद्र बनवतात."),
        ("उद्योग व व्यवसाय", "सातारी कंदी पेढे ही शहराची खास ओळख. 'सातारी कंदी पेढा उत्पादक संघा'ने त्यासाठी भौगोलिक मानांकनाचा (GI) अर्ज केला असून तो सध्या प्रक्रियेत आहे."),
        ("सार्वजनिक जीवन", "१८४८ मध्ये 'दत्तक वारसा नामंजूर' धोरणाखाली खालसा झालेले पहिले संस्थान सातारा होते. १९४३–४६ मध्ये साताऱ्यातील प्रतिसरकारने ब्रिटिश सत्तेला आव्हान दिले."),
        ("समाज", "'सैनिकांचे आणि पेन्शनर्सचे शहर' अशी साताऱ्याची ओळख आहे. जवळच्या अपशिंगे (मिलिटरी) गावात जवळपास प्रत्येक कुटुंबाने देशसेवा केली आहे."),
    ],
    "karad": [
        ("शिक्षण", "१९६० मध्ये स्थापन झालेले शासकीय अभियांत्रिकी महाविद्यालय, कराड २०१५ पासून स्वायत्त आहे. कराड हे पश्चिम महाराष्ट्रातील महत्त्वाचे शैक्षणिक केंद्र मानले जाते."),
        ("उद्योग व व्यवसाय", "आसपासच्या अनेक साखर कारखान्यांमुळे कराडला 'महाराष्ट्राचा साखरेचा वाडगा' म्हटले जाते. कोयना प्रकल्पासाठी १९५५ मध्ये येथे धावपट्टी बांधण्यात आली होती."),
        ("सार्वजनिक जीवन", "महाराष्ट्राचे पहिले मुख्यमंत्री आणि पुढे देशाचे उपपंतप्रधान झालेले यशवंतराव चव्हाण (१९१३–१९८४) कराडचे. त्यांचे स्मारक प्रीतिसंगमावर आहे."),
        ("क्रीडा", "गोळेश्वर (कराड) येथील कुस्तीगीर खाशाबा जाधव यांनी १९५२ च्या हेलसिंकी ऑलिम्पिकमध्ये कांस्यपदक जिंकले: स्वतंत्र भारताचे पहिले वैयक्तिक ऑलिम्पिक पदक."),
    ],
    "wai": [
        ("शिक्षण व ज्ञान", "महाराष्ट्र राज्य मराठी विश्वकोश निर्मिती मंडळाचे कार्यालय वाईत आहे. तर्कतीर्थ लक्ष्मणशास्त्री जोशी (१९०१–१९९४) यांनी विश्वकोशाची पायाभरणी केली. प्राज्ञ पाठशाळा आणि किसन वीर महाविद्यालय या वाईच्या प्रमुख संस्था."),
        ("उद्योग व व्यवसाय", "३०० हून अधिक चित्रपटांचे चित्रीकरण झाल्याने चित्रपट पर्यटन हा वाईचा महत्त्वाचा व्यवसाय आहे. बी. जी. शिर्के कन्स्ट्रक्शन टेक्नॉलॉजी कंपनीचे संस्थापक बी. जी. शिर्के यांचे नाव वाईशी जोडलेले आहे."),
        ("सार्वजनिक जीवन", "पेशवाईतील मुत्सद्दी नाना फडणवीस (१७४२–१८००) यांचा जन्म मेणवली येथे झाला. झाशीच्या राणी लक्ष्मीबाईंच्या तांबे घराण्याचे मूळ वाईत आहे."),
        ("कला", "लोकशाहीर कृष्णराव साबळे (१९२३–२०१५) आणि कवी वामन पंडित (१६०८–१६९५) यांचे नाव वाईशी जोडलेले आहे."),
    ],
    "mahabaleshwar": [
        ("शिक्षण", "याच तालुक्यातील पाचगणी १९व्या शतकाच्या अखेरीपासून निवासी शाळांसाठी प्रसिद्ध आहे. मुंबई, पुण्यासह देशभरातून विद्यार्थी येथे शिकायला येतात."),
        ("उद्योग व व्यवसाय", "स्ट्रॉबेरी, रासबेरी, तुती आणि जांभूळ येथे पिकतात, आणि त्यावर आधारित जॅम, सरबत बनवणारे उद्योग गुरेघर, भोसे येथे आहेत. मांघर हे खादी ग्रामोद्योग आयोगाच्या योजनेतून २०२२ मध्ये विकसित झालेले देशातील पहिले 'मधाचे गाव' आहे."),
        ("सार्वजनिक जीवन", "ब्रिटिश काळात महाबळेश्वर मुंबई प्रांताची उन्हाळी राजधानी होते. आज पर्यटन हा तालुक्यातील महत्त्वाचा व्यवसाय आहे."),
    ],
    "phaltan": [
        ("शिक्षण व संशोधन", "निंबकर कृषी संशोधन संस्था शेती, अक्षय ऊर्जा आणि पशुपालनावर काम करते. संस्थेशी जोडलेले बी. व्ही. निंबकर (पद्मश्री २००६) आणि अनिल राजवंशी (पद्मश्री २०२२) फलटणचा अभिमान आहेत. मुधोजी महाविद्यालय हे शहरातील प्रमुख महाविद्यालय."),
        ("उद्योग व व्यवसाय", "कमिन्स इंडियाचा सुमारे ३०० एकरांवरील इंजिन निर्मिती प्रकल्प फलटणमध्ये आहे. न्यू फलटण शुगर वर्क्स (साखरवाडी) आणि श्रीराम सहकारी साखर कारखाना हे दोन साखर कारखाने येथे आहेत."),
        ("सार्वजनिक जीवन", "फलटण हे ब्रिटिश काळात मुंबई प्रांतातील सुमारे १,०२८ चौ. किमीचे मराठा संस्थान होते, आणि नाईक निंबाळकर घराणे येथे राज्य करत होते."),
    ],
    "man": [
        ("उद्योग व व्यवसाय", "१९९७ मध्ये म्हसवड येथे चेतना गाला सिन्हा यांनी स्थापन केलेली माणदेशी महिला सहकारी बँक ही ग्रामीण महिलांसाठी आणि ग्रामीण महिलांनी चालवलेली देशातील पहिली बँक आहे."),
        ("शिक्षण", "माणदेशी फाउंडेशन ग्रामीण महिला उद्योजकांसाठी बिझनेस स्कूल, सामुदायिक रेडिओ आणि आर्थिक साक्षरतेचे वर्ग चालवते."),
        ("सार्वजनिक जीवन", "दहिवडी नगरपंचायत हे तालुक्याचे मुख्यालय, तर म्हसवड नगरपरिषद हे सर्वात मोठे शहर. दुष्काळप्रवण असल्याने आंधळी, राजेवाडी धरणे आणि जलसंधारणाचे काम येथे महत्त्वाचे आहे."),
    ],
    "khatav": [
        ("शिक्षण व संस्कृती", "१९३८ मध्ये स्थापन झालेल्या औंध येथील श्री भवानी संग्रहालयात ८,००० हून अधिक कलावस्तू आहेत."),
        ("सार्वजनिक जीवन", "१९३८–१९४७ मधील 'औंध प्रयोग' हा ग्रामस्वराज्याचा ऐतिहासिक प्रयोग होता. राजा भवानराव पंत प्रतिनिधी यांनी सत्ता लोकांकडे सोपवली, गावांत प्रौढ मताधिकाराने पंचायती आल्या, आणि महात्मा गांधींनी संविधानाचा अंतिम मसुदा सांगितला. या काळात २७ प्राथमिक, १४ माध्यमिक आणि ३ उच्च माध्यमिक शाळा उभ्या राहिल्या."),
        ("समाज", "कटगुण हे महात्मा जोतिबा फुले यांचे मूळ गाव आहे. वडूज ही तालुक्याची मुख्य बाजारपेठ आहे."),
    ],
    "koregaon": [
        ("शिक्षण व संस्कृती", "रहिमतपूर येथे सरदार बाबासाहेब माने महाविद्यालयासह अनेक शाळा-महाविद्यालये आहेत. प्रसिद्ध मराठी नाटककार वसंत कानेटकर यांचा जन्म रहिमतपूरचा."),
        ("सार्वजनिक जीवन", "रहिमतपूर नगरपरिषदेची स्थापना १८५३ मध्ये झाली, ती राज्यातील जुन्या नगरपरिषदांपैकी एक आहे. ब्रिटिश काळात रहिमतपूर हेच तालुक्याचे मुख्यालय होते."),
        ("शेती", "तिळगंगा, वसना आणि वांगणा नद्या तसेच सोळशी, देऊर धरणांमुळे तालुक्यात शेती हा मुख्य व्यवसाय आहे."),
    ],
    "patan": [
        ("उद्योग व ऊर्जा", "१९६४ पासून कार्यरत कोयना जलविद्युत प्रकल्पाची स्थापित क्षमता १,९६० मेगावॅट आहे. शिवसागर जलाशय सुमारे ५० किमी लांब पसरला आहे. पाटण शहरात वीटभट्टी हा मोठा व्यवसाय असून सोमवारी आठवडी बाजार भरतो."),
        ("शिक्षण", "कोयना एज्युकेशन संस्थेचे बाळासाहेब देसाई महाविद्यालय आणि दोन अध्यापक विद्यालये पाटणमध्ये आहेत."),
        ("सार्वजनिक जीवन", "स्वातंत्र्य लढ्यात पाटण तालुक्याचे योगदान मोठे आहे; तहसील कार्यालयात स्वातंत्र्यसैनिकांचे स्मारक आहे. १९६७ च्या कोयनानगर भूकंपानंतर धरणाची दुरुस्ती करून ते पुन्हा मजबूत करण्यात आले."),
    ],
    "jaoli": [
        ("शिक्षण", "जिल्हा परिषदेच्या २०० प्राथमिक शाळा आणि २७६ अंगणवाड्या डोंगराळ जावळीत शिक्षण पोहोचवतात."),
        ("उद्योग व व्यवसाय", "बामणोली आणि मुनावळे येथील नौकाविहार, कास पठार आणि वासोटा ट्रेक यांमुळे पर्यटन हा स्थानिकांचा महत्त्वाचा व्यवसाय आहे."),
        ("सार्वजनिक जीवन", "मेढा नगरपंचायत हे तालुक्याचे मुख्य ठिकाण. तालुक्यात ५ प्राथमिक आरोग्य केंद्रे आणि २५ उपकेंद्रे आहेत."),
    ],
    "khandala": [
        ("शिक्षण", "स्त्री शिक्षणाची प्रणेती सावित्रीबाई फुले यांचे जन्मगाव नायगाव याच तालुक्यात आहे. खंडाळा शहराचा साक्षरता दर ९१.१२% आहे."),
        ("उद्योग व व्यवसाय", "पुणे जिल्ह्याला लागून असलेल्या खंडाळा औद्योगिक वसाहतीकडे (MIDC) नवे उद्योग आकर्षित होत आहेत. तरीही तालुक्यात शेती हाच मुख्य व्यवसाय आहे."),
        ("समाज", "लोणंद येथे संत ज्ञानेश्वर महाराजांच्या पालखीचा अडीच दिवस मुक्काम असतो. २०१८ मध्ये लोणंदमध्ये 'मुलगी वाचवा' जनजागृतीसाठी दिंडी काढण्यात आली."),
    ],
}

EXTRA_SOURCES = {
    "district": [("Wikipedia: Rayat Shikshan Sanstha", WP + "Rayat_Shikshan_Sanstha"), ("Wikipedia: Aundh Experiment", WP + "Aundh_Experiment"), ("Wikipedia: Chetna Sinha", WP + "Chetna_Sinha")],
    "satara": [("Wikipedia: Rayat Shikshan Sanstha", WP + "Rayat_Shikshan_Sanstha"), ("IP India: Satara Kandi Pedha GI application", "https://search.ipindia.gov.in/GIRPublicSearch/Application/Details/1647")],
    "karad": [("Wikipedia: Karad", WP + "Karad"), ("Wikipedia: GCE Karad", WP + "Government_College_of_Engineering,_Karad"), ("Wikipedia: Khashaba Jadhav", WP + "Khashaba_Dadasaheb_Jadhav")],
    "wai": [("Raj Bhavan: Marathi Vishwakosh Mandal, Wai", "https://rajbhavan-maharashtra.gov.in/?p=38822")],
    "mahabaleshwar": [("ZP Satara: Mahabaleshwar", "https://www.zpsatara.gov.in/?p=8126"), ("Wikipedia: Panchgani", WP + "Panchgani"), ("Knocksense: Manghar honey village", "https://www.knocksense.com/mumbai/indias-first-honey-village-to-come-up-in-maharashtras-manghar")],
    "phaltan": [],
    "man": [("Wikipedia: Chetna Sinha", WP + "Chetna_Sinha")],
    "khatav": [("Wikipedia: Aundh Experiment", WP + "Aundh_Experiment")],
    "koregaon": [("Wikipedia: Rahimatpur", WP + "Rahimatpur")],
    "patan": [("Wikipedia: Patan, Maharashtra", WP + "Patan,_Maharashtra"), ("Wikipedia: Koyna Dam", WP + "Koyna_Dam")],
    "jaoli": [],
    "khandala": [("Wikipedia: Khandala, Satara", WP + "Khandala,_Satara"), ("Free Press Journal: Khandala MIDC", "https://www.freepressjournal.in/pune/chakan-midc-infra-crisis-pushes-20-companies-to-consider-relocating-to-khandala-in-satara")],
}


def _slide(src, w, h, alt, label, tag, eager):
    ratio = w / h
    fit = " dp-fit" if ratio > 2.2 or ratio < 1 else ""
    w480 = min(480, w)
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<figure class="dp-slide{fit}"><img src="{src}-960.webp" srcset="{src}-480.webp {w480}w, {src}-960.webp {w}w" '
            f'sizes="(max-width:1000px) 100vw, 760px" width="{w}" height="{h}" alt="{alt}" {load} decoding="async">'
            f'<figcaption><span class="dp-stag">{tag}</span>{label}</figcaption></figure>')


def carousel(p):
    k = p["key"]
    slides = [_slide(f"{IMG_BASE}sc-darshan-{k}", p["w"], p["h"], p["alt"], p["alt"], MAIN_TAG[k], True)]
    for n, (w, h, label, tag, *_rest) in enumerate(GALLERY[k], 1):
        slides.append(_slide(f"{IMG_BASE}sc-gal-{k}-{n}", w, h, label, label, tag, False))
    return f"""<div class="dp-car" data-car>
        <div class="dp-track" tabindex="0" role="region" aria-roledescription="carousel" aria-label="{p['name']}: फोटो">{''.join(slides)}</div>
        <button type="button" class="dp-nav dp-prev" aria-label="मागील फोटो">‹</button>
        <button type="button" class="dp-nav dp-next" aria-label="पुढील फोटो">›</button>
        <div class="dp-dots" aria-hidden="true"></div>
      </div>"""


def photo_credits(p):
    items = [(p["credit"], p["lic"], p["file"])] + [(a, l, f) for (_w, _h, _lab, _t, a, l, f) in GALLERY[p["key"]]]
    return ", ".join(f'<a href="https://commons.wikimedia.org/wiki/File:{f}" target="_blank" rel="noopener">{a}</a> ({l})' for a, l, f in items)


def sectors(p):
    return "".join(f'<div class="dp-sector"><h3>{t}</h3><p>{x}</p></div>' for t, x in SECTORS[p["key"]])

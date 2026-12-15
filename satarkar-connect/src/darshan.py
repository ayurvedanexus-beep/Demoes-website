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
            "कण्हेरखेड हे शिंदे घराण्याचे मूळ गाव आणि महादजी शिंदे यांचे जन्मस्थान मानले जाते. ब्रिटिश काळात तालुक्याचे मुख्यालय रहिमतपूर होते; नंतर ते कोरेगावला आले.",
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
    src = "".join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in p["sources"])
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
      <figure class="dp-figure">{picture(p, '(max-width:1000px) 100vw, 720px', eager=True)}<figcaption>{credit(p)}</figcaption></figure>
      <p class="dp-lead">{p['lead']}</p>
      {body}
      <h2>पाहण्यासारखे</h2>
      <ul class="dp-see">{see}</ul>
      <p class="en dp-en">{p['en_line']}</p>
    </article>
    <aside class="dp-aside" aria-label="एका नजरेत">
      <div class="dp-facts"><h2>एका नजरेत</h2><dl>{facts}</dl></div>
      <div class="dp-src"><h2>संदर्भ</h2><ul>{src}</ul><p>भेट देण्यापूर्वी वेळा, रस्ते आणि परवानग्या स्थानिक पातळीवर तपासा.</p></div>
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

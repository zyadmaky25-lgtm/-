
import streamlit as st # type: ignore
import random


#                                                                                                                                            -: من السطر 10 الى السطر 47 
#                                                                                                                                                      -: CSS Block
#                                                                          .الكود القادم يستخدم لتنسيق النصوص والخيارات في واجهة المستخدم بحيث تكون من اليمين إلى اليسار، بما يتناسب مع اللغة العربية

st.markdown("""
    <style>
    /* RTL for Arabic text, lists, and inputs */
    [data-testid="stMarkdownContainer"],
    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] ul,
    [data-testid="stExpander"],
    [data-testid="stAlert"],
    [data-testid="stTextInput"] label,
    [data-testid="stTextInput"] input,
    [data-testid="stHeading"] h3 {
        direction: rtl;
        text-align: right;
        width: 100%;
    }

    /* Stretch radio wrapper and align options right */
    [data-testid="stElementContainer"]:has([data-testid="stRadio"]),
    [data-testid="stRadio"] {
        width: 100%;
        direction: rtl;
        text-align: right;
    }

    [data-testid="stRadio"] [role="radiogroup"] {
        align-items: flex-start;
        width: 100%;
    }

    [data-testid="stRadio"] label,
    [data-testid="stSidebar"] button {
        width: 100%;
        direction: rtl;
        text-align: right;
        justify-content: flex-start;
    }
    </style>
""", unsafe_allow_html=True)










if "page" not in st.session_state:
    st.session_state.page = "1"
if "user_name" not in st.session_state:
    st.session_state.user_name = ""


#                                                                                                            -: من السطر 68 الى السطر 97
#                                                                                                  -:الصفحة الأولى (الصفحة الرئيسيه)
#                                               الكود القادم يستخدم للترحيب بالمستخدم مع إدخال الاسم للمتابعة إلى الصفحات الأخرى                                                                                                                                                                                                               

if st.session_state.page == "1":

    st.markdown("<h1 style='text-align: center;'>اهلا بكم</h1>", unsafe_allow_html=True)

    col1,col2=st.columns(2)

    with col1 :
        st.session_state.user_name = st.text_input("name", value=st.session_state.user_name)

    with col2 :
     st.markdown("<h3 style='text-align: right;'>   ادخل اسمك للمتابعة</h3>", unsafe_allow_html=True)

    if st.session_state.user_name:
        st.markdown(f"<h1 style='text-align: center;'>مرحبا {st.session_state.user_name}</h1>", unsafe_allow_html=True)
        with st.sidebar:
            if st.button("الانتقال إلى صفحة الأسئلة الشائعة"):
                st.session_state.page = "2"
                st.rerun()
            if st.button("الانتقال إلى صفحة التحقق من قوة كلمة المرور"):
                st.session_state.page = "3"
                st.rerun()
            if st.button("الانتقال الى صفحه التأكد من آمان الروابط") :
                st.session_state.page = "4"
                st.rerun()
            if st.button("الانتقال الى صفحه اختبار الامن السيبراني") : 
                st.session_state.page = "5"
                st.rerun()

    else:
        st.warning("الرجاء إدخال اسمك للمتابعة")



#                                                                                                           -: من السطر 105 الى السطر 134
#                                                                                               -: الصفحة الثانية (صفحة الاسئلة الشائعه) 
#                                                            هذا الكود يستخدم لعرض الأسئلة الشائعة حول الأمن السيبراني والإجابات عليها

elif st.session_state.page == "2":
    st.markdown("<h1 style='text-align: center;'><u>هذه هي صفحة الاسئلة الشائعه</u></h1>", unsafe_allow_html=True)

    st.subheader(f"مرحبا {st.session_state.user_name}، إليك بعض الأسئلة الشائعة حول الأمن السيبراني والإجابات عليها")

    with st.expander("ما هو أهم إجراء يمكنني اتخاذه للبقاء آمنًا عبر الإنترنت؟"):
        st.write("أهم إجراء يمكنك اتخاذه للبقاء آمنًا عبر الإنترنت هو استخدام كلمات مرور قوية وفريدة لكل حساب، وتفعيل المصادقة الثنائية (2FA) عند توفرها. كما يجب أن تكون حذرًا من الروابط المشبوهة وعدم مشاركة معلوماتك الشخصية مع مصادر غير موثوقة.")

    with st.expander("كيف يمكنني كشف و رصد روابط التصيد الاحتيالي؟"):
     st.write("يمكنك كشف روابط التصيد الاحتيالي من خلال التحقق من عنوان URL قبل النقر عليه، والبحث عن علامات التحذير مثل الأخطاء الإملائية أو النطاقات الغريبة. كما يمكنك استخدام أدوات فحص الروابط عبر الإنترنت للتحقق من سلامتها.")   

    with st.expander("هل شبكات الواي فاي العامة آمنة للاستخدام؟"):
     st.write("شبكات الواي فاي العامة ليست آمنة دائمًا، حيث يمكن أن تكون عرضة للاختراق والتجسس. من الأفضل استخدام شبكة افتراضية خاصة (VPN) عند الاتصال بشبكات عامة، وتجنب الوصول إلى المعلومات الحساسة مثل الحسابات المصرفية أو البريد الإلكتروني أثناء استخدام هذه الشبكات.")

    with st.expander("ماذا أفعل إذا كنت أعتقد أنني تعرضت للاحتيال عبر الإنترنت؟"):
     st.write("إذا كنت تعتقد أنك تعرضت للاحتيال عبر الإنترنت، يجب عليك اتخاذ الخطوات التالية: تغيير كلمات المرور الخاصة بك على الفور، الاتصال بالمؤسسات المالية إذا كانت معلوماتك المصرفية قد تم الوصول إليها، والإبلاغ عن الحادث للسلطات المختصة أو المنصات التي تعرضت فيها للاحتيال. كما يجب مراقبة حساباتك بعناية لأي نشاط غير معتاد.")

    with st.expander("كيف يمكنني حماية اطفالي على الإنترنت؟"):
        st.write("لحماية أطفالك على الإنترنت، يمكنك استخدام أدوات الرقابة الأبوية لتقييد الوصول إلى المحتوى غير المناسب، وتعليمهم عن مخاطر الإنترنت وكيفية التعرف على الروابط المشبوهة. كما يجب مراقبة نشاطهم عبر الإنترنت وتشجيعهم على التحدث معك إذا واجهوا أي مشاكل أو محتوى مريب.")

    with st.sidebar :
         if st.button("الذهاب إلى صفحة التحقق من قوة كلمة المرور"):
             st.session_state.page = "3"
             st.rerun()
         if st.button("الانتقال الى صفحه التأكد من آمان الروابط") :
             st.session_state.page = "4"
             st.rerun()
         if st.button("الانتقال الى صفحه اختبار الامن السيبراني") :
             st.session_state.page = "5"
             st.rerun()




#                                                                                                                               -: من السطر 143 الى السطر 190
#                                                                                                       -: الصفحة الثالثة (صفحة التحقق من قوة كلمة المرور)
#                                                         هذا الكود يستخدم للتحقق من قوة كلمة المرور التي يدخلها المستخدم ويعطيه ملاحظات حول مدى قوتها

elif st.session_state.page == "3":
    st.markdown("<h1 style='text-align: center;'><u>هذه هي صفحة التحقق من قوة كلمة المرور</u></h1>", unsafe_allow_html=True)

    st.subheader(f"مرحبا {st.session_state.user_name}، يمكنك التحقق من قوة كلمة المرور هنا")

    is_valid = False


    password = st.text_input(" ادخل كلمة المرور : ")
    st.write("لا تدخل كلمة المرور الخاصة بك هنا. هذا مجرد مثال على كيفية التحقق من قوة كلمة المرور.")


    is_english = all(32 <= ord(char) <= 126 for char in password)


    if password :
        is_valid = True
        if len(password) < 8:
            st.warning("كلمة المرور يجب أن تكون على الأقل 8 أحرف.")
            is_valid = False
        if not any(char.isupper() for char in password):
            st.warning("كلمة المرور يجب أن تحتوي على حرف كبير واحد على الأقل.")
            is_valid = False
        if not any(char.isdigit() for char in password):
            st.warning("كلمة المرور يجب أن تحتوي على رقم.")
            is_valid = False
         if not any(char in r"!@#$%^&*()-_=+[{]}\|;:'\",<.>/?`~" for char in password):
            st.warning("كلمة المرور يجب أن تحتوي على رمز خاص.")
            is_valid = False
        if not is_english:
            st.warning("كلمة المرور يجب أن تحتوي على أحرف إنجليزية فقط.")
            is_valid = False


    if is_valid== True :
            st.success("كلمة المرور صالحة.")


    with st.sidebar :
        if st.button("الذهاب إلى صفحة الأسئلة الشائعة"):
            st.session_state.page = "2"
            st.rerun()
        if st.button("الانتقال الى صفحه التأكد من آمان الروابط") :
            st.session_state.page = "4"
            st.rerun()
        if st.button("الانتقال الى صفحه اختبار الامن السيبراني") :
            st.session_state.page = "5"
            st.rerun()

#                                                                                                                      -: من السطر 196 الى السطر 474
#                                                                                                           -: الصفحة الرابعة (صفحة فاحص الروابط المشبوهة)
#                                                                       هذا الكود يستخدم لفحص الروابط المشبوهة التي يدخلها المستخدم ويعطيه تقييمًا لمستوى الخطر المرتبط بالرابط

elif st.session_state.page == "4":

    st.markdown("<h1 style='text-align: center;'><u>فاحص الروابط المشبوهة </u></h1>", unsafe_allow_html=True)

    st.subheader(f"مرحبا {st.session_state.user_name}، يمكنك فحص الروابط المشبوهة هنا")

    st.write("الصق أي رابط هنا لفحصه والتأكد من عدم وجود علامات تصيد احتيالي:")

    url = st.text_input("أدخل الرابط هنا (مثال: http://example.com) :")

    if st.button("فحص الرابط"):
        if url:
            risk_score = 0
            warnings = []
            url_lower = url.lower().strip()

            if not url_lower.startswith("https://"):
                risk_score += 1
                warnings.append(" الرابط لا يستخدم بروتوكول الحماية المشفر (HTTPS).")

            if "@" in url_lower:
                risk_score += 2
                warnings.append("الرابط يحتوي على رمز (@)، وهي خدعة شائعة لإخفاء الموقع الحقيقي.")

            domain_part = url_lower.replace("https://", "").replace("http://", "").split("/")[0]
            if domain_part.replace(".", "").isdigit():
                risk_score += 2
                warnings.append("الرابط يستخدم عنوان IP رقمي بدلاً من اسم موقع معروف.")

            if domain_part.count(".") > 3:
                risk_score += 1
                warnings.append("الرابط يحتوي على نطاقات فرعية كثيرة جداً، مما قد يدل على محاولة تقليد موقع رسمي.")

            suspicious_words = ["login", "verify", "update", "free", "prize", "bank", "secure", "account", "winner"]
            found_words = [word for word in suspicious_words if word in url_lower]
            if found_words:
                risk_score += 1
                warnings.append(f"الرابط يحتوي على كلمات مثيرة للشك: {', '.join(found_words)}")

            st.subheader("نتيجة الفحص:")
            if risk_score == 0:
                st.success(" الرابط يبدو آمناً مبدئياً، ولكن تأكد دائماً من مصدر الرسالة.")
            elif risk_score <= 2:
                st.warning(" الرابط مشبوه إلى حد ما. توخَّ الحذر قبل إدخال أي بيانات.")
            else:
                st.error(" خطر مرتفع! هذا الرابط يحمل علامات قوية للتصيد الاحتيالي. لا تقم بفتحه.")

            if warnings:
                st.write("**الأسباب المكتشفة:**")
                for w in warnings:
                    st.write(f"- {w}")
        else:
            st.warning("الرجاء إدخال رابط أولاً للفحص.")

    with st.sidebar:
        if st.button("الذهاب إلى صفحة الأسئلة الشائعة"):
            st.session_state.page = "2"
            st.rerun()
        if st.button("الذهاب إلى صفحة التحقق من قوة كلمة المرور"):
            st.session_state.page = "3"
            st.rerun()
        if st.button("الذهاب إلى صفحة اختبار الأمن السيبراني"):
            st.session_state.page = "5"
            st.rerun()
#                                                                                                                       -: من السطر 264 الى السطر 406
#                                                                                                      -: الصفحة الخامسة (صفحة اختبار الأمن السيبراني التفاعلي)
#                                  هذا الكود يستخدم لإنشاء اختبار تفاعلي حول الأمن السيبراني، حيث يمكن للمستخدم الإجابة على أسئلة متعددة الخيارات والحصول على نتيجته النهائية مع تقييم أدائه

elif st.session_state.page == "5":
    st.markdown("<h1 style='text-align: center;'><u>اختبار الأمن السيبراني التفاعلي </u></h1>", unsafe_allow_html=True)

    st.subheader(f"مرحبا {st.session_state.user_name}، يمكنك اختبار معرفتك بالأمن السيبراني من خلال الإجابة على الأسئلة التالية:")

    question_bank = [
        {
            "q": "ما هي أفضل ممارسة لإنشاء كلمات المرور؟",
            "options": [
                "استخدام نفس كلمة المرور لجميع حساباتي",
                "استخدام كلمة مرور طويلة ومختلفة لكل حساب تحتوي على حروف وأرقام ورموز",
                "استخدام تاريخ ميلادي ورقم هاتفي"
            ],
            "answer": "استخدام كلمة مرور طويلة ومختلفة لكل حساب تحتوي على حروف وأرقام ورموز"
        },
        {
            "q": "وصلتك رسالة تخبرك بفوزك بجائزة وتطلب الضغط على رابط لتأكيد بياناتك، ماذا تفعل؟",
            "options": [
                "أضغط على الرابط فوراً وأدخل بياناتي",
                "أقوم بإرسال الرابط لأصدقائي",
                "أتجاهل الرسالة ولا أضغط على الرابط لأنها محاولة تصيد احتيالي"
            ],
            "answer": "أتجاهل الرسالة ولا أضغط على الرابط لأنها محاولة تصيد احتيالي"
        },
        {
            "q": "هل يُنصح بإجراء معاملات بنكية عبر شبكة واي فاي عامة (مثل المقاهي)؟",
            "options": [
                "نعم، طالما أن الإنترنت سريع ومجاني",
                "لا، لأن الشبكات العامة غير مشفرة ويمكن للمخترقين مراقبة بياناتك",
                "نعم، في أوقات النهار فقط"
            ],
            "answer": "لا، لأن الشبكات العامة غير مشفرة ويمكن للمخترقين مراقبة بياناتك"
        },
        {
            "q": "ما هو أول إجراء يجب اتخاذه إذا شككت أن حسابك قد تم اختراقه؟",
            "options": [
                "إغلاق الهاتف لمدة أسبوع",
                "تغيير كلمة المرور فوراً وتفعيل المصادقة الثنائية (2FA)",
                "حذف التطبيق وإعادة تحميله فقط"
            ],
            "answer": "تغيير كلمة المرور فوراً وتفعيل المصادقة الثنائية (2FA)"
        },
        {
            "q": "أي من الروابط التالية يبدو أكثر أماناً لتسجيل الدخول إلى موقع رسمي؟",
            "options": [
                "http://bank-login-free-prize.com",
                "http://192.168.1",
                "https://bank.com"
            ],
            "answer": "https://bank.com"
        },
        {
            "q": "ما فائدة تفعيل المصادقة الثنائية (2FA) على حساباتك؟",
            "options": [
                "تسرّع من سرعة الإنترنت",
                "تضيف طبقة حماية ثانية حتى لو سرق المخترق كلمة مرورك",
                "تحفظ كلمات المرور تلقائياً"
            ],
            "answer": "تضيف طبقة حماية ثانية حتى لو سرق المخترق كلمة مرورك"
        },
        {
            "q": "لماذا من المهم تحديث نظام الهاتف والتطبيقات باستمرار؟",
            "options": [
                "لتغيير ألوان الشاشة فقط",
                "لإغلاق الثغرات الأمنية التي يستغلها المخترقون",
                "لتقليل مساحة التخزين"
            ],
            "answer": "لإغلاق الثغرات الأمنية التي يستغلها المخترقون"
        },
        {
            "q": "ماذا يعني وجود رمز القفل و (HTTPS) في بداية رابط الموقع؟",
            "options": [
                "أن الموقع مجاني بالكامل",
                "أن الاتصال بين جهازك والموقع مشفر وآمن",
                "أن الموقع لا يحتوي على صور"
            ],
            "answer": "أن الاتصال بين جهازك والموقع مشفر وآمن"
        },
        {
            "q": "ما هو خطر برامج الفدية (Ransomware) على جهازك؟",
            "options": [
                "تقوم ببطء سرعة الواي فاي في المنزل",
                "تقفل ملفاتك وتشفرها وتطلب دفع مال مقابل استرجاعها",
                "تمسح سجل البحث في المتصفح فقط"
            ],
            "answer": "تقفل ملفاتك وتشفرها وتطلب دفع مال مقابل استرجاعها"
        },
        {
            "q": "ما هي الطريقة الأضمن لحماية ملفاتك المهمة من الضياع أو الفيروسات؟",
            "options": [
                "حفظها في مجلد التنزيلات على الجهاز",
                "أخذ نسخ احتياطية بشكل دوري على قرص خارجي أو سحابة موثوقة",
                "تغيير أسماء الملفات كل فترة"
            ],
            "answer": "أخذ نسخ احتياطية بشكل دوري على قرص خارجي أو سحابة موثوقة"
        },
        {
            "q": "اتصل بك شخص يدعي أنه من خدمة عملاء البنك وطلب الرمز المرسل لهاتفك، ماذا تفعل؟",
            "options": [
                "أعطيه الرمز بسرعة حتى لا يتوقف حسابي",
                "أرفض إعطاءه الرمز وأغلق المكالمة لأن البنك لا يطلب رموز التحقق أبداً",
                "أطلب منه إرسال رسالة تأكيد أولاً"
            ],
            "answer": "أرفض إعطاءه الرمز وأغلق المكالمة لأن البنك لا يطلب رموز التحقق أبداً"
        },
        {
            "q": "وجدت فلاشة (USB) مرمية في مكان عام ولا تعرف صاحبها، ما التصرف الصحيح؟",
            "options": [
                "أوصلها بجهازي لأعرف لمن تعود",
                "لا أوصلها بجهازي أبداً لأنها قد تنقل فيروسات بمجرد توصيلها",
                "أفتحها على جهاز لا يتصل بالإنترنت"
            ],
            "answer": "لا أوصلها بجهازي أبداً لأنها قد تنقل فيروسات بمجرد توصيلها"
        },
        {
            "q": "ما هو دور الجدار الناري (Firewall) في حماية جهازك؟",
            "options": [
                "تنظيف الجهاز من الملفات المؤقتة",
                "مراقبة الاتصال بالشبكة ومنع محاولات الدخول غير المصرح بها",
                "حفظ كلمات المرور في المتصفح"
            ],
            "answer": "مراقبة الاتصال بالشبكة ومنع محاولات الدخول غير المصرح بها"
        },
        {
            "q": "هل يُنصح بمشاركة صور بطاقة الهوية أو تذكرة السفر على حساباتك العامة؟",
            "options": [
                "نعم، طالما أن الحساب خاص بالأصدقاء فقط",
                "لا، لأن البيانات الموجودة عليها قد تُستخدم في سرقة الهوية أو الاحتيال",
                "نعم، إذا قمت بتغطية الصورة الشخصية فقط"
            ],
            "answer": "لا، لأن البيانات الموجودة عليها قد تُستخدم في سرقة الهوية أو الاحتيال"
        },
        {
            "q": "متى يكون استخدام شبكة (VPN) مفيداً بشكل خاص؟",
            "options": [
                "عند الرغبة في تقوية إشارة الواي فاي البعيدة",
                "عند الاتصال بشبكة إنترنت عامة لحماية بياناتك وتشفير اتصالك",
                "عند تحميل التطبيقات من المتجر الرسمي"
            ],
            "answer": "عند الاتصال بشبكة إنترنت عامة لحماية بياناتك وتشفير اتصالك"
        }
    ]

    if "quiz_id" not in st.session_state:
        st.session_state.quiz_id = 0

    if "quiz_questions" not in st.session_state:
        picked = random.sample(question_bank, 5)
        for item in picked:
            random.shuffle(item["options"])
        st.session_state.quiz_questions = picked

    if st.button("تغيير الأسئلة (اختبار جديد)"):
        picked = random.sample(question_bank, 5)
        for item in picked:
            random.shuffle(item["options"])
        st.session_state.quiz_questions = picked
        st.session_state.quiz_id += 1
        st.rerun()

    st.write("---")

    user_answers = []
    for i, item in enumerate(st.session_state.quiz_questions):
        st.markdown(f"<h4 dir='rtl' style='text-align: right;'>{i+1}. {item['q']}</h4>", unsafe_allow_html=True)
        choice = st.radio(
            f"q_{i}",
            item["options"],
            index=None,
            label_visibility="collapsed",
            key=f"radio_{st.session_state.quiz_id}_{i}"
        )
        user_answers.append(choice)

    st.write("---")

    if st.button("عرض النتيجة النهائية"):
        if None in user_answers:
            st.warning("الرجاء الإجابة على جميع الأسئلة الخمسة أولاً!")
        else:
            score = 0
            for i, item in enumerate(st.session_state.quiz_questions):
                if user_answers[i] == item["answer"]:
                    score += 1

            st.markdown(f"<h2 style='text-align: center;'>نتيجتك: {score} من 5</h2>", unsafe_allow_html=True)

            if score == 5:
                st.success("ممتاز! أنت خبير في الأمن السيبراني.")
                st.balloons()
            elif score >= 3:
                st.info("جيد جداً! لديك وعي أمني جيد.")
            else:
                st.error("انتبه! ننصحك بمراجعة صفحة الأسئلة الشائعة.")

    with st.sidebar:
        if st.button("الذهاب إلى صفحة الأسئلة الشائعة"):
            del st.session_state.quiz_questions
            st.session_state.quiz_id += 1
            st.session_state.page = "2"
            st.rerun()
        if st.button("الذهاب إلى صفحة التحقق من قوة كلمة المرور"):
            del st.session_state.quiz_questions
            st.session_state.quiz_id += 1
            st.session_state.page = "3"
            st.rerun()
        if st.button("الذهاب إلى صفحة فاحص الروابط المشبوهة"):
            del st.session_state.quiz_questions
            st.session_state.quiz_id += 1
            st.session_state.page = "4"
            st.rerun()




#                         لكي تفاعل الكود يجب عليك كتابه 
#       "streamlit run cybersecurity_project.py"
#                                   terminal في

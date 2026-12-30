import streamlit as st
import importlib
import pandas as pd

# 1. إعدادات الصفحة والألوان المبهجة
st.set_page_config(
    page_title="منصة الأستاذة اعتماد السيد أحمد متولي - 2 إعدادي",
    page_icon="🌟",
    layout="centered"
)

# 2. رابط ملف التحكم (Google Sheets CSV) - ضعي الرابط الذي نسختيه هنا
SHEET_CSV_URL = "https://docs.google.com/spreadsheets/d/e/2PACX-1vTf6apkjNxjeLVI4SSxIWvN1QhwM_DOqPGpsLv2X66F3wuv7NLE7soJP7pcuq-sIm_raExHIns9IP9F/pub?output=csv"

@st.cache_data(ttl=60)
def load_students_data():
    return pd.read_csv(SHEET_CSV_URL, dtype=str)

# أكواد احتياطية للأمان
try:
    BACKUP_CODES = {code.strip().upper() for code in st.secrets["valid_codes"]}
except Exception:
    BACKUP_CODES = {"ETEMAD101", "PREP2_2026"}

# 3. تنسيقات الألوان والخطوط العربية (RTL)
st.markdown("""
    <style>
    @import url('https://googleapis.com');
    
    html, body, [class*="css"] {
        font-family: 'Cairo', sans-serif;
        direction: rtl;
        text-align: right;
    }
    
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e4efe9 100%);
    }
    
    .brand-banner {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        color: #ffffff;
        padding: 25px 20px;
        border-radius: 16px;
        text-align: center;
        box-shadow: 0 6px 20px rgba(30, 60, 114, 0.25);
        margin-bottom: 20px;
        border-bottom: 5px solid #ffb300;
    }

    .brand-title {
        font-size: 26px;
        font-weight: 800;
        color: #ffca28;
        margin-bottom: 8px;
    }

    .brand-info {
        font-size: 18px;
        font-weight: 600;
        background-color: rgba(255, 255, 255, 0.12);
        padding: 10px 15px;
        border-radius: 10px;
        display: inline-block;
        margin-top: 8px;
    }

    .main-header {
        background: linear-gradient(90deg, #00b09b 0%, #96c93d 100%);
        color: white;
        padding: 18px;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 4px 15px rgba(0, 176, 155, 0.3);
        margin-bottom: 25px;
    }
    
    .slide-card {
        background-color: #ffffff;
        border-right: 6px solid #ff9800;
        border-top: 2px solid #ffe0b2;
        padding: 22px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.06);
        margin-bottom: 18px;
    }
    
    .slide-title {
        color: #e65100;
        font-size: 22px;
        font-weight: 800;
        margin-bottom: 12px;
    }

    .question-box {
        background: linear-gradient(135deg, #e3f2fd 0%, #bbdefb 100%);
        border-right: 6px solid #1976d2;
        padding: 16px 20px;
        border-radius: 10px;
        margin-top: 15px;
        margin-bottom: 10px;
        font-size: 18px;
        font-weight: 700;
        color: #0d47a1;
        box-shadow: 0 2px 6px rgba(25, 118, 210, 0.15);
    }

    .essay-box {
        background-color: #fff3e0;
        border-right: 6px solid #fb8c00;
        padding: 14px 18px;
        border-radius: 10px;
        margin-top: 15px;
        margin-bottom: 8px;
        font-size: 17px;
        font-weight: 700;
        color: #e65100;
    }

    .book-box {
        background-color: #f3e5f5;
        border-right: 6px solid #8e24aa;
        padding: 15px 18px;
        border-radius: 10px;
        margin-top: 12px;
        margin-bottom: 12px;
        color: #4a148c;
    }

    div[role="radiogroup"] {
        direction: rtl;
        text-align: right;
        background-color: #ffffff;
        padding: 12px 18px;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
    }
    div[role="radiogroup"] label, div[role="radiogroup"] p {
        color: #1a1a1a !important;
        font-weight: 600 !important;
        font-size: 16px !important;
    }
    h1, h2, h3, h4, p, span {
        color: #1a1a1a;
    }
    div[data-testid="stAlert"] p, div[data-testid="stAlert"] span, div[data-testid="stAlert"] strong {
        color: #ffffff !important;
        font-size: 17px !important;
    }
    </style>
""", unsafe_allow_html=True)

# 4. ترويسة المنصة الثابتة في بداية الصفحة دائماً
st.markdown("""
<div class="brand-banner">
    <div class="brand-title">🌟 منصة الأستاذة / اعتماد السيد أحمد متولي 🌟</div>
    <div style="font-size: 17px; margin-bottom: 6px;">للدراسات الاجتماعية - الصف الثاني الإعدادي (الترم الأول)</div>
    <div class="brand-info">
        📞 للاشتراك والشحن وتفعيل الكود: <strong>01227125491</strong> &nbsp;|&nbsp; 💰 قيمة الاشتراك: <strong>150 جنيه</strong>
    </div>
</div>
""", unsafe_allow_html=True)
# 5. إدارة حالة تسجيل الدخول بالكود السري + Google Sheets
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.markdown("### 🔐 تسجيل دخول الطلاب المشتركين")
    st.info("أدخل **الكود السري** الخاص بك لفتح الحصص المباشرة، شرائح المنهج، والاختبارات التفاعلية.")
    
    col1, col2 = st.columns([3, 1])
    with col1:
        entered_code = st.text_input("اكتب كود الاشتراك هنا:", type="password", placeholder="أدخل الكود المكون من حروف وأرقام...")
    with col2:
        st.write("")
        st.write("")
        login_btn = st.button("🚀 دخول المنصة", use_container_width=True)
        
    if login_btn:
        clean_code = entered_code.strip().upper()
        found_in_sheet = False
        
        if SHEET_CSV_URL.startswith("http"):
            try:
                df = load_students_data()
                df['code'] = df['code'].str.strip().str.upper()
                df['status'] = df['status'].str.strip().str.lower()
                
                student = df[(df['code'] == clean_code) & (df['status'] == 'active')]
                if not student.empty:
                    st.session_state.authenticated = True
                    st.session_state.user_code = clean_code
                    st.session_state.student_name = student.iloc[0].get('name', 'طالب مجتهد')
                    st.session_state.zoom_link = student.iloc[0].get('zoom_link', '')
                    st.session_state.zoom_time = student.iloc[0].get('zoom_time', 'يُحدد قريباً')
                    found_in_sheet = True
                    st.rerun()
            except Exception:
                pass
        
        if not found_in_sheet and clean_code in BACKUP_CODES:
            st.session_state.authenticated = True
            st.session_state.user_code = clean_code
            st.session_state.student_name = "طالب مشترك"
            st.session_state.zoom_link = ""
            st.session_state.zoom_time = "راجع جدول الحصص"
            st.rerun()
        elif not found_in_sheet:
            st.error("❌ الكود غير صحيح أو اشتراكك منتهي! تواصل على رقم **01227125491** للاشتراك أو تجديد الكود.")
            
    st.stop()

# قسم حصص الشرح المباشر (Zoom)
st.success(f"🌟 أهلاً بك يا بطل: **{st.session_state.get('student_name', 'طالبنا المتميز')}**")
zoom_time = st.session_state.get('zoom_time', 'يُحدد قريباً')
zoom_link = str(st.session_state.get('zoom_link', '')).strip()

if zoom_link.startswith("http"):
    st.markdown(f"""
    <div style="background: linear-gradient(135deg, #0288d1 0%, #01579b 100%); padding: 18px; border-radius: 12px; text-align: center; margin-bottom: 15px; border: 2px solid #81d4fa;">
        <div style="color: #ffffff; font-size: 18px; font-weight: 700; margin-bottom: 10px;">
            🎥 حصص الشرح المباشر (Zoom) &nbsp;|&nbsp; 📅 الموعد: {zoom_time}
        </div>
        <a href="{zoom_link}" target="_blank" style="background-color: #ffca28; color: #000000 !important; padding: 10px 25px; border-radius: 8px; text-decoration: none; font-weight: 800; font-size: 17px; display: inline-block;">
            📹 اضغط هنا للدخول إلى حصة زووم الآن
        </a>
    </div>
    """, unsafe_allow_html=True)
else:
    st.info(f"📅 **موعد الحصة المباشرة القادمة:** {zoom_time} (سيتم تفعيل الرابط قبل الحصة بـ 10 دقائق)")


st.divider()

# المحتوى التعليمي
CURRICULUM = {
    "الوحدة الأولى: الملامح الطبيعية لقارتي آسيا وأوروبا": {
        "الدرس 1: موقع ومظاهر سطح قارتي آسيا وأوروبا": "u1_lesson1",
        "الدرس 2: المعادن ومصادر الطاقة في قارتي آسيا وأوروبا": "u1_lesson2",
    },
    "الوحدة الثانية: الحضارات القديمة في قارة آسيا وعلاقتها بمصر": {
        "الدرس 1: نماذج للحضارات القديمة بالشرق الأدنى": "u2_lesson1",
        "الدرس 2: نماذج لحضارات بلاد اليمن القديم": "u2_lesson2",
        "الدرس 3: نماذج للحضارات القديمة بالشرق الأقصى": "u2_lesson3",
        "الدرس 4: الحضارة الإسلامية": "u2_lesson4",
    },
    "الوحدة الثالثة: النُّظم البيئية في قارتي آسيا وأوروبا": {
        "الدرس 1: نُظُم الغابات في قارتي آسيا وأوروبا": "u3_lesson1",
        "الدرس 2: نُظُم الحشائش ونُظُم الصحاري": "u3_lesson2",
        "الدرس 3: النُّظم البيئية المائية في قارتي آسيا وأوروبا": "u3_lesson3",
    },
    "الوحدة الرابعة: الحضارات القديمة في قارة أوروبا وعلاقتها بمصر": {
        "الدرس 1: الحضارة اليونانية": "u4_lesson1",
        "الدرس 2: الحضارة الرومانية": "u4_lesson2",
    }
}

st.sidebar.markdown("## 🌟 منصة أ/ اعتماد السيد")
st.sidebar.success(f"✅ حساب مُفعّل ({st.session_state.get('student_name', '')})")
if st.sidebar.button("🚪 تسجيل الخروج"):
    st.session_state.authenticated = False
    st.rerun()

st.sidebar.divider()

section = st.sidebar.radio(
    "اختر وجهتك التعليمية:",
    ["📖 شرح الدروس واختباراتها", "🏆 مراجعة ليلة الامتحان (اختبارات شاملة)"]
)

def render_quiz(mcq_list, essay_list, prefix=""):
    st.markdown("### 📝 أولاً: أسئلة الاختيار من متعدد")
    st.caption("اختر الإجابة الصحيحة من الاختيارات أسفل كل سؤال:")
    
    for idx, q in enumerate(mcq_list):
        st.markdown(f'<div class="question-box">س{idx+1}: {q["question"]}</div>', unsafe_allow_html=True)
        
        user_choice = st.radio(
            "الاختيارات:",
            q["options"],
            index=None,
            key=f"{prefix}_mcq_{idx}",
            label_visibility="collapsed"
        )
        if user_choice is not None:
            prev_choice = st.session_state.get(f"prev_{prefix}_mcq_{idx}")
            st.session_state[f"prev_{prefix}_mcq_{idx}"] = user_choice
            
            if user_choice == q["answer"]:
                st.success("🎉 ممتاز يا بطل! إجابة صحيحة 100% 🌟")
                if prev_choice != user_choice:
                    st.balloons()
            else:
                st.error(f"❌ إجابة غير صحيحة. الإجابة الصحيحة هي: **{q['answer']}**")
                if prev_choice != user_choice:
                    st.toast("💡 ركّز يا بطل! راجع الإجابة الصحيحة وحاول في السؤال القادم", icon="🎯")
                
    if essay_list:
        st.divider()
        st.markdown("### ✍️ ثانياً: الأسئلة المقالية بإجاباتها النموذجية")
        for idx, eq in enumerate(essay_list):
            st.markdown(f'<div class="essay-box">س{idx+1}: {eq["question"]}</div>', unsafe_allow_html=True)
            with st.expander("💡 اضغط هنا لمشاهدة الإجابة النموذجية"):
                st.info(eq["answer"])

if section == "📖 شرح الدروس واختباراتها":
    selected_unit = st.sidebar.selectbox("اختر الوحدة:", list(CURRICULUM.keys()))
    lessons_in_unit = CURRICULUM[selected_unit]
    selected_lesson_title = st.sidebar.selectbox("اختر الدرس:", list(lessons_in_unit.keys()))
    module_name = lessons_in_unit[selected_lesson_title]
    
    st.markdown(f'<div class="main-header"><h2>{selected_lesson_title}</h2><p>{selected_unit}</p></div>', unsafe_allow_html=True)
    
    try:
        lesson_module = importlib.import_module(module_name)
        lesson_data = lesson_module.DATA
        
        tab_slides, tab_quiz, tab_book = st.tabs([
            "🖥️ شرائح الدرس (نقاط مركزة)",
            "🎯 اختبار شامل على الدرس",
            "📘 حل أسئلة الكتاب المدرسي"
        ])
        
        with tab_slides:
            slides = lesson_data["slides"]
            slide_titles = [f"شريحة {i+1}: {s['title']}" for i, s in enumerate(slides)]
            
            col1, col2 = st.columns([3, 1])
            with col1:
                selected_slide_idx = st.selectbox("اختر الشريحة:", range(len(slides)), format_func=lambda x: slide_titles[x])
            with col2:
                st.metric("إجمالي الشرائح", f"{selected_slide_idx + 1} / {len(slides)}")
                
            current_slide = slides[selected_slide_idx]
            
            points_html = "".join([f"<li style='margin-bottom: 10px; font-size: 17px;'>{p}</li>" for p in current_slide["points"]])
            st.markdown(f"""
            <div class="slide-card">
                <div class="slide-title">📌 {current_slide['title']}</div>
                <ul style="padding-right: 20px; color: #2c3e50;">
                    {points_html}
                </ul>
            </div>
            """, unsafe_allow_html=True)
        with tab_quiz:
            render_quiz(lesson_data["mcq"], lesson_data["essay"], prefix=module_name)
            
        with tab_book:
            st.markdown("### 📘 حل أسئلة الكتاب المدرسي")
            if "book_solutions" in lesson_data:
                for sec in lesson_data["book_solutions"]:
                    st.markdown(f'<div class="book-box"><h4>🔹 {sec["section_title"]}</h4></div>', unsafe_allow_html=True)
                    for item in sec["items"]:
                        st.markdown(f"**السؤال:** {item['q']}")
                        st.success(f"**الإجابة:** {item['a']}")
            else:
                st.info("لا توجد أسئلة كتاب مدرسي مضافة لهذا الدرس بعد.")
            
    except ModuleNotFoundError:
        st.warning(f"🚧 جاري تجهيز ملف هذا الدرس (`{module_name}.py`). أضف الملف في مجلد المشروع ليظهر هنا فوراً!")

elif section == "🏆 مراجعة ليلة الامتحان (اختبارات شاملة)":
    st.markdown('<div class="main-header"><h2>🏆 مراجعة ليلة الامتحان</h2><p>اختبارات شاملة على جميع وحدات المنهج</p></div>', unsafe_allow_html=True)
    try:
        exams_module = importlib.import_module("final_exams")
        exams = exams_module.EXAMS
        selected_exam = st.selectbox("اختر النموذج الاسترشادي:", list(exams.keys()))
        render_quiz(exams[selected_exam]["mcq"], exams[selected_exam]["essay"], prefix=selected_exam)
    except ModuleNotFoundError:
        st.warning("🚧 جاري تجهيز ملف الاختبارات الشاملة (`final_exams.py`).")

import streamlit as st
import pandas as pd

# إعدادات واجهة المنصة الاحترافية
st.set_page_config(page_title="منصة الهيكل الذكي", page_icon="🏥", layout="wide")

# تخصيص المظهر ليتناسب مع الهوية الصحية
st.markdown("""
    <style>
    .reportview-container { background: #f0f2f6; }
    .main-title { color: #008080; font-family: 'Cairo', sans-serif; text-align: center; }
    </style>
    """, unsafe_allow_html=True)

st.markdown("<h1 class='main-title'>🏥 منصة الهيكل الذكي - تجمع الحدود الشمالية الصحي</h1>", unsafe_allow_html=True)
st.write("### مسار العمل المشترك: الربط الدائم للهياكل ومتابعة الامتثال (سباهي CBAHI)")

# قاعدة البيانات الشجرية المثبتة ديناميكياً
if 'vault' not in st.session_state:
    st.session_state.vault = {
        "الإسعاف والطوارئ": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0},
        "العناية المركزة": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0},
        "الجودة وسلامة المرضى": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0},
        "الرعاية الصيدلانية": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0},
        "العمليات والتخدير": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0},
        "إدارة المخاطر": {"السياسات": 0, "الإجراءات": 0, "المؤشرات": 0, "الأدلة": 0, "النماذج": 0}
    }

# 1. لوحة المؤشرات العامة (Dashboard)
st.sidebar.header("🏢 اختيار المنشأة الطبية")
hospital = st.sidebar.selectbox("المستشفى الحالي:", ["مستشفى برج الشمال الطبي (300 سرير)", "مستشفى الشعبة العام (50 سرير)"])

# حساب نسبة الامتثال ديناميكياً
total_items = len(st.session_state.vault) * 5
uploaded_items = sum(sum(dept.values()) for dept in st.session_state.vault.values())
compliance_score = (uploaded_items / total_items) * 100 if total_items > 0 else 0

st.metric(label="📊 مؤشر الامتثال الحالي للكلستر (CBAHI)", value=f"{compliance_score:.1f} %", delta=f"{compliance_score - 52.0:.1f}% عن النسبة السابقة")
st.progress(int(compliance_score))

st.write("---")

# 2. شاشة التنقل الذكي والأقسام
st.write("## 🗂️ التنقل الذكي بين الأقسام والإدارات (حسب الهيكل المرفق)")
selected_dept = st.selectbox("اختر القسم المستهدف للعمل عليه:", list(st.session_state.vault.keys()))

# 3. دورك أنت: مرحلة رفع الملفات والمستندات
st.write(f"### 📥 بوابتك لرفع مستندات قسم: ({selected_dept})")
col1, col2 = st.columns(2)

with col1:
    doc_type = st.radio("اختر نوع المستند المراد رفعه:", ["السياسات", "الإجراءات", "المؤشرات", "الأدلة", "النماذج"])
    uploaded_file = st.file_uploader(f"قم بسحب وإفلات ملف {doc_type} هنا")

with col2:
    if uploaded_file is not exists and st.button("🔥 ارفع واربط ديناميكياً"):
        st.session_state.vault[selected_dept][doc_type] = 1
        st.success(f"✅ تم ربط [{uploaded_file.name}] بنجax في قسم [{selected_dept}] تحت تصنيف [{doc_type}] بشكل دائم!")
        st.rerun()

# 4. استعراض حالة الجاهزية الحالية للهيكل
st.write("---")
st.write("### 📉 جدول حوكمة البيانات المربوطة بالهيكل")
df = pd.DataFrame(st.session_state.vault).T
st.dataframe(df.style.highlight_max(axis=0, color='#e6f2f2'))

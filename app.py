import streamlit as st
import google.generativeai as genai

# 1. إعداد الصفحة
st.set_page_config(page_title="My Gemini App", page_icon="🤖")

# 2. العنوان
st.title("🤖 تطبيقي الذكي باستخدام Gemini")
st.write("أهلاً بك! اسألني أي سؤال وسأجيبك.")

# 3. إعداد مفتاح API (سنضعه لاحقاً في إعدادات الموقع وليس هنا)
# هذا الكود يجلب المفتاح من مخزن الأسرار في Streamlit
api_key = st.secrets["GEMINI_API_KEY"]

if not api_key:
    st.error("الرجاء إضافة مفتاح API في إعدادات التطبيق.")
else:
    genai.configure(api_key=api_key)
    
    # 4. إعداد النموذج (نفس الإعدادات التي اخترتها في Studio)
    model = genai.GenerativeModel('gemini-pro')

    # 5. مربع الكتابة للمستخدم
    user_input = st.text_input("اكتب سؤالك هنا:", placeholder="مثال: اكتب لي قصيدة عن القهوة")

    # 6. زر الإرسال والرد
    if st.button("إرسال") and user_input:
        with st.spinner('جاري التفكير...'):
            try:
                response = model.generate_content(user_input)
                st.success("الرد:")
                st.write(response.text)
            except Exception as e:
                st.error(f"حدث خطأ: {e}")
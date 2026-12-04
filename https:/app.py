import streamlit as st

RULES = ["كود التحقق", "رقم الكارت", "مبروك", "bit.ly", "فورا", "آخر تحذير"]

st.title("فاحص النصب")
text = st.text_area("الصق الرسالة المشبوهة هنا")

if st.button("افحص"):
    hits = [r for r in RULES if r in text]
    if hits:
        st.error("مشبوه: " + " | ".join(hits))
    else:
        st.success("مفيش علامات واضحة")

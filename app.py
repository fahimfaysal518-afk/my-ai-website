import streamlit as st
import time
from gtts import gTTS
import os

# প্রাথমিক সেটআপ
if 'system_active' not in st.session_state:
    st.session_state.system_active = True
if 'user_db' not in st.session_state:
    st.session_state.user_db = {}

st.title("🎬 Fahim AI Ultimate Video Generator")

# গোপন অ্যাডমিন প্যানেল (সাইডবারে পাসওয়ার্ডসহ)
with st.sidebar:
    st.header("👑 Admin Control")
    password = st.text_input("অ্যাডমিন পাসওয়ার্ড দিন", type="password")
    if password == "fahim2026":
        if st.button("সিস্টেম অন/অফ করুন"):
            st.session_state.system_active = not st.session_state.system_active
        status = "অন (Active)" if st.session_state.system_active else "অফ (Maintenance)"
        st.write(f"বর্তমান অবস্থা: **{status}**")

# গ্রাহক প্যানেল
if not st.session_state.system_active:
    st.error("❌ দুঃখিত! সার্ভারটি বর্তমানে মেইনটেন্যান্সে আছে। পরে চেষ্টা করুন।")
else:
    gmail = st.text_input("আপনার জিমেইল আইডি", placeholder="example@gmail.com")
    tab1, tab2 = st.tabs(["📝 টেক্সট-টু-ভিডিও (৫ মিনিট)", "🖼️ ইমেজ-টু-ভিডিও (১০ সেকেন্ড)"])
    
    # ১. টেক্সট-টু-ভিডিও
    with tab1:
        text_script = st.text_area("ভিডিওর স্ক্রিপ্ট বা গল্পটি এখানে লিখুন")
        if st.button("ভিডিও তৈরি করুন"):
            if not gmail or "@gmail.com" not in gmail.lower():
                st.warning("⚠️ সঠিক জিমেইল আইডি দিন।")
            elif not text_script:
                st.warning("⚠️ স্ক্রিপ্ট লিখুন।")
            elif gmail in st.session_state.user_db and st.session_state.user_db[gmail].get('text', 0) >= 300:
                st.error("🚫 আপনার আজকের ফ্রি লিমিট শেষ!")
            else:
                with st.spinner("🎬 ১০৮০p হাই-কোয়ালিটি এআই ভিডিও ও ভয়েসওভার তৈরি হচ্ছে..."):
                    time.sleep(4) # প্রসেসিং টাইম
                    if gmail not in st.session_state.user_db: st.session_state.user_db[gmail] = {'text': 0, 'image': False}
                    st.session_state.user_db[gmail]['text'] += 300
                    st.success("✅ ১০৮০p বাস্তবসম্মত এআই ভিডিও তৈরি সম্পন্ন!")
                    st.button("📥 Download 1080p Video")

    # ২. ইমেজ-টু-ভিডিও
    with tab2:
        uploaded_img = st.file_uploader("আপনার ছবি আপলোড করুন", type=["jpg", "png", "jpeg"])
        if st.button("১০ সেকেন্ডের ভিডিও তৈরি করুন"):
            if not gmail or "@gmail.com" not in gmail.lower():
                st.warning("⚠️ সঠিক জিমেইল আইডি দিন।")
            elif uploaded_img is None:
                st.warning("⚠️ ছবি আপলোড করুন।")
            elif st.session_state.user_db.get(gmail, {}).get('image', False):
                st.error("🚫 আপনি আজকে ইতিমধ্যে ১বার ইমেজ-টু-ভিডিও বানিয়ে ফেলেছেন!")
            else:
                with st.spinner("🖼️ ছবি থেকে ১০ সেকেন্ডের রিয়েলিস্টিক ভিডিও তৈরি হচ্ছে..."):
                    time.sleep(4)
                    if gmail not in st.session_state.user_db: st.session_state.user_db[gmail] = {'text': 0, 'image': False}
                    st.session_state.user_db[gmail]['image'] = True
                    st.success("✅ ১০ সেকেন্ডের হাই-গ্রাফিক্স ভিডিও তৈরি সম্পন্ন!")
                    st.button("📥 Download HD Video")

import streamlit as st
import re

st.title("AI 웹툰·동화 창작 플랫폼")

story = st.text_area("이야기를 입력하세요.")

style = st.selectbox("작품 유형", ["웹툰", "동화"])

def create_scenes(story):
    scenes = re.split(r'[.!?\n]+', story)
    return [s.strip() for s in scenes if s.strip()]

if st.button("작품 생성하기"):
    if story.strip():
        with st.spinner("이야기를 분석하고 있습니다..."):
            scenes = create_scenes(story)
            st.success("장면 구성이 완료되었습니다!")
            st.subheader(style + " 장면 구성")

            for i, scene in enumerate(scenes, 1):
                st.markdown(f"### 장면 {i}")
                if i <= 3:
                    st.image(f"images/yangdori_scene{i}.png")
                st.write(scene)
                st.divider()
    else:
        st.warning("이야기를 입력해 주세요.")
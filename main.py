
import streamlit as st

# --------------------------------
# 1. 페이지 기본 설정
# --------------------------------
st.set_page_config(
    page_title="두근두근 급식실",
    page_icon="💗",
    layout="centered"
)

# --------------------------------
# 2. 제목과 안내 문구
# --------------------------------
st.title("💗 두근두근 급식실")
st.subheader("12월 3일(목) 점심 메뉴 🍚")
st.write("오늘 가장 맛있는 메뉴에 하트를 눌러 주세요!")

st.divider()

# --------------------------------
# 3. 오늘의 급식 메뉴
# --------------------------------
menus = [
    "친환경잡곡밥",
    "꿀호떡",
    "설렁탕",
    "고등어무조림",
    "시금치나물",
    "미트볼데리야끼볶음",
    "배추김치"
]

# --------------------------------
# 4. 메뉴별 하트 수 초기화
# --------------------------------
# session_state를 이용하면 버튼을 눌러도
# 현재 접속 세션의 하트 수가 유지됩니다.
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu: 0 for menu in menus
    }

# --------------------------------
# 5. 메뉴와 하트 버튼 표시
# --------------------------------
st.markdown("### 🍴 오늘의 메뉴")

for index, menu in enumerate(menus):

    # 메뉴와 하트 버튼을 한 줄에 배치
    col1, col2 = st.columns([4, 1])

    with col1:
        st.write(f"**{index + 1}. {menu}**")

    with col2:
        # 버튼을 누르면 해당 메뉴의 하트 수 증가
        if st.button(
            f"❤️ {st.session_state.heart_counts[menu]}",
            key=f"heart_{index}",
            use_container_width=True
        ):
            st.session_state.heart_counts[menu] += 1
            st.rerun()

st.divider()

# --------------------------------
# 6. 마무리 안내
# --------------------------------
st.markdown(
    """
    <div style="text-align:center;">
        <h3>💗 오늘의 급식도 맛있게 먹어요! 💗</h3>
        <p>여러분이 좋아하는 메뉴에 하트를 보내 주세요!</p>
    </div>
    """,
    unsafe_allow_html=True
)

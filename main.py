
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
st.write("가장 좋아하는 메뉴 하나에만 하트를 눌러 주세요!")
st.caption("💡 한 번 선택하면 변경할 수 없어요.")

st.divider()

# --------------------------------
# 3. 메뉴 이름과 사진 주소
# --------------------------------
menus = [
    {
        "name": "친환경잡곡밥",
        "image": "https://greatsong.github.io/screens/meal/d/c53d23e437.webp"
    },
    {
        "name": "꿀호떡",
        "image": "https://greatsong.github.io/screens/meal/d/59b516dc57.webp"
    },
    {
        "name": "설렁탕",
        "image": "https://greatsong.github.io/screens/meal/d/5e8289afa5.webp"
    },
    {
        "name": "고등어무조림",
        "image": "https://greatsong.github.io/screens/meal/d/99642e7234.webp"
    },
    {
        "name": "시금치나물",
        "image": "https://greatsong.github.io/screens/meal/d/84e0a53dd7.webp"
    },
    {
        "name": "미트볼데리야끼볶음",
        "image": "https://greatsong.github.io/screens/meal/d/9a1ecd6e01.webp"
    },
    {
        "name": "배추김치",
        "image": "https://greatsong.github.io/screens/meal/d/5c64fa15e3.webp"
    }
]

# --------------------------------
# 4. 하트 투표 상태 초기화
# --------------------------------

# 메뉴별 하트 수 초기화
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu["name"]: 0 for menu in menus
    }

# 내가 선택한 메뉴 초기화
if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = None

# --------------------------------
# 5. 메뉴 목록 표시
# --------------------------------
st.markdown("### 🍴 오늘의 메뉴")

for index, menu in enumerate(menus):

    menu_name = menu["name"]

    # 현재 메뉴가 선택된 메뉴인지 확인
    is_selected = (
        st.session_state.selected_menu == menu_name
    )

    # 이미 다른 메뉴를 선택했는지 확인
    already_voted = (
        st.session_state.selected_menu is not None
    )

    # 메뉴별 강조 스타일
    if is_selected:
        st.markdown(
            """
            <style>
            div[data-testid="stVerticalBlockBorderWrapper"] {
                border: 2px solid #ff69b4;
                background-color: #fff0f6;
                border-radius: 12px;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

    # 메뉴를 하나의 영역으로 구성
    with st.container(border=is_selected):
        col1, col2, col3 = st.columns([1, 3, 1])

        with col1:
            # 메뉴 사진 표시
            st.image(
                menu["image"],
                width=75
            )

        with col2:
            # 메뉴 이름 표시
            if is_selected:
                st.write(f"✨ **{menu_name}** ✨")
                st.caption("💗 내가 선택한 메뉴!")
            else:
                st.write(f"**{index + 1}. {menu_name}**")

        with col3:
            # 이미 투표했다면 모든 버튼 비활성화
            button_disabled = already_voted

            # 하트 버튼 표시
            if st.button(
                f"❤️ {st.session_state.heart_counts[menu_name]}",
                key=f"heart_{index}",
                disabled=button_disabled,
                use_container_width=True
            ):
                # 선택한 메뉴 저장
                st.session_state.selected_menu = menu_name

                # 해당 메뉴의 하트 수 증가
                st.session_state.heart_counts[menu_name] += 1

                # 화면 새로고침
                st.rerun()

# --------------------------------
# 6. 투표 결과 안내
# --------------------------------
st.divider()

if st.session_state.selected_menu is not None:

    st.success(
        f"🎉 '{st.session_state.selected_menu}'에 하트를 보냈어요!"
    )

    st.markdown(
        """
        <div style="
            background-color: #fff0f6;
            border: 2px solid #ff69b4;
            border-radius: 15px;
            padding: 20px;
            text-align: center;
        ">
            <h2>💗 투표 완료! 💗</h2>
            <p>소중한 한 표를 보내 주셔서 감사합니다!</p>
            <h1>✨ 맛있게 먹어요! ✨</h1>
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.info("💌 아직 하트를 선택하지 않았어요!")

# --------------------------------
# 7. 마무리 안내
# --------------------------------
st.markdown(
    """
    <div style="text-align:center; padding:20px;">
        <h3>💗 두근두근 급식실 💗</h3>
        <p>오늘도 맛있는 점심시간 보내세요!</p>
    </div>
    """,
    unsafe_allow_html=True
)

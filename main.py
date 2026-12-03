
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
st.write("가장 좋아하는 메뉴 하나에 하트를 눌러 주세요!")
st.caption("💡 한 번만 투표할 수 있어요.")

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
# 4. 투표 데이터 초기화
# --------------------------------

# 메뉴별 하트 수
if "heart_counts" not in st.session_state:
    st.session_state.heart_counts = {
        menu["name"]: 0 for menu in menus
    }

# 내가 선택한 메뉴
if "selected_menu" not in st.session_state:
    st.session_state.selected_menu = None

# --------------------------------
# 5. 오늘의 메뉴 표시
# --------------------------------
st.markdown("### 🍴 오늘의 메뉴")

for index, menu in enumerate(menus):

    menu_name = menu["name"]

    # 현재 메뉴가 선택되었는지 확인
    is_selected = (
        st.session_state.selected_menu == menu_name
    )

    # 이미 투표했는지 확인
    already_voted = (
        st.session_state.selected_menu is not None
    )

    # 선택된 메뉴 강조
    with st.container(
        border=is_selected
    ):

        col1, col2, col3 = st.columns([1, 3, 1])

        with col1:
            st.image(
                menu["image"],
                width=75
            )

        with col2:
            if is_selected:
                st.markdown(
                    f"✨ **{menu_name}** ✨"
                )
                st.caption("💗 내가 선택한 메뉴!")
            else:
                st.markdown(
                    f"**{index + 1}. {menu_name}**"
                )

        with col3:

            if st.button(
                f"❤️ {st.session_state.heart_counts[menu_name]}",
                key=f"heart_{index}",
                disabled=already_voted,
                use_container_width=True
            ):

                # 선택한 메뉴 저장
                st.session_state.selected_menu = menu_name

                # 하트 수 증가
                st.session_state.heart_counts[menu_name] += 1

                # 화면 갱신
                st.rerun()

# --------------------------------
# 6. 투표 결과 안내
# --------------------------------
st.divider()

if st.session_state.selected_menu:

    st.success(
        f"🎉 '{st.session_state.selected_menu}'에 투표했어요!"
    )

else:

    st.info("💌 아직 하트를 선택하지 않았어요!")

# --------------------------------
# 7. 인기 메뉴 순위 계산
# --------------------------------

st.divider()

st.markdown("## 🏆 오늘의 인기 메뉴 순위")
st.write("하트 투표수가 많은 순서입니다!")

# 하트 수가 많은 순서대로 정렬
ranking = sorted(
    st.session_state.heart_counts.items(),
    key=lambda x: x[1],
    reverse=True
)

# 순위별 메달
medals = ["🥇", "🥈", "🥉"]

previous_count = None
current_rank = 0

# --------------------------------
# 8. 순위표 표시
# --------------------------------
for index, (menu_name, count) in enumerate(ranking):

    # 공동 순위 계산
    if count != previous_count:
        current_rank = index + 1

    previous_count = count

    # 1~3위 메달 표시
    if current_rank <= 3:
        rank_icon = medals[current_rank - 1]
    else:
        rank_icon = f"{current_rank}위"

    # 순위별 색상
    if current_rank == 1:
        background = "#FFF3CD"
        border_color = "#FFC107"
    elif current_rank == 2:
        background = "#F1F3F5"
        border_color = "#ADB5BD"
    elif current_rank == 3:
        background = "#FCE4D6"
        border_color = "#CD7F32"
    else:
        background = "#FFFFFF"
        border_color = "#E0E0E0"

    # 순위 카드
    st.markdown(
        f"""
        <div style="
            display:flex;
            align-items:center;
            justify-content:space-between;
            padding:14px;
            margin:8px 0;
            border-radius:12px;
            border:2px solid {border_color};
            background-color:{background};
        ">
            <div>
                <span style="font-size:20px;">
                    {rank_icon}
                </span>
                <strong style="margin-left:10px;">
                    {menu_name}
                </strong>
            </div>
            <div style="
                font-size:18px;
                font-weight:bold;
                color:#E91E63;
            ">
                ❤️ {count}
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

# --------------------------------
# 9. 투표 통계
# --------------------------------
total_votes = sum(
    st.session_state.heart_counts.values()
)

st.divider()

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "💗 총 투표 수",
        f"{total_votes}표"
    )

with col2:
    if ranking:
        st.metric(
            "👑 현재 인기 메뉴",
            ranking[0][0]
        )

# --------------------------------
# 10. 마무리 안내
# --------------------------------
st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
    ">
        <h3>💗 두근두근 급식실 💗</h3>
        <p>오늘도 맛있는 점심시간 보내세요!</p>
        <h2>맛있는 급식 최고! 🍚</h2>
    </div>
    """,
    unsafe_allow_html=True
)

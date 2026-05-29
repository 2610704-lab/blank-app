import streamlit as st

# 앱의 제목 설정
st.title("🔢 구구단 출력기")
st.subheader("2단부터 9단까지 한눈에 확인하세요!")

# 레이아스트 구성을 위해 컬럼 생성 (선택 사항)
cols = st.columns(4) # 4열로 배치

for i in range(2, 10):
    # 각 단을 어떤 컬럼에 넣을지 결정
    with cols[(i-2) % 4]:
        st.markdown(f"### {i}단")
        for j in range(1, 10):
            st.text(f"{i} x {j} = {i*j}")
# 스트림릿
import streamlit as st

st.title('~~안녕하세요, 제목입니다!!~~')

# 마크다운
st.markdown('''
# 이 글은 마크다운으로 작성되었습니다. 
1. 이것은 마크다운의 테스트입니다.
            ~~왜 들여쓰기가 되는지 모르겠습니다.~~
            가나다라마바사아
''')

menu = st.sidebar.selectbox(
    "메뉴 선택",
 ["홈", "회원관리", "설정"]
)
tab1, tab2, tab3, tab4 = st.tabs(["메뉴1", "메뉴2", "메뉴3", "메뉴4"])


with tab1:
    st.write("첫 번째 탭입니다.")
    
    with st.expander('자세히보기'):
        st.write('숨겨진 내용입니다.')
    

with tab2:
    st.write("두 번째 탭입니다.")
    a = st.selectbox("선택하세요", ["옵션1", "옵션2", "옵션3"])
    st.write(f"선택한 옵션: {a}")


with tab3:
    st.write("세 번째 탭입니다.")
    if st.button("버튼누르기"):
        st.write("버튼이 클릭되었습니다.")
with tab4:
    st.write("이것은 스파이럴 탭입니다.")

import streamlit as st
from math import log

# ---------------------------
# 기본 설정
# ---------------------------
st.set_page_config(page_title="다기능 계산기", page_icon="🧮")

st.title("🧮 다기능 계산기")
st.write("사칙연산, 모듈러, 지수, 로그 연산을 지원합니다.")

# ---------------------------
# 연산 종류 선택 (사이드바)
# ---------------------------
operation = st.sidebar.selectbox(
    "연산 종류를 선택하세요",
    ("사칙연산", "모듈러 연산", "지수 연산", "로그 연산")
)

st.sidebar.info("각 연산을 선택하면 필요한 입력창이 나타납니다.")

# ---------------------------
# 사칙연산
# ---------------------------
if operation == "사칙연산":
    st.header("➕ 사칙연산")

    op = st.selectbox("연산자를 선택하세요", ["+", "-", "×", "÷"])
    a = st.number_input("첫 번째 숫자", value=0.0)
    b = st.number_input("두 번째 숫자", value=0.0)

    if st.button("계산하기", key="basic"):
        result = None
        error_msg = None

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "×":
            result = a * b
        elif op == "÷":
            if b == 0:
                error_msg = "0으로는 나눌 수 없습니다."
            else:
                result = a / b

        if error_msg:
            st.error(error_msg)
        else:
            st.success(f"결과: {a} {op} {b} = {result}")

# ---------------------------
# 모듈러 연산
# ---------------------------
elif operation == "모듈러 연산":
    st.header("🔢 모듈러 연산 (a % b)")

    st.write("정수 a, b에 대해 `a % b` 값을 계산합니다.")

    a_int = st.number_input("정수 a", value=0, step=1, format="%d")
    b_int = st.number_input("정수 b (0이 아니어야 합니다)", value=1, step=1, format="%d")

    if st.button("계산하기", key="mod"):
        error_msg = None
        result = None

        if b_int == 0:
            error_msg = "0으로는 나머지 연산을 할 수 없습니다."
        else:
            result = int(a_int) % int(b_int)

        if error_msg:
            st.error(error_msg)
        else:
            st.success(f"결과: {int(a_int)} % {int(b_int)} = {result}")

# ---------------------------
# 지수 연산
# ---------------------------
elif operation == "지수 연산":
    st.header("⚡ 지수 연산 (a^b)")

    base = st.number_input("밑 (a)", value=2.0)
    exp = st.number_input("지수 (b)", value=2.0)

    if st.button("계산하기", key="pow"):
        try:
            result = base ** exp
            st.success(f"결과: {base} ^ {exp} = {result}")
        except Exception as e:
            st.error(f"계산 중 오류가 발생했습니다: {e}")

# ---------------------------
# 로그 연산
# ---------------------------
elif operation == "로그 연산":
    st.header("📈 로그 연산 (log₍base₎(x))")

    x = st.number_input("진수 값 x (0보다 커야 합니다)", value=1.0, min_value=0.0)
    base_type = st.radio(
        "밑 (base)을 선택하세요",
        ("e (자연로그)", "10", "직접 입력")
    )

    custom_base = None
    if base_type == "직접 입력":
        custom_base = st.number_input("밑 (base) 값 입력", value=2.0)

    if st.button("계산하기", key="log"):
        error_msg = None
        result = None

        # 입력값 검증
        if x <= 0:
            error_msg = "x는 0보다 커야 합니다."
        else:
            # 밑 결정
            if base_type == "e (자연로그)":
                try:
                    result = log(x)  # 자연로그
                except Exception as e:
                    error_msg = f"계산 중 오류가 발생했습니다: {e}"
            elif base_type == "10":
                try:
                    result = log(x, 10)
                except Exception as e:
                    error_msg = f"계산 중 오류가 발생했습니다: {e}"
            else:  # 직접 입력
                b = custom_base
                if b is None:
                    error_msg = "밑을 입력해주세요."
                elif b <= 0 or b == 1:
                    error_msg = "밑은 0보다 크고, 1이 아니어야 합니다."
                else:
                    try:
                        result = log(x, b)
                    except Exception as e:
                        error_msg = f"계산 중 오류가 발생했습니다: {e}"

        if error_msg:
            st.error(error_msg)
        else:
            if base_type == "e (자연로그)":
                st.success(f"결과: ln({x}) = {result}")
            elif base_type == "10":
                st.success(f"결과: log₁₀({x}) = {result}")
            else:
                st.success(f"결과: log₍{custom_base}₎({x}) = {result}")

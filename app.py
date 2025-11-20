import streamlit as st
import requests
import json
import os
from datetime import datetime

# --- 설정 및 파일 관리 ---
SETTINGS_FILE = "secrets.json"
st.set_page_config(page_title="명분 제조기(Demo)", page_icon="🧐")

def load_settings():
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE, "r") as f:
            return json.load(f)
    return {"token": "", "chat_id": ""}

def save_settings(token, chat_id):
    with open(SETTINGS_FILE, "w") as f:
        json.dump({"token": token, "chat_id": chat_id}, f)

def send_telegram_message(token, chat_id, text):
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    data = {"chat_id": chat_id, "text": text}
    return requests.post(url, data=data)

current_settings = load_settings()

# ==========================================
# 🎨 UI 구성: 명분 제조기
# ==========================================

st.title("🧐 명분 제조기 (Excuse Generator)")
st.caption("더 이상 변명을 고민하지 마세요. AI(인 척하는 파이썬)가 만들어드립니다.")

# --- 1. 사이드바 (설정) ---
with st.sidebar:
    st.header("⚙️ 봇 설정")
    input_token = st.text_input("Bot Token", value=current_settings["token"], type="password")
    input_chat_id = st.text_input("Chat ID", value=current_settings["chat_id"])
    
    if st.button("💾 설정 저장", use_container_width=True):
        save_settings(input_token, input_chat_id)
        st.toast("설정 완료! 이제 명분을 만들어볼까요?", icon="✅")

# --- 2. 메인 화면: 상황 선택 ---
st.subheader("1️⃣ 어떤 명분이 필요하신가요?")

scenario = st.radio(
    "상황 선택",
    ["🏃‍♂️ 모임/약속 불참", "📦 늦은 배송 사유", "💼 과제/업무 제출 지연", "📝 직접 입력"],
    horizontal=True
)

st.divider()

# --- 3. 상황별 입력창 및 문장 생성 (핵심 로직) ---
final_message = ""

if scenario == "🏃‍♂️ 모임/약속 불참":
    col1, col2 = st.columns(2)
    with col1:
        receiver = st.text_input("받는 사람 호칭", placeholder="팀장님, 친구야...")
    with col2:
        event_name = st.text_input("약속/모임 이름", placeholder="오늘 회식, 저녁 약속")
    
    reason_type = st.selectbox(
        "불참 사유 선택",
        ["갑작스러운 몸살/체기", "집안 급한 사정", "야근/급한 업무", "가족/반려동물 병원"]
    )
    
    tone = st.radio("말투 선택", ["정중하게 (존댓말)", "친근하게 (반말)"], horizontal=True)

    if receiver and event_name:
        if tone == "정중하게 (존댓말)":
            if reason_type == "갑작스러운 몸살/체기":
                detail = "갑자기 오한이 들고 몸살 기운이 너무 심해서"
            elif reason_type == "집안 급한 사정":
                detail = "집안에 갑작스러운 일이 생겨서 급하게 처리하느라"
            elif reason_type == "야근/급한 업무":
                detail = "갑자기 긴급하게 처리해야 할 업무가 터지는 바람에"
            else:
                detail = "저희 집 강아지가 갑자기 아파서 병원에 가봐야 해서"
            
            final_message = f"{receiver}, 정말 죄송합니다. 오늘 {event_name}에 꼭 참석하려고 했는데, {detail} 도저히 참석이 어려울 것 같습니다.. 미리 말씀드렸어야 했는데 죄송합니다. 다음엔 꼭 함께하겠습니다!"
            
        else:
            # 반말 모드
            if reason_type == "갑작스러운 몸살/체기":
                detail = "갑자기 몸살 났나 봐. 열나고 컨디션이 너무 안 좋네 ㅠㅠ"
            else:
                detail = "갑자기 급한 일이 생겨버렸어.. 진짜 미안."
                
            final_message = f"{receiver}, 진짜 미안! 오늘 {event_name} 못 갈 것 같아. {detail} 다음에 내가 맛있는 거 살게! ㅠㅠ"


elif scenario == "📦 늦은 배송 사유":
    # 여기가 오류가 났던 부분입니다. 괄호를 닫았습니다.
    customer = st.text_input("고객명", placeholder="홍길동")
    product = st.text_input("상품명", placeholder="겨울 기모 슬랙스")
    
    delay_reason = st.selectbox(
        "지연 원인",
        ["주문 폭주로 인한 재고 부족", "택배사 파업 영향", "검수 중 불량 발견", "폭설/악천후 천재지변"]
    )
    
    expected_date = st.date_input("발송 예정일")
    
    if customer and product:
        final_message = f"""[배송 지연 안내]
안녕하세요, {customer} 고객님. 
주문해주신 상품 '{product}' 배송 관련하여 죄송한 말씀을 드립니다.

현재 {delay_reason}으로 인해 배송이 다소 지연되고 있습니다.
고객님의 소중한 상품은 {expected_date.strftime('%m월 %d일')}에 발송될 예정입니다.

기다리게 해 드려 정말 죄송합니다. 최대한 빠르게 받아보실 수 있도록 최선을 다하겠습니다."""


elif scenario == "💼 과제/업무 제출 지연":
    prof_name = st.text_input("교수님/상사 성함")
    task_name = st.text_input("과제/보고서 명")
    
    excuse = st.selectbox("변명 선택", ["파일 손상/오류", "참고 자료 보강", "건강 상의 이유"])
    
    if prof_name and task_name:
        if excuse == "파일 손상/오류":
            msg_body = "마무리 단계에서 파일 저장이 안 되는 오류가 발생하여 복구 중에 있습니다."
        elif excuse == "참고 자료 보강":
            msg_body = "작성하다 보니 조금 더 정확한 자료 조사가 필요할 것 같아 보완 중에 있습니다."
        else:
            msg_body = "갑작스러운 건강 악화로 인해 작업 속도가 늦어지고 있습니다."
            
        final_message = f"{prof_name} 교수님(팀장님), {task_name} 제출 관련하여 연락드립니다. \n{msg_body} \n완성도 있게 마무리하여 오늘 중으로 반드시 제출하겠습니다. 너른 양해 부탁드립니다."


else: # 직접 입력
    final_message = st.text_area("보내고 싶은 내용을 자유롭게 적으세요", height=150)

# --- 4. 결과 확인 및 전송 ---
if final_message:
    st.info("👇 생성된 명분 (수정 가능)")
    final_message = st.text_area("최종 메시지 확인", value=final_message, height=200)
    
    if st.button("이 명분으로 전송하기 🚀", type="primary", use_container_width=True):
        if not input_token or not input_chat_id:
            st.toast("설정을 먼저 해주세요!", icon="⚠️")
        else:
            with st.spinner("명분 전송 중..."):
                res = send_telegram_message(input_token, input_chat_id, final_message)
                if res.status_code == 200:
                    st.success("성공적으로 명분을 만들었습니다!")
                    st.balloons()
                else:
                    st.error("전송 실패")

else:
    st.caption("👆 위 내용을 입력하면 자동으로 문장이 생성됩니다.")
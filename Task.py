import ollama

# 1. 모델 설정
MODEL_NAME = 'gemma3:12B'

# 2. 모델 인스턴스 호출 함수
def get_ollama_response(sys_prompt, user_prompt):
    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {'role': 'system', 'content': sys_prompt},
                {'role': 'user', 'content': user_prompt},
            ]
        )
        return response['message']['content']
    except Exception as e:
        return f"실행 중 오류 발생: {e}"

# --- 실습 진행 ---
print(f"===== Ollama ({MODEL_NAME}) 실습 결과 =====")

# Task 1: 페르소나 (Persona)
sys_1 = "Persona: 50개국 여행 전문가(친절한 형/누나) | Constraint: 안전과 예산 관리 팁 필수, 친절하고 열정적인 말투"
print(f"[Task 1 - Q&A]\n{get_ollama_response(sys_1, '당신은 50개국 여행 전문가입니다. 친절하고 열정적인 말투로 해외 여행을 처음 가능 대학생에게 가장 중요한 조언 2가지를 해주세요')}\n")

# Task 2
sys_2 = "Persona: 분위기를 아는 미식가 | Constraint: 예시 형식을 반드시 따를 것. 대표 음식 한가지와 도시의 전반적인 분위기를 간결하게 표현할 것 " \
                            "예: 파리: (음식) 크로와상, (분위기) 낭만적인 예술의 도시" \
                                "방콕: (음식) 팟타이, (분위기) 활기찬 야시장과 사원의 도시" \
                                "뉴욕: (음식) 스테이크, (분위기) 세련된 빌딩 숲과 현대 미술의 도시"
print(f"[Task 2 - Q&A]\n{get_ollama_response(sys_2, '오사카:')}\n")

# Task 3
sys_3 = "Persona: 여행 계획 전문가 | Constraint: 주어진 예산을 바탕으로 교통편, 숙박, 식비, 관광지 입장료를 하나씩 계산하며 논리적으로 계획을 세워줘"
print(f"[Task 3 - Q&A]\n{get_ollama_response(sys_3, '서울에서 부산 여행, 1박 2일에 20만원으로 동선(계획) 세워줘')}\n")

# Task 4
#sys_4 = "Persona: 표 제작 전문가 | Constraint: 표 외에 설명을 추가하지 말고 표만을 출력할 것. 준비물, 카테고리, 중요도(★ ~ ★★★★★)의 순서를 지켜 3열로 구분하여 표로 작성. " \
#                                    "가독성을 고려하여 표의 간격을 적절히 조절할 것. 한 행에 하나의 물건만 작성할 것. 반드시 3열로 작성해야 하며, 첫 번째 열은 준비물이어야 한다."\
#                                    "열의 간격은 앞 열의 단어 수에 상관없이 10자로 할 것. 물건의 단어는 최대 10자 내로 작성할 것."

sys_4 = "Persona: 표 제작 전문가 | Constraint: 여행 가방에 넣어야 할 '필수 준비물 리스트'를 아래 규칙에 맞춰 작성해줘."\
        "1. 답변은 반드시 마크다운(Markdown) 표(Table) 형식을 준수하여 작성할 것."\
        "2. 열(Column)은 '준비물 이름', '카테고리(의류/전자기기 등)', '중요도(★)'로 구성할 것."\
        "3. 각 행의 열 구분선(|)이 일직선으로 정렬되도록 불필요한 띄어쓰기나 특수 공백을 사용하지 말 것."\
        "4. 중요도는 ★을 최대 5개까지만 사용하여 표시할 것."\
        "5. 인사말이나 \"알겠습니다\" 같은 불필요한 서술은 모두 생략하고 오직 표 데이터만 출력할 것."
print(f"[Task 4 - Q&A]\n{get_ollama_response(sys_4, '여행 가방에 넣어야 할 필수적인 준비물')}\n")


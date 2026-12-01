# AI 종류: ChatGPT
# AI 사용 목적: 대기시간 분류와 터미널·검색대별 시연용 시설 추천
# 사용한 AI 프롬프트: 그럼 시설 추천도 넣어줘 우리 팀프로젝트 파악해서 코드 다시 짜줘
# AI 요청자: 장태현
# AI 사용 날짜: 2026-11-23


def congestion_level(wait_time):
    if wait_time < 10:
        return "원활"
    if wait_time < 15:
        return "보통"
    return "혼잡"


# 각 항목은 (시설명, 종류, 시연용 위치) 순서다.
FACILITIES_BY_CHECKPOINT = {
    ("제1여객터미널", "동편 보안검색대"): [
        ("카페", "음료", "보안검색 전 동편"),
        ("편의점", "편의", "보안검색 전 동편"),
    ],
    ("제1여객터미널", "서편 보안검색대"): [
        ("카페", "음료", "보안검색 전 서편"),
        ("푸드코트", "식사", "보안검색 전 서편"),
    ],
    ("제2여객터미널", "동편 보안검색대"): [
        ("한국전통문화센터", "문화", "보안검색 후"),
        ("면세구역 카페", "음료", "보안검색 후"),
        ("푸드코트", "식사", "보안검색 후"),
    ],
    ("제2여객터미널", "서편 보안검색대"): [
        ("카페", "음료", "보안검색 전 서편"),
        ("식당", "식사", "보안검색 전 서편"),
    ],
}


def recommended_facilities(flight):
    if flight.wait_time < 15:
        return []

    location = (flight.terminal, flight.checkpoint)
    facility_details = FACILITIES_BY_CHECKPOINT.get(location, [])
    allowed_names = set(flight.facilities)

    return [
        f"{category} · {name} ({area})"
        for name, category, area in facility_details
        if name in allowed_names
    ]
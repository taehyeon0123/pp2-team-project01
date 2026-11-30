# AI 종류: ChatGPT
# AI 사용 목적: 인천공항 출발을 가정한 시연용 데이터와 항공편 검색
# 사용한 AI 프롬프트: 이거 인천공항만 허려고 하는데 코드 수정해줘
# AI 요청자: 장태현
# AI 사용 날짜: 2026-11-24


class FlightInfo:
    def __init__(self, number, airline, destination, terminal, checkpoint,
                 wait_time, facilities):
        self.number = number
        self.airline = airline
        self.destination = destination
        self.terminal = terminal
        self.checkpoint = checkpoint
        self.wait_time = wait_time
        self.facilities = facilities


def load_sample_flights():
    """인천국제공항(ICN) 출발을 가정한 시연용 항공편 목록을 만든다."""
    return [
        FlightInfo("KE123", "대한항공", "도쿄", "제2여객터미널",
                   "동편 보안검색대", 18,
                   ["한국전통문화센터", "면세구역 카페", "푸드코트"]),
        FlightInfo("OZ101", "아시아나항공", "오사카", "제1여객터미널",
                   "서편 보안검색대", 12, ["카페", "푸드코트"]),
        FlightInfo("7C201", "제주항공", "후쿠오카", "제1여객터미널",
                   "동편 보안검색대", 7, ["카페", "편의점"]),
        FlightInfo("LJ301", "진에어", "타이베이", "제2여객터미널",
                   "서편 보안검색대", 15, ["카페", "식당"]),
    ]


def find_flight(flights, number):
    """입력 앞뒤 공백을 지우고 대문자로 바꾼 뒤 목록에서 검색한다."""
    number = number.strip().upper()
    for flight in flights:
        if flight.number == number:
            return flight
    return None
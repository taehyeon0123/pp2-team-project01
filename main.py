# AI 종류: ChatGPT
# AI 사용 목적: 9팀 공항 안내 프로그램 실행 및 검색 기록 저장
# 사용한 AI 프롬프트: 파일로 말고 그냥 파트별로 전체 코드로 보내줘
# AI 요청자: 장태현
# AI 사용 날짜: 2026-11-24

from datetime import datetime
import json
from pathlib import Path

HISTORY_FILE = Path(__file__).resolve().with_name("search_history.json")


def save_search(flight, level, facilities, history_file=HISTORY_FILE):
    if history_file.exists():
        with open(history_file, "r", encoding="utf-8") as file:
            history = json.load(file)
        if not isinstance(history, list):
            raise ValueError("기록 파일의 내용은 JSON 목록이어야 합니다.")
    else:
        history = []

    history.append({
        "searched_at": datetime.now().isoformat(timespec="seconds"),
        "number": flight.number,
        "airline": flight.airline,
        "destination": flight.destination,
        "terminal": flight.terminal,
        "checkpoint": flight.checkpoint,
        "wait_time": flight.wait_time,
        "congestion": level,
        "facilities": facilities,
    })

    temporary_file = history_file.with_suffix(".tmp")
    with open(temporary_file, "w", encoding="utf-8") as file:
        json.dump(history, file, ensure_ascii=False, indent=2)
        file.write("\n")
    temporary_file.replace(history_file)


def main():
    import tkinter as tk

    from flights import load_sample_flights
    from gui import AirportGuideApp

    root = tk.Tk()
    AirportGuideApp(root, load_sample_flights(), save_search)
    root.mainloop()


if __name__ == "__main__":
    main()
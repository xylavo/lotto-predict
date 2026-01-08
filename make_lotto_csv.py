import requests
import pandas as pd
from pathlib import Path


def fetch_lotto_all():
    """
    동행복권 API에서 전체 로또 회차 데이터를 가져온다.
    """
    url = "https://www.dhlottery.co.kr/lt645/selectPstLt645Info.do"
    params = {"srchLtEpsd": "all"}
    headers = {"User-Agent": "Mozilla/5.0"}

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()

    json_data = response.json()
    return json_data["data"]["list"]


def preprocess_lotto_data(lotto_list):
    """
    EDA 및 모델링용으로 컬럼 정리
    """
    df = pd.DataFrame(lotto_list)

    cols = [
        "ltEpsd",      # 회차
        "ltRflYmd",    # 추첨일
        "tm1WnNo",
        "tm2WnNo",
        "tm3WnNo",
        "tm4WnNo",
        "tm5WnNo",
        "tm6WnNo",
        "bnsWnNo"
    ]

    df = df[cols].copy()
    df = df.sort_values("ltEpsd").reset_index(drop=True)

    # 날짜 타입 변환
    df["ltRflYmd"] = pd.to_datetime(df["ltRflYmd"])

    return df


def save_lotto_csv(df, path="data/lotto_raw.csv"):
    """
    CSV 파일로 저장
    """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)

    df.to_csv(path, index=False, encoding="utf-8-sig")
    print(f"✅ lotto_raw.csv 저장 완료 ({len(df)}회차)")


if __name__ == "__main__":
    lotto_list = fetch_lotto_all()
    lotto_df = preprocess_lotto_data(lotto_list)
    save_lotto_csv(lotto_df)

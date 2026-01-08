import requests
import pandas as pd


def fetch_lotto_all():
    """
    동행복권 API에서 전체 로또 회차 데이터를 가져온다.
    반환값: pandas DataFrame
    """
    url = "https://www.dhlottery.co.kr/lt645/selectPstLt645Info.do"
    
    params = {
        "srchLtEpsd": "all"
    }

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(url, params=params, headers=headers)
    response.raise_for_status()

    json_data = response.json()

    lotto_list = json_data["data"]["list"]

    df = pd.DataFrame(lotto_list)

    return df

def preprocess_lotto_df(df):
    """
    EDA/모델링에 필요한 컬럼만 정리
    """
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

def extract_numbers(df):
    """
    각 회차의 당첨 번호를 리스트로 반환
    """
    numbers = df[
        ["tm1WnNo", "tm2WnNo", "tm3WnNo", "tm4WnNo", "tm5WnNo", "tm6WnNo"]
    ].values.tolist()

    bonus = df["bnsWnNo"].values.tolist()

    return numbers, bonus


if __name__ == "__main__":
    lotto_df = fetch_lotto_all()

    print("총 회차 수:", len(lotto_df))
    print(lotto_df.head())

    lotto_df = preprocess_lotto_df(lotto_df)
    print(lotto_df.head())

    numbers, bonus = extract_numbers(lotto_df)
    print(numbers[:3])
    print(bonus[:3])

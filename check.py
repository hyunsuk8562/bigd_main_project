import pandas as pd

# 1) dtype 없이 읽기 -> 앞자리 0이 사라진다
watchlist_df = pd.read_csv("watchlist.csv")
print(watchlist_df["code"].tolist())

# 2) code 열을 문자열로 읽기 -> 앞자리 0이 살아난다
watchlist_df = pd.read_csv("watchlist.csv", dtype={"code": str})
print(watchlist_df["code"].tolist())

# 3) 종목코드와 종목명을 짝짓기
print(dict(zip(watchlist_df["code"], watchlist_df["name"])))

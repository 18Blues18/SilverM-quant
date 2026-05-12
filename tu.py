import os
import tushare as ts
# pro = ts.pro_api('')
pro._DataApi__http_url = "http://124.220.22.110:8020/"
df = pro.index_basic(limit=5)
print(df)
df = ts.pro_bar(api=pro, ts_code="002647.SZ")
print(df)

# python data/updaters/fetcher_dwd.py --start 20250101 --end 20260511
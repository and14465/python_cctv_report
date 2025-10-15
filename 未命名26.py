from pyecharts import options as opts
from pyecharts.charts import Bar, Line
from pyecharts.faker import Faker
import MySQLdb
import pandas as pd
import matplotlib.pyplot as plt
import sys
import matplotlib.font_manager as fm
import numpy as np

# ======================
# 設定中文 (Matplotlib 部分，與 Pyecharts 無直接關係，但保留)
# ======================
plt.rcParams["font.family"] = "Microsoft JhengHei"  # 微軟正黑體
plt.rcParams["font.size"] = 10
plt.rcParams["axes.unicode_minus"] = False

# 使用特殊字體 (Matplotlib 部分)
font_path = r"C:\Users\USER\AppData\Local\Microsoft\Windows\Fonts\Huninn-Regular.ttf"
font_prop = fm.FontProperties(fname=font_path)

# ======================
# 資料庫連接取得data
# ======================

crime_data = pd.DataFrame() # 初始化為空 DataFrame 以防連接失敗
cctv_data = pd.DataFrame() # 初始化為空 DataFrame 以防連接失敗

try:
    # 開啟資料庫連接
    conn = MySQLdb.connect(host="localhost",       # 主機名稱
                             user="root",           # 帳號
                             password="1qaz@WSX", # 密碼
                             database = "mylab",    # 資料庫
                             port=3306,             # port
                             charset="utf8")        # 資料庫編碼
    
    # 使用cursor()方法操作資料庫
    cursor = conn.cursor()
    
    sql = "SELECT * from tot_crime WHERE oc_county='全國' and type='故意殺人' " 
    cursor.execute(sql)
    data = cursor.fetchall()
    crime_data = pd.DataFrame(data, columns=["type","oc_year","oc_county","oc_tatal"])
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print("資料庫連接失敗 (tot_crime):", e)

try:
    # 開啟資料庫連接
    conn = MySQLdb.connect(host="localhost",       # 主機名稱
                             user="root",           # 帳號
                             password="1qaz@WSX", # 密碼
                             database = "mylab",    # 資料庫
                             port=3306,             # port
                             charset="utf8")        # 資料庫編碼
    
    # 使用cursor()方法操作資料庫
    cursor = conn.cursor()
    
    sql = "SELECT * FROM cctv " 
    cursor.execute(sql)
    data1 = cursor.fetchall()
    cctv_data = pd.DataFrame(data1, columns=["year","county","tatal"])
    
    cursor.close()
    conn.close()
    
except Exception as e:
    print("資料庫連接失敗 (cctv):", e)



### **關鍵的資料型別轉換**


# 確保資料已成功載入，避免空 DataFrame 操作

crime_data["oc_year"] = crime_data["oc_year"].astype(str)
    

#crime_data["oc_tatal"] = pd.to_numeric(crime_data["oc_tatal"], errors='coerce')
#cctv_data["tatal"] = pd.to_numeric(cctv_data["tatal"], errors='coerce')

a=np.array(cctv_data["tatal"])
b=np.array(crime_data["oc_tatal"])
#取得相關係數
x=np.corrcoef(a,b)
corr=np.round(x[0][1],decimals=2)
print(corr)

#     # 檢查轉換後的資料型別 (可選，用於偵錯)
# bar = (
#         Bar()
#         .add_xaxis(crime_data["oc_year"].tolist()) # 轉換為列表
#         .add_yaxis("發生數", crime_data["oc_tatal"].tolist()) # 轉換為列表
#         .extend_axis(
#             yaxis=opts.AxisOpts(
#                 axislabel_opts=opts.LabelOpts(formatter="{value} 個"), # 修改單位為「個」更合適
#                 interval=50000 # 調整 interval 讓軸標籤更清晰，或根據您的數據範圍調整
#             )
#         )
#         .set_series_opts(label_opts=opts.LabelOpts(is_show=False))
#         .set_global_opts(
#             title_opts=opts.TitleOpts(title="故意殺人案件發生數與CCTV個數"), # 更具體的標題
#             yaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(formatter="{value} 件")), # 犯罪數單位為「件」
#             tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="cross") # 增加 tooltip 顯示數據
#         )
#     )

# line = (
#         Line()
#         .add_xaxis(crime_data["oc_year"].tolist()) # X軸與 Bar 圖保持一致
#         .add_yaxis("CCTV個數", cctv_data["tatal"].tolist(), yaxis_index=1,z_level=10,
#                    label_opts=opts.LabelOpts(is_show=False)) # Line 圖的 label 預設也不顯示
#         .set_series_opts(
#             linestyle_opts=opts.LineStyleOpts(width=2) # 調整線條寬度
 
#         )
#     )


# bar.overlap(line)
# bar.render("故意殺人.html")

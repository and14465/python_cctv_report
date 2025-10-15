import MySQLdb
import pandas as pd
import matplotlib.pyplot as plt
import sys
import matplotlib.font_manager as fm

# ======================
# 設定中文
# ======================
plt.rcParams["font.family"] = "Microsoft JhengHei"  # 微軟正黑體
plt.rcParams["font.size"] = 10
plt.rcParams["axes.unicode_minus"] = False

# 使用特殊字體 
font_path = r"C:\Users\USER\AppData\Local\Microsoft\Windows\Fonts\Huninn-Regular.ttf"

# ======================
# 資料庫連接取得data
# ======================

try:
    # 開啟資料庫連接
    conn = MySQLdb.connect(host="localhost",      # 主機名稱
                             user="root",         # 帳號
                             password="1qaz@WSX", # 密碼
                             database = "mylab",  # 資料庫
                             port=3306,           # port
                             charset="utf8")      # 資料庫編碼

    # 使用cursor()方法操作資料庫
    cursor = conn.cursor()

    sql = "SELECT * \
            FROM most_cctv \
            ORDER BY cctv_people DESC \
            limit 50"
           
    cursor.execute(sql)
    data = cursor.fetchall()
    citydata = pd.DataFrame(data, columns=["City","Country","CCTV_Cameras","of_People","CCTV_People"])

    cursor.close()
    conn.close()

except Exception as e:
    print("資料庫連接失敗：", e)
    sys.exit() # 資料庫連接失敗，程式終止



# ======================
# 散點圖
# ======================
# X 軸為國家，Y 軸為 CCTV_People

plt.figure(figsize=(20, 8)) # 調整畫布大小

# 準備 X 軸的國家數據和 Y 軸的數量數據
x_countries = citydata["Country"].tolist()
y_cctv_people = citydata["CCTV_People"].tolist()


# 創建一個唯一的國家列表，並為每個國家分配一個索引
unique_countries = citydata["Country"].unique().tolist()
country_to_index = {country: i for i, country in enumerate(unique_countries)}
# 獲取國家索引
x_indices = [country_to_index[country] for country in x_countries]


# 繪製散點圖

plt.scatter(x_indices, y_cctv_people
            )

# 設定 X 軸刻度為國家的名稱
plt.xticks(list(country_to_index.values()), list(country_to_index.keys()))
plt.xlabel("國家") # 增加 X 軸標籤

# 設定 Y 軸標籤
plt.ylabel("每千人攝影機數量 (CCTV_People)")

# 設定標題
plt.title("前50名城市所在國家分布圖", size=20)

# 調整 Y 軸刻度範圍，給散點留一些空間
plt.ylim(0, citydata["CCTV_People"].max()*1.1) 

# 增加網格線
plt.grid(axis="y", linestyle='--', alpha=0.7, zorder=0)

plt.savefig("cctv_scatter.jpg")
plt.show()
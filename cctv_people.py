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
font_prop = fm.FontProperties(fname=font_path)

# ======================
# 資料庫連接取得data
# ======================

try:
    # 開啟資料庫連接
    conn = MySQLdb.connect(host="localhost",     # 主機名稱
                            user="root",         # 帳號
                            password="1qaz@WSX", # 密碼
                            database = "mylab",   # 資料庫
                            port=3306,           # port
                            charset="utf8")      # 資料庫編碼
    
    # 使用cursor()方法操作資料庫
    cursor = conn.cursor()
    
    
        
    sql = "SELECT * \
            FROM most_cctv \
            ORDER BY cctv_people DESC \
            limit 10" 
    cursor.execute(sql)
    data = cursor.fetchall()
    citydata = pd.DataFrame(data, columns=["City","Country","CCTV_Cameras","of_People","CCTV_People"])
        
    cursor.close()
    conn.close()
        
    
 
except Exception as e:
    print("資料庫連接失敗：", e)
    
    
# ======================
# 設定畫布
# ======================
# 由縣市總數量決定畫布寬度

plt.figure(figsize=(16,4))

# ======================
# 繪製圖表
# ======================
# x與y軸
x = [i for i in range(len(citydata))]
# y 軸資料現在是 CCTV_People
y = [citydata.iloc[i,4] for i in range(len(citydata))] # CCTV_People (第5欄，索引4)

# 使用colormap(顏色圖函數)
cm = plt.get_cmap("YlGn")
# 參數範圍為0.0~1.0
color_maps = [cm(1.0), cm(0.9), cm(0.8), cm(0.7), cm(0.6), cm(0.5), cm(0.4), cm(0.3), cm(0.2), cm(0.17)]

# 長條圖
plt.bar(x, y, width=0.6, color=color_maps, zorder=10)

# 將x軸更改為區域名 (顯示的名稱CITY)
name = [citydata.iloc[i,0] for i in range(len(citydata))]
plt.xticks(x, name, rotation=0)

# 設定資料標籤
# 資料標籤顯示 CCTV_People 的值
for i, value in enumerate(citydata["CCTV_People"]):
    plt.text(i, value, value, ha = "center", va = "bottom", fontsize = 10)

# 調整y軸刻度
# Y 軸根據 CCTV_People 的最大值來調整
plt.ylim(0, citydata["CCTV_People"].max() * 1.1) # 給 Y 軸留一些頂部空間

# 設定標題
# 標題 CCTV_People

plt.title("CCTV_People (每千人攝影機數量) 前十大城市", size=20)


# 設定網格
plt.grid(axis="y", zorder=0)

# 增加 Y 軸標籤
plt.ylabel("CCTV_People 數量")
plt.savefig("cctv_people.jpg")
plt.show()
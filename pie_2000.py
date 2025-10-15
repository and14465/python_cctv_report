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
    conn = MySQLdb.connect(host="localhost",     # 主機名稱
                            user="root",         # 帳號
                            password="1qaz@WSX", # 密碼
                            database = "mylab",   # 資料庫
                            port=3306,           # port
                            charset="utf8")      # 資料庫編碼
    
    # 使用cursor()方法操作資料庫
    cursor = conn.cursor()
    
    
        
    sql = "SELECT * FROM tot_crime WHERE oc_year='2000' AND oc_county='全國'" 
    cursor.execute(sql)
    data = cursor.fetchall()
    yeardata = pd.DataFrame(data, columns=["TYPE","oc_year","oc_county","oc_tatal"])
        
    cursor.close()
    conn.close()
        
    
 
except Exception as e:
    print("資料庫連接失敗：", e)
plt.figure(figsize=(5,12))
cm = plt.get_cmap("Greens")
# 參數範圍為0.0~1.0
color_maps = [cm(0.1), cm(0.3), cm(0.5), cm(0.7), cm(0.9)]
    
plt.pie(yeardata["oc_tatal"],labels=yeardata["TYPE"],
        colors=color_maps,
        radius=1.3,
        autopct="%.1f%%",
        pctdistance=0.8,startangle=320,
        wedgeprops={'linewidth':3,'edgecolor':'w'})   
plt.title("2000年全國犯罪案件類型分布圖")
plt.savefig("pie_2000.jpg")
plt.show()
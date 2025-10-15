import MySQLdb
import pandas as pd
import matplotlib.pyplot as plt
import sys
import matplotlib.font_manager as fm
from matplotlib.patches import ConnectionPatch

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
    
    
        
    sql = "SELECT case when TYPE NOT IN  ('詐欺') then '其他' ELSE TYPE END AS TYPE, \
          oc_year,oc_county,SUM(oc_tatal)oc_tatal FROM tot_crime WHERE oc_year='2023'\
          AND oc_county='全國' GROUP BY case when TYPE NOT IN  ('詐欺') then '其他' ELSE TYPE END,oc_year,oc_county" 
    cursor.execute(sql)
    data = cursor.fetchall()
    yeardata = pd.DataFrame(data, columns=["TYPE","oc_year","oc_county","oc_tatal"])
        
    cursor.close()
    conn.close()
        
    
 
except Exception as e:
    print("資料庫連接失敗：", e)
    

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
    
    
        
    sql = "SELECT * FROM tot_crime WHERE oc_year='2023' AND oc_county='全國'\
           AND TYPE NOT IN  ('詐欺')" 
    cursor.execute(sql)
    data1 = cursor.fetchall()
    otherdata = pd.DataFrame(data1, columns=["TYPE","oc_year","oc_county","oc_tatal"])
        
    cursor.close()
    conn.close()
        
    
 
except Exception as e:
    print("資料庫連接失敗：", e)    

# 建立子圖
fig = plt.figure()
ax1 = fig.add_subplot(121)
ax2 = fig.add_subplot(122)

# 繪制子圖1
    
#plt.figure(figsize=(5,12))
cm = plt.get_cmap("Greens")
cm2 = plt.get_cmap("Blues")
# 參數範圍為0.0~1.0
color_maps = [cm(0.7), cm(0.9)]
color_maps_2 = [cm2(0.3), cm2(0.5),cm2(0.6),cm2(0.8)]
    
ax1.pie(yeardata["oc_tatal"],labels=yeardata["TYPE"],
        colors=color_maps,
        radius=1.3,
        autopct="%.1f%%",
        pctdistance=0.7,startangle=0,
        wedgeprops={'linewidth':2,'edgecolor':'w'})   
ax1.set_title("2023年全國犯罪案件類型分布圖")
#plt.savefig("pie_2023.jpg")

# 繪制子圖2
ax2.pie(otherdata["oc_tatal"], labels=otherdata["TYPE"], autopct = "%.1f%%",
        colors=color_maps_2,wedgeprops={'linewidth':1,'edgecolor':'w'},#切割白邊
        startangle=320,textprops={'size':7},      # 圓餅起始角度調整為320
        radius=0.65)         # 將子圖2的大小稍為調整小一點

# 建立上方線
con_a = ConnectionPatch(xyA=(1.3,0.3), xyB=(0,0.7),     # A點與B點座標
                        coordsA=ax1.transData,      # A點的座標系統
                        coordsB=ax2.transData,      # B點的座標系統
                        axesA=ax1, axesB=ax2)       # A點所在圖表與B點所在圖表

# 建立下方線
con_b = ConnectionPatch(xyA=(1.3,0.02), xyB=(0,-0.7),
                        coordsA=ax1.transData,
                        coordsB=ax2.transData,
                        axesA=ax1, axesB=ax2)

# 線條連接
for con in [con_a, con_b]:
    ax2.add_artist(con)     # 由ax2(子圖2)負責畫線

plt.savefig("pie_2023.jpg")
plt.show()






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



crime_data["oc_year"] = crime_data["oc_year"].astype(str) #轉換型態繪圖
    
#取得相關係數至小數2位
a=np.array(cctv_data["tatal"])
b=np.array(crime_data["oc_tatal"])

x=np.corrcoef(a,b)
corr=np.round(x[0][1],decimals=2)





bar = (
        Bar()
        .add_xaxis(crime_data["oc_year"].tolist()) # X軸西元年
        .add_yaxis("發生數", crime_data["oc_tatal"].tolist()) 
        .extend_axis(
            yaxis=opts.AxisOpts(
                axislabel_opts=opts.LabelOpts(formatter="{value} "), # 
                interval=50000 # 調整範圍調整
            )
        )
        .set_series_opts(label_opts=opts.LabelOpts(is_show=False))
        .set_global_opts(
            title_opts=opts.TitleOpts(title="故意殺人案件發生數與CCTV估計數,\n相關係數 : %.2f" % (corr)), # 標題
            yaxis_opts=opts.AxisOpts(axislabel_opts=opts.LabelOpts(formatter="{value} 件")), # 
            tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="cross") #
        )
    )

line = (
        Line()
        .add_xaxis(crime_data["oc_year"].tolist()) # X軸西元年 共用X軸
        .add_yaxis("CCTV個數", cctv_data["tatal"].tolist(), yaxis_index=1,
                   z_level=10,#折線圖移至上層
                   label_opts=opts.LabelOpts(is_show=False)) 
        .set_series_opts(
            linestyle_opts=opts.LineStyleOpts(width=2) # 調整線條寬度
 
        )
    )


bar.overlap(line)
bar.render("故意殺人.html")

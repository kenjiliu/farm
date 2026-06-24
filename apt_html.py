# -*- coding: utf-8 -*-
import os
import sys
import time
# 從優化後的 get_price.py 引入所需的函式與全域變數
from get_price import price_list_formatter, TODAY

# 時間與基本設定
today = TODAY  # 直接使用優化版模組產生的民國日期字串 (格式: YYY.mm.dd)
now_time = time.strftime("%H:%M:%S")

crop_code = 'G3'
markets = ['台北一', '台北二', '三重區', '板橋區', '桃農', '豐原區', '台中市', '高雄市', '鳳山區']

# 取得 Bootstrap 格式的表格列 (Tr/Td)
items_list = price_list_formatter(crop_code, markets, mode="html")     

# 優化：只要 items_list 有內容就進行渲染，不再寫死索引值
if items_list:
    # 使用 "\n" 將 list 中的各個 <tr> 欄位優雅地串接起來，完美支援動態市場數量
    table_rows = "\n        ".join(items_list)
    
    msg_html = f'''<!DOCTYPE html>
<html lang="en">
  <head>
    <title>酪梨市場價格</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <link rel="stylesheet" href="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.0/css/bootstrap.min.css">
    <script src="https://ajax.googleapis.com/ajax/libs/jquery/3.5.1/jquery.min.js"></script>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/popper.js/1.16.0/umd/popper.min.js"></script>
    <script src="https://maxcdn.bootstrapcdn.com/bootstrap/4.5.0/js/bootstrap.min.js"></script>
  </head>
<body>
<div class="container-sm p-3 my-3 border">
  <h5>今日酪梨市場價格（{today}）：</h5>
  <table class="table border table-hover">
    <thead class="thead-dark">
      <tr>
        <th>市場別</th>
        <th>上價</th>
        <th>中價</th>
        <th>下價</th>
        <th>平均價</th>
        <th>交易量</th>
      </tr>
    </thead>
    <tbody>
        {table_rows}
    </tbody>
  </table>
  <p>更多資料：<a href="https://amis.afa.gov.tw/main/Main.aspx" target="_blank">農產品批發市場交易行情站</a></p>
</div>
</body>
</html>'''

    print(msg_html)

else:
    print(f'Dataless, Try again later! {now_time}')
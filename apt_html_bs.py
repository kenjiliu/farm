# -*- coding: utf-8 -*-
#
import os, sys
import time
import base64
# from farm_trans_data import days_ago, price_list_bootstrap
from get_price import fetch_farm_data, price_list_formatter

today = days_ago(0)
ndays_ago = days_ago(2)
now_time = time.strftime("%H:%M:%S")
day_time = time.strftime("%Y-%m-%d %H:%M:%S")
end_info = '交易日期：{}'.format(today)

crop_code = 'G3'
markets = ['台北一', '台北二', '三重區', '台中市', '高雄市']

# items_list = price_list_bootstrap(crop_code, markets,)	
items_list = price_list_formatter(crop_code, markets, mode="bootstrap")		

#print(items_list)

if items_list != []:
	msg_html = f'''
	<html>
	  <head>
	    <title>酪梨市場價格</title>
	    <meta charset="utf-8">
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
	    {items_list[0]}
   	    {items_list[1]}
	    {items_list[2]}
	    {items_list[3]}
	    {items_list[4]}
	  </tbody>
	</table>
	<p>更多資料：<a href="https://amis.afa.gov.tw/main/Main.aspx" target="_blank">農產品批發市場交易行情站</a></p>
	</div>
	</body>
	</html>'''

	print(msg_html)

else:
	print('Dataless, Try again later!', now_time)
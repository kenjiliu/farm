#!/bin/env python3
# -*- coding: utf-8 -*-
import json
import time

import requests

import farm_trans_data as ftd

date = time.strftime("%Y.%m.%d", time.localtime())
today = ftd.xiyuan_to_minguo(date, ".")
# today = '112.09.30'
# print(today)

columns = [
    "交易日期",
    "作物代號",
    "作物名稱",
    "市場代號",
    "市場名稱",
    "上價",
    "中價",
    "下價",
    "平均價",
    "交易量",
]

print(f"今日({today})酪梨市場交易價格：")
print("=" * 48)
for i in range(4, len(columns)):
    print(columns[i], end="  ")
print()
print("=" * 48)

# 想要的品種
crops = ["G3"]
# 想要的市場
markets = ["台北一", "台北二", "台中市", "高雄市"]

for market in markets:
    data = ftd.get_trans_data(crops, market, today, today)
    for item in data:
        for rows in range(5, len(item)):
            print(item[rows], end="	")
        print()
    print("-" * 48)

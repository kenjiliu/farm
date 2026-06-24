#!/bin/env python3
# -*- coding: utf-8 -*-
"""
農產品市場交易價格查詢 (優化版)
資料來源：農業部資料開放平台
"""
import sys
import requests
from datetime import datetime, timedelta

# 欄位定義
COLUMNS = ['交易日期', '種類代碼', '作物代號', '作物名稱', '市場代號', '市場名稱', '上價', '中價', '下價', '平均價', '交易量']
API_URL = 'https://data.moa.gov.tw/Service/OpenData/FromM/FarmTransData.aspx'

def get_minguo_date(days_offset=0, sep='.'):
    """取得相隔指定天數的民國日期字串 (格式: YYY.mm.dd)"""
    target_date = datetime.today().date() + timedelta(days=days_offset)
    y, m, d = target_date.year - 1911, target_date.month, target_date.day
    return f"{y}{sep}{m:02d}{sep}{d:02d}"

# 預設全域日期變數
TODAY = get_minguo_date(0)
YESTERDAY = get_minguo_date(-1)

def fetch_farm_data(crop_code, market, start_date=TODAY, end_date=TODAY):
    """
    向農業部 API 請求資料的核心函數 (內部使用)
    """
    payload = {
        'CropCode': crop_code, 
        'Market': market, 
        'StartDate': start_date, 
        'EndDate': end_date
    }
    try:
        response = requests.get(API_URL, params=payload, timeout=10)
        response.raise_for_status()
        return response.json()
    except (requests.RequestException, ValueError) as e:
        print(f"網路連線或資料解析錯誤: {e}", file=sys.stderr)
        return []

def get_trans_data(crop_code, market, start_date=TODAY, end_date=TODAY, raw_data=False):
    """
    獲取轉換後的交易資料
    raw_data = True: 回傳原始 dict 清單
    raw_data = False: 回傳依照 COLUMNS 順序排列的 list 清單
    """
    result = fetch_farm_data(crop_code, market, start_date, end_date)
    
    if raw_data or not result:
        return result
        
    # 優化：利用 Dict 映射取代原本的三層巢狀迴圈
    return [[item.get(col, '') for col in COLUMNS] for item in result]

def price_list_formatter(crop_code, markets, mode='text'):
    """
    整合型市場價格產生器 (一次解決文字、HTML、Bootstrap 輸出)
    mode 可選: 'text', 'html', 'bootstrap'
    """
    items_list = []
    
    for market in markets:
        # 優化：不再單獨呼叫 check_market_rest，直接戳資料
        data_list = get_trans_data(crop_code, market, TODAY, TODAY, raw_data=False)
        
        # 檢查是否休市 (查無當日資料通常代表休市或尚未盤後更新)
        if not data_list:
            if mode == 'text':
                items_list.append(f"{market} [本日休市 / 尚無資料]")
            elif mode == 'html':
                items_list.append(f'<tr style="background-color: white;"><td style="padding: 10px;">{market}</td><td colspan="5">[本日休市 / 尚無資料]</td></tr>')
            elif mode == 'bootstrap':
                items_list.append(f'<tr><td>{market}</td><td colspan="5">[本日休市 / 尚無資料]</td></tr>')
            continue
            
        for item in data_list:
            try:
                # 找出市場名稱後的欄位數據
                market_idx = item.index(market)
                sub_data = item[market_idx:]
                
                if mode == 'text':
                    items_list.append(" | ".join(map(str, sub_data)))
                elif mode == 'html':
                    td_elements = "".join(f'<td style="padding: 10px; text-align: right;">{x}</td>' for x in sub_data)
                    items_list.append(f'<tr style="background-color: white;">{td_elements}</tr>')
                elif mode == 'bootstrap':
                    td_elements = "".join(f'<td>{x}</td>' for x in sub_data)
                    items_list.append(f'<tr>{td_elements}</tr>')
            except ValueError:
                # 若 item 內找不到該市場名稱則跳過
                continue
                
    return items_list

def main():
    sep_num = 92
    crop_codes = ['G3']
    markets = ['台北一', '台北二']
    
    # 範例：查詢昨日到今天的資料
    start_date = YESTERDAY
    end_date = TODAY

    print(f"查詢期間：{start_date} ~ {end_date}")
    
    # 先測試第一筆是否有資料
    has_data = False
    output_buffer = []
    
    for crop_code in crop_codes:
        for market in markets:
            list_items = get_trans_data(crop_code, market, start_date, end_date)
            if list_items:
                has_data = True
                for item in list_items:
                    output_buffer.append("   ".join(map(str, item)))

    if has_data:
        print('-' * sep_num)
        print('  '.join(COLUMNS))
        print('-' * sep_num)
        for line in output_buffer:
            print(line)
        print('-' * sep_num)            
    else:
        print('查無資料！')

if __name__ == '__main__':
    main()
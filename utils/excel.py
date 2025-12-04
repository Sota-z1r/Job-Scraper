# エクセル出力用

import os
from datetime import datetime
import pandas as pd

def save_to_excel(data, filename_prefix="scraping_result"):
    if not data:
        print("⚠️ データが空のため Excel 出力をスキップしました。")
        return None

    os.makedirs("output", exist_ok=True)
    today = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"output/{filename_prefix}_{today}.xlsx"

    df = pd.DataFrame(data)
    
    with pd.ExcelWriter(filename, engine="openpyxl") as writer:
        for area, area_df in df.groupby("取得エリア"):
            area_df.to_excel(writer, sheet_name=area, index=False)
    
    print(f"✅ Excel 保存完了: {filename}")
    return filename

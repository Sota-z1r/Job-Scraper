# setting.py

# 日本語 → URLパラメータ 変換マップ
PREF_MAP = {
    "北海道": "hokkaido",
    "青森": "aomori",
    "岩手": "iwate",
    "宮城": "miyagi",
    "秋田": "akita",
    "山形": "yamagata",
    "福島": "fukushima",
    "茨城": "ibaraki",
    "栃木": "tochigi",
    "群馬": "gunma",
    "埼玉": "saitama",
    "千葉": "chiba",
    "東京": "tokyo",
    "神奈川": "kanagawa",
    "新潟": "niigata",
    "富山": "toyama",
    "石川": "ishikawa",
    "福井": "fukui",
    "山梨": "yamanashi",
    "長野": "nagano",
    "岐阜": "gifu",
    "静岡": "shizuoka",
    "愛知": "aichi",
    "大阪": "osaka"
    
}

def convert_pref_list(japanese_input: str):
    """
    日本語の複数都道府県名を URL 用コードのリストへ変換
    例: "千葉 東京 埼玉" → ["chiba","tokyo","saitama"]
    """
    names = japanese_input.replace("、", " ").replace(",", " ").split()
    result = []

    for n in names:
        code = PREF_MAP.get(n)
        if code:
            result.append(code)
        else:
            print(f"⚠️ 対応していない都道府県名: {n}")

    return result

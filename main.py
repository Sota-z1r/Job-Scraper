from scrapers.typejp import TypeJpScraper
from scrapers.gourmetcaree import GourmetCareeScraper
from utils.excel import save_to_excel
from config.settings import convert_pref_list


def main():
    # ユーザーの複数入力
    jp_input = input("都道府県名を複数入力（例：千葉 東京 埼玉）→ ")

    # 日本語 → 英語コードのリスト変換
    pref_list = convert_pref_list(jp_input)

    if not pref_list:
        print("⚠️ 有効な都道府県名がありませんでした。終了します。")
        return

    print("変換結果:", pref_list)  # 例: ["chiba","tokyo"]

    # スクレイピング条件
    conditions = {
        "pref": pref_list,
        "pages": 2
    }

    scrapers = [
        TypeJpScraper(),
        GourmetCareeScraper(),
    ]

    all_data = []
    for scraper in scrapers:
        rows = scraper.run(conditions)
        all_data.extend(rows)

    save_to_excel(all_data, f"joblist")


if __name__ == "__main__":
    main()

# グルメキャリーのスクレイパー

import requests
from bs4 import BeautifulSoup
from datetime import datetime
from .base import BaseScraper

class GourmetCareeScraper(BaseScraper):
    media_name = "gourmetcaree"

    def build_url(self, prefecture, page):
        """
        グルメキャリーの検索 URL パターン
        例:
          https://www.gourmetcaree.jp/kanto/list/chiba/pg2/
        """
        base = "https://www.gourmetcaree.jp/kanto/list"
        return f"{base}/{prefecture}?&page={page}"

    def scrape_page(self, url, prefecture):
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        # この辺から、エクセルに出力されない理由を探す
        jobs = soup.select(".company")
        results = []
        
        for job in jobs:
            # 求人詳細URL
            detail_link = job.select_one("a.overimg")
            job_url = detail_link["href"] if detail_link else ""


            # 職種名
            title_text = ""
            job_type_th = job.find("th", string="募集職種")
            if job_type_th:
                job_type_td = job_type_th.find_next("td")
                title_text = job_type_td.get_text(strip=True) if job_type_td else ""


            # 企業名
            company = job.select_one("h2")
            company_text = company.text.strip() if company else ""

            # キャッチコピー（仕事内容）
            jobcatch = job.select_one("h4")
            work_text = jobcatch.text.strip() if jobcatch else ""

            # 給与
            salary = ""
            salary_th = job.find("th", string="給与")
            if salary_th:
                salary_td = salary_th.find_next("td")
                salary = salary_td.text.strip() if salary_td else ""

            # 勤務地
            location_tag = job.find("p", string=lambda text: text and "勤務地" in text)
            if location_tag:
                location_text = location_tag.get_text(strip=True).replace("勤務地：", "").strip()


            results.append({
                "媒体名": self.media_name,
                "取得日": datetime.now().strftime("%Y-%m-%d"),
                "取得エリア": prefecture,
                "企業名": company_text,
                "企業HP": "",
                "住所": "",
                "職種名": title_text,
                "雇用形態": "",
                "勤務地": location_text,
                "電話番号": "",
                "給与": salary,
                "仕事内容": work_text,
                "URL": job_url,
            })

        return results

    def run(self, conditions):
        all_data = []
        prefectures = conditions["pref"]
        pages = conditions.get("pages", 1)

        for pref in prefectures:
            
            for p in range(1, pages + 1):
                url = self.build_url(pref, p)
                # print(f"[gourmetcaree] Fetch: {url}")
                rows = self.scrape_page(url, pref)
                all_data.extend(rows)

        return all_data

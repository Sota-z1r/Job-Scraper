# typejpのスクレイパー

from bs4 import BeautifulSoup
from datetime import datetime
from .base import BaseScraper
import requests
from config.typejp_area_map import TYPEJP_AREA_MAP

class TypeJpScraper(BaseScraper):
    media_name = "type.jp"

    def build_url(self, prefecture, page):
        """
        都道府県ごとの求人取得URLを生成
        """
        area = TYPEJP_AREA_MAP.get(prefecture)

        if not area:
            raise ValueError(f"エリア番号が設定されていない都道府県: {prefecture}")
        return f"https://type.jp/job-area{area}/{prefecture}/p{page}?pathway=37"

    def scrape_page(self, url, prefecture):
        res = requests.get(url, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
        jobs = soup.select(".mod-job-info-item")
        results = []

        for job in jobs:
            # 求人URL
            title_link = job.select_one("h2 .title a")
            job_url = title_link.get("href") if title_link else ""

            # 企業名
            company = job.select_one("p.company span")
            company_name = company.text.strip() if company else ""

            # 職種名
            title = title_link.text.strip() if title_link else ""

            # 雇用形態
            emp_tag = job.select_one(".pr-area .black span")
            employment = emp_tag.text.strip() if emp_tag else ""

            # 給与
            salary = ""
            salary_th = job.find("th", class_="income")
            if salary_th:
                salary_td = salary_th.find_next("td")
                salary = salary_td.text.strip() if salary_td else ""

            # 勤務地
            location = ""
            place_th = job.find("th", class_="place")
            if place_th:
                place_td = place_th.find_next("td")
                location = place_td.text.strip() if place_td else ""

            # 仕事内容
            work = ""
            work_h3 = job.select_one(".mod-job-info-text")
            if work_h3:
                work = work_h3.text.strip()

            results.append({
                "媒体名": self.media_name,
                "取得日": datetime.now().strftime("%Y-%m-%d"),
                "取得エリア": prefecture,
                "企業名": company_name,
                "企業HP": "",
                "住所": "",
                "職種名": title,
                "雇用形態": employment,
                "勤務地": location,
                "電話番号": "",
                "給与": salary,
                "仕事内容": work,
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
                # print(f"[type.jp] Fetch: {url}")
                rows = self.scrape_page(url, pref)
                all_data.extend(rows)
        return all_data

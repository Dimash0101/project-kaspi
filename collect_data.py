import csv
import datetime as dt
import hashlib
import re
from google_play_scraper import Sort, reviews

APP_ID = "kz.kaspi.mobile"
APP_NAME = "Kaspi.kz"
LIMIT = 8000

COLS = [
    "record_id",
    "app_id",
    "review_timestamp",
    "reply_timestamp",
    "rating",
    "thumbs_up_count",
    "app_version",
    "review_created_version",
    "review_text",
    "reply_text",
    "fetched_at_utc",
]

PHONE = re.compile(r"(?:\+?7|8)[\s\-\(\)]*\d{3}[\s\-\(\)]*\d{3}[\s\-]*\d{2}[\s\-]*\d{2}")
EMAIL = re.compile(r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b")
CARD_OR_ID = re.compile(r"\b(?:\d{4}[\s\-]?){3}\d{4}\b|\b\d{10,16}\b")
SIGN_AGENT = re.compile(
    r"((?:Ваш|Сіздің)\s+#?Kaspi\s*Гид\s+|(?:С уважением|Құрметпен|Ваш консультант|Сіздің кеңесшіңіз)[\s,:/\-]+)([А-ЯЁӘІҢҒҮҰҚӨҺA-Z][а-яёәіңғүұқөһa-z\-]{1,25})",
    re.I,
)
TEXT_AGENT = re.compile(
    r"\b((?:консультант|оператор|менеджер|специалист|курьер)\s+)([А-ЯЁӘІҢҒҮҰҚӨҺ][а-яёәіңғүұқөһ]{2,20})\b"
)
ADDR = re.compile(
    r"(?:(?:мкрн?\.?\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z0-9\-]+\s*[.,\s]+)?"
    r"(?:\bул\.|\bулица|\bпр\.|\bпроспект)\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z\-]+(?:\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z\-]+)?(?:\s+\d+[а-яёa-z]?)?"
    r"|\b\d+\s*мкрн?\.?\s+\d+\s*(?:дом|д\.?)\b"
    r"|\bмкрн?\.?\s*\d+[а-яё]?\s*,?\s*(?:дом|д\.?)\s*\d+[а-яё]?\b"
    r"|\bжк\s+[А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z][А-ЯЁӘІҢҒҮҰҚӨҺа-яёәіңғүұқөһA-Za-z0-9\-]{2,20}\b)",
    re.I,
)
SKIP_NAMES = {
    "kaspi", "каспи", "каспий", "гид", "команда", "служба", "поддержка",
    "банк", "магазин", "доставка", "ватсап", "казахстан", "казахстана",
}

mask_count = 0


def _sub_count(pattern, repl, text):
    global mask_count
    new_text, n = pattern.subn(repl, text)
    mask_count += n
    return new_text


def mask_text(s):
    global mask_count
    if not isinstance(s, str):
        return s
    s = _sub_count(PHONE, "[REDACTED_PHONE]", s)
    s = _sub_count(EMAIL, "[REDACTED_EMAIL]", s)
    s = _sub_count(CARD_OR_ID, "[REDACTED_ID]", s)

    def _repl_agent(m):
        global mask_count
        if m.group(2).lower() in SKIP_NAMES:
            return m.group(0)
        mask_count += 1
        return m.group(1) + "[AGENT]"

    s = SIGN_AGENT.sub(_repl_agent, s)
    s = TEXT_AGENT.sub(_repl_agent, s)
    s = _sub_count(ADDR, "[REDACTED_ADDRESS]", s)
    return s


def make_id(raw_id):
    return "rev_" + hashlib.sha256(("kaspi_kz_project2::" + str(raw_id or "")).encode()).hexdigest()[:12]


def main():
    rows = []
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
    token = None
    count = 0

    while count < LIMIT:
        batch = min(200, LIMIT - count)
        res, token = reviews(
            APP_ID,
            lang="ru",
            country="kz",
            sort=Sort.NEWEST,
            count=batch,
            continuation_token=token,
        )
        if not res:
            break
        for r in res:
            rows.append({
                "record_id": make_id(r.get("reviewId")),
                "app_id": APP_ID,
                "review_timestamp": r["at"].strftime("%Y-%m-%d %H:%M:%S") if r.get("at") else None,
                "reply_timestamp": r["repliedAt"].strftime("%Y-%m-%d %H:%M:%S") if r.get("repliedAt") else None,
                "rating": r.get("score"),
                "thumbs_up_count": r.get("thumbsUpCount"),
                "app_version": r.get("appVersion"),
                "review_created_version": r.get("reviewCreatedVersion"),
                "review_text": mask_text(r.get("content")),
                "reply_text": mask_text(r.get("replyContent")),
                "fetched_at_utc": now,
            })
            count += 1
        if token is None:
            break

    with open("data_raw.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=COLS)
        writer.writeheader()
        writer.writerows(rows)

    dates = [r["review_timestamp"] for r in rows if r["review_timestamp"]]
    print(f"Saved data_raw.csv: {len(rows)} rows")
    print(f"Date range: {min(dates)} -> {max(dates)}")
    print(f"Masked PII tokens: {mask_count}")


if __name__ == "__main__":
    main()

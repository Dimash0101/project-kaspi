# Data dictionary — data_clean.csv (6,063 rows, 16 columns)

| Column | Meaning | Type | Unit | Allowed range | Missing code |
|---|---|---|---|---|---|
| record_id | Hashed review identifier (SHA-256) | text (id) | - | unique (`rev_` + 12 hex) | none |
| review_timestamp | Exact review time (Almaty, UTC+5) | datetime | YYYY-MM-DD HH:MM:SS | 2025-12-18 to 2026-12-17 | none |
| review_date | Calendar date of the review | date | YYYY-MM-DD | 365 unique days | none |
| year_month | Month of the review | categorical | YYYY-MM | 2025-12 to 2026-12 | none |
| review_hour | Local hour when review was posted | integer | hours | 0-23 | none |
| day_type | Weekday or weekend (for H0-4) | categorical | - | `Weekday`, `Weekend` | none |
| time_of_day | Shift window (for H0-3) | categorical | - | `Day` (09-21), `Night` (22-08) | none |
| rating | Star rating submitted by user | integer | stars | 1-5 | none |
| is_negative | 1 if rating is 1 or 2 stars (for H0-1 & H0-2) | binary | - | 0/1 | none |
| topic | Main complaint topic from RU/KZ keyword rules | categorical | - | `Delivery_Shop`, `Account_Card`, `Payments`, `App`, `Support`, `Other` | none |
| thumbs_up_count | Users who marked the review helpful | integer | count | 0-686 | none |
| app_version | App version reported by Google Play | categorical | - | 149 versions or `unknown` | `unknown` (1,003) |
| review_length | Length of review text | integer | characters | 1-500 | none |
| is_replied | **Target 1** (H0-1): public Google Play reply recorded | binary | - | 0/1 | none |
| reply_type | Type of public reply from RU/KZ keyword rules | categorical | - | `No reply`, `Redirect`, `Troubleshoot`, `Thanks`, `Other` | `No reply` (47) |
| wait_minutes | **Target 2** (H0-2, H0-3, H0-4): minutes from review to public reply (valid replied reviews only) | float | minutes | 0.58-5,804.65 (n = 5,583) | empty (480: 47 unanswered + 433 edited after reply) |

*Note on `wait_minutes`:* observed only for the 5,583 reviews with a valid non-negative public reply interval; it does not measure wait time for the 47 unanswered reviews or the 433 reviews edited by users after receiving a reply.

`data_raw.csv` = 8,000 rows as collected (11 columns: `record_id`, `app_id`, `review_timestamp`, `reply_timestamp`, `rating`, `thumbs_up_count`, `app_version`, `review_created_version`, `review_text`, `reply_text`, `fetched_at_utc`), with reviewer names and avatars omitted and 7,750 phone numbers, emails, card/ID numbers, `#KaspiГид` agent names, and street addresses masked before saving.

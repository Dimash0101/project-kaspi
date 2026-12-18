# Kaspi.kz — public Google Play review responses as a bottleneck

DA Project 2, Task 2 (B2B bottleneck). Data: 8,000 public Google Play reviews of `kz.kaspi.mobile` collected 2026-12-18 (6,063 clean rows in the 365-day window, Dec 18, 2025 – Dec 17, 2026).

**Scope & short answer** (see `memo.pdf`): this analysis examines **observed patterns in public Google Play review replies** — it does not observe Kaspi.kz's internal support queues (in-app Kaspi Guide chat, 9999 call center, or social media DMs).
- **Primary bottleneck — overnight/evening shift gap (survives Bonferroni α = 0.0125):** night reviews (22:00–08:59 Almaty time) wait **6.4× longer** at the median than daytime reviews (09:00–21:59): mean 511.7 vs 242.6 min (Welch t = 32.11, p = 1.8e-204; median 516.1 vs 80.2 min, Mann–Whitney p = 1.6e-263 → **H0-3 rejected**). An exploratory hourly breakdown shows the cutoff actually starts at **20:00** (median jumps from 30.8 min at 19:00 to 708.4 min at 20:00) during peak evening traffic (20:00–23:59 accounts for 21.2% of all replied reviews), followed by a linear ~60 min/hour queue drain until 13:00.
- **No evidence of complaint-ignoring or weekend understaffing:** over the full year, 99.2% of reviews receive a public reply, and unanswered shares do not differ significantly between 1–2★ and 3–5★ (0.99% vs 0.69%, χ² = 1.07, p = 0.301 → **H0-1 not rejected**). Weekend and weekday reply waits are also virtually identical (mean 322.1 vs 327.1 min, Welch t = -0.51, p = 0.612 → **H0-4 not rejected**).
- **Borderline rating-wait signal (replied reviews only, n = 5,583):** 1–2★ reviews average 308.7 min vs 332.2 min for 3–5★ (Welch t = -2.35, p = 0.019), which does not survive Bonferroni correction (p_Bonf = 0.076) or Mann–Whitney rank check (p = 0.161 → **H0-2 rejected at nominal α = 0.05 only**).
- **Exploratory channel breakdown:** 2,646 agent-signed `#KaspiГид` replies go to thanking 3–5★ reviewers (44.0% of all 6,016 public replies), while 1,062 critical 1–2★ reviews (61.8% of 1–2★ volume) are redirected to private social/support channels. Top 1–2★ complaint categories are App (23.1%), Delivery/Shop (22.4%), and Account/Card (16.7%); January 2026 (immediately after the Jan 1 seller delivery tariff change) recorded the highest monthly mean wait (475.1 min).

| File | What it is |
|---|---|
| `data_raw.csv` | 8,000 reviews as collected (personal data inside texts masked) |
| `data_clean.csv` | Clean data, 6,063 rows × 16 columns, targets `is_replied` and `wait_minutes` (replied only) |
| `analysis.ipynb` | Cleaning steps, spot-check, 4 hypothesis tests, figure, exploratory & bias/scope check |
| `data_note.pdf` | 1 page: sources, data dictionary, cleaning, missing data & bias check, limits |
| `memo.pdf` | 1 page: Problem → Bottleneck → H1 → H0 → Result → Advice + figure |
| `hypotheses.md` | 4 hypothesis pairs fixed before testing |
| `data_dictionary.md` | Every column: meaning, type, unit, allowed range, missing code |
| `sources.md` | Google Play source and 5 Kazakhstan media sources with URLs |
| `collect_data.py` | Collection and PII masking script (run 2026-12-18) |
| `test_results.csv`, `cleaning_log.csv`, `kaspi_queue.png` | Test results, cleaning log, and two-panel figure |

## Reproduce
```bash
pip install pandas numpy scipy matplotlib nbconvert ipykernel
jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
```

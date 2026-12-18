# Hypotheses (fixed before testing)

**Company:** Kaspi.kz (Joint Stock Company Kaspi.kz, Kazakhstan).
**Process flow:** payment, delivery, card/account, or app issue -> user writes a public review in Google Play -> **public Google Play review-response workflow (suspected bottleneck)** -> public reply (with delay) or no public reply -> user is redirected to private social/support channels, remains unresolved, or escalates.
**Suspected bottleneck:** handling and triage of public Google Play reviews, specifically whether critical 1-2 star complaints receive fewer or slower public replies than 3-5 star reviews, and whether reply delays widen during night hours or weekends.
**Scope boundary:** public Google Play data observe only review-and-reply outcomes in this single public channel. They do not observe Kaspi.kz's full internal support queue (Kaspi Guide in-app chat, call center, social media DMs, or App Store), and therefore establish **observed associations** rather than proven internal causal mechanisms.

**4 candidate explanations (MECE, to investigate):**
1. Public Google Play handling may not prioritize 1-2 star complaints ahead of 3-5 star reviews, spending agent capacity on thank-you replies to high ratings.
2. Night shifts (22:00-08:59 Almaty time) may have thinner coverage than daytime shifts (09:00-21:59), lengthening reply waits.
3. Weekend coverage (Sat-Sun) may lag behind weekday staffing (Mon-Fri), increasing wait times.
4. Complex complaints (account/card restrictions, delivery disputes, payment issues) may require extra verification or moderation, leading to higher no-reply shares or slower responses.

**Data:** public Google Play reviews of `kz.kaspi.mobile`, collected 2026-12-18.
**Analysis window:** 2025-12-18 to 2026-12-17 (365 full days, Almaty local time UTC+5).
**Unit of analysis:** one review. **Nominal alpha = 0.05**, all tests two-sided. Because 4 hypothesis tests are run simultaneously, a Bonferroni-adjusted threshold is **alpha / 4 = 0.0125** (reported alongside nominal results).
**Targets:** `is_replied` (0 = no public reply, 1 = public reply recorded; all clean reviews) and `wait_minutes` (minutes from review to public reply, observed **only for replied reviews with valid non-negative timestamps**; excludes unanswered reviews and reviews edited after the reply).

| # | H1 (what we expect) | H0 (what we test) | Test |
|---|---|---|---|
| H0-1 | 1-2 star complaints are left unanswered in Google Play at a different rate than 3-5 star reviews | Share of unanswered public reviews is the same for 1-2 star and 3-5 star reviews (all clean reviews) | chi-square 2x2 |
| H0-2 | Among replied reviews, 1-2 star complaints wait a different average time than 3-5 star reviews | Mean reply wait time (minutes) is the same for 1-2 star and 3-5 star reviews (valid replied reviews only) | Welch t-test (+ Mann-Whitney rank check) |
| H0-3 | Among replied reviews, reviews posted at night (22:00-08:59) wait a different average time than daytime (09:00-21:59) | Mean reply wait time (minutes) is the same in night and daytime hours (valid replied reviews only) | Welch t-test (+ Mann-Whitney rank check) |
| H0-4 | Among replied reviews, reviews posted on weekends wait a different average time than on weekdays | Mean reply wait time (minutes) is the same on weekends and weekdays (valid replied reviews only) | Welch t-test (+ Mann-Whitney rank check) |

Wording convention: report "H0 rejected" or "H0 not rejected", never "proved". Frame statistically significant differences as observed associations in Google Play replies. Any breakdowns outside these 4 pairs (topics, reply types, monthly trends) are labelled exploratory.

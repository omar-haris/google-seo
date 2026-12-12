# Search Status Dashboard — ranking update history (as of 12 Dec 2026)

Source: https://status.search.google.com/products/rGHU1u87FJnkP6W2GwMi/history (live data; machine-readable feed
https://status.search.google.com/incidents.json, about the last 12 months). `../../scripts/ranking_updates.py`
prints the feed and the updates near a given date. All times US/Pacific on the dashboard.

| Year | Update (start date, length) |
|---|---|
| 2026 | December spam (8 Dec, 1 d 4 h) · December core (24 Nov, still rolling out on 12 Dec; improves understanding of longer, complex questions and personalised results) · November core (10 Nov, 13 d 20 h) · September spam (24 Sep, 13 d 16 h) · August spam (18 Aug, 2 d 16 h) · June spam (24 Jun, 2 d 1 h) · May core (21 May, 11 d 21 h) · March core (27 Mar, 12 d 4 h) · March spam (24 Mar, 19 h 30 min) · February Discover update (5 Feb, 21 d 17 h) · Serving issue (25 Feb, same day) |
| 2025 | December core (11 Dec, 18 d 2 h) · August spam (26 Aug, 26 d 15 h) · June core (30 Jun, 16 d 18 h) · March core (13 Mar, 13 d 21 h) |
| 2024 | December spam (19 Dec, 7 d 2 h) · December core (12 Dec, 6 d 4 h) · November core (11 Nov, 23 d 13 h) · ranking issue (15 Aug, 4 d 11 h) · August core (15 Aug, 19 d 4 h) · June spam (20 Jun, 7 d 1 h) · March spam (5 Mar, 14 d 21 h) · March core (5 Mar, 45 d) |
| 2023 | November reviews (8 Nov, 29 d) · November core (2 Nov, 25 d 21 h) · October core (5 Oct, 13 d 23 h) · ranking issue (5 Oct, 26 d) · October spam (4 Oct, 15 d 12 h) · September helpful content (14 Sep, 13 d 11 h) · August core (22 Aug, 16 d 3 h) · April reviews (12 Apr, 13 d 2 h) · March core (15 Mar, 13 d 7 h) · February product reviews (21 Feb, 14 d) |
| 2022 | December link spam (14 Dec, 29 d) · December helpful content (5 Dec, 38 d) · October spam (19 Oct, 2 d) · September product reviews (20 Sep, 6 d) · September core (12 Sep, 14 d) · August helpful content (25 Aug, 15 d) · July product reviews (27 Jul, 6 d) · May core (25 May, 15 d) · March product reviews (23 Mar, 14 d) · Page experience for desktop (22 Feb, 9 d) |

- Spam updates per year: 2022: 2 (one link spam) · 2023: 1 · 2024: 3 · 2025: 1 · **2026: 5**.
- Core updates usually take about 2 weeks (up to 45 days). Spam updates in 2026 took from under a day to 15 days.
- Before diagnosing a drop: check the dashboard, wait for the rollout to finish plus at least a week, then compare.

## What the announcements said (each update's dashboard page, read 12 Dec 2026)
- **Spam updates**: from Dec 2024 on, each "applies globally and to all languages". The **October 2023 spam update**
  "improves our coverage in many languages, including Turkish, Vietnamese, Indonesian, Hindi, Chinese". October and
  December 2022: "global and affects all languages". The December 2022 one was a **link spam** update.
- **Core updates**: usually "may take up to 2 weeks"; March and August 2024 "up to a month"; June and December 2025
  "up to 3 weeks". December 2026 was **pre-announced** (24 Nov) and "focuses on multiple improvements to how our systems
  understand and rank relevant content (including for longer and more complex questions), as well as improving
  personalized results for people who have personalization turned on".
- **Helpful content updates** (Aug 2022, Dec 2022, Sep 2023) "improve our classifier"; the system later became part of
  core ranking (2024).
- **Reviews updates**: April 2023 extended the system to reviews of "products, services, and things". After November
  2023: "as the reviews system is now being improved at a regular and ongoing pace, we will no longer be posting about
  future updates on the status dashboard". A reviews-related drop can happen with no dashboard entry.
- **Discover**: the February 2026 Discover core update started with English-language users in the US. In October 2023 a
  bug applied the core update wrongly to Discover; it was fixed on 31 Oct 2023 and "some sites may see an increase in
  Discover-related traffic".
- **Bugs, not updates**: "Ranking is experiencing an ongoing issue" (5–31 Oct 2023, the Discover bug above; 15–20 Aug 2024, "unrelated to the
  ongoing core update rollout") and a serving issue on 25 Feb 2026. A drop on those days can be Google's bug.

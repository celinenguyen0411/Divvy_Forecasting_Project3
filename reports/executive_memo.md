# How many rides should Chicago prepare for this week?

**To the Divvy operations manager · December 1, 2026**  
**From Mai Hong Nguyen and Jeremy David Mueller**

### Where to put the extra attention

Friday, December 4 is our busiest forecast day, at about 12,750 rides across Chicago. Sunday looks quieter, at about 8,200. We would have a rebalancing crew available Friday morning and check early pickups and returns before moving bikes. A citywide forecast can tell us when pressure is likely to build. Dock availability and neighborhood-level demand tell us where a truck should go.

| Chicago date | Expected rides | Weather in the December 1 snapshot |
|---|---:|---|
| Wed, Dec 2 | 12,045 | Partly sunny |
| Thu, Dec 3 | 12,352 | Cloudy |
| Fri, Dec 4 | 12,754 | Rain tapering off |
| Sat, Dec 5 | 11,585 | Cloudy |
| Sun, Dec 6 | 8,211 | Rain much of the day |
| Mon, Dec 7 | 9,358 | Cloudy and breezy |
| Tue, Dec 8 | 9,364 | Mostly sunny |

### How much room to leave in the plan

Friday and Thursday are only about 400 rides apart. That difference is small compared with our historical forecasting error, so we would staff those days similarly. The outlook model uses forecast highs and lows, the day of the week and the time of year. Rain appears in the table because a dispatcher will care about it. Its effect is not explicitly modeled, which makes Sunday worth checking again as the weekend approaches.

We tested the same model design on 92 days in October–December 2025 after training on earlier dates. With the temperatures that actually occurred, its predictions missed by about 2,246 rides per day on average and ran about 626 rides low. A live weather forecast can also miss, so 2,246 is a planning reference, not a guaranteed margin. We refit the outlook model on the available history through October 2026. The trip file ends there, which rules out using last week's actual pickups for this December outlook.

### What past rides tell us

In the required 2025 data, August averaged roughly 25,500 rides a day and January about 4,500. We saw one summer and one winter that year, so the exact gap could change. Across the longer dataset, cold and snowy days averaged roughly 4,770 rides, while the other two weather groups averaged about 16,500–16,800. That gives us a reason to scale back citywide expectations when snow arrives, while still checking stations where bikes tend to run out.

When recent ride counts are available, last week's count for the same weekday is a useful second opinion. It missed by 3,436 rides per day on the 2025 holdout, slightly less than the Ridge model's 3,511. Ridge had fewer large errors by the RMSE measure. Both tended to predict too many rides during that period. For this week, our practical choice is to keep capacity flexible and update dispatch decisions with actual station activity each morning.

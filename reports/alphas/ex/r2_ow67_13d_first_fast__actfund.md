# r2_ow67_13d_first_fast__actfund

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; ACTFLAG and funds only (c and d).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.05 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.01 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -3378% / 53% / 3434% |
| rank IC (1 session ahead), mean | 0.0112 |
| IC information ratio, annualised | 1.52 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.25 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -1.71 |
| annual return, net of 5 bps | -1.83% |
| daily turnover | 12.4% |
| cost-model cost a year | 12.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 45% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | -0.07 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.04 | -0.10 |
| residual Sharpe after momentum and reversal | 0.05 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.06 |
| rank IC x 100 | 1.12 | 0.17 |
| IC t-stat | 2.89 | 0.73 |
| P&L t-stat, gross, unsmoothed | -0.13 | -0.29 |
| Sharpe, gross, best-net half-life | -0.01 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | -0.23 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.01 | **0.05** | -0.16 | -0.06 | 0.01 |
| unsmoothed (h0) | -0.04 | 0.04 | -0.09 | -0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.02 | -0.06 | 0.03 | -0.03 | -0.01 | -0.08 | 0.05 | -0.05 | 0.02 | 0.03 | 0.05 | 0.03 | 0.08 | -0.02 | 0.02 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | -0.04 | -3.15% | 2.73% | 21.7% |
| 2 | -0.58 | -0.30 | -4.80% | 2.16% | 17.1% |
| 5 | -0.25 | -0.01 | -1.83% | 1.56% | 12.4% |
| 10 | -0.40 | -0.20 | -2.56% | 1.03% | 8.2% |
| 20 | -0.54 | -0.37 | -2.89% | 0.65% | 5.2% |
| 40 | -0.62 | -0.44 | -2.68% | 0.50% | 4.0% |
| 60 | -0.65 | -0.48 | -2.64% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.12 | 0.69 | 0.48 | 0.64 | 0.31 | 0.29 | 0.32 | 0.30 | 0.34 | 0.46 | 0.52 | 0.11 | 0.12 | 0.45 | 0.65 | 0.55 | 0.78 | 0.33 | 0.23 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.86 | 0.15 | -0.20 | -1.39 | -1.88 | 0.15 | -0.20 |
| 2013 | 0.77 | 0.32 | -0.03 | 0.70 | 0.20 | 0.32 | -0.03 |
| 2014 | 1.26 | -0.74 | -1.09 | -1.24 | -1.91 | -0.74 | -1.09 |
| 2015 | 1.36 | 0.56 | 0.33 | -0.01 | -0.44 | 0.56 | 0.33 |
| 2016 | -0.90 | 1.39 | 1.12 | 0.90 | 0.50 | 1.39 | 1.12 |
| 2017 | 0.38 | 0.77 | 0.50 | 0.48 | 0.10 | 0.77 | 0.50 |
| 2018 | 0.57 | -0.01 | -0.25 | 0.89 | 0.49 | -0.01 | -0.25 |
| 2019 | 0.78 | -0.64 | -0.82 | -0.19 | -0.57 | -0.64 | -0.82 |
| 2020 | 4.42 | -0.82 | -0.96 | -1.42 | -1.60 | -0.82 | -0.96 |
| 2021 | 4.23 | -0.27 | -0.55 | 1.20 | 0.81 | -0.27 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.01

- Top 1% of name-days: -3378% of the gross P&L (53% of the absolute contributions); top 10 names: 3434%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.11% against -0.06%).
- Against the market: long side 0.13% a year (Sharpe 0.02), short side -0.25% (Sharpe -0.08; positive = its names lagged the market); long share -115%. Raw: long 6.19%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -534% | 0.35% | 0.08 | 0.27 |
| mid | 922% | -0.60% | -0.09 | 0.29 |
| high | -288% | 0.19% | 0.05 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -0.676% | 1042.6% | 2103 |
| OLN@2004-01-02 | OLN | -0.623% | 961.0% | 2103 |
| EGRX@2014-02-12 | EGRX | 0.606% | -934.3% | 1395 |
| MTW@2004-01-02 | MTW | -0.557% | 860.0% | 1992 |
| TROX@2012-06-18 | TROX | -0.555% | 856.4% | 1412 |
| TERP@2014-07-18 | TERP | 0.495% | -763.0% | 1098 |
| RDC@2004-01-02 |  | -0.459% | 708.2% | 1583 |
| PLT@2004-01-02 | POLY | -0.440% | 678.7% | 2103 |
| CRON@2018-02-27 | CRON | -0.433% | 667.6% | 531 |
| FPTB@2004-01-02 | BANC | 0.417% | -643.5% | 1163 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.20175 | -29.8% | -6.0217% | 930.1% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -804.6% |  |
| 2020-05-01 | CAKE@2004-01-02 | CAKE | 0.37466 | -9.7% | -3.6307% | 560.8% |  |
| 2020-05-12 | CAKE@2004-01-02 | CAKE | 0.37857 | -9.4% | -3.5721% | 551.7% |  |
| 2020-05-08 | CAKE@2004-01-02 | CAKE | 0.37494 | 8.9% | 3.3490% | -517.3% |  |
| 2014-04-21 | CBEY@2005-11-02 | CBEY | 0.08249 | 38.6% | 3.1808% | -491.3% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.11050 | 28.5% | 3.1468% | -486.1% |  |
| 2020-04-30 | CAKE@2004-01-02 | CAKE | 0.36771 | -8.5% | -3.1246% | 482.6% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.12323 | -24.6% | -3.0305% | 468.1% |  |
| 2015-11-11 | EROS@2013-11-13 | EROS | 0.09525 | -31.4% | -2.9930% | 462.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 53% of the gross P&L (55% of the absolute contributions); top 10 names: 300%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.16% against -0.31%).
- Against the market: long side -1.03% a year (Sharpe -0.13), short side 0.69% (Sharpe 0.22; positive = its names lagged the market); long share 302%. Raw: long 0.26%, short -0.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -587% | 1.79% | 0.39 | 0.14 |
| mid | 1037% | -3.17% | -0.56 | 0.16 |
| high | -350% | 1.07% | 0.29 | 0.15 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.117% | 365.5% | 1133 |
| MW@2004-01-02 | TLRD | 0.813% | -265.8% | 913 |
| CUTR@2004-03-31 | CUTR | 0.590% | -192.9% | 421 |
| LXU@2004-01-02 | LXU | 0.564% | -184.6% | 754 |
| BLI@2004-01-02 | BIG | -0.498% | 162.7% | 1133 |
| RDC@2004-01-02 |  | -0.485% | 158.8% | 859 |
| BWLD@2004-01-02 |  | 0.460% | -150.6% | 733 |
| MTW@2004-01-02 | MTW | -0.430% | 140.8% | 1085 |
| HZNP@2011-07-28 | HZNP | -0.415% | 135.8% | 919 |
| OLN@2004-01-02 | OLN | -0.398% | 130.3% | 1133 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-02-20 | PDX@2004-01-02 | MD | 0.35214 | -21.2% | -7.4561% | 244.2% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -170.6% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 161.8% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | -129.4% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 126.1% |  |
| 2017-02-07 | FMI@2013-09-25 | FMI | 0.30903 | 12.3% | 3.8035% | -124.6% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -122.1% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -121.8% |  |
| 2019-09-09 | MW@2004-01-02 | TLRD | 0.30591 | 12.1% | 3.7131% | -121.6% |  |
| 2020-05-01 | CAKE@2004-01-02 | CAKE | 0.37473 | -9.7% | -3.6313% | 118.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.23 | 0.83 | 1.27 |

## Trials

Trials in this window, every evaluation counted: **53,258**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

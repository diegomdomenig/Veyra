# r2_an1_rc_quiet_signed__large

As main, ranks 1-1,000 only.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 12% / 14% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 3.5% |
| cost-model cost a year | 0.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.63 |
| residual Sharpe after momentum and reversal | 0.47 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.63 |
| rank IC x 100 | 0.06 | 0.05 |
| IC t-stat | 1.59 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.85 | 2.08 |
| Sharpe, gross, best-net half-life | 0.16 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.47** | 0.05 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.47 | 0.05 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.03 | -0.01 | 0.04 | 0.02 | -0.04 | 0.21 | -0.12 | 0.05 | -0.03 | -0.13 | -0.03 | -0.03 | 0.03 | 0.07 | 0.09 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.56 | -2.01% | 3.40% | 27.0% |
| 2 | -0.45 | 0.39 | -1.23% | 2.06% | 16.4% |
| 5 | -0.37 | 0.33 | -0.92% | 1.48% | 11.8% |
| 10 | -0.33 | 0.30 | -0.69% | 1.07% | 8.5% |
| 20 | -0.32 | 0.23 | -0.57% | 0.74% | 5.8% |
| 40 | -0.32 | 0.17 | -0.51% | 0.52% | 4.1% |
| 60 | -0.30 | 0.16 | -0.45% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | 0.03 | 0.02 | 0.02 | -0.01 | -0.00 | 0.00 | 0.03 | -0.01 | 0.01 | -0.02 | 0.02 | 0.01 | 0.03 | 0.03 | 0.05 | 0.03 | 0.03 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 1.38 | 0.06 | 1.38 | 0.06 | 0.13 | -0.39 |
| 2013 | 0.30 | 0.76 | -0.67 | 0.76 | -0.67 | 1.34 | 0.78 |
| 2014 | 0.20 | 1.18 | -0.16 | 1.18 | -0.16 | 0.28 | -0.24 |
| 2015 | 0.06 | 0.66 | -0.64 | 0.66 | -0.64 | 0.62 | 0.15 |
| 2016 | -0.05 | 0.24 | -0.98 | 0.24 | -0.98 | -1.63 | -2.04 |
| 2017 | -0.01 | 0.17 | -1.35 | 0.17 | -1.35 | 0.99 | 0.47 |
| 2018 | 0.18 | 0.17 | -1.26 | 0.17 | -1.26 | -0.26 | -0.72 |
| 2019 | -0.08 | -0.29 | -1.54 | -0.29 | -1.54 | 0.58 | 0.05 |
| 2020 | 0.02 | 0.19 | -0.74 | 0.19 | -0.74 | -1.83 | -2.21 |
| 2021 | 0.27 | 1.26 | 0.12 | 1.26 | 0.12 | 2.58 | 2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 1% of the gross P&L (12% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.66% against 1.64%).
- Against the market: long side 0.15% a year (Sharpe 0.05), short side 1.50% (Sharpe 0.48; positive = its names lagged the market); long share 9%. Raw: long 8.04%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.24% | 0.31 | 0.03 |
| mid | 62% | 1.01% | 0.55 | 0.24 |
| high | 24% | 0.39% | 0.15 | 0.73 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.196% | -11.9% | 658 |
| EOG@2004-01-02 | EOG | 0.174% | 10.6% | 892 |
| NOI@2004-01-02 | NOV | 0.167% | 10.2% | 780 |
| LYB@2010-10-14 | LYB | -0.129% | -7.9% | 713 |
| CREE@2004-01-02 | WOLF | -0.129% | -7.8% | 610 |
| TRGP@2010-12-07 | TRGP | 0.126% | 7.6% | 813 |
| DB@2004-01-02 | DB | 0.113% | 6.9% | 621 |
| PCG@2004-01-02 | PCG | 0.112% | 6.8% | 390 |
| IST@2004-01-02 | MT | -0.109% | -6.7% | 644 |
| NAV@2004-01-02 | NAV | 0.107% | 6.5% | 136 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | APA@2004-01-02 | APA | 0.02427 | -53.9% | -1.3074% | -8.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.02450 | 46.6% | 1.1424% | 7.0% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02093 | 35.4% | -0.7412% | -4.5% |  |
| 2020-03-18 | KMI@2011-02-11 | KMI | 0.03403 | -21.0% | -0.7162% | -4.4% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.01831 | 35.3% | -0.6461% | -3.9% |  |
| 2020-03-09 | WLK@2004-08-11 | WLK | 0.02497 | -23.8% | -0.5943% | -3.6% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.01061 | 48.1% | 0.5106% | 3.1% |  |
| 2012-11-15 | VELT@2011-01-28 | VELT | -0.01488 | -34.2% | 0.5086% | 3.1% |  |
| 2020-09-01 | PENN@2004-01-02 | PENN | -0.03642 | 13.4% | -0.4867% | -3.0% |  |
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.02667 | 17.6% | -0.4702% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.12 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **88,223**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

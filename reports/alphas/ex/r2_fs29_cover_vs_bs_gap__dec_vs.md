# r2_fs29_cover_vs_bs_gap__dec_vs

Decrease leg sized by inverse volatility.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.40 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.58 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.43 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 370% / 20% / 117% |
| rank IC (1 session ahead), mean | -0.0043 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.82 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0069 / 1.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.19 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / -0.63% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.42 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.40 | 0.37 |
| residual Sharpe after momentum and reversal | 0.58 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.45 |
| rank IC x 100 | -0.43 | -0.20 |
| IC t-stat | -2.82 | -1.43 |
| P&L t-stat, gross, unsmoothed | 1.19 | 1.09 |
| Sharpe, gross, best-net half-life | 0.33 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.24 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.46 | **0.58** | -0.12 | 0.02 | 0.10 |
| unsmoothed (h0) | 0.40 | 0.46 | -0.10 | 0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.05 | -0.21 | 0.06 | -0.06 | 0.05 | -0.31 | -0.04 | -0.29 | 0.05 | 0.20 | 0.25 | 0.33 | 0.25 | -0.21 | 0.24 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | 0.40 | -1.43% | 2.11% | 16.8% |
| 2 | -0.68 | 0.25 | -1.51% | 1.82% | 14.4% |
| 5 | -0.42 | 0.44 | -0.87% | 1.53% | 12.1% |
| 10 | -0.22 | 0.46 | -0.40% | 0.99% | 7.9% |
| 20 | -0.09 | 0.33 | -0.15% | 0.47% | 3.8% |
| 40 | -0.20 | 0.20 | -0.34% | 0.42% | 3.3% |
| 60 | -0.28 | 0.13 | -0.44% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.43 | -0.39 | -0.45 | -0.47 | -0.52 | -0.51 | -0.43 | -0.39 | -0.41 | -0.40 | -0.49 | -0.50 | -0.46 | -0.54 | -0.61 | -0.61 | -0.61 | -0.64 | -0.65 | -0.68 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.92 | -0.25 | -0.98 | 0.38 | -0.63 | 0.32 | -0.18 |
| 2013 | -0.45 | 0.83 | -0.09 | 0.28 | -1.01 | 0.58 | -0.00 |
| 2014 | -0.40 | -0.48 | -1.47 | -0.05 | -1.51 | -0.42 | -1.03 |
| 2015 | -0.34 | 0.49 | -0.25 | 1.69 | 0.66 | 0.12 | -0.32 |
| 2016 | 0.18 | 1.50 | 0.81 | 0.97 | -0.28 | 2.40 | 1.99 |
| 2017 | -0.34 | 1.05 | 0.15 | -0.20 | -1.43 | 0.31 | -0.18 |
| 2018 | -0.35 | -0.67 | -1.43 | -0.52 | -1.53 | -0.39 | -0.84 |
| 2019 | -0.82 | 0.50 | -0.15 | -0.38 | -1.53 | 0.34 | -0.04 |
| 2020 | 0.21 | 0.03 | -0.46 | 0.11 | -0.68 | -0.85 | -1.18 |
| 2021 | -1.00 | 1.59 | 1.00 | 1.51 | 0.70 | 1.16 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.46

- Top 1% of name-days: 370% of the gross P&L (20% of the absolute contributions); top 10 names: 117%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.78% against 0.84%).
- Against the market: long side 1.38% a year (Sharpe 0.60), short side -0.56% (Sharpe -0.33; positive = its names lagged the market); long share 169%. Raw: long 9.26%, short -8.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.23% | -0.19 | 0.29 |
| mid | 54% | 0.46% | 0.38 | 0.33 |
| high | 73% | 0.61% | 0.49 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOW@2004-01-02 | LOW | 0.128% | 15.3% | 2306 |
| PANL@2004-01-02 | OLED | 0.112% | 13.4% | 1921 |
| JBL@2004-01-02 | JBL | 0.107% | 12.7% | 2235 |
| DVA@2004-01-02 | DVA | 0.103% | 12.3% | 2345 |
| HPQ@2004-01-02 | HPQ | 0.099% | 11.9% | 1267 |
| SGMS@2004-01-02 | SGMS | 0.096% | 11.4% | 1448 |
| ORLY@2004-01-02 | ORLY | 0.088% | 10.5% | 2349 |
| KFY@2004-01-02 | KFY | 0.085% | 10.1% | 2349 |
| HMST@2012-02-10 | HMST | 0.080% | 9.6% | 1142 |
| AGO@2004-04-23 | AGO | 0.079% | 9.4% | 2357 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.01587 | 39.3% | 0.6241% | 7.5% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.02631 | 16.4% | 0.4317% | 5.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.02957 | 12.4% | 0.3667% | 4.4% |  |
| 2019-11-08 | UBNT@2011-10-14 | UI | 0.00910 | 36.0% | 0.3272% | 3.9% |  |
| 2020-09-15 | EXLS@2006-10-20 | EXLS | 0.03746 | 8.6% | 0.3215% | 3.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00336 | 91.1% | 0.3065% | 3.7% |  |
| 2012-10-31 | WUw@2006-09-20 | WU | 0.00988 | -29.0% | -0.2867% | -3.4% |  |
| 2020-08-06 | GMED@2012-08-03 | GMED | 0.02013 | 14.1% | 0.2846% | 3.4% |  |
| 2020-07-29 | AGYS@2004-01-02 | AGYS | 0.01375 | 20.4% | 0.2808% | 3.4% |  |
| 2012-02-10 | NUAN@2004-01-02 | NUAN | 0.02027 | -13.0% | -0.2632% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.40

- Top 1% of name-days: 376% of the gross P&L (23% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.96% against 0.93%).
- Against the market: long side 1.31% a year (Sharpe 0.48), short side -0.40% (Sharpe -0.20; positive = its names lagged the market); long share 144%. Raw: long 9.14%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.25% | -0.16 | 0.28 |
| mid | 9% | 0.09% | 0.05 | 0.32 |
| high | 118% | 1.10% | 0.71 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LAKE@2004-01-02 | LAKE | 0.248% | 26.6% | 258 |
| HPQ@2004-01-02 | HPQ | 0.247% | 26.5% | 886 |
| LOW@2004-01-02 | LOW | 0.173% | 18.6% | 1626 |
| SGMS@2004-01-02 | SGMS | 0.173% | 18.6% | 1043 |
| KFY@2004-01-02 | KFY | 0.159% | 17.0% | 1668 |
| TTC@2004-01-02 | TTC | -0.151% | -16.3% | 1673 |
| BBY@2004-01-02 | BBY | 0.137% | 14.7% | 1613 |
| LRCX@2004-01-02 | LRCX | 0.132% | 14.2% | 1678 |
| KMX@2004-01-02 | KMX | 0.132% | 14.2% | 1580 |
| SMG@2004-01-02 | SMG | -0.127% | -13.7% | 1614 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-26 | JBL@2004-01-02 | JBL | 0.20274 | -4.5% | -0.9133% | -9.8% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.05902 | -14.2% | -0.8377% | -9.0% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02868 | 24.9% | 0.7150% | 7.7% |  |
| 2020-09-14 | SGMS@2004-01-02 | SGMS | 0.01804 | 39.3% | 0.7096% | 7.6% |  |
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.04031 | 16.4% | 0.6615% | 7.1% |  |
| 2020-07-29 | SGMS@2004-01-02 | SGMS | 0.08544 | 7.5% | 0.6393% | 6.9% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.04578 | 12.4% | 0.5676% | 6.1% |  |
| 2020-10-28 | JBL@2004-01-02 | JBL | 0.10017 | -5.4% | -0.5425% | -5.8% |  |
| 2021-02-08 | LAKE@2004-01-02 | LAKE | 0.03893 | 13.4% | 0.5205% | 5.6% |  |
| 2018-02-01 | GES@2004-01-02 | GES | 0.02738 | -17.7% | -0.4859% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.44 | -0.22 | -0.43 |

## Trials

Trials in this window, every evaluation counted: **12,098**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

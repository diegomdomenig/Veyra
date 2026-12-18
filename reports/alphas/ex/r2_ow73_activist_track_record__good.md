# r2_ow73_activist_track_record__good

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; good records only (tr > 0.5): the long side.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.33** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.35 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.34 / -0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -126% / 53% / -21% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0230 / 0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -3.14% |
| daily turnover | 5.7% |
| cost-model cost a year | 3.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.81% / -0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.33 | -0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.33 | -0.29 |
| residual Sharpe after momentum and reversal | -0.35 | -0.38 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.30 |
| rank IC x 100 | 0.10 | -0.24 |
| IC t-stat | 0.49 | -1.37 |
| P&L t-stat, gross, unsmoothed | -1.10 | -0.97 |
| Sharpe, gross, best-net half-life | -0.33 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.39 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.33 | **-0.35** | -0.12 | 0.10 | 0.01 |
| unsmoothed (h0) | -0.33 | -0.35 | -0.12 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.00 | -0.10 | 0.04 | 0.02 | 0.06 | -0.10 | -0.07 | -0.05 | 0.06 | 0.01 | 0.09 | 0.07 | 0.10 | -0.08 | 0.04 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | -0.33 | -3.14% | 0.72% | 5.7% |
| 2 | -0.54 | -0.41 | -3.48% | 0.59% | 4.7% |
| 5 | -0.56 | -0.44 | -3.59% | 0.53% | 4.2% |
| 10 | -0.61 | -0.49 | -3.74% | 0.48% | 3.8% |
| 20 | -0.68 | -0.56 | -3.94% | 0.45% | 3.5% |
| 40 | -0.75 | -0.62 | -3.89% | 0.41% | 3.3% |
| 60 | -0.75 | -0.62 | -3.63% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.09 | 0.07 | 0.05 | 0.02 | 0.03 | 0.03 | 0.08 | 0.11 | 0.10 | 0.07 | 0.09 | 0.03 | 0.02 | -0.02 | -0.09 | -0.07 | -0.05 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.77 | 0.59 | 0.77 | 0.59 | 0.77 | 0.59 |
| 2013 | 0.06 | -1.54 | -1.71 | -1.54 | -1.71 | -1.54 | -1.71 |
| 2014 | 0.15 | 0.32 | 0.11 | 0.32 | 0.11 | 0.32 | 0.11 |
| 2015 | -0.76 | -0.15 | -0.38 | -0.15 | -0.38 | -0.15 | -0.38 |
| 2016 | 0.10 | -0.49 | -0.62 | -0.49 | -0.62 | -0.49 | -0.62 |
| 2017 | -0.13 | 1.04 | 0.88 | 1.04 | 0.88 | 1.04 | 0.88 |
| 2018 | -0.70 | -0.31 | -0.50 | -0.31 | -0.50 | -0.31 | -0.50 |
| 2019 | 1.44 | -0.53 | -0.68 | -0.53 | -0.68 | -0.53 | -0.68 |
| 2020 | -1.32 | -1.21 | -1.33 | -1.21 | -1.33 | -1.21 | -1.33 |
| 2021 | 2.15 | -0.43 | -0.55 | -0.43 | -0.55 | -0.43 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.33

- Top 1% of name-days: -126% of the gross P&L (53% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -2.13% against -2.17%).
- Against the market: long side -1.81% a year (Sharpe -0.26), short side -0.32% (Sharpe -0.14; positive = its names lagged the market); long share 85%. Raw: long 6.01%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | -0.62% | -0.15 | 0.29 |
| mid | 4% | -0.08% | -0.01 | 0.37 |
| high | 68% | -1.47% | -0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LNG@2004-01-02 | LNG | -0.659% | 30.4% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.602% | 27.8% | 1824 |
| EVH@2015-06-05 | EVH | 0.507% | -23.4% | 1300 |
| AOL@2009-12-10 |  | 0.464% | -21.4% | 879 |
| ACHC@2011-11-01 | ACHC | -0.461% | 21.3% | 2266 |
| BETR@2015-08-05 |  | 0.425% | -19.6% | 356 |
| CRZO@2004-01-02 |  | -0.414% | 19.1% | 2013 |
| VVI@2004-01-02 | VVI | 0.405% | -18.7% | 2517 |
| GDOT@2010-07-22 | GDOT | 0.401% | -18.5% | 2517 |
| SWIR@2004-01-02 | SWIR | 0.397% | -18.3% | 1887 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-12 | LPLA@2010-11-18 | LPLA | 0.11505 | -34.7% | -3.9898% | 18.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.05314 | 71.6% | 3.8036% | -17.6% |  |
| 2021-11-17 | ABG@2004-01-02 | ABG | 0.40333 | -9.4% | -3.7927% | 17.5% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | 0.06924 | 43.3% | 2.9998% | -13.9% |  |
| 2013-02-04 | VVI@2004-01-02 | VVI | 0.24472 | -10.3% | -2.5185% | 11.6% |  |
| 2016-02-16 | LPLA@2010-11-18 | LPLA | 0.11576 | 19.5% | 2.2591% | -10.4% |  |
| 2013-02-05 | VVI@2004-01-02 | VVI | 0.24356 | 9.2% | 2.2449% | -10.4% |  |
| 2019-09-16 | CRZO@2004-01-02 | CRZO | 0.11207 | 19.5% | 2.1889% | -10.1% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.08684 | 24.4% | 2.1156% | -9.8% |  |
| 2021-10-27 | ALKS@2004-01-02 | ALKS | 0.22534 | -9.1% | -2.0453% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.14 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **64,626**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

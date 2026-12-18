# r2_xs23_ea_surprise_x_cgo__surp

Control: SURP alone; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -125% / 16% / -13% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 1.65 |
| IC t-stat (Newey-West, 10 lags) | 4.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.46% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.35 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.55 |
| rank IC x 100 | 0.33 | 0.42 |
| IC t-stat | 4.49 | 4.87 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.07 |
| Sharpe, gross, best-net half-life | 0.48 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.35** | 0.31 | -0.02 | 0.43 |
| unsmoothed (h0) | 0.02 | -0.16 | 0.22 | -0.02 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.04 | 0.05 | -0.05 | 0.01 | 0.59 | 0.02 | 0.31 | 0.14 | -0.33 | -0.29 | -0.17 | -0.18 | 0.32 | 0.44 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.90 | 0.02 | -1.70% | 1.51% | 12.0% |
| 2 | -0.59 | 0.07 | -1.10% | 0.99% | 7.9% |
| 5 | -0.35 | 0.16 | -0.66% | 0.72% | 5.7% |
| 10 | -0.19 | 0.22 | -0.37% | 0.55% | 4.4% |
| 20 | -0.03 | 0.30 | -0.07% | 0.45% | 3.6% |
| 40 | 0.13 | 0.42 | 0.28% | 0.38% | 3.0% |
| 60 | 0.21 | 0.48 | 0.46% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.34 | 0.34 | 0.33 | 0.34 | 0.35 | 0.35 | 0.33 | 0.33 | 0.33 | 0.32 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -0.70 | -0.92 | -1.18 | -1.68 | -0.70 | -0.92 |
| 2013 | 0.32 | 0.63 | 0.15 | 1.09 | -0.26 | 0.63 | 0.15 |
| 2014 | 0.25 | 1.68 | 1.26 | 0.69 | -0.73 | 1.68 | 1.26 |
| 2015 | 0.72 | 2.21 | 1.94 | 2.08 | 1.07 | 2.21 | 1.94 |
| 2016 | 0.19 | -2.60 | -2.87 | -2.59 | -3.65 | -2.60 | -2.87 |
| 2017 | 0.49 | 1.95 | 1.65 | 0.64 | -0.51 | 1.95 | 1.65 |
| 2018 | 0.39 | 1.81 | 1.52 | 0.46 | -0.65 | 1.81 | 1.52 |
| 2019 | -0.18 | -1.00 | -1.30 | -1.63 | -2.61 | -1.00 | -1.30 |
| 2020 | 0.40 | 0.27 | 0.06 | 0.03 | -0.68 | 0.27 | 0.06 |
| 2021 | 0.81 | 1.64 | 1.39 | 1.22 | 0.37 | 1.64 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -125% of the gross P&L (16% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.20% against 1.05%).
- Against the market: long side 0.89% a year (Sharpe 0.70), short side 0.14% (Sharpe 0.10; positive = its names lagged the market); long share 86%. Raw: long 8.58%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.28% | 0.26 | 0.32 |
| mid | 59% | 0.62% | 0.57 | 0.32 |
| high | 14% | 0.15% | 0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.077% | -7.3% | 2126 |
| STMP@2004-01-02 |  | 0.072% | 6.9% | 2331 |
| STRP@2013-08-01 |  | -0.062% | -5.9% | 565 |
| IMMU@2004-01-02 |  | -0.059% | -5.6% | 926 |
| BLNK@2018-02-14 | BLNK | -0.057% | -5.4% | 336 |
| TSRO@2012-06-28 |  | -0.055% | -5.2% | 1407 |
| CYBX@2004-01-02 | LIVN | 0.051% | 4.8% | 2408 |
| BTE@2006-03-27 | BTE | 0.050% | 4.7% | 431 |
| SGMS@2004-01-02 | SGMS | -0.048% | -4.6% | 2365 |
| SHOP@2015-05-21 | SHOP | 0.046% | 4.4% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03323 | -15.2% | 0.5044% | 4.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03929 | 11.0% | -0.4320% | -4.1% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00483 | 85.8% | 0.4145% | 4.0% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.04690 | 7.6% | -0.3573% | -3.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04584 | 7.3% | -0.3359% | -3.2% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.05669 | 5.6% | 0.3160% | 3.0% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.04634 | -6.8% | 0.3151% | 3.0% |  |
| 2012-06-11 | JOYG@2004-01-02 | JOY | 0.06060 | -4.9% | -0.2982% | -2.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00169 | 171.6% | -0.2898% | -2.8% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | 0.05328 | -5.4% | -0.2876% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.02

- Top 1% of name-days: -4100% of the gross P&L (17% of the absolute contributions); top 10 names: -521%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.23% against 0.05%).
- Against the market: long side 0.41% a year (Sharpe 0.30), short side -0.39% (Sharpe -0.24; positive = its names lagged the market); long share 1622%. Raw: long 8.11%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -805% | -0.36% | -0.36 | 0.32 |
| mid | 589% | 0.27% | 0.25 | 0.32 |
| high | 316% | 0.14% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.089% | -196.7% | 1628 |
| TSRO@2012-06-28 | TSRO | -0.055% | -121.6% | 1093 |
| CLVS@2011-11-16 | CLVS | 0.053% | 116.4% | 1523 |
| IMMU@2004-01-02 | IMMU | -0.051% | -113.7% | 636 |
| AVII@2004-01-02 | SRPT | -0.048% | -105.8% | 1762 |
| TITN@2007-12-06 | TITN | 0.048% | 105.5% | 740 |
| XRTX@2004-06-24 | XRTX | -0.047% | -104.9% | 350 |
| OCZ@2010-04-23 | OCZ | -0.047% | -103.3% | 50 |
| UNFI@2004-01-02 | UNFI | 0.047% | 103.1% | 1904 |
| BE@2018-07-25 | BE | -0.045% | -99.8% | 424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00321 | 134.8% | -0.4330% | -95.8% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05879 | 7.3% | -0.4308% | -95.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.04896 | 7.6% | -0.3729% | -82.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00250 | 146.0% | 0.3652% | 80.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02331 | -15.2% | 0.3538% | 78.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00293 | 120.1% | -0.3514% | -77.8% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.04806 | 7.3% | 0.3514% | 77.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02912 | 11.0% | -0.3202% | -70.8% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.03985 | 7.9% | -0.3162% | -70.0% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.04927 | -6.4% | -0.3146% | -69.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.50 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **56,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

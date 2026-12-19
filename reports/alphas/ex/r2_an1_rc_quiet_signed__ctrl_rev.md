# r2_an1_rc_quiet_signed__ctrl_rev

Control: on the quiet event name-days, x = -sign(z1530[k]) (a 15:30 reversal of the event-day move, no analyst direction), DECAY 10.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.01 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.05 / -0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2720% / 30% / -66% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0022 / -1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.64 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.06 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | -0.09 | -0.02 |
| residual Sharpe after momentum and reversal | -0.01 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.06 |
| rank IC x 100 | -0.03 | -0.04 |
| IC t-stat | -0.70 | -0.80 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.05 |
| Sharpe, gross, best-net half-life | -0.07 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.65 |
| best-net half-life | 40 | 20 |
| style R² | 0.07 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.02 | **-0.01** | -0.08 | 0.07 | 0.05 |
| unsmoothed (h0) | -0.09 | -0.25 | -0.09 | 0.29 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | 0.04 | -0.03 | -0.04 | 0.05 | -0.23 | 0.05 | -0.09 | -0.05 | 0.11 | 0.09 | 0.03 | 0.08 | -0.07 | 0.07 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | -0.09 | -6.78% | 6.09% | 48.3% |
| 2 | -1.03 | -0.04 | -3.68% | 3.29% | 26.1% |
| 5 | -0.85 | 0.01 | -2.32% | 2.11% | 16.7% |
| 10 | -0.74 | 0.02 | -1.59% | 1.39% | 11.0% |
| 20 | -0.63 | 0.01 | -1.12% | 0.89% | 7.1% |
| 40 | -0.62 | -0.07 | -0.96% | 0.61% | 4.8% |
| 60 | -0.66 | -0.15 | -0.98% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.09 | -0.09 | -0.07 | -0.09 | -0.10 | -0.06 | -0.09 | -0.09 | -0.07 | -0.05 | -0.04 | 0.01 | 0.01 | 0.01 | 0.03 | -0.01 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.41 | -2.26 | -2.00 | -3.84 | -0.79 | -1.43 |
| 2013 | -0.46 | -1.37 | -2.28 | -2.24 | -3.97 | -1.71 | -2.33 |
| 2014 | 0.08 | -2.58 | -3.45 | -1.46 | -3.15 | -2.21 | -2.77 |
| 2015 | -0.01 | 1.07 | 0.25 | 0.07 | -1.49 | -0.41 | -0.98 |
| 2016 | 0.15 | 0.23 | -0.56 | 1.50 | -0.05 | 1.52 | 1.00 |
| 2017 | 0.13 | -0.83 | -1.57 | -0.49 | -2.06 | -1.62 | -2.20 |
| 2018 | -0.13 | 1.04 | 0.18 | -0.16 | -1.66 | 1.48 | 0.89 |
| 2019 | -0.01 | -0.09 | -0.82 | 0.77 | -0.61 | 0.45 | -0.10 |
| 2020 | 0.20 | 1.74 | 1.15 | 0.82 | -0.02 | 1.75 | 1.28 |
| 2021 | 0.03 | 1.17 | 0.51 | 0.47 | -0.72 | -0.36 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.02

- Top 1% of name-days: 2720% of the gross P&L (30% of the absolute contributions); top 10 names: -66%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.10% against 0.05%).
- Against the market: long side 0.15% a year (Sharpe 0.07), short side -0.10% (Sharpe -0.05; positive = its names lagged the market); long share 334%. Raw: long 8.03%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -994% | -0.47% | -0.42 | 0.15 |
| mid | 984% | 0.47% | 0.31 | 0.33 |
| high | 110% | 0.05% | 0.03 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.093% | -195.7% | 1966 |
| XEC@2004-01-02 |  | -0.084% | -177.4% | 2387 |
| SWN@2004-01-02 | SWN | 0.082% | 172.3% | 1645 |
| BOLD@2016-07-20 |  | -0.082% | -172.3% | 266 |
| ROSE@2006-02-13 |  | -0.074% | -156.8% | 901 |
| CREE@2004-01-02 | WOLF | 0.074% | 155.6% | 2517 |
| RRC@2004-01-02 | RRC | 0.073% | 154.6% | 2303 |
| APLS@2017-11-09 | APLS | 0.072% | 151.8% | 624 |
| UAUA@2006-02-02 | UAL | 0.069% | 144.5% | 2511 |
| AEOS@2004-01-02 | AEO | -0.068% | -143.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00629 | 112.4% | -0.7073% | -149.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00601 | 106.0% | -0.6368% | -134.5% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | 0.01467 | -33.5% | -0.4919% | -103.9% |  |
| 2020-11-09 | PLAY@2014-10-10 | PLAY | -0.01313 | 33.3% | -0.4373% | -92.3% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00880 | 48.1% | 0.4236% | 89.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.00765 | -53.9% | 0.4121% | 87.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00525 | 74.1% | -0.3892% | -82.2% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | 0.01088 | 35.3% | 0.3839% | 81.1% |  |
| 2017-12-13 | FNSR@2004-01-02 | FNSR | 0.01538 | 22.8% | 0.3506% | 74.0% |  |
| 2021-11-30 | TGTX@2013-05-30 | TGTX | 0.00974 | -34.9% | -0.3403% | -71.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: -100%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.64% against -0.44%).
- Against the market: long side 0.23% a year (Sharpe 0.06), short side -0.66% (Sharpe -0.17; positive = its names lagged the market); long share -52%. Raw: long 8.11%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 149% | -0.65% | -0.26 | 0.14 |
| mid | -50% | 0.22% | 0.07 | 0.32 |
| high | 1% | -0.00% | -0.00 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | 0.216% | -49.6% | 517 |
| SLB@2004-01-02 | SLB | -0.199% | 45.8% | 304 |
| SWN@2004-01-02 | SWN | 0.187% | -42.9% | 348 |
| MGNX@2013-10-10 | MGNX | 0.182% | -41.7% | 40 |
| CF@2005-08-11 | CF | 0.172% | -39.5% | 499 |
| FSLR@2006-11-17 | FSLR | 0.166% | -38.1% | 350 |
| MTSC@2004-01-02 | MTSC | 0.165% | -38.0% | 10 |
| HZNP@2011-07-28 | HZNP | -0.155% | 35.7% | 90 |
| WXS@2005-02-16 | WEX | -0.149% | 34.3% | 200 |
| Z@2011-07-20 | Z | -0.147% | 33.7% | 238 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.03914 | -59.5% | 2.3298% | -53.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01471 | 130.4% | 1.9187% | -44.1% |  |
| 2020-03-10 | TNK@2007-12-13 | TNK | -0.03759 | 35.6% | -1.3400% | 30.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01175 | 112.4% | -1.3206% | 30.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | -0.02291 | -53.9% | 1.2342% | -28.4% |  |
| 2020-12-29 | ARCT@2017-11-16 | ARCT | 0.02206 | -54.2% | -1.1947% | 27.5% |  |
| 2021-08-05 | VNE@2018-07-02 | VNE | 0.03811 | 28.5% | 1.0854% | -25.0% |  |
| 2020-11-09 | PAMT@2012-03-22 | HEAR | -0.05683 | -18.3% | 1.0402% | -23.9% |  |
| 2018-08-08 | HZNP@2011-07-28 | HZNP | -0.09410 | 10.8% | -1.0156% | 23.4% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.02106 | 46.6% | -0.9821% | 22.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.05 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **87,523**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

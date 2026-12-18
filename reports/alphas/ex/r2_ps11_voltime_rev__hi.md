# r2_ps11_voltime_rev__hi

PS11 main only after heavy volume (av_5 > 0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.16 / -0.58 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.62 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 133% / 30% / -14% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -1.57 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0027 / -1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.17 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -2.48 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 17.5% |
| cost-model cost a year | 7.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.15% / 1.67% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.43 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.06 | -0.18 |
| residual Sharpe after momentum and reversal | 0.16 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.47 |
| rank IC x 100 | -0.09 | -0.09 |
| IC t-stat | -1.57 | -1.39 |
| P&L t-stat, gross, unsmoothed | -0.17 | -0.54 |
| Sharpe, gross, best-net half-life | 0.58 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.37 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.16** | -0.07 | 0.56 | 0.45 |
| unsmoothed (h0) | -0.06 | -0.58 | -0.02 | 0.76 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.02 | -0.06 | 0.04 | 0.18 | -0.21 | -0.52 | 0.00 | -0.23 | 0.09 | 0.18 | 0.12 | 0.11 | 0.01 | 0.37 | -1.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | -0.06 | -13.86% | 13.31% | 105.6% |
| 2 | -1.23 | 0.35 | -5.04% | 6.23% | 49.4% |
| 5 | -0.59 | 0.60 | -1.90% | 3.55% | 28.2% |
| 10 | -0.36 | 0.58 | -0.94% | 2.20% | 17.5% |
| 20 | -0.36 | 0.35 | -0.85% | 1.41% | 11.2% |
| 40 | -0.45 | 0.09 | -1.05% | 1.02% | 8.1% |
| 60 | -0.48 | -0.01 | -1.17% | 0.90% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.07 | -0.04 | -0.06 | -0.03 | 0.02 | -0.02 | -0.06 | -0.09 | -0.12 | 0.01 | 0.02 | 0.07 | 0.07 | 0.03 | 0.07 | 0.04 | 0.07 | 0.08 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 2.07 | 0.43 | 1.91 | -2.04 | 1.98 | 0.81 |
| 2013 | -0.18 | -1.06 | -3.02 | -1.66 | -5.99 | -0.92 | -2.35 |
| 2014 | -0.07 | -0.12 | -1.68 | -1.55 | -5.33 | -0.36 | -1.55 |
| 2015 | -0.13 | -0.56 | -1.99 | -0.60 | -3.88 | -0.54 | -1.61 |
| 2016 | -0.25 | -0.79 | -2.28 | -1.10 | -4.37 | -0.55 | -1.70 |
| 2017 | -0.24 | 0.71 | -0.90 | -1.75 | -4.73 | 1.25 | 0.06 |
| 2018 | 0.24 | 1.57 | -0.03 | 2.64 | -0.77 | 0.65 | -0.55 |
| 2019 | -0.10 | 0.66 | -0.65 | -0.13 | -3.01 | 0.80 | -0.29 |
| 2020 | 0.01 | 1.22 | 0.57 | 0.76 | -0.68 | 1.21 | 0.67 |
| 2021 | -0.12 | 1.29 | 0.35 | -0.17 | -2.19 | 1.28 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: 133% of the gross P&L (30% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.90% against 1.90%).
- Against the market: long side -0.12% a year (Sharpe -0.05), short side 2.02% (Sharpe 0.69; positive = its names lagged the market); long share -6%. Raw: long 7.75%, short -5.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.56% | 0.36 | 0.36 |
| mid | 22% | 0.42% | 0.23 | 0.36 |
| high | 48% | 0.92% | 0.60 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.137% | -7.2% | 2178 |
| RETA@2016-05-26 | RETA | -0.130% | -6.8% | 838 |
| SGMS@2004-01-02 | SGMS | -0.101% | -5.3% | 2517 |
| INHX@2004-06-04 |  | 0.099% | 5.2% | 38 |
| GPRO@2014-06-26 | GPRO | 0.086% | 4.5% | 1182 |
| ERI@2014-09-22 | CZR | -0.086% | -4.5% | 1177 |
| EROS@2013-11-13 | EROS | -0.086% | -4.5% | 946 |
| MOXC@2016-11-15 | MOXC | 0.084% | 4.4% | 85 |
| IMMU@2004-01-02 |  | 0.083% | 4.4% | 924 |
| SI@2019-11-07 | SI | -0.073% | -3.8% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00677 | 140.1% | 0.9479% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00578 | 121.7% | 0.7032% | 3.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00592 | 112.4% | -0.6655% | -3.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00567 | 99.8% | 0.5659% | 3.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00608 | -84.5% | 0.5139% | 2.7% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00526 | 96.0% | -0.5046% | -2.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00602 | -81.2% | 0.4884% | 2.6% | yes |
| 2019-10-03 | GPRO@2014-06-26 | GPRO | -0.02519 | -19.0% | 0.4788% | 2.5% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00664 | 71.6% | -0.4751% | -2.5% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00616 | -75.9% | 0.4678% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: -100% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.25% against -0.30%).
- Against the market: long side -1.20% a year (Sharpe -0.30), short side 0.93% (Sharpe 0.20; positive = its names lagged the market); long share 448%. Raw: long 6.67%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 232% | -0.69% | -0.24 | 0.37 |
| mid | 37% | -0.11% | -0.04 | 0.36 |
| high | -169% | 0.51% | 0.21 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.276% | 91.9% | 414 |
| ZGNX@2010-11-23 | ZGNX | -0.203% | 67.8% | 219 |
| IMMU@2004-01-02 |  | 0.192% | -63.9% | 204 |
| ITCI@2014-01-31 | ITCI | 0.146% | -48.7% | 246 |
| SRNE@2013-10-25 | SRNE | 0.131% | -43.6% | 115 |
| NVAX@2004-01-02 | NVAX | 0.130% | -43.3% | 252 |
| ERI@2014-09-22 | CZR | -0.129% | 43.2% | 146 |
| SSYS@2004-01-02 | SSYS | -0.126% | 42.0% | 427 |
| AVII@2004-01-02 | SRPT | 0.122% | -40.7% | 462 |
| LEAP@2005-06-29 |  | -0.121% | 40.4% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.01110 | 172.2% | -1.9124% | 63.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01770 | 99.8% | 1.7660% | -59.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00661 | 193.5% | 1.2789% | -42.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01073 | 112.4% | -1.2063% | 40.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.01353 | -84.5% | 1.1441% | -38.2% | yes |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.01464 | 71.6% | -1.0480% | 35.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00823 | 121.7% | 1.0008% | -33.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.01322 | 73.9% | 0.9767% | -32.6% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.01111 | -87.3% | -0.9702% | 32.4% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00640 | 140.1% | 0.8972% | -30.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.06 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **8,710**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

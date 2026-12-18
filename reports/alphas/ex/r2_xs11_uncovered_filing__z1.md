# r2_xs11_uncovered_filing__z1

As main, only filings with |z0| >= 1.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.54 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.34 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 35% / -22% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.92% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.29 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.12 | 0.09 |
| residual Sharpe after momentum and reversal | 0.54 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.26 |
| rank IC x 100 | 0.02 | 0.03 |
| IC t-stat | 0.48 | 0.58 |
| P&L t-stat, gross, unsmoothed | 0.37 | 0.27 |
| Sharpe, gross, best-net half-life | 0.37 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.01 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.39 | **0.54** | 0.02 | -0.16 | 0.04 |
| unsmoothed (h0) | 0.12 | 0.29 | -0.09 | -0.33 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.14 | -0.05 | 0.11 | -0.01 | -0.11 | 0.11 | 0.16 | -0.01 | 0.10 | -0.06 | -0.04 | -0.01 | -0.01 | 0.02 | 0.07 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.12 | -4.59% | 5.12% | 40.6% |
| 2 | -0.46 | 0.08 | -2.65% | 2.88% | 22.8% |
| 5 | -0.34 | 0.12 | -1.61% | 1.93% | 15.3% |
| 10 | -0.12 | 0.29 | -0.46% | 1.32% | 10.5% |
| 20 | 0.02 | 0.39 | 0.07% | 0.87% | 6.9% |
| 40 | 0.03 | 0.38 | 0.09% | 0.60% | 4.7% |
| 60 | 0.04 | 0.37 | 0.08% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.00 | 0.04 | 0.05 | 0.03 | -0.01 | 0.01 | 0.01 | 0.04 | 0.02 | 0.06 | 0.05 | 0.08 | 0.07 | 0.10 | 0.08 | 0.05 | 0.03 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.76 | -1.20 | 0.20 | -0.72 | 0.15 | -0.21 |
| 2013 | 0.07 | 0.99 | 0.49 | -0.10 | -1.27 | 0.84 | 0.36 |
| 2014 | -0.09 | 1.22 | 0.78 | 0.08 | -0.97 | 0.53 | 0.15 |
| 2015 | 0.10 | 0.91 | 0.51 | 0.23 | -0.65 | 0.51 | 0.14 |
| 2016 | 0.22 | 0.98 | 0.65 | 1.58 | 0.62 | 0.95 | 0.66 |
| 2017 | 0.15 | 0.69 | 0.30 | -0.77 | -1.72 | 0.92 | 0.56 |
| 2018 | -0.15 | 0.72 | 0.29 | -0.70 | -1.54 | 0.43 | 0.05 |
| 2019 | 0.10 | 0.15 | -0.23 | 0.18 | -0.61 | -0.05 | -0.41 |
| 2020 | -0.02 | 0.43 | 0.18 | 0.50 | -0.02 | 0.56 | 0.31 |
| 2021 | -0.13 | -1.11 | -1.45 | -0.31 | -1.11 | -0.87 | -1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.39

- Top 1% of name-days: 66% of the gross P&L (35% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.98% against 1.19%).
- Against the market: long side -0.25% a year (Sharpe -0.11), short side 1.43% (Sharpe 0.60; positive = its names lagged the market); long share -21%. Raw: long 7.61%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.00% | 0.49 | 0.35 |
| mid | 9% | 0.11% | 0.06 | 0.35 |
| high | 7% | 0.08% | 0.05 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.273% | -22.9% | 251 |
| PACB@2010-10-27 | PACB | -0.169% | -14.1% | 281 |
| CTMX@2015-10-08 | CTMX | -0.135% | -11.3% | 733 |
| ANAC@2010-11-24 |  | 0.111% | 9.3% | 568 |
| THC@2004-01-02 | THC | 0.109% | 9.2% | 2160 |
| AIR@2004-01-02 | AIR | -0.107% | -9.0% | 2193 |
| NVAX@2004-01-02 | NVAX | 0.104% | 8.7% | 699 |
| MDCO@2004-01-02 |  | -0.104% | -8.7% | 2034 |
| NYLD@2013-07-17 | CWEN | 0.103% | 8.6% | 1715 |
| TSE@2014-06-12 | TSE | 0.100% | 8.3% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01035 | 84.4% | 0.8734% | 7.3% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00937 | 92.4% | 0.8659% | 7.3% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | -0.01628 | 42.4% | -0.6904% | -5.8% |  |
| 2021-11-05 | EBS@2006-11-15 | EBS | 0.01830 | -37.1% | -0.6782% | -5.7% |  |
| 2016-10-18 | FPTB@2004-01-02 | BANC | -0.02145 | -29.0% | 0.6230% | 5.2% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | -0.02469 | 24.4% | -0.6015% | -5.1% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | -0.01214 | -48.8% | 0.5924% | 5.0% |  |
| 2019-02-26 | CTMX@2015-10-08 | CTMX | 0.01678 | -31.5% | -0.5282% | -4.4% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | -0.01653 | 31.8% | -0.5264% | -4.4% |  |
| 2020-09-17 | MLHR@2004-01-02 | MLHR | 0.01561 | 33.5% | 0.5225% | 4.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: 133% of the gross P&L (13% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 1.09% against 0.77%).
- Against the market: long side -0.58% a year (Sharpe -0.11), short side 1.39% (Sharpe 0.28; positive = its names lagged the market); long share -71%. Raw: long 7.24%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 238% | 1.84% | 0.41 | 0.35 |
| mid | -242% | -1.87% | -0.42 | 0.35 |
| high | 104% | 0.80% | 0.25 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | -0.585% | -75.8% | 101 |
| NBIX@2004-01-02 | NBIX | -0.461% | -59.7% | 75 |
| CUBI@2013-05-16 | CUBI | 0.424% | 55.0% | 104 |
| CDIS@2004-01-02 | HLX | 0.387% | 50.2% | 140 |
| FITB@2004-01-02 | FITB | -0.347% | -44.9% | 241 |
| ACAD@2004-05-27 | ACAD | 0.342% | 44.2% | 92 |
| QCOM@2004-01-02 | QCOM | 0.329% | 42.7% | 30 |
| RNT@2004-01-02 | AAN | 0.285% | 37.0% | 98 |
| SWN@2004-01-02 | SWN | 0.259% | 33.6% | 90 |
| NABI@2004-01-02 | VXRT | -0.258% | -33.4% | 15 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-14 | CTMX@2015-10-08 | CTMX | 0.08498 | -36.1% | -3.0662% | -39.8% |  |
| 2020-07-30 | QCOM@2004-01-02 | QCOM | 0.17563 | 15.2% | 2.6732% | 34.7% |  |
| 2018-05-10 | DEPO@2004-01-02 | DEPO | 0.10050 | 23.2% | 2.3270% | 30.2% |  |
| 2020-05-05 | AAVL@2014-07-31 | ADVM | -0.05467 | 38.3% | -2.0963% | -27.2% |  |
| 2019-08-09 | PUMP@2017-03-17 | PUMP | 0.07690 | -26.5% | -2.0356% | -26.4% |  |
| 2020-05-08 | CTMX@2015-10-08 | CTMX | 0.12440 | 16.2% | 2.0209% | 26.2% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.03308 | -57.8% | -1.9111% | -24.8% |  |
| 2019-11-06 | BXC@2004-12-14 | BXC | -0.04384 | -42.4% | 1.8566% | 24.1% |  |
| 2017-11-02 | NBIX@2004-01-02 | NBIX | -0.09290 | 19.4% | -1.8068% | -23.4% |  |
| 2019-08-07 | AXGN@2013-08-09 | AXGN | 0.05772 | -29.2% | -1.6877% | -21.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | 0.00 |

## Trials

Trials in this window, every evaluation counted: **16,284**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

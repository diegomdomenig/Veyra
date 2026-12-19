# r2_nw73_stale_news_fade__spread

Both legs in one book: -z[k] where ST >= 0.6, +z[k] where ST <= 0.2 (variants b + d).

Family NW, catalogue idea NW73; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.05 / -0.53 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.14 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -221% / 25% / -594% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0015 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 9.0% |
| cost-model cost a year | 2.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.99% / 2.03% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.06 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.55 | -1.13 |
| residual Sharpe after momentum and reversal | 0.05 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.14 | 0.11 |
| rank IC x 100 | 0.01 | -0.14 |
| IC t-stat | 0.10 | -1.35 |
| P&L t-stat, gross, unsmoothed | -0.81 | -1.64 |
| Sharpe, gross, best-net half-life | 0.02 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.63 |
| best-net half-life | 20 | 40 |
| style R² | 0.14 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.03 | **0.05** | 0.05 | -0.13 | 0.06 |
| unsmoothed (h0) | -0.55 | -0.53 | -0.03 | -0.30 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.24 | -0.08 | -0.05 | -0.02 | -0.29 | 0.18 | 0.16 | -0.08 | 0.25 | 0.01 | 0.10 | 0.09 | 0.11 | -0.06 | 0.14 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.97 | -0.55 | -14.01% | 9.81% | 77.8% |
| 2 | -1.39 | -0.16 | -5.58% | 4.67% | 37.1% |
| 5 | -1.04 | -0.06 | -3.19% | 2.76% | 21.9% |
| 10 | -0.75 | 0.03 | -1.93% | 1.76% | 14.0% |
| 20 | -0.60 | 0.02 | -1.35% | 1.13% | 9.0% |
| 40 | -0.63 | -0.12 | -1.31% | 0.81% | 6.4% |
| 60 | -0.67 | -0.22 | -1.43% | 0.71% | 5.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.06 | -0.02 | 0.17 | 0.16 | 0.10 | -0.05 | -0.07 | 0.04 | 0.06 | 0.03 | 0.06 | 0.16 | 0.13 | -0.12 | -0.05 | -0.13 | -0.13 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.04 | 0.17 | -0.59 | -0.67 | -2.39 | 0.24 | -0.35 |
| 2023 | 0.06 | -0.11 | -0.93 | -0.48 | -1.70 | -0.23 | -0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.03

- Top 1% of name-days: -221% of the gross P&L (25% of the absolute contributions); top 10 names: -594%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.34% against 0.08%).
- Against the market: long side -1.67% a year (Sharpe -0.78), short side 1.75% (Sharpe 0.68; positive = its names lagged the market); long share -2368%. Raw: long -0.76%, short 0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 157% | 0.13% | 0.09 | 0.19 |
| mid | -1598% | -1.27% | -0.87 | 0.30 |
| high | 1540% | 1.23% | 0.70 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.564% | 708.7% | 314 |
| EBS@2006-11-15 | EBS | -0.443% | -556.9% | 419 |
| RETA@2016-05-26 |  | -0.306% | -384.4% | 439 |
| SMCI@2007-03-29 | SMCI | -0.284% | -356.6% | 321 |
| LYFT@2019-03-29 | LYFT | -0.284% | -356.4% | 501 |
| RYTM@2017-10-05 | RYTM | 0.265% | 333.5% | 311 |
| CFVI@2021-04-14 | RUM | 0.250% | 314.1% | 251 |
| UBER@2019-05-10 | UBER | -0.222% | -278.8% | 501 |
| OLPX@2021-09-30 | OLPX | -0.216% | -271.0% | 21 |
| ZYME@2017-04-28 | ZYME | 0.202% | 253.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-24 | SI@2019-11-07 | SI | -0.01047 | 52.2% | -0.5465% | -345.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00259 | 198.9% | -0.5152% | -325.7% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.01331 | -36.8% | 0.4899% | 309.7% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00825 | -57.7% | 0.4763% | 301.1% |  |
| 2023-01-06 | FATE@2013-10-01 | FATE | -0.00658 | -61.5% | 0.4042% | 255.5% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00281 | 124.8% | -0.3508% | -221.7% |  |
| 2022-07-05 | PVAC@2016-12-28 | ROCC | 0.03318 | -10.4% | -0.3440% | -217.5% |  |
| 2023-10-04 | NUVL@2021-07-29 | NUVL | 0.00807 | 35.6% | 0.2871% | 181.5% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.01028 | -27.1% | 0.2788% | 176.2% |  |
| 2022-10-19 | OLPX@2021-09-30 | OLPX | 0.00472 | -56.7% | -0.2677% | -169.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: 122% of the gross P&L (14% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.73% against -3.96%).
- Against the market: long side -0.90% a year (Sharpe -0.21), short side -3.06% (Sharpe -0.48; positive = its names lagged the market); long share 23%. Raw: long 0.05%, short -4.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | -0.25% | -0.08 | 0.16 |
| mid | 58% | -2.31% | -0.42 | 0.27 |
| high | 35% | -1.39% | -0.37 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -3.103% | 78.4% | 25 |
| CHRS@2014-11-06 | CHRS | -1.121% | 28.3% | 36 |
| NTN@2004-01-02 | BTX | -0.910% | 23.0% | 1 |
| FCBP@2004-01-02 |  | 0.648% | -16.4% | 40 |
| AMC@2013-12-18 | AMC | 0.645% | -16.3% | 97 |
| SBNY@2004-03-23 |  | 0.624% | -15.8% | 35 |
| HE@2004-01-02 | HE | 0.600% | -15.2% | 20 |
| RNG@2013-09-27 | RNG | -0.576% | 14.5% | 73 |
| DMYI@2021-01-04 | IONQ | 0.528% | -13.3% | 35 |
| CALX@2010-03-24 | CALX | -0.507% | 12.8% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.03191 | 198.9% | -6.3477% | 80.7% |  |
| 2022-01-03 | NTN@2004-01-02 | BTX | -0.11260 | 16.1% | -1.8092% | 23.0% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.01773 | 81.7% | 1.4486% | -18.4% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | -0.02426 | -55.0% | 1.3343% | -17.0% |  |
| 2022-12-29 | CHRS@2014-11-06 | CHRS | -0.06640 | 17.0% | -1.1315% | 14.4% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.02104 | -50.6% | -1.0649% | 13.5% |  |
| 2022-01-04 | CALX@2010-03-24 | CALX | 0.14623 | -5.2% | -0.7585% | 9.6% |  |
| 2023-09-06 | AMC@2013-12-18 | AMC | -0.02020 | -36.8% | 0.7435% | -9.4% |  |
| 2023-05-22 | ICPT@2012-10-11 | ICPT | -0.02485 | -29.7% | 0.7386% | -9.4% |  |
| 2022-06-21 | ACAD@2004-05-27 | ACAD | 0.02215 | -33.3% | -0.7378% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.07 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **6,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

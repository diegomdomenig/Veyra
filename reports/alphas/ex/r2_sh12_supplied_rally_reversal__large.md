# r2_sh12_supplied_rally_reversal__large

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3, traded in the more liquid half only (mirror).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 19% / 5% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.58 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 7.0% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.02% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.57 |
| residual Sharpe after momentum and reversal | 0.43 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.63 |
| rank IC x 100 | 0.23 | 0.21 |
| IC t-stat | 2.67 | 2.37 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.67 |
| Sharpe, gross, best-net half-life | 0.10 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.43** | -0.01 | 0.11 | 0.04 |
| unsmoothed (h0) | 0.57 | 0.43 | -0.01 | 0.11 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | -0.05 | -0.08 | 0.10 | 0.04 | -0.27 | -0.09 | -0.31 | 0.07 | 0.15 | 0.21 | 0.13 | 0.15 | -0.12 | 0.19 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.58 | 0.57 | -11.01% | 11.89% | 94.4% |
| 2 | -2.86 | 0.41 | -4.78% | 5.21% | 41.4% |
| 5 | -1.81 | 0.32 | -2.78% | 3.01% | 23.9% |
| 10 | -1.23 | 0.26 | -1.85% | 1.99% | 15.8% |
| 20 | -0.89 | 0.18 | -1.36% | 1.39% | 11.0% |
| 40 | -0.66 | 0.13 | -1.06% | 1.02% | 8.1% |
| 60 | -0.57 | 0.10 | -0.97% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.16 | 0.09 | 0.13 | 0.10 | 0.04 | 0.10 | 0.00 | 0.05 | 0.10 | 0.07 | 0.15 | 0.21 | 0.25 | 0.19 | 0.26 | 0.22 | 0.20 | 0.15 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -0.81 | -8.77 | -0.81 | -8.77 | 1.23 | 0.39 |
| 2013 | 0.36 | 2.32 | -6.69 | 2.32 | -6.69 | -0.07 | -1.02 |
| 2014 | 0.66 | 0.94 | -6.88 | 0.94 | -6.88 | -0.99 | -1.80 |
| 2015 | 0.24 | 1.91 | -5.52 | 1.91 | -5.52 | -0.87 | -1.58 |
| 2016 | 0.03 | 1.11 | -5.68 | 1.11 | -5.68 | 1.40 | 0.58 |
| 2017 | 0.10 | 0.46 | -7.98 | 0.46 | -7.98 | 0.40 | -0.57 |
| 2018 | 0.26 | 0.22 | -6.44 | 0.22 | -6.44 | 0.14 | -0.64 |
| 2019 | 0.11 | -1.84 | -9.05 | -1.84 | -9.05 | -1.16 | -1.90 |
| 2020 | 0.57 | 1.54 | -2.40 | 1.54 | -2.40 | -0.88 | -1.39 |
| 2021 | 0.02 | 0.01 | -4.01 | 0.01 | -4.01 | 1.41 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 17% of the gross P&L (19% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.20% against 1.13%).
- Against the market: long side -0.09% a year (Sharpe -0.03), short side 1.24% (Sharpe 0.42; positive = its names lagged the market); long share -8%. Raw: long 7.78%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.16 | 0.00 |
| mid | 50% | 0.57% | 0.45 | 0.34 |
| high | 50% | 0.56% | 0.34 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.150% | 13.3% | 2251 |
| CLF@2004-01-02 | CLF | -0.101% | -8.9% | 2211 |
| GEB@2004-01-02 | INO | 0.083% | 7.3% | 356 |
| ACAD@2004-05-27 | ACAD | 0.079% | 7.0% | 2019 |
| ATI@2004-01-02 | ATI | -0.071% | -6.3% | 2012 |
| AMC@2013-12-18 | AMC | -0.070% | -6.2% | 577 |
| SEDG@2015-03-26 | SEDG | -0.068% | -6.0% | 920 |
| TCO@2004-01-02 |  | -0.064% | -5.7% | 1748 |
| NVAX@2004-01-02 | NVAX | 0.061% | 5.4% | 899 |
| FEYE@2013-09-20 | MNDT | 0.061% | 5.4% | 1823 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00505 | 134.8% | 0.6804% | 6.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00561 | 95.2% | -0.5343% | -4.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00585 | 85.8% | -0.5017% | -4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00535 | 92.7% | 0.4960% | 4.4% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00675 | 62.1% | -0.4190% | -3.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00767 | -49.7% | 0.3808% | 3.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00592 | -60.0% | 0.3550% | 3.1% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00664 | 53.2% | -0.3533% | -3.1% |  |
| 2021-11-04 | PTIE@2004-01-02 | SAVA | -0.00675 | 49.0% | -0.3306% | -2.9% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.00606 | -51.9% | -0.3142% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.83 | 0.21 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **34,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

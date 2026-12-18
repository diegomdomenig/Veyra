# r2_in1_buy_scaled__tiny

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; diagnostic: only purchases below 1 bp of market cap (the ones the scale discounts), 1 per owner-day, decayed over 40 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -490% / 22% / -71% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.21 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.66 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.99 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.42% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.54% / -0.30% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | 0.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.22 | 0.00 |
| residual Sharpe after momentum and reversal | -0.21 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | 0.11 |
| rank IC x 100 | -0.03 | 0.03 |
| IC t-stat | -0.21 | 0.24 |
| P&L t-stat, gross, unsmoothed | -0.66 | 0.01 |
| Sharpe, gross, best-net half-life | -0.49 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.44 |
| best-net half-life | 40 | 40 |
| style R² | 0.44 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.22 | **-0.21** | -0.14 | 0.06 | 0.17 |
| unsmoothed (h0) | -0.22 | -0.21 | -0.14 | 0.06 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.17 | -0.21 | -0.09 | 0.07 | -0.02 | -0.47 | -0.14 | -0.29 | -0.09 | 0.34 | 0.37 | 0.35 | 0.38 | -0.23 | 0.44 | -1.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.22 | -1.66% | 1.04% | 8.3% |
| 2 | -0.91 | -0.31 | -1.52% | 0.76% | 6.0% |
| 5 | -0.86 | -0.34 | -1.44% | 0.62% | 5.0% |
| 10 | -0.86 | -0.40 | -1.43% | 0.52% | 4.1% |
| 20 | -0.86 | -0.46 | -1.45% | 0.43% | 3.4% |
| 40 | -0.84 | -0.49 | -1.42% | 0.35% | 2.8% |
| 60 | -0.85 | -0.51 | -1.43% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.04 | -0.04 | -0.04 | -0.06 | -0.05 | -0.06 | -0.05 | -0.04 | -0.01 | -0.05 | -0.04 | -0.04 | -0.06 | -0.11 | -0.09 | -0.10 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | -1.11 | -2.18 | -1.11 | -2.18 | -0.83 | -1.36 |
| 2013 | 0.20 | 1.95 | 0.93 | 1.95 | 0.93 | 1.28 | 0.72 |
| 2014 | -0.42 | -1.01 | -1.85 | -1.01 | -1.85 | -1.71 | -2.19 |
| 2015 | -0.44 | -2.02 | -2.72 | -2.02 | -2.72 | -1.60 | -1.93 |
| 2016 | -0.52 | 1.44 | 0.71 | 1.44 | 0.71 | 1.23 | 0.85 |
| 2017 | 0.22 | -1.08 | -1.94 | -1.08 | -1.94 | -0.01 | -0.43 |
| 2018 | 0.52 | 0.23 | -0.63 | 0.23 | -0.63 | -0.86 | -1.26 |
| 2019 | 0.64 | 0.57 | -0.20 | 0.57 | -0.20 | 0.48 | 0.17 |
| 2020 | 0.23 | -1.68 | -2.24 | -1.68 | -2.24 | -1.71 | -1.96 |
| 2021 | -0.65 | 1.16 | 0.45 | 1.16 | 0.45 | -0.18 | -0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.22

- Top 1% of name-days: -490% of the gross P&L (22% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.16% against -0.37%).
- Against the market: long side -0.41% a year (Sharpe -0.18), short side 0.02% (Sharpe 0.02; positive = its names lagged the market); long share 106%. Raw: long 7.47%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | -0.08% | -0.08 | 0.30 |
| mid | 56% | -0.21% | -0.18 | 0.32 |
| high | 24% | -0.09% | -0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.107% | -28.6% | 2517 |
| MNK@2013-07-01 | MNK | -0.069% | 18.5% | 1302 |
| TROX@2012-06-18 | TROX | -0.062% | 16.5% | 1658 |
| LTD@2004-01-02 |  | 0.061% | -16.2% | 2433 |
| SN@2011-12-14 | SN | 0.060% | -16.1% | 1116 |
| NVAX@2004-01-02 | NVAX | 0.058% | -15.6% | 985 |
| FAST@2004-01-02 | FAST | 0.057% | -15.2% | 2517 |
| WD@2010-12-15 | WD | 0.053% | -14.2% | 1616 |
| MTDR@2012-02-02 | MTDR | 0.051% | -13.6% | 1992 |
| INSY@2013-05-02 | INSY | -0.051% | 13.5% | 1176 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00446 | 62.1% | 0.2772% | -7.4% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.00812 | 33.0% | 0.2685% | -7.2% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00448 | -55.8% | -0.2495% | 6.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00303 | 76.3% | 0.2316% | -6.2% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.00637 | 35.7% | 0.2271% | -6.1% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.00812 | -25.9% | -0.2102% | 5.6% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00601 | -34.4% | -0.2070% | 5.6% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.00351 | -58.3% | -0.2048% | 5.5% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.00519 | 39.3% | 0.2040% | -5.5% |  |
| 2016-08-02 | EIGI@2013-10-25 | EIGI | 0.00855 | -23.3% | -0.1995% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.11 | 0.08 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **13,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

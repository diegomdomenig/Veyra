# r2_al23_rec_event_surge__cls1

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; Class I events only (1 each), trailing 6 months.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.41 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -52% / 25% / -41% |
| rank IC (1 session ahead), mean | 0.0086 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0083 / 2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 1.55% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.96% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.45 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.31 | 0.33 |
| residual Sharpe after momentum and reversal | 0.41 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.38 |
| rank IC x 100 | 0.86 | 0.15 |
| IC t-stat | 3.10 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.99 | 1.09 |
| Sharpe, gross, best-net half-life | 0.52 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.36 |
| best-net half-life | 40 | 40 |
| style R² | 0.07 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.52 | **0.41** | 0.19 | 0.06 | 0.05 |
| unsmoothed (h0) | 0.31 | 0.19 | 0.21 | 0.07 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.08 | 0.04 | -0.02 | -0.02 | 0.20 | -0.07 | 0.13 | 0.01 | -0.12 | -0.10 | -0.02 | -0.13 | 0.10 | 0.07 | 0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.31 | 0.65% | 0.52% | 4.1% |
| 2 | 0.11 | 0.26 | 0.49% | 0.46% | 3.6% |
| 5 | 0.15 | 0.30 | 0.69% | 0.43% | 3.4% |
| 10 | 0.22 | 0.36 | 1.00% | 0.40% | 3.1% |
| 20 | 0.32 | 0.46 | 1.37% | 0.36% | 2.9% |
| 40 | 0.38 | 0.52 | 1.55% | 0.33% | 2.6% |
| 60 | 0.37 | 0.51 | 1.45% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.86 | 0.74 | 0.73 | 0.79 | 0.76 | 0.76 | 0.76 | 0.75 | 0.82 | 0.87 | 0.86 | 0.91 | 0.88 | 0.91 | 0.90 | 0.89 | 0.90 | 0.94 | 0.95 | 0.88 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.33 | 0.92 | 0.77 | 1.02 | 0.85 | 0.92 | 0.77 |
| 2014 | 0.05 | 0.10 | -0.08 | -0.56 | -0.79 | 0.10 | -0.08 |
| 2015 | 0.74 | 0.58 | 0.43 | -0.31 | -0.49 | 0.58 | 0.43 |
| 2016 | -0.36 | 0.37 | 0.22 | -0.55 | -0.77 | 0.37 | 0.22 |
| 2017 | -0.63 | -2.08 | -2.26 | -1.44 | -1.62 | -2.08 | -2.26 |
| 2018 | 1.47 | 2.04 | 1.88 | 2.57 | 2.37 | 2.04 | 1.88 |
| 2019 | 1.25 | 0.95 | 0.83 | 0.44 | 0.30 | 0.95 | 0.83 |
| 2020 | 1.46 | 1.19 | 1.07 | 1.34 | 1.20 | 1.19 | 1.07 |
| 2021 | 2.39 | 0.27 | 0.12 | -0.22 | -0.38 | 0.27 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.52

- Top 1% of name-days: -52% of the gross P&L (25% of the absolute contributions); top 10 names: -41%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.18% against 2.11%).
- Against the market: long side 1.16% a year (Sharpe 0.25), short side 0.96% (Sharpe 0.17; positive = its names lagged the market); long share 55%. Raw: long 8.05%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 0.94% | 0.52 | 0.14 |
| mid | 47% | 0.98% | 0.40 | 0.21 |
| high | 9% | 0.19% | 0.07 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HSP@2004-05-03 |  | -0.536% | -25.4% | 692 |
| PFE@2004-01-02 | PFE | -0.404% | -19.2% | 2266 |
| ENDP@2004-01-02 | ENDP | 0.386% | 18.3% | 1697 |
| JNJ@2004-01-02 | JNJ | -0.303% | -14.4% | 2266 |
| LMAT@2006-10-19 | LMAT | -0.292% | -13.9% | 442 |
| RDYN@2006-06-28 | CSII | 0.290% | 13.8% | 1616 |
| HTWR@2009-02-25 |  | 0.284% | 13.5% | 820 |
| EW@2004-01-02 | EW | -0.280% | -13.3% | 2266 |
| WFMI@2004-01-02 |  | -0.271% | -12.9% | 1176 |
| SWY@2004-01-02 |  | 0.256% | 12.2% | 524 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03448 | -60.0% | 2.0689% | 9.8% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | -0.04819 | -35.1% | 1.6920% | 8.0% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04500 | -33.3% | 1.4969% | 7.1% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.03831 | 35.2% | -1.3504% | -6.4% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.03662 | 35.3% | -1.2924% | -6.1% |  |
| 2021-02-10 | THS@2005-06-28 | THS | -0.06366 | 19.4% | -1.2339% | -5.9% |  |
| 2016-11-02 | DXCM@2005-04-14 | DXCM | -0.05996 | -19.2% | 1.1534% | 5.5% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.02851 | 37.3% | -1.0634% | -5.1% |  |
| 2019-03-04 | ENDP@2004-01-02 | ENDP | -0.05973 | -17.0% | 1.0151% | 4.8% |  |
| 2016-02-11 | MYL@2004-01-02 | MYL | -0.05568 | -18.0% | 1.0048% | 4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.31

- Top 1% of name-days: -115% of the gross P&L (28% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.38% against 1.39%).
- Against the market: long side 0.68% a year (Sharpe 0.14), short side 0.74% (Sharpe 0.12; positive = its names lagged the market); long share 48%. Raw: long 7.58%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.69% | 0.35 | 0.13 |
| mid | 107% | 1.49% | 0.55 | 0.20 |
| high | -56% | -0.78% | -0.24 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HSP@2004-05-03 |  | -0.513% | -36.7% | 692 |
| ENDP@2004-01-02 | ENDP | 0.486% | 34.8% | 1697 |
| WFMI@2004-01-02 |  | -0.407% | -29.2% | 1176 |
| EW@2004-01-02 | EW | -0.312% | -22.4% | 2266 |
| SYK@2004-01-02 | SYK | -0.298% | -21.4% | 2266 |
| JNJ@2004-01-02 | JNJ | -0.298% | -21.3% | 2266 |
| PFE@2004-01-02 | PFE | -0.278% | -19.9% | 2266 |
| STJ@2004-01-02 |  | -0.247% | -17.7% | 1028 |
| SVU@2004-01-02 |  | 0.236% | 16.9% | 548 |
| GE@2004-01-02 | GE | -0.234% | -16.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04456 | -60.0% | 2.6735% | 19.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.04186 | -44.4% | -1.8597% | -13.3% |  |
| 2018-11-08 | ENDP@2004-01-02 | ENDP | -0.09712 | -17.7% | 1.7206% | 12.3% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04664 | -33.3% | 1.5512% | 11.1% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.04354 | -35.2% | 1.5306% | 11.0% |  |
| 2015-02-05 | HSP@2004-05-03 | HSP | -0.04252 | 35.2% | -1.4986% | -10.8% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.04006 | 35.3% | -1.4135% | -10.1% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.03580 | 37.3% | -1.3353% | -9.6% |  |
| 2017-06-16 | WFMI@2004-01-02 | WFM | -0.04531 | 29.1% | -1.3184% | -9.5% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.05525 | -23.8% | 1.3157% | 9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.98 | 0.93 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **25,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

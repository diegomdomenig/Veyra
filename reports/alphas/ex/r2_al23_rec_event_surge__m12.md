# r2_al23_rec_event_surge__m12

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 12 months (252 sessions).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 134% / 16% / 135% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.34 |
| residual Sharpe after momentum and reversal | 0.19 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.35 |
| rank IC x 100 | 0.06 | -0.05 |
| IC t-stat | 0.41 | -0.36 |
| P&L t-stat, gross, unsmoothed | 0.85 | 1.11 |
| Sharpe, gross, best-net half-life | 0.25 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.17 |
| best-net half-life | 2 | 0 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.19** | -0.01 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.19 | -0.01 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.09 | 0.04 | -0.07 | 0.03 | 0.01 | -0.03 | -0.11 | 0.00 | -0.00 | 0.02 | -0.02 | -0.02 | -0.02 | -0.02 | 0.03 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.26 | 0.17% | 0.36% | 2.9% |
| 2 | 0.06 | 0.25 | 0.17% | 0.33% | 2.6% |
| 5 | 0.03 | 0.21 | 0.07% | 0.31% | 2.5% |
| 10 | -0.02 | 0.15 | -0.07% | 0.30% | 2.3% |
| 20 | -0.08 | 0.09 | -0.24% | 0.28% | 2.2% |
| 40 | -0.18 | -0.02 | -0.53% | 0.27% | 2.2% |
| 60 | -0.26 | -0.09 | -0.75% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.02 | 0.00 | 0.00 | 0.01 | -0.01 | -0.03 | -0.06 | -0.02 | -0.00 | 0.00 | 0.01 | 0.01 | 0.00 | -0.01 | -0.02 | -0.02 | -0.02 | -0.03 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.24 | 0.29 | 0.12 | 0.29 | 0.12 | 0.19 | 0.02 |
| 2014 | 0.73 | 0.49 | 0.18 | 0.49 | 0.18 | 0.47 | 0.17 |
| 2015 | 0.07 | 0.54 | 0.31 | 0.54 | 0.31 | 0.51 | 0.28 |
| 2016 | 0.19 | 0.70 | 0.50 | 0.70 | 0.50 | 0.73 | 0.55 |
| 2017 | -0.77 | -1.77 | -2.02 | -1.77 | -2.02 | -1.83 | -2.07 |
| 2018 | -0.30 | -0.73 | -0.96 | -0.73 | -0.96 | -0.53 | -0.76 |
| 2019 | 0.27 | 1.59 | 1.41 | 1.59 | 1.41 | 1.45 | 1.28 |
| 2020 | 0.23 | 0.10 | -0.08 | 0.10 | -0.08 | 0.15 | -0.02 |
| 2021 | 0.22 | 0.79 | 0.56 | 0.79 | 0.56 | 0.72 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 134% of the gross P&L (16% of the absolute contributions); top 10 names: 135%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.87% against 0.74%).
- Against the market: long side 0.97% a year (Sharpe 0.22), short side -0.22% (Sharpe -0.04; positive = its names lagged the market); long share 129%. Raw: long 7.18%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.02% | 0.01 | 0.17 |
| mid | 19% | 0.14% | 0.08 | 0.21 |
| high | 78% | 0.58% | 0.33 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.386% | 52.0% | 2142 |
| RDYN@2006-06-28 | CSII | 0.265% | 35.7% | 1616 |
| MNK@2013-07-01 | MNK | 0.225% | 30.3% | 1302 |
| WPI@2004-01-02 |  | -0.192% | -25.9% | 1741 |
| ITEK@2015-02-18 | RCKT | -0.189% | -25.4% | 483 |
| HOLX@2004-01-02 | HOLX | 0.182% | 24.5% | 2142 |
| ENDP@2004-01-02 | ENDP | 0.177% | 23.8% | 1573 |
| BAX@2004-01-02 | BAX | 0.155% | 20.8% | 2142 |
| AKN@2004-11-24 | AKRX | -0.141% | -18.9% | 1386 |
| CAG@2004-01-02 | CAG | 0.132% | 17.8% | 2142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.01162 | 92.8% | -1.0782% | -14.5% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.01169 | 83.4% | -0.9751% | -13.1% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01494 | -60.0% | 0.8964% | 12.1% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | 0.01374 | -58.7% | -0.8068% | -10.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01365 | -54.0% | 0.7370% | 9.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00894 | 82.2% | 0.7344% | 9.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01313 | 46.8% | -0.6145% | -8.3% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01460 | 40.8% | -0.5959% | -8.0% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01279 | -44.4% | 0.5683% | 7.7% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00981 | -57.8% | 0.5668% | 7.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.22 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **25,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

# r2_al23_rec_event_surge__unw

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; unweighted events in the trailing 6 months.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.76 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.77 / 0.77 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 17% / 54% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0041 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.54 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.55 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.67% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.46% / 0.90% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.73 |
| residual Sharpe after momentum and reversal | 0.76 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.67 |
| rank IC x 100 | 0.40 | 0.12 |
| IC t-stat | 2.45 | 0.82 |
| P&L t-stat, gross, unsmoothed | 2.54 | 2.38 |
| Sharpe, gross, best-net half-life | 0.78 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.55 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.76** | -0.05 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.78 | 0.76 | -0.05 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.09 | 0.01 | -0.01 | -0.00 | 0.01 | -0.07 | -0.06 | -0.00 | -0.06 | 0.02 | -0.01 | -0.07 | -0.02 | -0.05 | 0.03 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.78 | 1.67% | 0.46% | 3.7% |
| 2 | 0.55 | 0.76 | 1.65% | 0.43% | 3.4% |
| 5 | 0.49 | 0.70 | 1.48% | 0.39% | 3.1% |
| 10 | 0.48 | 0.67 | 1.43% | 0.36% | 2.9% |
| 20 | 0.48 | 0.66 | 1.44% | 0.33% | 2.7% |
| 40 | 0.39 | 0.57 | 1.18% | 0.31% | 2.5% |
| 60 | 0.32 | 0.50 | 0.95% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.38 | 0.39 | 0.38 | 0.34 | 0.33 | 0.33 | 0.32 | 0.28 | 0.28 | 0.29 | 0.28 | 0.24 | 0.26 | 0.24 | 0.24 | 0.23 | 0.26 | 0.27 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.36 | 0.69 | 0.35 | 0.69 | 0.35 | 0.69 | 0.35 |
| 2014 | 0.80 | 1.07 | 0.78 | 1.07 | 0.78 | 1.07 | 0.78 |
| 2015 | 0.82 | 2.42 | 2.18 | 2.42 | 2.18 | 2.42 | 2.18 |
| 2016 | 0.94 | 0.05 | -0.18 | 0.05 | -0.18 | 0.05 | -0.18 |
| 2017 | -0.79 | -0.50 | -0.73 | -0.50 | -0.73 | -0.50 | -0.73 |
| 2018 | 0.50 | 0.63 | 0.38 | 0.63 | 0.38 | 0.63 | 0.38 |
| 2019 | -0.56 | 1.16 | 0.97 | 1.16 | 0.97 | 1.16 | 0.97 |
| 2020 | 0.76 | 0.97 | 0.76 | 0.97 | 0.76 | 0.97 | 0.76 |
| 2021 | 0.73 | 0.90 | 0.66 | 0.90 | 0.66 | 0.90 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: 81% of the gross P&L (17% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.25% against 2.36%).
- Against the market: long side 1.46% a year (Sharpe 0.33), short side 0.90% (Sharpe 0.18; positive = its names lagged the market); long share 62%. Raw: long 8.36%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.83% | 0.50 | 0.18 |
| mid | 38% | 0.89% | 0.52 | 0.20 |
| high | 27% | 0.63% | 0.30 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.360% | 15.3% | 1302 |
| RDYN@2006-06-28 | CSII | 0.295% | 12.5% | 1616 |
| WPI@2004-01-02 |  | -0.253% | -10.7% | 1865 |
| COO@2004-01-02 | COO | 0.212% | 9.0% | 2266 |
| MYL@2004-01-02 |  | 0.208% | 8.8% | 1993 |
| AKN@2004-11-24 | AKRX | 0.165% | 7.0% | 1510 |
| IART@2004-01-02 | IART | 0.151% | 6.4% | 2266 |
| SPNC@2004-01-02 |  | -0.146% | -6.2% | 842 |
| BAX@2004-01-02 | BAX | 0.145% | 6.2% | 2266 |
| ISRG@2004-01-02 | ISRG | 0.141% | 6.0% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01747 | -60.0% | 1.0483% | 4.5% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01675 | -58.7% | 0.9833% | 4.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01622 | -54.0% | 0.8761% | 3.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01585 | -51.5% | 0.8156% | 3.5% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01825 | -44.4% | 0.8110% | 3.4% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.01947 | -38.4% | -0.7478% | -3.2% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01392 | 52.6% | -0.7325% | -3.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01530 | 44.0% | -0.6730% | -2.9% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01430 | 46.8% | -0.6690% | -2.8% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.01590 | 40.6% | -0.6457% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.47 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **25,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

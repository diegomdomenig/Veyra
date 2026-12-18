# r2_fl34_nt_late_filing_drift__ctrl_short

FL34 control, short every NT filer plain: -1 for a firm with any NT 10-K / NT 10-Q notice known on rows t-62 .. t (no weights, no decay); others 0, sessions with none NaN.

Family FL, catalogue idea FL34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.81 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -7% / 50% / 8% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.76 |
| IC t-stat (Newey-West, 10 lags) | -2.38 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0111 / -1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 3.16% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 4.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.80 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.76 |
| residual Sharpe after momentum and reversal | 0.76 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.83 |
| rank IC x 100 | -0.49 | 0.18 |
| IC t-stat | -2.38 | 1.09 |
| P&L t-stat, gross, unsmoothed | 2.52 | 2.36 |
| Sharpe, gross, best-net half-life | 0.81 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.67 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.76** | 0.15 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.78 | 0.75 | 0.13 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.02 | -0.05 | -0.01 | 0.01 | -0.08 | 0.11 | -0.01 | 0.03 | 0.09 | -0.06 | -0.07 | -0.05 | -0.03 | 0.02 | 0.03 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.78 | 2.88% | 0.96% | 7.6% |
| 2 | 0.62 | 0.81 | 3.16% | 0.70% | 5.5% |
| 5 | 0.56 | 0.73 | 2.77% | 0.59% | 4.7% |
| 10 | 0.51 | 0.67 | 2.47% | 0.52% | 4.1% |
| 20 | 0.49 | 0.65 | 2.21% | 0.45% | 3.6% |
| 40 | 0.47 | 0.63 | 1.87% | 0.40% | 3.1% |
| 60 | 0.45 | 0.61 | 1.64% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.51 | -0.53 | -0.54 | -0.56 | -0.56 | -0.57 | -0.60 | -0.66 | -0.66 | -0.61 | -0.59 | -0.56 | -0.57 | -0.55 | -0.50 | -0.49 | -0.54 | -0.54 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.91 | -0.53 | -0.77 | -0.62 | -0.92 | -0.53 | -0.77 |
| 2013 | -0.17 | 1.32 | 1.08 | 1.74 | 1.45 | 1.32 | 1.08 |
| 2014 | -1.28 | 1.50 | 1.25 | 1.18 | 0.89 | 1.50 | 1.25 |
| 2015 | -0.38 | 1.25 | 1.07 | 0.98 | 0.76 | 1.25 | 1.07 |
| 2016 | 0.40 | -0.56 | -0.77 | -0.25 | -0.52 | -0.56 | -0.77 |
| 2017 | -0.35 | 1.19 | 0.99 | 0.82 | 0.58 | 1.19 | 0.99 |
| 2018 | 0.44 | 1.69 | 1.51 | 1.72 | 1.49 | 1.69 | 1.51 |
| 2019 | 0.02 | 0.97 | 0.76 | 0.80 | 0.54 | 0.97 | 0.76 |
| 2020 | -0.91 | 1.09 | 0.94 | 1.38 | 1.18 | 1.09 | 0.94 |
| 2021 | -1.77 | 0.36 | 0.22 | 0.18 | 0.01 | 0.36 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: -7% of the gross P&L (50% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 3.91% against 4.11%).
- Against the market: long side 0.03% a year (Sharpe 0.01), short side 4.04% (Sharpe 0.76; positive = its names lagged the market); long share 1%. Raw: long 7.89%, short -3.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 3.09% | 0.85 | 0.43 |
| mid | 27% | 1.09% | 0.36 | 0.32 |
| high | -2% | -0.08% | -0.03 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.644% | -15.7% | 985 |
| PUMP@2017-03-17 | PUMP | 0.463% | 11.3% | 525 |
| MWK@2019-06-12 | ATER | 0.347% | 8.4% | 169 |
| FLR@2004-01-02 | FLR | -0.309% | -7.5% | 2517 |
| TWGP@2004-10-21 | TWGP | 0.303% | 7.4% | 462 |
| GVA@2004-01-02 | GVA | -0.302% | -7.3% | 2517 |
| CLSK@2020-01-24 | CLSK | 0.274% | 6.7% | 232 |
| BE@2018-07-25 | BE | -0.260% | -6.3% | 547 |
| CAND@2004-01-02 | ICON | 0.222% | 5.4% | 1469 |
| BRKS@2004-01-02 | AZTA | 0.214% | 5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.05083 | 64.9% | -3.2975% | -8.0% |  |
| 2021-02-25 | PLAB@2004-01-02 | PLAB | -0.27568 | -9.6% | 2.6579% | 6.5% |  |
| 2018-09-13 | PI@2016-07-21 | PI | -0.05868 | 33.2% | -1.9466% | -4.7% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.03840 | -49.9% | 1.9174% | 4.7% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.04171 | 45.2% | -1.8860% | -4.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.03195 | -57.2% | 1.8288% | 4.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02904 | -62.3% | 1.8099% | 4.4% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.05656 | 31.5% | -1.7826% | -4.3% |  |
| 2021-09-24 | MDP@2004-01-02 | MDP | -0.06934 | 25.4% | -1.7624% | -4.3% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.05427 | -30.5% | 1.6539% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: -17% of the gross P&L (50% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 3.89% against 4.09%).
- Against the market: long side 0.09% a year (Sharpe 0.04), short side 3.97% (Sharpe 0.73; positive = its names lagged the market); long share 2%. Raw: long 7.95%, short -3.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 3.18% | 0.84 | 0.42 |
| mid | 27% | 1.12% | 0.36 | 0.32 |
| high | -5% | -0.21% | -0.08 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.772% | -18.9% | 985 |
| PUMP@2017-03-17 | PUMP | 0.543% | 13.3% | 525 |
| BRKS@2004-01-02 | AZTA | 0.347% | 8.5% | 2517 |
| FLR@2004-01-02 | FLR | -0.340% | -8.3% | 2517 |
| CLSK@2020-01-24 | CLSK | 0.322% | 7.9% | 232 |
| MWK@2019-06-12 | ATER | 0.310% | 7.6% | 169 |
| TWGP@2004-10-21 | TWGP | 0.309% | 7.5% | 462 |
| BE@2018-07-25 | BE | -0.295% | -7.2% | 547 |
| CAND@2004-01-02 | ICON | 0.292% | 7.1% | 1469 |
| GVA@2004-01-02 | GVA | -0.272% | -6.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.05090 | 64.9% | -3.3017% | -8.1% |  |
| 2021-02-25 | PLAB@2004-01-02 | PLAB | -0.31944 | -9.6% | 3.0798% | 7.5% |  |
| 2015-02-13 | MX@2011-03-11 | MX | -0.04444 | -49.9% | 2.2191% | 5.4% |  |
| 2018-09-13 | PI@2016-07-21 | PI | -0.05844 | 33.2% | -1.9385% | -4.7% |  |
| 2020-10-01 | AVM@2004-01-02 | AMAG | -0.04170 | 45.2% | -1.8853% | -4.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.03195 | -57.2% | 1.8289% | 4.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.02904 | -62.3% | 1.8096% | 4.4% |  |
| 2018-09-24 | XON@2013-08-08 | XON | -0.05654 | 31.5% | -1.7819% | -4.4% |  |
| 2021-09-24 | MDP@2004-01-02 | MDP | -0.06989 | 25.4% | -1.7765% | -4.3% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.05470 | -30.5% | 1.6670% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.44 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **39,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

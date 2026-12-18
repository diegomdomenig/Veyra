# r2_ea24_surp_carry_next_window__large

EA24: the latest release's surprise held only in the expected window of the next release, from X - k to X + 10 sessions until a release is known (X: the next fiscal quarter's release date a year earlier + 364 days); own-history scales only; EA1's SZ in W(3), more liquid half of the universe (63-session dollar volume rank through t-1).

Family EA, catalogue idea EA24; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.54** |
| Sharpe, gross, unsmoothed | -0.65 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.52 / -0.66 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.55 / -0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 17% / 27% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | -0.0050 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.07 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.43 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.65 | -0.35 |
| residual Sharpe after momentum and reversal | 0.52 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.50 |
| rank IC x 100 | -0.02 | -0.01 |
| IC t-stat | -0.33 | -0.14 |
| P&L t-stat, gross, unsmoothed | -2.07 | -1.13 |
| Sharpe, gross, best-net half-life | 0.52 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.54 | **0.52** | 0.12 | -0.04 | 0.11 |
| unsmoothed (h0) | -0.65 | -0.66 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.13 | 0.11 | -0.03 | -0.01 | 0.28 | 0.13 | 0.11 | 0.09 | -0.17 | -0.14 | -0.04 | -0.09 | 0.14 | 0.16 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.65 | -9.81% | 4.70% | 37.3% |
| 2 | -0.74 | -0.28 | -4.20% | 2.47% | 19.6% |
| 5 | -0.46 | 0.13 | -1.39% | 1.60% | 12.7% |
| 10 | -0.25 | 0.29 | -0.54% | 0.96% | 7.6% |
| 20 | 0.06 | 0.51 | 0.11% | 0.57% | 4.5% |
| 40 | 0.16 | 0.54 | 0.27% | 0.42% | 3.4% |
| 60 | 0.17 | 0.52 | 0.28% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.08 | -0.06 | -0.03 | 0.02 | -0.02 | 0.02 | -0.01 | 0.00 | -0.02 | 0.09 | 0.08 | 0.19 | 0.10 | 0.06 | 0.15 | 0.15 | 0.14 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.47 | -0.70 | -1.03 | -0.92 | -1.21 | -0.66 | -1.00 |
| 2014 | 0.10 | 1.47 | 1.00 | -0.48 | -1.28 | 1.56 | 1.11 |
| 2015 | -0.09 | 1.41 | 0.96 | -0.24 | -0.89 | 1.53 | 1.12 |
| 2016 | -0.14 | -0.69 | -1.09 | -0.25 | -0.94 | -0.73 | -1.10 |
| 2017 | -0.05 | 0.18 | -0.25 | -2.01 | -2.67 | 0.18 | -0.20 |
| 2018 | -0.20 | 0.83 | 0.40 | -0.80 | -1.43 | 0.96 | 0.56 |
| 2019 | 0.01 | 0.33 | -0.10 | -0.41 | -1.18 | 0.13 | -0.28 |
| 2020 | 0.09 | 0.57 | 0.25 | -0.80 | -1.41 | 0.27 | -0.03 |
| 2021 | 0.21 | 1.52 | 1.12 | -0.45 | -1.26 | 1.67 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.54

- Top 1% of name-days: -8% of the gross P&L (17% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 0.90% against 0.89%).
- Against the market: long side 0.57% a year (Sharpe 0.32), short side 0.31% (Sharpe 0.17; positive = its names lagged the market); long share 65%. Raw: long 6.39%, short -5.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.04% | -0.41 | 0.00 |
| mid | 85% | 0.76% | 0.71 | 0.28 |
| high | 20% | 0.18% | 0.13 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EQT@2004-01-02 | EQT | 0.117% | 13.1% | 2003 |
| STMP@2004-01-02 |  | 0.105% | 11.8% | 1445 |
| NVAX@2004-01-02 | NVAX | -0.085% | -9.6% | 794 |
| APA@2004-01-02 | APA | 0.083% | 9.2% | 1976 |
| ALGN@2004-01-02 | ALGN | 0.082% | 9.2% | 2070 |
| NVDA@2004-01-02 | NVDA | 0.081% | 9.0% | 2054 |
| ATHN@2007-09-20 |  | -0.078% | -8.7% | 1353 |
| AMD@2004-01-02 | AMD | -0.071% | -8.0% | 1380 |
| URI@2004-01-02 | URI | 0.068% | 7.6% | 2004 |
| RFMD@2004-01-02 |  | -0.062% | -7.0% | 263 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-18 | ATHN@2007-09-20 | ATHN | -0.02607 | 24.1% | -0.6271% | -7.0% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01648 | 30.7% | -0.5055% | -5.7% |  |
| 2013-10-18 | ALGN@2004-01-02 | ALGN | 0.01737 | 26.2% | 0.4557% | 5.1% |  |
| 2013-10-23 | APOL@2004-01-02 | APOL | 0.01386 | 28.0% | 0.3878% | 4.3% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00866 | 37.3% | 0.3233% | 3.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00483 | 65.5% | 0.3165% | 3.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00570 | -50.5% | 0.2876% | 3.2% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.01079 | 26.4% | 0.2849% | 3.2% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00655 | -42.7% | 0.2797% | 3.1% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | -0.00812 | 33.7% | -0.2742% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.65

- Top 1% of name-days: 84% of the gross P&L (27% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -4.51% against -4.99%).
- Against the market: long side -4.11% a year (Sharpe -0.62), short side -0.93% (Sharpe -0.14; positive = its names lagged the market); long share 81%. Raw: long 1.53%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | 0.00% | n/a | 0.00 |
| mid | -6% | 0.29% | 0.06 | 0.14 |
| high | 106% | -5.29% | -0.81 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SYMC@2004-01-02 | NLOK | -0.564% | 11.3% | 177 |
| FOSL@2004-01-02 | FOSL | -0.550% | 11.0% | 90 |
| FL@2004-01-02 | FL | -0.536% | 10.7% | 114 |
| DSW@2005-06-29 | DBI | -0.522% | 10.5% | 47 |
| SINA@2004-01-02 | SINA | 0.506% | -10.1% | 126 |
| SFIX@2017-11-17 | SFIX | -0.486% | 9.7% | 11 |
| SPLK@2012-04-19 | SPLK | -0.470% | 9.4% | 137 |
| ROST@2004-01-02 | ROST | -0.443% | 8.9% | 151 |
| GPS@2004-01-02 | GPS | 0.402% | -8.1% | 156 |
| VEEV@2013-10-16 | VEEV | 0.390% | -7.8% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-11 | SYMC@2004-01-02 | SYMC | 0.16997 | -33.1% | -5.6267% | 11.3% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | -0.14088 | 39.2% | -5.5284% | 11.1% |  |
| 2015-03-04 | VEEV@2013-10-16 | VEEV | -0.22892 | -21.3% | 4.8809% | -9.8% |  |
| 2017-11-10 | IMMU@2004-01-02 | IMMU | -0.18627 | 18.8% | -3.4970% | 7.0% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.08831 | -36.5% | -3.2236% | 6.5% |  |
| 2016-05-13 | JWN@2004-01-02 | JWN | -0.23615 | -13.4% | 3.1693% | -6.4% |  |
| 2017-05-11 | DDS@2004-01-02 | DDS | -0.16028 | -17.5% | 2.8042% | -5.6% |  |
| 2016-08-10 | SPWRA@2008-09-30 | SPWR | -0.09226 | -30.2% | 2.7904% | -5.6% |  |
| 2017-08-18 | FL@2004-01-02 | FL | 0.09215 | -27.9% | -2.5734% | 5.2% |  |
| 2021-11-12 | FTCH@2018-09-21 | FTCH | 0.13920 | 17.7% | 2.4583% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.04 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **61,994**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

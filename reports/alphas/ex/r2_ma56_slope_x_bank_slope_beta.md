# r2_ma56_slope_x_bank_slope_beta

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): the catalogue's main: B(SLP3) x (c + 0.5 l), ranked within SIC2 60-67 (its 2,520 and 756 windows capped by the look-back rule).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.43 / -0.57 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.39 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 11% / 39% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0023 / -1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -1.06% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.75 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.46 | -0.82 |
| residual Sharpe after momentum and reversal | -0.43 | -0.84 |
| Sharpe, gross, returns clipped at ±30% | -0.39 | -0.77 |
| rank IC x 100 | -0.06 | -0.14 |
| IC t-stat | -1.34 | -2.28 |
| P&L t-stat, gross, unsmoothed | -1.51 | -2.63 |
| Sharpe, gross, best-net half-life | -0.37 | -0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.94 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.37 | **-0.43** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.46 | -0.57 | 0.03 | 0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.06 | 0.05 | -0.17 | 0.15 | -0.12 | 0.02 | -0.08 | -0.05 | -0.01 | 0.02 | -0.08 | 0.00 | -0.09 | -0.02 | 0.08 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.46 | -2.28% | 1.00% | 7.9% |
| 2 | -0.92 | -0.48 | -2.03% | 0.73% | 5.8% |
| 5 | -1.02 | -0.63 | -2.26% | 0.62% | 4.9% |
| 10 | -0.95 | -0.59 | -2.09% | 0.53% | 4.2% |
| 20 | -0.79 | -0.48 | -1.71% | 0.42% | 3.3% |
| 40 | -0.68 | -0.39 | -1.43% | 0.36% | 2.9% |
| 60 | -0.65 | -0.37 | -1.31% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.04 | -0.08 | -0.10 | -0.13 | -0.12 | -0.09 | -0.09 | -0.11 | -0.13 | -0.12 | -0.12 | -0.09 | -0.10 | -0.08 | -0.08 | -0.08 | -0.08 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -0.13 | -0.39 | -0.16 | -0.60 | -0.13 | -0.39 |
| 2013 | 0.39 | -0.53 | -0.93 | 1.07 | 0.25 | -0.53 | -0.93 |
| 2014 | -0.09 | 1.55 | 1.18 | 0.15 | -1.07 | 1.55 | 1.18 |
| 2015 | -0.19 | -0.71 | -1.09 | -1.37 | -2.38 | -0.71 | -1.09 |
| 2016 | -0.27 | -1.39 | -1.63 | -1.45 | -1.79 | -1.39 | -1.63 |
| 2017 | 0.06 | -0.64 | -1.04 | 0.78 | 0.19 | -0.64 | -1.04 |
| 2018 | 0.14 | 0.04 | -0.26 | 0.37 | -0.21 | 0.04 | -0.26 |
| 2019 | -0.13 | 0.14 | -0.13 | -0.27 | -0.68 | 0.14 | -0.13 |
| 2020 | -0.12 | -0.78 | -1.00 | -1.30 | -1.68 | -0.78 | -1.00 |
| 2021 | -0.22 | -0.46 | -0.68 | -0.52 | -0.87 | -0.46 | -0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.37

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.78% against -0.74%).
- Against the market: long side 0.31% a year (Sharpe 0.06), short side -1.06% (Sharpe -0.22; positive = its names lagged the market); long share -41%. Raw: long 8.19%, short -8.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.19% | -0.14 | 0.40 |
| mid | 62% | -0.46% | -0.33 | 0.33 |
| high | 12% | -0.09% | -0.07 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZION@2004-01-02 | ZION | -0.187% | 25.2% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.173% | -23.3% | 2517 |
| COWN@2006-07-13 | COWN | -0.151% | 20.3% | 442 |
| MOH@2004-01-02 | MOH | 0.139% | -18.7% | 2517 |
| FII@2004-01-02 | FHI | -0.138% | 18.5% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.130% | -17.4% | 2517 |
| FITB@2004-01-02 | FITB | -0.128% | 17.2% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.123% | 16.5% | 2412 |
| TCBI@2004-01-02 | TCBI | -0.119% | 16.0% | 2517 |
| MWD@2004-01-02 | MS | 0.115% | -15.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00721 | 92.6% | 0.6673% | -9.0% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01032 | 47.8% | 0.4935% | -6.6% |  |
| 2020-03-13 | AMTD@2004-01-02 | AMTD | -0.02176 | 19.2% | -0.4181% | 5.6% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00789 | 44.0% | -0.3475% | 4.7% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00666 | 50.4% | 0.3358% | -4.5% |  |
| 2020-03-19 | FNB@2004-01-02 | FNB | 0.01251 | 26.4% | 0.3306% | -4.5% |  |
| 2020-03-19 | WTFC@2004-01-02 | WTFC | -0.01267 | 24.4% | -0.3086% | 4.2% |  |
| 2020-03-12 | AMTD@2004-01-02 | AMTD | -0.02181 | -13.9% | 0.3038% | -4.1% |  |
| 2020-03-09 | AMTD@2004-01-02 | AMTD | -0.02233 | -13.5% | 0.3017% | -4.1% |  |
| 2020-03-09 | CIT@2009-12-10 | CIT | -0.01253 | -23.9% | 0.2995% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.46

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -1.10% against -1.03%).
- Against the market: long side 0.10% a year (Sharpe 0.02), short side -1.13% (Sharpe -0.24; positive = its names lagged the market); long share -10%. Raw: long 7.97%, short -9.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | 0.14% | 0.09 | 0.39 |
| mid | 71% | -0.73% | -0.48 | 0.33 |
| high | 42% | -0.44% | -0.28 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EWBC@2004-01-02 | EWBC | 0.201% | -19.6% | 2517 |
| ZION@2004-01-02 | ZION | -0.174% | 16.9% | 2517 |
| FII@2004-01-02 | FHI | -0.172% | 16.7% | 2517 |
| FITB@2004-01-02 | FITB | -0.160% | 15.6% | 2517 |
| AVZ@2004-01-02 | IVZ | 0.139% | -13.5% | 2517 |
| SIVB@2004-01-02 | SIVB | 0.131% | -12.8% | 2517 |
| COWN@2006-07-13 | COWN | -0.128% | 12.5% | 442 |
| AIG@2004-01-02 | AIG | -0.124% | 12.0% | 2517 |
| BPOP@2004-01-02 | BPOP | -0.123% | 12.0% | 2412 |
| FBC@2004-01-02 | FBC | -0.123% | 12.0% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00687 | 92.6% | 0.6366% | -6.2% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01175 | 47.9% | 0.5635% | -5.5% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01035 | 47.8% | 0.4950% | -4.8% |  |
| 2020-12-03 | WDR@2004-01-02 | WDR | 0.00625 | 50.4% | 0.3150% | -3.1% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | 0.00793 | 37.3% | 0.2959% | -2.9% |  |
| 2018-01-22 | VR@2007-07-25 | VR | -0.00657 | 44.0% | -0.2892% | 2.8% |  |
| 2020-03-18 | ECPG@2004-01-02 | ECPG | 0.00744 | -38.7% | -0.2880% | 2.8% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | 0.00526 | -54.7% | -0.2880% | 2.8% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00643 | -42.9% | -0.2757% | 2.7% |  |
| 2016-02-12 | LPLA@2010-11-18 | LPLA | -0.00732 | -34.7% | 0.2538% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.15 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **73,187**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

# r2_in5_buy_breadth__xsame

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; without purchases that another insider of the issuer reported at the same trade date and price (group purchases in an offering or placement); NB / sqrt(ROSTER + 1) where NB >= 2; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.14** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.08 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1102% / 34% / -121% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0050 / 1.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.59% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.02% / 0.00% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.14 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.14 | 0.04 |
| residual Sharpe after momentum and reversal | -0.08 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.08 |
| rank IC x 100 | 0.38 | 0.11 |
| IC t-stat | 1.98 | 0.81 |
| P&L t-stat, gross, unsmoothed | -0.45 | 0.11 |
| Sharpe, gross, best-net half-life | -0.43 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.14 | **-0.08** | -0.19 | 0.06 | 0.13 |
| unsmoothed (h0) | -0.14 | -0.08 | -0.19 | 0.06 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.19 | -0.18 | -0.08 | 0.05 | 0.00 | -0.52 | -0.08 | -0.34 | -0.05 | 0.33 | 0.40 | 0.33 | 0.42 | -0.21 | 0.46 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | -0.14 | -2.24% | 1.66% | 13.1% |
| 2 | -0.91 | -0.36 | -2.30% | 1.15% | 9.1% |
| 5 | -0.89 | -0.46 | -2.23% | 0.84% | 6.7% |
| 10 | -0.84 | -0.48 | -2.05% | 0.62% | 4.9% |
| 20 | -0.79 | -0.48 | -1.89% | 0.49% | 3.9% |
| 40 | -0.73 | -0.45 | -1.69% | 0.39% | 3.1% |
| 60 | -0.70 | -0.43 | -1.59% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.32 | 0.32 | 0.34 | 0.36 | 0.39 | 0.47 | 0.52 | 0.51 | 0.46 | 0.51 | 0.49 | 0.50 | 0.57 | 0.55 | 0.57 | 0.49 | 0.51 | 0.50 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.56 | -0.47 | 0.56 | -0.47 | -0.06 | -0.41 |
| 2013 | 0.55 | 0.95 | 0.05 | 0.95 | 0.05 | 0.32 | -0.01 |
| 2014 | 0.62 | -1.22 | -2.10 | -1.22 | -2.10 | -1.68 | -2.00 |
| 2015 | -0.08 | -1.29 | -1.89 | -1.29 | -1.89 | -1.71 | -1.93 |
| 2016 | -0.54 | 0.54 | -0.11 | 0.54 | -0.11 | 1.21 | 0.93 |
| 2017 | 0.44 | -0.31 | -1.05 | -0.31 | -1.05 | -0.39 | -0.71 |
| 2018 | 0.62 | -0.93 | -1.73 | -0.93 | -1.73 | -0.90 | -1.20 |
| 2019 | 1.04 | 1.07 | 0.21 | 1.07 | 0.21 | 0.92 | 0.66 |
| 2020 | 0.62 | -0.91 | -1.51 | -0.91 | -1.51 | -0.86 | -1.07 |
| 2021 | 0.34 | 0.70 | -0.02 | 0.70 | -0.02 | -0.68 | -0.95 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.14

- Top 1% of name-days: -1102% of the gross P&L (34% of the absolute contributions); top 10 names: -121%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.10% against -0.35%).
- Against the market: long side -0.53% a year (Sharpe -0.15), short side 0.17% (Sharpe 0.08; positive = its names lagged the market); long share 146%. Raw: long 7.34%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -61% | 0.21% | 0.14 | 0.34 |
| mid | 117% | -0.41% | -0.25 | 0.31 |
| high | 44% | -0.16% | -0.12 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.163% | -46.3% | 2099 |
| ZONA@2004-01-02 | RPRX | -0.143% | 40.6% | 632 |
| UNT@2004-01-02 | UNT | -0.123% | 34.9% | 1815 |
| MTDR@2012-02-02 | MTDR | 0.121% | -34.6% | 1850 |
| VRX@2004-01-02 | BHC | 0.113% | -32.3% | 2326 |
| BBBY@2004-01-02 | BBBY | 0.109% | -31.1% | 2305 |
| CNX@2004-01-02 | CNX | 0.093% | -26.5% | 1905 |
| ESPR@2013-06-26 | ESPR | 0.092% | -26.3% | 1645 |
| VOG@2011-03-01 | EOX | -0.084% | 24.0% | 103 |
| PRSP@2004-01-02 | PB | 0.081% | -22.9% | 2326 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.01127 | 62.1% | 0.6999% | -19.9% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.02299 | -27.7% | -0.6376% | 18.2% |  |
| 2015-04-27 | VCG@2005-02-09 | WIN | 0.01599 | 35.5% | 0.5676% | -16.2% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01273 | -44.1% | -0.5611% | 16.0% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.01598 | -34.4% | -0.5500% | 15.7% |  |
| 2019-07-30 | CNX@2004-01-02 | CNX | 0.01923 | 26.3% | 0.5064% | -14.4% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.01351 | -36.0% | -0.4864% | 13.9% |  |
| 2016-04-22 | AVII@2004-01-02 | SRPT | 0.01331 | 35.7% | 0.4748% | -13.5% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.01640 | 28.4% | 0.4658% | -13.3% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00602 | 67.6% | 0.4068% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.37 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **32,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

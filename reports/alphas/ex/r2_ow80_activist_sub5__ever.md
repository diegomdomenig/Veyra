# r2_ow80_activist_sub5__ever

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; no 13D/G by the filer on the name in the window.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.21 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.19 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1217% / 37% / -451% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -1.12 |
| IC t-stat (Newey-West, 10 lags) | -3.79 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0049 / 0.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.39 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | 0.04 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | -0.44 | -0.22 |
| residual Sharpe after momentum and reversal | -0.21 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.19 | 0.03 |
| rank IC x 100 | -0.61 | -0.04 |
| IC t-stat | -3.79 | -0.28 |
| P&L t-stat, gross, unsmoothed | -1.39 | -0.70 |
| Sharpe, gross, best-net half-life | -0.16 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.12 |
| best-net half-life | 60 | 20 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.16 | **-0.21** | -0.05 | 0.08 | 0.02 |
| unsmoothed (h0) | -0.44 | -0.45 | -0.08 | 0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.07 | 0.07 | -0.05 | 0.11 | -0.10 | -0.09 | -0.05 | 0.06 | -0.01 | 0.13 | 0.09 | 0.16 | -0.00 | 0.07 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.44 | -2.24% | 0.56% | 4.4% |
| 2 | -0.58 | -0.36 | -1.87% | 0.47% | 3.7% |
| 5 | -0.51 | -0.30 | -1.62% | 0.43% | 3.4% |
| 10 | -0.45 | -0.24 | -1.40% | 0.40% | 3.2% |
| 20 | -0.40 | -0.20 | -1.20% | 0.36% | 2.9% |
| 40 | -0.37 | -0.17 | -1.03% | 0.32% | 2.5% |
| 60 | -0.37 | -0.16 | -0.96% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.62 | -0.61 | -0.65 | -0.65 | -0.65 | -0.64 | -0.64 | -0.65 | -0.62 | -0.64 | -0.64 | -0.61 | -0.62 | -0.60 | -0.60 | -0.62 | -0.61 | -0.62 | -0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | 0.30 | 0.07 | -0.49 | -0.73 | 0.30 | 0.07 |
| 2013 | -0.49 | 1.43 | 1.18 | 1.15 | 0.87 | 1.43 | 1.18 |
| 2014 | -0.58 | -0.11 | -0.37 | -0.53 | -0.83 | -0.11 | -0.37 |
| 2015 | -0.70 | -1.67 | -1.92 | -1.68 | -1.99 | -1.67 | -1.92 |
| 2016 | -0.58 | 0.28 | 0.09 | -0.55 | -0.76 | 0.28 | 0.09 |
| 2017 | -0.50 | -1.77 | -2.01 | -1.13 | -1.39 | -1.77 | -2.01 |
| 2018 | -0.41 | -0.20 | -0.42 | -1.11 | -1.37 | -0.20 | -0.42 |
| 2019 | -0.38 | -0.93 | -1.14 | -1.41 | -1.66 | -0.93 | -1.14 |
| 2020 | -1.28 | 0.30 | 0.13 | 0.59 | 0.37 | 0.30 | 0.13 |
| 2021 | -0.40 | 0.33 | 0.13 | 0.05 | -0.18 | 0.33 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.16

- Top 1% of name-days: -1217% of the gross P&L (37% of the absolute contributions); top 10 names: -451%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.47% against -0.41%).
- Against the market: long side -0.07% a year (Sharpe -0.03), short side -0.33% (Sharpe -0.28; positive = its names lagged the market); long share 18%. Raw: long 7.77%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 216% | -0.89% | -0.53 | 0.21 |
| mid | 79% | -0.33% | -0.20 | 0.29 |
| high | -194% | 0.81% | 0.41 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.296% | -71.4% | 2517 |
| VG@2006-05-24 | VG | 0.293% | -70.6% | 1490 |
| HPQ@2004-01-02 | HPQ | 0.283% | -68.4% | 2517 |
| MGG@2004-01-02 | MGM | 0.279% | -67.3% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.207% | -49.9% | 2266 |
| URI@2004-01-02 | URI | 0.195% | -47.1% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.188% | 45.3% | 881 |
| BK@2004-01-02 | BK | 0.186% | -45.0% | 2517 |
| SQ@2015-11-19 | SQ | 0.166% | -40.0% | 1279 |
| ACM@2007-05-10 | ACM | 0.152% | -36.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01681 | 92.8% | 1.5596% | -37.7% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.03050 | 27.0% | 0.8236% | -19.9% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.02144 | 33.1% | 0.7099% | -17.1% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01577 | -44.6% | -0.7039% | 17.0% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.02061 | -33.6% | -0.6928% | 16.7% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01917 | 34.4% | 0.6603% | -15.9% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01348 | 48.9% | 0.6589% | -15.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00768 | 83.9% | 0.6441% | -15.6% |  |
| 2020-11-09 | PETD@2004-01-02 | PDCE | 0.02668 | 22.0% | 0.5873% | -14.2% |  |
| 2014-08-13 | SEAS@2013-04-19 | SEAS | 0.01765 | -32.9% | -0.5799% | 14.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: -334% of the gross P&L (45% of the absolute contributions); top 10 names: -135%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.45% against -1.43%).
- Against the market: long side -0.91% a year (Sharpe -0.27), short side -0.54% (Sharpe -0.38; positive = its names lagged the market); long share 63%. Raw: long 6.97%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 126% | -1.80% | -0.96 | 0.22 |
| mid | 2% | -0.03% | -0.01 | 0.30 |
| high | -28% | 0.40% | 0.17 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.251% | -17.6% | 2517 |
| ACM@2007-05-10 | ACM | 0.209% | -14.6% | 2517 |
| VG@2006-05-24 | VG | 0.202% | -14.1% | 1490 |
| URI@2004-01-02 | URI | 0.199% | -13.9% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.195% | -13.7% | 2266 |
| USFD@2016-05-26 | USFD | 0.193% | -13.5% | 1155 |
| HAR@2004-01-02 |  | 0.176% | -12.3% | 1321 |
| AMG@2004-01-02 | AMG | 0.176% | -12.3% | 2517 |
| LVLT@2004-01-02 |  | 0.167% | -11.6% | 1490 |
| KBR@2006-11-16 | KBR | 0.161% | -11.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.02039 | 92.8% | 1.8916% | -13.2% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02973 | 40.9% | 1.2146% | -8.5% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.02342 | -48.2% | -1.1296% | 7.9% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.03051 | 34.4% | 1.0508% | -7.4% |  |
| 2020-09-10 | PETD@2004-01-02 | PDCE | 0.04915 | -21.3% | -1.0455% | 7.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01290 | 74.6% | 0.9625% | -6.7% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.02124 | -42.7% | -0.9075% | 6.4% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.02561 | 33.1% | 0.8481% | -5.9% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.02469 | -33.6% | -0.8298% | 5.8% |  |
| 2020-11-09 | USFD@2016-05-26 | USFD | 0.02839 | 28.9% | 0.8217% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.57 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **71,451**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

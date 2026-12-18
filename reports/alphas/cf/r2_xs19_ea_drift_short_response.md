# r2_xs19_ea_drift_short_response

SEC seasonal surprise S (XS18's mean z of a new eps_sue / revenue_sue) from a+3, conf = -sign(S) rk(AS), AS = mean abnormal FINRA short ratio Z_63(q*) over the trade dates a .. a+2; S (1 + 2 conf), decayed over 30 sessions (catalogue (a)).

Family XS, catalogue idea XS19; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.39** |
| Sharpe, gross, unsmoothed | -0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.51 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.33 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 296% / 23% / 125% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.32 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -2.43% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.20% / -0.59% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.39 | -0.65 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.39 | -0.68 |
| residual Sharpe after momentum and reversal | -0.51 | -0.82 |
| Sharpe, gross, returns clipped at ±30% | -0.33 | -0.55 |
| rank IC x 100 | 0.30 | 0.12 |
| IC t-stat | 2.26 | 0.84 |
| P&L t-stat, gross, unsmoothed | -0.57 | -0.98 |
| Sharpe, gross, best-net half-life | -0.64 | -0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.87 | -0.83 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.39 | **-0.51** | 0.22 | 0.06 | 0.10 |
| unsmoothed (h0) | -0.39 | -0.51 | 0.22 | 0.06 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | 0.05 | 0.16 | 0.22 | -0.05 | -0.11 | 0.31 | -0.03 | 0.18 | 0.07 | -0.39 | -0.47 | -0.10 | -0.32 | 0.45 | 0.56 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.39 | -4.54% | 2.90% | 23.0% |
| 2 | -1.22 | -0.59 | -3.98% | 1.81% | 14.4% |
| 5 | -1.17 | -0.68 | -3.44% | 1.19% | 9.5% |
| 10 | -0.96 | -0.59 | -2.65% | 0.77% | 6.1% |
| 20 | -0.90 | -0.61 | -2.47% | 0.54% | 4.3% |
| 40 | -0.90 | -0.66 | -2.51% | 0.43% | 3.4% |
| 60 | -0.87 | -0.64 | -2.43% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.32 | 0.28 | 0.25 | 0.18 | 0.25 | 0.28 | 0.15 | 0.15 | 0.09 | 0.15 | 0.11 | 0.09 | 0.07 | 0.08 | 0.06 | 0.10 | 0.13 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.39 | 0.18 | -0.68 | 0.18 | -0.68 | -1.01 | -1.24 |
| 2023 | 0.22 | -1.03 | -1.96 | -1.03 | -1.96 | -0.24 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.39

- Top 1% of name-days: 296% of the gross P&L (23% of the absolute contributions); top 10 names: 125%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.17% against -1.39%).
- Against the market: long side -0.84% a year (Sharpe -0.23), short side -0.59% (Sharpe -0.18; positive = its names lagged the market); long share 59%. Raw: long 0.08%, short -1.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | -0.23% | -0.12 | 0.30 |
| mid | 35% | -0.49% | -0.24 | 0.31 |
| high | 48% | -0.67% | -0.31 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.596% | 42.8% | 238 |
| DCT@2020-08-14 | DCT | -0.572% | 41.1% | 150 |
| AZZ@2004-01-02 | AZZ | 0.491% | -35.3% | 240 |
| CLSK@2020-01-24 | CLSK | -0.425% | 30.5% | 111 |
| VERI@2017-05-12 | VERI | -0.405% | 29.1% | 90 |
| FCEL@2004-01-02 | FCEL | 0.363% | -26.1% | 50 |
| AI@2020-12-09 | AI | -0.312% | 22.5% | 222 |
| JBL@2004-01-02 | JBL | 0.310% | -22.3% | 240 |
| RH@2012-11-02 | RH | -0.304% | 21.9% | 237 |
| APPY@2007-08-28 | RIOT | -0.293% | 21.1% | 222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-18 | AZZ@2004-01-02 | AZZ | 0.04943 | 7.4% | 0.3644% | -13.2% |  |
| 2022-04-29 | VERI@2017-05-12 | VERI | 0.01679 | -21.7% | -0.3641% | 13.2% |  |
| 2022-10-21 | MU@2004-01-02 | MU | -0.07881 | 4.4% | -0.3449% | 12.5% |  |
| 2022-01-13 | BBBY@2004-01-02 | BBBY | -0.03689 | 9.3% | -0.3416% | 12.4% |  |
| 2022-10-21 | JBL@2004-01-02 | JBL | 0.07034 | 4.7% | 0.3334% | -12.1% |  |
| 2022-01-18 | AVII@2004-01-02 | SRPT | 0.04662 | -7.0% | -0.3265% | 11.8% |  |
| 2023-10-18 | APLD@2022-04-13 | APLD | 0.02879 | -11.1% | -0.3191% | 11.5% |  |
| 2022-01-24 | BBBY@2004-01-02 | BBBY | -0.03798 | 8.3% | -0.3165% | 11.5% |  |
| 2022-01-24 | APLS@2017-11-09 | APLS | -0.03238 | 9.4% | -0.3032% | 11.0% |  |
| 2023-10-12 | PHR@2019-07-18 | PHR | 0.03268 | -9.1% | -0.2984% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.20 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **2,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

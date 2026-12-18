# r2_xs21_ea_insider_contra_response

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); contra buys (R < 0) x = ln(1 + bps of mcap) (1 + |EAR2| / sigma63 / 3); abnormal sales (IS_15 above its seasonal mean) after R > 0, x = -ln(1 + bps) / 2; DEC(x, 40) summed over owners (catalogue (b)).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 543% / 23% / 32% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.77 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 88% |
| event IC (scored names only), mean / t-stat | -0.0071 / -3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.09% / -0.33% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.25 |
| residual Sharpe after momentum and reversal | 0.46 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.20 |
| rank IC x 100 | 0.37 | 0.15 |
| IC t-stat | 2.77 | 1.49 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.77 |
| Sharpe, gross, best-net half-life | -0.12 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.63 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.46** | -0.29 | 0.04 | 0.44 |
| unsmoothed (h0) | 0.15 | 0.46 | -0.29 | 0.04 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.19 | -0.12 | -0.06 | 0.04 | 0.08 | -0.72 | -0.05 | -0.36 | -0.18 | 0.36 | 0.36 | 0.25 | 0.30 | -0.28 | 0.63 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.15 | -1.40% | 1.46% | 11.6% |
| 2 | -0.70 | -0.07 | -1.40% | 1.01% | 8.0% |
| 5 | -0.62 | -0.13 | -1.26% | 0.75% | 6.0% |
| 10 | -0.52 | -0.12 | -1.07% | 0.58% | 4.6% |
| 20 | -0.45 | -0.12 | -0.96% | 0.46% | 3.7% |
| 40 | -0.46 | -0.17 | -1.01% | 0.38% | 3.0% |
| 60 | -0.50 | -0.23 | -1.10% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.32 | 0.29 | 0.30 | 0.25 | 0.20 | 0.21 | 0.25 | 0.27 | 0.29 | 0.26 | 0.29 | 0.26 | 0.26 | 0.24 | 0.23 | 0.22 | 0.25 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.94 | -0.16 | 0.94 | -0.16 | 0.23 | -0.23 |
| 2013 | 0.77 | 0.53 | -0.79 | 0.53 | -0.79 | 0.95 | 0.42 |
| 2014 | 0.57 | -0.10 | -1.27 | -0.10 | -1.27 | 0.11 | -0.39 |
| 2015 | 0.66 | -1.01 | -1.87 | -1.01 | -1.87 | -1.47 | -1.80 |
| 2016 | -0.42 | 1.17 | 0.18 | 1.17 | 0.18 | 1.80 | 1.45 |
| 2017 | 0.18 | -0.47 | -1.59 | -0.47 | -1.59 | -0.67 | -1.13 |
| 2018 | 0.17 | -0.41 | -1.46 | -0.41 | -1.46 | -0.72 | -1.09 |
| 2019 | 0.62 | 1.74 | 0.88 | 1.74 | 0.88 | 0.94 | 0.60 |
| 2020 | 0.63 | 0.38 | -0.12 | 0.38 | -0.12 | -0.26 | -0.47 |
| 2021 | -0.02 | -0.99 | -1.72 | -0.99 | -1.72 | -1.40 | -1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 543% of the gross P&L (23% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.25% against 0.31%).
- Against the market: long side 0.32% a year (Sharpe 0.23), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 99%. Raw: long 8.19%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 160% | 0.50% | 0.49 | 0.31 |
| mid | -150% | -0.47% | -0.42 | 0.33 |
| high | 90% | 0.28% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMWD@2004-01-02 | AMWD | 0.062% | 19.7% | 1595 |
| SPWH@2014-04-17 | SPWH | -0.049% | -15.8% | 464 |
| FOSL@2004-01-02 | FOSL | 0.047% | 15.0% | 2053 |
| GMS@2016-05-26 | GMS | -0.045% | -14.4% | 1090 |
| THO@2004-01-02 | THO | 0.043% | 13.9% | 2517 |
| CONN@2004-01-02 | CONN | 0.042% | 13.5% | 1970 |
| FLWS@2004-01-02 | FLWS | 0.040% | 12.9% | 588 |
| APOL@2004-01-02 |  | 0.040% | 12.8% | 1298 |
| ROG@2004-01-02 | ROG | -0.040% | -12.7% | 2517 |
| CUBI@2013-05-16 | CUBI | -0.040% | -12.7% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00793 | -48.4% | 0.3840% | 12.3% |  |
| 2021-02-02 | VRNT@2004-01-02 | VRNT | -0.01004 | -32.9% | 0.3300% | 10.6% |  |
| 2015-07-22 | CZR@2012-02-08 | CZR | -0.00800 | -40.6% | 0.3253% | 10.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00284 | -92.8% | 0.2633% | 8.4% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00237 | 95.1% | 0.2252% | 7.2% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | 0.00552 | 39.7% | 0.2195% | 7.0% |  |
| 2014-10-20 | KMRT@2004-01-02 | SHLD | 0.00879 | 23.1% | 0.2027% | 6.5% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.00572 | -34.4% | -0.1967% | -6.3% |  |
| 2017-01-25 | VIVO@2004-01-02 | VIVO | 0.00883 | -22.2% | -0.1959% | -6.3% |  |
| 2020-10-29 | HOME@2016-08-04 | HOME | 0.00862 | -22.3% | -0.1924% | -6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.23 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **43,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.

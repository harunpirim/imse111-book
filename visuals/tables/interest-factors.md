| You know | You want | Factor | Formula | Value | Spreadsheet |
|:--|:--|:--|:--|--:|:--|
| $P$ now | $F$ later | $(F/P, i, n)$ | $(1+i)^n$ | 1.6105 | `=FV(i, n, 0, -P)` |
| $F$ later | $P$ now | $(P/F, i, n)$ | $\dfrac{1}{(1+i)^n}$ | 0.6209 | `=PV(i, n, 0, -F)` |
| $A$ each period | $F$ later | $(F/A, i, n)$ | $\dfrac{(1+i)^n - 1}{i}$ | 6.1051 | `=FV(i, n, -A)` |
| $F$ later | $A$ each period | $(A/F, i, n)$ | $\dfrac{i}{(1+i)^n - 1}$ | 0.1638 | `=PMT(i, n, 0, -F)` |
| $A$ each period | $P$ now | $(P/A, i, n)$ | $\dfrac{(1+i)^n - 1}{i(1+i)^n}$ | 3.7908 | `=PV(i, n, -A)` |
| $P$ now | $A$ each period | $(A/P, i, n)$ | $\dfrac{i(1+i)^n}{(1+i)^n - 1}$ | 0.2638 | `=PMT(i, n, -P)` |

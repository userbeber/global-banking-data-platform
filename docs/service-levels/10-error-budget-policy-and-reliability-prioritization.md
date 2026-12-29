# 10 — Error-Budget Policy and Reliability Prioritization

## 1. Purpose

An error budget balances delivery speed with service reliability. It is a decision tool, not permission to consume reliability indiscriminately.

## 2. Proposed policy states

| State | Condition | Expected response |
|---|---|---|
| Healthy | Less than 50% of window budget consumed and no critical reliability trend | Normal change policy; continue monitoring |
| Caution | 50–99% consumed or burn rate indicates likely exhaustion | Review risky releases, prioritize reliability backlog and increase review frequency |
| Exhausted | 100% or more consumed | Pause non-essential high-risk releases for the affected service; focus on remediation, unless an approved critical security/regulatory fix must proceed |

The percentages are policy proposals and may be refined by service governance.

## 3. Burn rate

`burn_rate = observed_bad_event_ratio / allowed_bad_event_ratio` over the same interval. A burn rate of 2 means errors are accruing twice as fast as the SLO permits. Use multiple alert windows to detect both fast burns and slow sustained degradation.

## 4. Release decisions

When budget is exhausted, the Technical Service Owner and Product Owner jointly decide release restrictions. Emergency security fixes, data-loss prevention and legally required remediation must not be blocked automatically. Document risk acceptance and rollback plans.

## 5. Review cadence

- Daily: critical SLO breaches and active incidents.
- Weekly: error-budget trend, top dependencies and corrective actions.
- Monthly: service review, SLO attainment, incident and change failure analysis.
- Quarterly: tier, target, cost and risk review.

## 6. Anti-patterns

Do not reset the error budget by changing SLOs after an incident; do not exclude outages retroactively without approval; do not optimize a vanity infrastructure metric at the expense of consumer outcomes; do not set a target so high that it costs more than the business value it protects.

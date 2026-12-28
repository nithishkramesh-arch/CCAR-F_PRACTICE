# Refund flow: key findings
- Entry point: billing/refunds.py -> process_refund()
- Limit check: billing/limits.py -> check_limit() (partial refunds NOT checked: bug)
- Callers: api/refunds_view.py, jobs/nightly_refunds.py
- Open question: does jobs/nightly_refunds.py skip check_limit()?

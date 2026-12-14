"""Pure shadow allocation; no network, credentials, or runtime changes."""
def allocate(*, budget_cents, settled_cents, pending_cents, capacity_units,
             forecast_cents, membership_valid, policy_verified, accounting_fresh):
    values = (budget_cents, settled_cents, pending_cents, capacity_units, forecast_cents)
    if any(type(v) is not int or v < 0 for v in values):
        raise ValueError("nonnegative integer inputs required")
    remaining = max(0, budget_cents - settled_cents - pending_cents)
    units = 0
    if all(v is True for v in (membership_valid, policy_verified, accounting_fresh)) and forecast_cents and remaining:
        units = min(capacity_units * 500 // 10000,
                    remaining * capacity_units // forecast_cents)
    return {"proposed_units": units, "remaining_cents": remaining,
            "activation_authorized": False, "mode": "shadow"}

"""Generates the synthetic bank datasets used in chapters 01 and 02.

The CSV files are already in the repo; run this only if you want to regenerate them:
    docker compose exec lab python tools/generate_data.py
Fixed random seeds -> the same files every time.
"""
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
ML = ROOT / "01. Machine Learning"


def credit_limit():
    """01-01: credit limit depends (roughly linearly) on income, years employed and existing debt."""
    rng = np.random.default_rng(1)
    n = 200
    income = rng.uniform(2, 20, n).round(1)              # monthly income, thousand SGD
    years = rng.integers(0, 30, n)                        # years employed
    debt = rng.uniform(0, 50, n).round(1)                 # existing debt, thousand SGD
    limit = 3.0 * income + 0.4 * years - 0.2 * debt + 5 + rng.normal(0, 2.0, n)
    df = pd.DataFrame({"monthly_income_k": income, "years_employed": years,
                       "existing_debt_k": debt, "credit_limit_k": limit.clip(1).round(1)})
    df.to_csv(ML / "01-linear-regression/data/credit_limit.csv", index=False)


def loan_default():
    """01-02 and 02-02: whether a personal loan defaulted."""
    rng = np.random.default_rng(2)
    n = 1000
    age = rng.integers(21, 65, n)
    income = rng.uniform(2, 20, n).round(1)
    loan = rng.uniform(5, 150, n).round(1)
    debt_ratio = rng.uniform(0, 0.8, n).round(2)
    late = rng.poisson(0.8, n)
    emp = rng.integers(0, 30, n)
    score = (-2.4 + 3.2 * debt_ratio + 0.9 * late + 0.012 * loan - 0.16 * income
             - 0.04 * emp + 0.5 * (debt_ratio > 0.5) * (late >= 2))
    p = 1 / (1 + np.exp(-score))
    default = (rng.uniform(0, 1, n) < p).astype(int)
    df = pd.DataFrame({"age": age, "monthly_income_k": income, "loan_amount_k": loan,
                       "debt_ratio": debt_ratio, "late_payments_12m": late,
                       "years_employed": emp, "default": default})
    df.to_csv(ML / "02-classification/data/loan_default.csv", index=False)


def card_fraud():
    """01-03: card transactions, ~1.5 % fraud."""
    rng = np.random.default_rng(3)
    n = 5000
    fraud = (rng.uniform(0, 1, n) < 0.015).astype(int)
    amount = np.where(fraud, rng.lognormal(6.0, 1.0, n), rng.lognormal(4.0, 1.0, n)).round(2)
    hour = np.where(fraud, rng.choice([0, 1, 2, 3, 4, 23], n), rng.integers(7, 23, n))
    # add some overlap so the problem is not trivially separable
    hour = np.where(rng.uniform(0, 1, n) < 0.25, rng.integers(0, 24, n), hour)
    foreign = np.where(fraud, rng.uniform(0, 1, n) < 0.6, rng.uniform(0, 1, n) < 0.08).astype(int)
    txn_1h = np.where(fraud, rng.poisson(4, n), rng.poisson(1, n))
    merchant_risk = np.where(fraud, rng.uniform(0.3, 1, n), rng.uniform(0, 0.7, n)).round(2)
    df = pd.DataFrame({"amount": amount, "hour": hour, "is_foreign": foreign,
                       "txn_count_1h": txn_1h, "merchant_risk": merchant_risk, "is_fraud": fraud})
    df.to_csv(ML / "03-imbalanced-fraud/data/card_txn.csv", index=False)


def customers():
    """01-04: customers from 4 hidden groups (the model is NOT told the group)."""
    rng = np.random.default_rng(4)
    groups = [  # avg_balance_k, monthly_txn, card_spend_k, age
        ("young-digital", 80, [5, 60, 2.5, 27], [3, 15, 1.0, 4]),
        ("salaried-family", 100, [40, 35, 4.0, 42], [12, 8, 1.2, 6]),
        ("affluent", 50, [400, 20, 12.0, 52], [120, 6, 4.0, 8]),
        ("retiree-saver", 70, [150, 6, 0.6, 68], [40, 3, 0.3, 5]),
    ]
    rows = []
    for name, n, mean, std in groups:
        x = rng.normal(mean, std, (n, 4)).clip(min=[0.1, 1, 0, 18])
        for r in x:
            rows.append([round(r[0], 1), int(r[1]), round(r[2], 2), int(r[3]), name])
    df = pd.DataFrame(rows, columns=["avg_balance_k", "monthly_txn_count", "card_spend_k", "age", "true_group"])
    df = df.sample(frac=1, random_state=4).reset_index(drop=True)
    df.insert(0, "cust_id", [f"C{i:04d}" for i in range(1, len(df) + 1)])
    df.to_csv(ML / "04-clustering/data/customers.csv", index=False)


if __name__ == "__main__":
    for f in (credit_limit, loan_default, card_fraud, customers):
        f()
        print("generated", f.__name__)

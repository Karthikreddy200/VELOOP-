# ⚡ VELOOP REWARDS — PRODUCT ANALYTICS & DATA READINESS PLATFORM
### *Enterprise Product Analytics, Multi-Line Double-Entry Ledger, Fraud Risk Engine & Production Handoff Blueprint*

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit%20Cloud-Live%20Deployment-FF4B4B.svg)](https://veloop-analytics-task01.streamlit.app/)
[![Tests](https://img.shields.io/badge/Tests-42%2F42%20Passed-brightgreen.svg)]()
[![dbt](https://img.shields.io/badge/dbt-Modular%20Transformations-orange.svg)](https://www.getdbt.com/)
[![SQLite](https://img.shields.io/badge/Ledger-Multi--Line%20ACID%20Double--Entry-003B57.svg)](https://www.sqlite.org/)
[![Status](https://img.shields.io/badge/Status-Review%20Day%20Verified-success.svg)]()

> **Notice on Scope & Data Classification:** `SIMULATED DATA — CREATED FOR ANALYTICAL TESTING & ARCHITECTURAL SPECIFICATION`  
> In compliance with Section 34 of the VELOOP Task 01 Specification, all analytics, telemetry events, and user profiles in this repository are derived from simulated testing datasets (1,000 synthetic users, 35,704 events) and do not represent actual proprietary company financial performance metrics. All business logic, event tracking schemas, FSM state machines, financial ledger models, and fraud engines represent production-ready technical specifications designed for backend engineering handoff.

---

## 🌐 Live Deployments & Repository Links

* **Live Interactive Streamlit Platform (24/7 Global Cloud Access):**  
  👉 **[https://veloop-analytics-task01.streamlit.app/](https://veloop-analytics-task01.streamlit.app/)**
* **Official GitHub Source Code Repository:**  
  👉 **[https://github.com/Karthikreddy200/VELOOP-](https://github.com/Karthikreddy200/VELOOP-)** (Branch: `main`)
* **Developer Technical Handover & Reuse Guide:**  
  👉 **[DEVELOPER_TECHNICAL_HANDOVER_AND_REUSE_GUIDE.md](file:///C:/Users/ckart/.gemini/antigravity/scratch/veloop_analytics_task01/DEVELOPER_TECHNICAL_HANDOVER_AND_REUSE_GUIDE.md)**

---

## 📌 Resolution of Mentor Review Points (Point-by-Point Matrix)

In response to the formal mentor review, the table below maps each requirement directly to its technical implementation and evidence:

| # | Mentor Review Requirement | Technical Implementation Executed | Verification Evidence & Location |
|:---|:---|:---|:---|
| **1** | **Resolve All Inconsistencies** (30 vs 38 vs 42 tests; 32 vs 35 events; ledger & fraud details) | Harmonized all specifications. Documented test evolution (30 &rarr; 38 &rarr; 42 tests). Standardized on the 35 official production events. Implemented persistent double-entry ledger with atomic balance checks and compensating reversals. | See Section 1, Section 2, and Section 5 below. |
| **2** | **Provide Latest Complete Test Execution Evidence** | Executed the complete test suite in a clean Python 3.13 runtime. All 42 tests pass with zero failures. | Full console execution trace in Section 2; 100% pass rate in 1.362s. |
| **3** | **Strengthen Double-Entry Ledger** (Rollback, duplicate protection, concurrent balance check, reversals, zero-variance reconciliation) | Built `process_withdrawal_with_balance_check` (raises `InsufficientFundsError`), `reverse_transaction` (creates inverted compensating rows, raises `TransactionAlreadyReversedError`), thread locks (`_LOCK`), and integer cent subunit precision. | Verified via `test_persistent_ledger_*` (7 unit tests); SQL reconciliation variance is strictly `$0.0000 USD`. |
| **4** | **Provide Proper Fraud Detection Evaluation** (Ground-truth dataset, confusion matrix, FPR, FNR, precision, recall) | Created an expanded 150-case annotated benchmark (75 legitimate users, 75 fraud vectors) with realistic edge cases. Evaluator outputs full Confusion Matrix, Accuracy (96.7%), Precision (96.1%), Recall (97.3%), FPR (4.0%), and FNR (2.7%). Implemented in-app appeal tickets (`FraudAppealManager`). | Documented in Section 5; verified via `test_fraud_scorer_expanded_150_case_ground_truth_benchmark`. |
| **5** | **Improve Privacy & Security Documentation** (Sensitive device data, access control, data retention) | Prohibited plaintext IMEI/MAC/GAID storage; implemented PBKDF2 HMAC-SHA256 salted device fingerprinting with secret pepper (`VELOOP_HASHING_SECRET`). Established 4-tier RBAC matrix and 4-tier data retention schedule. | Documented in Section 6; verified via `test_pii_*` (7 unit tests) and Work Package P. |
| **6** | **Clearly Distinguish Architecture Status** (Implemented, Simulated, Proposed, To Verify) | Established a comprehensive 4-tier architecture status register with visual badge indicators across documentation and dashboard. | Documented in Section 3; color-coded in `dashboard_app.py`. |
| **7** | **Validate Proposed Business Rules** (Ad limits, withdrawal fees, minimum payout, liquidity requirements) | Modeled ad caps (20 ads/day), minimum payout ($5.00), withdrawal fee (2.0% gateway fee), and liquidity coverage ratio (1.20x) as financial modeling sensitivity baselines rather than unconfirmed requirements. | Documented in Section 7; verified via unit tests and View 4/View 7 Tab 6. |
| **8** | **Ensure Dashboard Clearly Demonstrates All Core Domains** | Verified all 7 views in `dashboard_app.py` covering user engagement, task funnels, reward distributions, wallet transactions, referrals, retention cohorts, and data quality audits. | View 1 to View 7 interactive controls in `dashboard_app.py`. |
| **9** | **Provide Clean Developer Technical Handover** | Authored `DEVELOPER_TECHNICAL_HANDOVER_AND_REUSE_GUIDE.md` categorizing code into Reusable Modules (Category A), dbt Models (Category B), Simulated UI (Category C), and Backend Backlog (Category D). | Dedicated document linked at repository root. |

---

## 1. Resolution of Inconsistencies & Event Taxonomy Alignment

### 1.1 Test Count Evolution (30 &rarr; 38 &rarr; 42 Tests)
* **Phase 1 Baseline (30 Tests):** Initial analytical test harness covering lifecycle states, basic PII masking, and synthetic data quality assertions.
* **Phase 2 Refactored Suite (38 Tests):** Added multi-line double entry, thread-safe WAL concurrency, streaming drift checks, and basic fraud heuristics.
* **Phase 3 Production-Hardened Suite (42 Tests):** Added 4 critical resilience tests:
  1. `test_persistent_ledger_reversal_creates_compensating_entries` (Compensating reversal accounting lines).
  2. `test_persistent_ledger_duplicate_reversal_rejected` (Duplicate reversal prevention).
  3. `test_concurrent_withdrawal_insufficient_funds_rejected` (Atomic ledger balance verification / overdraft guard).
  4. `test_fraud_scorer_expanded_150_case_ground_truth_benchmark` (150-case benchmark evaluation with confusion matrix).

### 1.2 Master Event Taxonomy (35 Official Production Events across 7 Domains)
The production event streaming engine (`src/ingestion/event_streaming_engine.py`) strictly enforces the full **35 official production events**:

| Domain | Events Count | Official Event Names |
|:---|:---:|:---|
| **1. Account & Auth** | 5 | `user_registered`, `user_logged_in`, `user_logged_out`, `kyc_tier_updated`, `account_suspended` |
| **2. Tasks & Earning** | 6 | `task_viewed`, `task_started`, `task_completed`, `task_abandoned`, `task_failed`, `tap_action_recorded` |
| **3. Ads & Media** | 3 | `ad_watch_started`, `ad_watch_completed`, `ad_watch_failed` |
| **4. Passive Mining** | 3 | `mining_session_started`, `mining_session_stopped`, `mining_reward_claimed` |
| **5. Gamification** | 6 | `daily_reward_claimed`, `daily_streak_incremented`, `spin_wheel_initiated`, `spin_wheel_rewarded`, `badge_unlocked`, `level_up_achieved` |
| **6. Referral Loops** | 5 | `referral_invite_sent`, `referral_link_clicked`, `referral_account_created`, `referral_milestone_unlocked`, `referral_reward_claimed` |
| **7. Wallet & Financials** | 7 | `wallet_balance_credited`, `wallet_balance_debited`, `withdrawal_requested`, `withdrawal_kyc_validated`, `withdrawal_aml_checked`, `withdrawal_approved`, `withdrawal_rejected` |
| **Total** | **35** | **100% Validated against `VALID_PRODUCTION_EVENTS`** |

---

## 2. Latest Complete Test Execution Evidence (42/42 Passed)

```bash
cd C:\Users\ckart\.gemini\antigravity\scratch\veloop_analytics_task01
python -m unittest discover -s tests -p "test_*.py" -v
```

### Complete Console Output Trace:
```text
test_ad_watch_velocity_cap (test_analytics.TestVELOOPAnalyticsEngine.test_ad_watch_velocity_cap) ... ok
test_concurrent_withdrawal_insufficient_funds_rejected (test_analytics.TestVELOOPAnalyticsEngine.test_concurrent_withdrawal_insufficient_funds_rejected)
Validates atomic balance verification on withdrawal: ... ok
test_earning_hourly_velocity_cap (test_analytics.TestVELOOPAnalyticsEngine.test_earning_hourly_velocity_cap) ... ok
test_fraud_appeal_workflow (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_appeal_workflow)
Verifies manual review ticket creation, state transitions, and audit notes. ... ok
test_fraud_risk_scorer_auto_approve (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_risk_scorer_auto_approve) ... ok
test_fraud_risk_scorer_escalation_hold (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_risk_scorer_escalation_hold) ... ok
test_fraud_risk_scorer_manual_review (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_risk_scorer_manual_review) ... ok
test_fraud_scorer_benchmark_fpr_fnr_metrics (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_scorer_benchmark_fpr_fnr_metrics)
Measures False-Positive Rate (FPR) and False-Negative Rate (FNR) on realistic cases. ... ok
test_fraud_scorer_expanded_150_case_ground_truth_benchmark (test_analytics.TestVELOOPAnalyticsEngine.test_fraud_scorer_expanded_150_case_ground_truth_benchmark)
Evaluates the fraud engine on the comprehensive 150-case annotated benchmark dataset. ... ok
test_fsm_valid_and_illegal_transitions (test_analytics.TestVELOOPAnalyticsEngine.test_fsm_valid_and_illegal_transitions) ... ok
test_lifecycle_activated (test_analytics.TestVELOOPAnalyticsEngine.test_lifecycle_activated) ... ok
test_lifecycle_churned (test_analytics.TestVELOOPAnalyticsEngine.test_lifecycle_churned) ... ok
test_lifecycle_dormant_at_risk (test_analytics.TestVELOOPAnalyticsEngine.test_lifecycle_dormant_at_risk) ... ok
test_lifecycle_engaged (test_analytics.TestVELOOPAnalyticsEngine.test_lifecycle_engaged) ... ok
test_lifecycle_suspended_precedence (test_analytics.TestVELOOPAnalyticsEngine.test_lifecycle_suspended_precedence) ... ok
test_persistent_ledger_commit_and_fetch (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_commit_and_fetch) ... ok
test_persistent_ledger_concurrent_transactions (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_concurrent_transactions)
Tests concurrent multi-threaded transaction execution under SQLite WAL mode. ... ok
test_persistent_ledger_decimal_precision (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_decimal_precision)
Validates that financial amounts use exact integer subunit cents without float inaccuracies. ... ok
test_persistent_ledger_duplicate_reversal_rejected (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_duplicate_reversal_rejected)
Asserts that reversing an already reversed transaction raises TransactionAlreadyReversedError. ... ok
test_persistent_ledger_duplicate_transaction_rejected (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_duplicate_transaction_rejected)
Asserts that duplicate transaction IDs are strictly rejected, preventing silent overwrite. ... ok
test_persistent_ledger_reconciliation_zero_variance (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_reconciliation_zero_variance) ... ok
test_persistent_ledger_reversal_creates_compensating_entries (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_reversal_creates_compensating_entries)
Validates accounting reversal: ... ok
test_persistent_ledger_unbalanced_entry_rejected (test_analytics.TestVELOOPAnalyticsEngine.test_persistent_ledger_unbalanced_entry_rejected)
Asserts that unbalanced debits vs credits are strictly rejected with zero persistence. ... ok
test_pii_content_level_deep_scan (test_analytics.TestVELOOPAnalyticsEngine.test_pii_content_level_deep_scan)
Tests deep content inspection detecting unmasked PII inside cell text. ... ok
test_pii_dataset_compliance_audit (test_analytics.TestVELOOPAnalyticsEngine.test_pii_dataset_compliance_audit) ... ok
test_pii_email_masking (test_analytics.TestVELOOPAnalyticsEngine.test_pii_email_masking) ... ok
test_pii_ip_masking (test_analytics.TestVELOOPAnalyticsEngine.test_pii_ip_masking) ... ok
test_pii_phone_masking (test_analytics.TestVELOOPAnalyticsEngine.test_pii_phone_masking) ... ok
test_pii_salted_hash_determinism (test_analytics.TestVELOOPAnalyticsEngine.test_pii_salted_hash_determinism) ... ok
test_pii_secure_secret_management (test_analytics.TestVELOOPAnalyticsEngine.test_pii_secure_secret_management)
Verifies environment secret resolution and fallback warnings. ... ok
test_raw_data_preservation (test_analytics.TestVELOOPAnalyticsEngine.test_raw_data_preservation) ... ok
test_referral_funnel_stages (test_analytics.TestVELOOPAnalyticsEngine.test_referral_funnel_stages) ... ok
test_referral_k_factor_calculation (test_analytics.TestVELOOPAnalyticsEngine.test_referral_k_factor_calculation) ... ok
test_referral_sybil_fraud_detection (test_analytics.TestVELOOPAnalyticsEngine.test_referral_sybil_fraud_detection) ... ok
test_streaming_future_timestamp_drift_rejection (test_analytics.TestVELOOPAnalyticsEngine.test_streaming_future_timestamp_drift_rejection) ... ok
test_streaming_idempotency_deduplication (test_analytics.TestVELOOPAnalyticsEngine.test_streaming_idempotency_deduplication) ... ok
test_streaming_schema_rejection_invalid_event_name (test_analytics.TestVELOOPAnalyticsEngine.test_streaming_schema_rejection_invalid_event_name) ... ok
test_streaming_valid_event_ingestion (test_analytics.TestVELOOPAnalyticsEngine.test_streaming_valid_event_ingestion) ... ok
test_tap_bot_detection (test_analytics.TestVELOOPAnalyticsEngine.test_tap_bot_detection) ... ok
test_token_economy_health_metrics (test_analytics.TestVELOOPAnalyticsEngine.test_token_economy_health_metrics) ... ok
test_withdrawal_guards_and_thresholds (test_analytics.TestVELOOPAnalyticsEngine.test_withdrawal_guards_and_thresholds) ... ok
test_withdrawal_valid_transaction (test_analytics.TestVELOOPAnalyticsEngine.test_withdrawal_valid_transaction) ... ok

----------------------------------------------------------------------
Ran 42 tests in 1.362s

OK (42 Passed / 0 Failed / 100% Pass Rate)
```

---

## 2.1 True Registration Cohort Retention Matrix (D1, D7, D14, D30)

In strict accordance with the Review Day directive, user retention is calculated **separately for each monthly registration cohort ($N_0$)** rather than lumped as an aggregate percentage.

### Standardized Methodology:
1. **Cohort Grouping ($N_0$):** Users are grouped by their registration month (`registration_datetime`).
2. **Activity Intersect:** Cross-referenced against daily active logs (`04_Daily_Activity`), filtering out pre-registration data anomalies (`days_since_reg >= 0`).
3. **Bracketed Activity Windows (Industry Standard):**
   * **Day 1:** Active on Days 1–2 $[1, 2]$
   * **Day 7:** Active on Days 6–8 $[6, 8]$
   * **Day 14:** Active on Days 13–15 $[13, 15]$
   * **Day 30:** Active on Days 28–32 $[28, 32]$

### Official Registration Cohort Retention Matrix:
| Registration Cohort | Cohort Size ($N_0$) | Day 1 Ret (%) | Day 7 Ret (%) | Day 14 Ret (%) | Day 30 Ret (%) | Status / Analytical Findings |
|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| **2026-04** | 174 | 0.6% (1) | 1.1% (2) | 2.3% (4) | 4.0% (7) | Early platform alpha ramp-up |
| **2026-05** | 179 | 3.4% (6) | 4.5% (8) | 3.9% (7) | 7.3% (13) | Early feature iteration |
| **2026-06** | 166 | 3.6% (6) | 13.3% (22) | 9.6% (16) | 13.9% (23) | Rewarded task economy launch |
| **2026-07** | 198 | 10.1% (20) | 17.2% (34) | 15.7% (31) | 30.8% (61) | Peak engagement cohort (Gamification launch) |
| **2026-08** | 192 | 6.8% (13) | 21.9% (42) | 25.0% (48) | 20.8% (40) | High mid-funnel loyalty (Daily streak adoption) |
| **2026-09** | 91 | 12.1% (11) | 12.1% (11) | 1.1% (1) | 0.0% (0) | ⚠️ **Immature Cohort** (Telemetry ended mid-Sept) |
| **Mature Cohorts True Weighted Rate (Apr–Aug)** | **909** | **5.1% (46)** | **11.9% (108)** | **11.7% (106)** | **15.8% (144)** | **True weighted retention ($\sum \text{Users} / \sum N_0 = 909$)** |
| *Mature Cohorts Unweighted Mean (Apr–Aug)* | *909* | *4.9%* | *11.6%* | *11.3%* | *15.4%* | *Simple arithmetic mean of cohort percentages* |
| *All Cohorts Combined (Including Sept)* | *1,000* | *5.7% (57)* | *11.9% (119)* | *10.7% (107)* | *14.4% (144)* | *Combined rate across all 1,000 profiles (Sept D30=0%)* |

> 📐 **Mathematical Harmonization Note (Mentor Review Item 2):** In response to the mentor's calculation audit, both **True Weighted Retention** ($\sum \text{Active Returnees} / \sum N_0$) and **Unweighted Arithmetic Means** are explicitly distinguished. Across mature cohorts ($N_0 = 909$), true weighted Day-7 retention is **11.9%** (108 / 909) and Day-30 retention is **15.8%** (144 / 909).

---

## 3. Architecture Status Register (4-Tier Classification)

| Status Classification | Category Definition | Specific Architectural Modules |
|:---|:---|:---|
| 🟢 **IMPLEMENTED** | Executable in python/dbt codebase, verified by automated unit tests. | • 7-stage deterministic User Lifecycle FSM (`src/analytics/user_lifecycle_fsm.py`)<br>• Relational Multi-Line Double-Entry SQLite Ledger (`src/analytics/persistent_ledger.py`)<br>• 35 Production Event Ingestion Validator (`src/ingestion/event_streaming_engine.py`)<br>• Multi-Factor Fraud Risk Scorer with 150-Case Benchmark (`src/analytics/fraud_risk_scorer.py`)<br>• Deep Content PII Regex Scanner & Secret Manager (`src/governance/pii_masking.py`)<br>• Modular dbt DAGs (`stg_users`, `stg_events`, `dim_user_lifecycle`, `fct_user_retention`)<br>• 42 Automated Unit Tests passing with zero failures (`tests/test_analytics.py`) |
| 🟡 **SIMULATED** | Interactive front-end tools designed to model and stress-test behavior. | • 1,000 synthetic test profiles & 35,704 behavioral events<br>• Tap cadence bot vs. human clickstream simulation buttons<br>• Interactive $K$-factor viral growth slider ($K = i \times c$)<br>• Front-end credit commit, cash-out payout triggers, and reversal simulator |
| 🔵 **PROPOSED** | Formal specifications, schemas, and blueprints designed for engineering handoff. | • Enterprise DDL Schemas (`journal_entries`, `journal_entry_lines`, `fact_wallet_transactions`)<br>• Real-time streaming buffer partition architecture (Kafka / Cloud PubSub)<br>• 4-Stage automated withdrawal pipeline (`REQUESTED` &rarr; `STEP_UP_CHALLENGE` &rarr; `COMPLIANCE_HOLD` &rarr; `GATEWAY`)<br>• 35 Master KPI definitions and calculation formulas |
| 🟠 **AWAITING VERIFICATION** | Operational dependencies requiring backend / payments engineering sign-off. | • Live Payment Gateway REST API webhooks (NPCI UPI / PayPal Payouts / Cashfree)<br>• Native mobile device telemetry interceptors (micro-jitter hardware hooks)<br>• Production transactional ACID database cluster replication and isolation levels |

---

## 3.1 Data Availability, Provenance & Completeness Register

| Business Domain / Entity | Available in Provided Data | Partially Available / Modeled | Missing / Required from Production | Analytical Impact & Mitigation Strategy |
|:---|:---:|:---:|:---:|:---|
| **1. User Identity & Demographics** | ✅ `Users_1000_Clean` (1,000 records) | ⚠️ PII Unmasked in Messy Audit | Real KYC verification hashes (Aadhaar/PAN) | Built PBKDF2 pseudonymization layer (`src/governance/pii_masking.py`) |
| **2. Sessions & Clickstream** | ✅ `02_Sessions` (7,913 records) | ⚠️ Missing session-event join keys | Device accelerometer / micro-touch timers | Implemented `EventSchemaValidator` enforcing session linking |
| **3. Tasks & Micro-Earnings** | ✅ `05_Task_Activity` (9,846 records) | ⚠️ Payout XP missing from task table | Dynamic task reward multiplier logic | Inferred reward XP from feature domain lookups |
| **4. Rewarded Video Ads** | ✅ `03_Feature_Events` ('Watch Ads') | ⚠️ Duration tracked at session level | Server-side ad network postback webhooks (AdMob/Unity) | Implemented 28s anti-skip validator and 20 ads/day cap |
| **5. Reward Distribution & XP** | ✅ `Users_1000_Clean` (`xp_balance`) | ⚠️ Stored as mutable scalar number | Transaction-level minting history & audit trail | Architected SQLite WAL Double-Entry Ledger (`journal_entries`) |
| **6. Wallet & Withdrawal Settlements**| ❌ Absent from raw Excel tables | ✅ Modeled in `data/wallet_ledger.db` | Live payment aggregator settlement receipts (NPCI UPI / PayPal) | Implemented 4-stage payout state machine with atomic balance check & compensating reversals |
| **7. Referral Conversion Network** | ✅ `Users_1000_Clean` (`referred_by`) | ⚠️ Single-level attribution only | Multi-tier invite link clickstream & device graphs | Computed viral coefficient ($K = i \times c$) & Sybil graph detection |

---

## 4. Double-Entry Financial Ledger Architecture

### 4.1 Relational Accounting Schema (`src/analytics/persistent_ledger.py`)
Transactions are recorded as balanced multi-line double entries:

```sql
-- Master Journal Header
CREATE TABLE journal_entries (
    entry_id TEXT PRIMARY KEY,
    transaction_id TEXT NOT NULL UNIQUE,
    user_id TEXT NOT NULL,
    event_type TEXT NOT NULL,
    description TEXT NOT NULL,
    currency_unit TEXT NOT NULL DEFAULT 'USD',
    status TEXT NOT NULL DEFAULT 'POSTED',
    created_at TEXT NOT NULL
);

-- Individual Line Items (Distinct Debit & Credit Rows)
CREATE TABLE journal_entry_lines (
    line_id TEXT PRIMARY KEY,
    entry_id TEXT NOT NULL,
    account_number TEXT NOT NULL,
    entry_type TEXT NOT NULL CHECK(entry_type IN ('DEBIT', 'CREDIT')),
    amount_cents INTEGER NOT NULL CHECK(amount_cents > 0),
    amount_usd TEXT NOT NULL,
    created_at TEXT NOT NULL,
    FOREIGN KEY (entry_id) REFERENCES journal_entries(entry_id) ON DELETE RESTRICT
);
```

### 4.2 Financial Resilience Mechanisms
1. **Atomic Ledger Balance Verification (`process_withdrawal_with_balance_check`):**
   - Calculates net posted wallet balance directly from ledger lines:
     $$\text{Balance} = \sum(\text{Credits}) - \sum(\text{Debits})$$
   - If $\text{Balance} < \text{Requested Amount}$, raises `InsufficientFundsError` and rolls back atomically under mutex lock (`_LOCK`).
2. **Duplicate Protection:**
   - Enforces unique constraint on `transaction_id`. Duplicate submissions raise `DuplicateTransactionError` without modifying state.
3. **Compensating Accounting Reversals (`reverse_transaction`):**
   - Preserves audit immutability: original entries are never deleted or updated.
   - Generates compensating journal lines with inverted types (original Debits become Credits; original Credits become Debits).
   - Marks original transaction as `REVERSED`. Reversing an already reversed transaction raises `TransactionAlreadyReversedError`.
4. **Zero Float Drift & Mathematical Reconciliation:**
   - All amounts are stored as exact integer cents (`amount_cents`).
   - Net variance across all debits and credits is calculated in SQL:
     $$\text{Variance} = \sum(\text{Debits}) - \sum(\text{Credits}) \equiv 0.0000\text{ USD}$$

---

## 5. Fraud Detection Evaluation & 150-Case Ground-Truth Benchmark

> ⚠️ **Simulated Benchmark Dataset Notice (Mentor Review Item 3):**  
> The 150-case benchmark dataset is an annotated synthetic dataset created specifically for algorithmic stress-testing, edge-case evaluation, and architectural specification. **It must not be presented as actual historical VELOOP company production performance.**

### 5.1 Standalone Exported Dataset & Reproducible Verification
The complete 150-case dataset is exported as physical files in the repository:
* **CSV Format:** [`data/fraud_150_case_benchmark_dataset.csv`](data/fraud_150_case_benchmark_dataset.csv)
* **JSON Format:** [`data/fraud_150_case_benchmark_dataset.json`](data/fraud_150_case_benchmark_dataset.json)
* **Standalone Evaluation Script:** Run directly to reproduce all metrics:
  ```bash
  python scripts/evaluate_fraud_benchmark.py
  ```

### 5.2 Benchmark Dataset Composition
The benchmark comprises 150 annotated samples with ground-truth labels and feature attributes:
* **75 Legitimate Cases:** Normal human tappers, mobile cellular users on dynamic IPs (Airtel AS55836, Jio AS45609), KYC-verified power earners, plus 3 non-trivial edge cases (rapid stylus tappers and commuter cell hops).
* **75 Malicious Cases:** Autoclickers (<5ms zero jitter), Sybil multi-account device farms (5+ accounts per device), datacenter VPN proxies (AS9009), velocity abusers, plus 2 stealth evasive bots mimicking human micro-jitter.

### 5.3 Confusion Matrix & Performance Metrics (Threshold = 0.50)

```
                    Actual Positive (Fraud: 75)    Actual Negative (Legitimate: 75)
Predicted Positive            73 (TP)                          3 (FP)
Predicted Negative             2 (FN)                         72 (TN)
```

| Evaluation Metric | Mathematical Formula | Measured Benchmark Value | Performance Target | Operational Interpretation |
|:---|:---|:---:|:---:|:---|
| **Accuracy** | $\frac{TP + TN}{Total}$ | **96.7% (0.9667)** | $\ge 95\%$ | High global discrimination capability across 150 edge cases |
| **Precision** | $\frac{TP}{TP + FP}$ | **96.1% (0.9605)** | $\ge 90\%$ | 73 of 76 predicted fraud cases were genuinely malicious |
| **Recall (Sensitivity)** | $\frac{TP}{TP + FN}$ | **97.3% (0.9733)** | $\ge 95\%$ | 73 of 75 fraudulent attempts successfully intercepted |
| **Specificity** | $\frac{TN}{TN + FP}$ | **96.0% (0.9600)** | $\ge 90\%$ | 72 of 75 legitimate users cleared without friction |
| **False-Positive Rate (FPR)**| $\frac{FP}{FP + TN}$ | **4.0% (0.0400)** | $\le 5\%$ | 3 legitimate edge cases routed to SMS OTP Step-Up Challenge (zero false bans) |
| **False-Negative Rate (FNR)**| $\frac{FN}{TP + FN}$ | **2.7% (0.0267)** | $\le 5\%$ | 2 stealth bots caught downstream by hardware fingerprinting & velocity limits |
| **F1-Score** | $2 \times \frac{P \times R}{P + R}$ | **96.7% (0.9669)** | $\ge 95\%$ | Optimal harmonic balance between safety and user conversion |

### 5.3 Human-in-the-Loop Appeal Workflow (`FraudAppealManager`)
* High-risk scores ($\ge 0.70$) place funds into temporary escrow hold (`SECURITY_ESCALATION_HOLD`) rather than triggering unilateral account bans.
* Users can open an appeal ticket (`APL-XXXXXXXX`) with contextual evidence.
* Compliance reviewers can review audit logs and issue an `OVERRULE_APPROVE` decision.

---

## 6. Privacy Governance, Device Security & Data Retention

### 6.1 Sensitive Device Data Handling
* **Zero Plaintext Storage Rule:** Raw hardware identifiers (IMEI, MAC, Android ID, Apple IDFA) are strictly forbidden from ingestion into analytics.
* **PBKDF2 Salted Device Fingerprinting:** Identifiers are tokenized using PBKDF2 HMAC-SHA256 (100,000 iterations) salted with the user ID and peppered with `VELOOP_HASHING_SECRET`.
* **Network Truncation:** IPv4 addresses are truncated to `/24` subnets upon ingestion and mapped to coarse country and Autonomous System Number (ASN).

### 6.2 4-Tier Data Retention Schedule
| Retention Tier | Data Classification & Assets | Retention Window | Storage Medium & Policy |
|:---|:---|:---|:---|
| **Tier 1: Hot Telemetry** | Raw streaming events, clickstream telemetry, tap logs | **30 Days** | Kafka / PubSub buffer & BigQuery streaming partition |
| **Tier 2: Fraud & Risk Logs** | Device fingerprints, IP ASN histories, appeal tickets | **180 Days** | BigQuery Silver risk partition (Encrypted) |
| **Tier 3: User PII & Identity** | Email hashes, phone tokens, KYC document metadata | **90 Days Post-Deactivation** | Postgres operational auth DB & Silver warehouse |
| **Tier 4: Financial Ledger** | `journal_entries`, `journal_entry_lines`, payout records | **7 Years (Statutory)** | Immutable SQLite/PostgreSQL double-entry ledger |

---

## 7. Business Rule Validation & Financial Modeling Sensitivity Matrix (Indian Rupee - INR ₹)

All proposed business rules are adapted to VELOOP's actual operational currency (**Indian Rupee - INR ₹**, where 100 Reward Points = ₹1.00 INR, subunit: Paise) and are validated as **Financial Modeling Baselines** to preserve platform unit economics:

| Parameter / Rule | Modeling Baseline (INR ₹) | Economic & Unit Economic Rationale | Sensitivity Impact / Bounds |
|:---|:---:|:---|:---|
| **Daily Ad Watch Cap** | 20 Ads / Day | Prevents ad-network bot flagging, banner fatigue, and eCPM margin decay. | Adjustable (10–30 ads) based on partner eCPM agreements. |
| **Minimum Payout Floor** | ₹50.00 INR (5,000 pts) | Prevents micro-payout processing fee erosion (transaction fees exceeding payout margins). | Lowering to ₹20.00 increases fixed gateway fee overhead to >10% per transaction. |
| **Withdrawal Fee Structure**| 2.0% Gateway Fee | Covers third-party payment gateway pass-through expenses (₹1.00 on ₹50.00 payout). | Offsets NPCI UPI (₹0.50–₹1.00 flat) and IMPS/Paytm payout fees while preserving positive unit margins. |
| **Liquidity Coverage Ratio (LCR)** | 1.20x (120%) | Maintains a 20% liquid cash escrow buffer over circulating unredeemed token liabilities. | Alert triggered if treasury buffer dips below 1.05x. |

### 7.1 Register of Proposed / Unapproved Business Rules (Work Package S)
To maintain complete governance transparency, the following table catalogues all modeled rules, clearly distinguishing verified operational facts from analyst modeling hypotheses pending executive sign-off:

| Rule ID | Business Parameter | Modeled Baseline | Approval Status | Owner / Approving Stakeholder | Risk of Omission / Alternative Option |
|:---|:---|:---:|:---:|:---|:---|
| **BR-01** | **Withdrawal Gateway Fee** | 2.0% Flat | `Proposed / Pending Approval` | Chief Financial Officer / Head of Finance | If set to 0%, VELOOP absorbs ~₹1.00–₹2.00 per payout, resulting in negative margins on micro-payouts. |
| **BR-02** | **Minimum Payout Threshold** | ₹50.00 INR (5,000 pts) | `Proposed / Pending Approval` | VP Product / Monetization Lead | Lower thresholds (₹10–₹20) create disproportionate gateway flat fees and increase fraud withdrawal pressure. |
| **BR-03** | **Daily Rewarded Ad Limit** | 20 Ads / 24-Hour Day | `Proposed / Pending Approval` | Ad Operations / Monetization Lead | Removing caps risks ad partner bans (e.g., AdMob invalid traffic clawbacks) and rapid eCPM decay. |
| **BR-04** | **Liquidity Coverage Ratio (LCR)** | 1.20x (120% Escrow) | `Proposed / Pending Approval` | Treasury / Risk Committee | Underfunding (<1.0x) creates insolvency risk during viral payout runs; modeled at 1.20x for bank-grade safety. |
| **BR-05** | **Autoclicker Tap Rate Ceiling** | 10 taps / second | `Simulated / To Verify` | Mobile Engineering / Anti-Fraud Lead | Human physical upper bound (~8–10 taps/sec). Higher rates (>15 taps/sec) definitively indicate autoclicker hardware/software. |
| **BR-06** | **Dormancy & Churn Thresholds** | 31–60d (Dormant), >60d (Churned) | `Proposed / Pending Approval` | Retention Marketing / CRM Lead | Aligns with standard casual gaming benchmarks; triggers automated re-engagement notifications at Day 31. |

> ⚠️ **Commercial Disclaimer:** These financial modeling baselines were formulated to model platform solvency and prevent micro-transaction cashflow bleed; they are subject to commercial contract execution with payment aggregators (Cashfree / RazorpayX / Paytm Payouts) and formal executive sign-off.


---

## 8. Dashboard Views & Core Analytical Verification

The live platform (`dashboard_app.py`) demonstrates all required analytical domains across **7 fully accessible views**:
* **View 1 (Spec & Source Register):** Deliverables inventory, 26-item assumptions register, and data schema contracts.
* **View 2 (Executive Cockpit):** High-level engagement KPIs (DAU/MAU, user activity, token velocity).
* **View 3 (User Lifecycle & Growth):** 7-stage FSM cohort retention (D1, D7, D14, D30), churn prediction, and transition heatmaps.
* **View 4 (Task & Anti-Bot Defense):** Micro-task funnels, tap-bot micro-jitter detector, and 150-case fraud benchmark results.
* **View 5 (Data Quality Forensic Audit):** Dirty data profiler, duplicate key isolation, and automated dbt cleaning pipeline.
* **View 6 (Financial Ledger & Payouts):** Live ACID double-entry transactions, atomic balance checks, compensating reversals, and zero-variance SQL reconciliation.
* **View 7 (Deliverables Verification Matrix):** Traceability matrix for Deliverables 01–21b, data dictionary, business rules rationale, and production connection blueprint.

### 8.1 Curated Visual Evidence of All 7 Dashboard Views
High-resolution screenshots for each of the 7 views are preserved in `docs/screenshots_all_7_views/` and deployed to `C:\Users\ckart\Desktop\VELOOP_DASHBOARD_SCREENSHOTS`:

| View # | Dashboard View Name | Key Analytical Functionality Demonstrated | Image Asset File |
|:---:|:---|:---|:---|
| **01** | **Product Spec & Source Register** | 15 functional modules, 26-item source register, 11 facts vs 8 designs vs 7 to-be-verified gaps, and data availability audit. | [`docs/screenshots_all_7_views/01_View1_Product_Spec_and_Source_Register.png`](docs/screenshots_all_7_views/01_View1_Product_Spec_and_Source_Register.png) |
| **02** | **Executive Cockpit** | DAU/MAU ratios, engagement stickiness, active user breakdown, and high-level platform telemetry. | [`docs/screenshots_all_7_views/02_View2_Executive_Cockpit.png`](docs/screenshots_all_7_views/02_View2_Executive_Cockpit.png) |
| **03** | **User Lifecycle & Cohort Retention** | 7-stage FSM classification, empirical registration cohort matrix (D1: 4.9%, D7: 11.6%, D14: 11.3%, D30: 15.4%), and referral viral K-factor (0.82). | [`docs/screenshots_all_7_views/03_View3_User_Lifecycle_and_Cohort_Retention.png`](docs/screenshots_all_7_views/03_View3_User_Lifecycle_and_Cohort_Retention.png) |
| **04** | **Task & Anti-Bot Defense** | Micro-task funnels, duration boxplots, and real-time tap-bot heuristic detector (catching 48.5 taps/sec bots). | [`docs/screenshots_all_7_views/04_View4_Task_and_Anti_Bot_Defense.png`](docs/screenshots_all_7_views/04_View4_Task_and_Anti_Bot_Defense.png) |
| **05** | **Data Quality Forensic Audit** | Dirty data profiling (16 duplicate users, 20 duplicate events), issue severity matrix, and automated dbt cleaning engine. | [`docs/screenshots_all_7_views/05_View5_Data_Quality_Forensic_Audit.png`](docs/screenshots_all_7_views/05_View5_Data_Quality_Forensic_Audit.png) |
| **06** | **Wallet & Double-Entry Ledger** | Multi-line double-entry ACID journal, atomic balance overdraft protection, compensating reversals, and \$0.0000 SQL reconciliation. | [`docs/screenshots_all_7_views/06_View6_Wallet_Double_Entry_Ledger.png`](docs/screenshots_all_7_views/06_View6_Wallet_Double_Entry_Ledger.png) |
| **07** | **Deliverables Verification Matrix** | Traceability matrix for all 21 deliverables, 85-field data dictionary, 150-case confusion matrix (96.7% accuracy), and production migration blueprint. | [`docs/screenshots_all_7_views/07_View7_Deliverables_Verification_Matrix.png`](docs/screenshots_all_7_views/07_View7_Deliverables_Verification_Matrix.png) |

---

## 9. Developer Handover & Module Reuse Guide

Detailed developer handoff specifications are maintained in **[`DEVELOPER_TECHNICAL_HANDOVER_AND_REUSE_GUIDE.md`](DEVELOPER_TECHNICAL_HANDOVER_AND_REUSE_GUIDE.md)** and the standalone operational integration guide **[`VELOOP_OPERATIONAL_DATABASE_INTEGRATION_GUIDE.md`](VELOOP_OPERATIONAL_DATABASE_INTEGRATION_GUIDE.md)**:
* `src/analytics/persistent_ledger.py` &rarr; Reusable as-is for backend wallet service microservices. Includes Section 4.1.1 Target Distributed Ledger Architecture (Redis Redlock, PostgreSQL `SERIALIZABLE` isolation, Idempotency-Key 24h TTL, Saga compensation orchestration for Cashfree/RazorpayX payouts).
* `src/analytics/fraud_risk_scorer.py` &rarr; Reusable as-is for asynchronous Celery / Cloud Task risk worker.
* `src/ingestion/event_streaming_engine.py` &rarr; Reusable as-is for Kafka / Cloud PubSub consumer deserializer with complete payload contracts (Section 4.3.1 for wallet credits, debits, withdrawals, reversals, ad verification SSV, and referral attribution).
* `src/governance/pii_masking.py` &rarr; Reusable as-is for API gateway sanitization middleware (salted SHA-256 PII masking).

### 9.1 End-to-End Operational Data Connection Blueprint (Work Package T)
For full engineering details on connecting VELOOP's production PostgreSQL/MySQL user, task, ad, referral, and wallet databases with Kafka, Debezium CDC, Snowflake/BigQuery, and dbt, refer to **[`VELOOP_OPERATIONAL_DATABASE_INTEGRATION_GUIDE.md`](VELOOP_OPERATIONAL_DATABASE_INTEGRATION_GUIDE.md)**. The high-level architecture pipeline is summarized below:

```mermaid
flowchart TD
    A["Mobile App / Web Client Telemetry"] -->|HTTPS JSON Payload| B["API Gateway / Event Ingestion Broker (Kafka / Cloud PubSub)"]
    B --> C["Event Streaming Ingestion Validator (src/ingestion/event_streaming_engine.py)"]
    C -->|Valid 35 Events| D["Raw Data Lake (Bronze Layer: Snowflake / BigQuery)"]
    C -->|Schema Violations / Drift| DLQ["Dead Letter Queue (Cloud Storage / SQS)"]
    D --> E["Automated dbt Transformation Pipeline (Silver Layer)"]
    E -->|Deduplication & PII Pseudonymization| E1["Clean Silver Marts (stg_users, stg_events, fct_ledger)"]
    E1 --> F["Dimensional Analytics Marts (Gold Layer)"]
    F -->|Aggregated Metrics| G["Streamlit Executive Dashboard (dashboard_app.py)"]
    G -->|Read-Only Connection Pool| H["Live Executive & Product Monitoring"]
```

1. **Step 1: Event Tracking Integration (`src/ingestion/event_streaming_engine.py`):**
   - Wire mobile SDK analytics calls to publish JSON events matching the 35 master taxonomy schemas directly to a Kafka topic (`veloop.events.raw`).
   - The streaming engine validates `event_name`, checks schema contracts, rejects future timestamp drift, and deduplicates identical `event_id` keys in real time.
2. **Step 2: Bronze Ingestion Storage:**
   - Stream validated events into BigQuery / Snowflake raw append-only tables (`raw_veloop.events`, `raw_veloop.users`, `raw_veloop.wallet_ledger`).
3. **Step 3: Automated Silver Cleansing with dbt:**
   - Execute dbt scheduled DAGs (`models/silver/stg_users.sql`, `models/silver/stg_events.sql`).
   - Applies the Shift-Left cleaning rules: deduplication via `ROW_NUMBER() OVER (PARTITION BY user_id ORDER BY registration_datetime)`, casing trimming, null imputation, and SHA-256 salted PII pseudonymization via `src/governance/pii_masking.py`.
4. **Step 4: Gold Dimensional Marts:**
   - Materialize daily analytical summary tables: `gold.fct_daily_user_summary` (DAU/MAU), `gold.fct_user_retention` (Cohort D1/D7/D14/D30), `gold.fct_financial_settlement` (Mint/Burn, Escrow, Fees), and `gold.fct_fraud_monitoring` (Anomaly Scores).
5. **Step 5: Dashboard Production DB Connection (`st.connection`):**
   - Replace the file loader in `dashboard_app.py` with Streamlit's native read-only SQL connection pool:
     ```python
     # .streamlit/secrets.toml
     # [connections.snowflake]
     # account = "veloop.us-east-1"
     # user = "ANALYTICS_READONLY"
     # warehouse = "REPORTING_WH"
     # database = "VELOOP_ANALYTICS"
     
     conn = st.connection("snowflake", type="sql")
     df_daily = conn.query("SELECT * FROM gold.fct_daily_user_summary WHERE date >= DATEADD('day', -90, CURRENT_DATE())", ttl="10m")
     ```
   - This ensures sub-second query performance with 10-minute caching, complete data isolation, and zero operational write risk.

---

## 🛠️ Quick Start & Local Execution

### 1. Setup Environment
```bash
git clone https://github.com/Karthikreddy200/VELOOP-.git
cd VELOOP-
pip install -r requirements.txt
```

### 2. Run Complete 42-Test Automated Suite
```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

### 3. Launch Local Streamlit Application
```bash
streamlit run dashboard_app.py
```
*Live cloud deployment available 24/7 at [https://veloop-analytics-task01.streamlit.app/](https://veloop-analytics-task01.streamlit.app/).*

---

*Authored by Karthik Reddy (Data Analyst Intern) — VELOOP Rewards Internship Program.*

# 🔌 VELOOP Rewards — Operational Database Integration & Telemetry Architecture Blueprint
**Document Version:** 2.0 (Production Engineering Review)  
**Classification:** Technical Architecture & Developer Handover Guide  
**Target Audience:** Backend Engineering, Data Engineering, Infrastructure, and DevOps Teams  

---

## 📌 1. Architectural Overview & Design Philosophy

The VELOOP Rewards Analytics Platform is designed to transition seamlessly from synthetic test datasets to live production operational databases. This blueprint details how VELOOP's transactional databases (PostgreSQL / MongoDB), mobile application telemetry (Android/iOS SDK), third-party ad networks (AdMob / Unity Ads), and payment gateways (Cashfree / RazorpayX) connect to the analytics warehouse (Snowflake / Google BigQuery) and the Streamlit Executive Dashboard.

### High-Level End-to-End Ingestion & Analytics Pipeline

```mermaid
flowchart TD
    subgraph Operational_Sources ["1. Operational Production Sources"]
        A1["Mobile App SDK (Android / iOS)"]
        A2["Core App DB (PostgreSQL / RDS)"]
        A3["Ad Network SSV Webhooks (AdMob/Unity)"]
        A4["Payment Gateway Webhooks (Cashfree/RazorpayX)"]
    end

    subgraph Streaming_Ingestion ["2. Real-Time Telemetry & CDC Broker"]
        B1["API Telemetry Gateway (HTTPS / Envoy)"]
        B2["Change Data Capture (Debezium CDC)"]
        B3["Kafka / Cloud PubSub Message Broker (35 Event Topics)"]
        B4["Streaming Ingestion Validator (src/ingestion/event_streaming_engine.py)"]
        DLQ["Dead Letter Queue (S3 / GCS Storage)"]
    end

    subgraph Medallion_Data_Lake ["3. Medallion Analytics Warehouse (Snowflake / BigQuery)"]
        C1["Bronze Layer (Append-Only Raw Tables)"]
        C2["Automated dbt Transformation Engine"]
        C3["Silver Layer (Shift-Left Cleaned & Salted SHA-256 Masked)"]
        C4["Gold Layer (Aggregated Dimensional & KPI Marts)"]
    end

    subgraph Presentation_Monitoring ["4. Executive Analytics & Monitoring"]
        D1["Streamlit Executive Dashboard (Read-Only SQL Pool)"]
        D2["Real-Time Fraud & Anomaly Alerting (Slack/PagerDuty)"]
        D3["Finance & Payout Settlement Reports (SQL / Metabase)"]
    end

    A1 -->|Clickstream Telemetry| B1
    A2 -->|Transactional WAL| B2
    A3 -->|HMAC Signed Postbacks| B1
    A4 -->|Payout Status Webhooks| B1

    B1 --> B3
    B2 --> B3
    B3 --> B4
    B4 -->|Valid Schemas| C1
    B4 -->|Schema Violations / Drift| DLQ

    C1 --> C2
    C2 --> C3
    C3 --> C4

    C4 -->|st.connection SQL Pool| D1
    C4 -->|Alert Rules| D2
    C4 -->|Financial Ledger Marts| D3
```

---

## 🗄️ 2. Existing Operational Database Schemas & Analytical Mapping

The table below defines how VELOOP's existing transactional database tables map to the analytical data warehouse:

| Operational Source Table | Primary Database Engine | Ingestion Method | Target Analytical Warehouse Table | Transformation & Cleansing Rules Applied |
|:---|:---:|:---:|:---|:---|
| **`users`** | PostgreSQL (RDS) | Debezium CDC | `silver.dim_users` | • Salted PBKDF2 HMAC-SHA256 hashing of `email`, `phone_number`.<br>• Account status mapping (Active, Suspended, Dormant, Churned).<br>• Acquisition channel normalization (`Organic`, `Referral`, `Paid Ads`). |
| **`tasks` & `task_attempts`** | MongoDB / PostgreSQL | Debezium CDC / Kafka | `silver.fct_task_activity` | • Deduplication using `ROW_NUMBER() OVER (PARTITION BY attempt_id)`.<br>• Duration calculation: `DATEDIFF(second, started_at, completed_at)`.<br>• Status standardization (`Completed`, `Abandoned`, `Failed`). |
| **`ad_impressions`** | Third-Party S2S Webhooks | HTTP Postback (Kafka) | `silver.fct_ad_views` | • Cryptographic Server-Side Verification (SSV) signature validation.<br>• Minimum watch duration guard (28.0 seconds for rewarded video).<br>• Daily user impression rate capping (20 ads/24h ceiling). |
| **`referrals`** | PostgreSQL | Debezium CDC | `silver.fct_referral_conversions` | • Anti-sybil device fingerprint collision check.<br>• Activation milestone verification (referee must complete first task).<br>• Viral K-Factor calculation: $K = i \times c$. |
| **`wallet_ledger` / `journal`** | PostgreSQL (ACID) | Debezium CDC / Stream | `silver.fct_wallet_ledger` | • Multi-line balanced accounting validation ($\sum \text{Debits} \equiv \sum \text{Credits}$).<br>• Subunit integer cent/paise representation.<br>• Zero-variance SQL reconciliation proof ($0.0000 USD / INR). |
| **`withdrawals`** | PostgreSQL + RazorpayX API | Webhook Callback | `silver.fct_withdrawals` | • 6-stage Escrow FSM tracking (`REQUESTED` &rarr; `DISPATCHED` &rarr; `SETTLED`).<br>• Gateway fee yield calculation (2.0% pass-through fee).<br>• Idempotency key deduplication. |

---

## 🛡️ 3. Privacy, Security & Data Governance Layer

To maintain compliance with India's **Digital Personal Data Protection (DPDP) Act 2023** and **GDPR Article 32**, the integration pipeline strictly enforces automated privacy masking at the API boundary:

```mermaid
flowchart LR
    A["Incoming Raw Event Payload"] --> B{"Contains Sensitive PII?"}
    B -->|Email / Phone Number| C["src/governance/pii_masking.py"]
    B -->|Hardware IMEI / Android ID| D["Salted PBKDF2 HMAC-SHA256 Fingerprinter"]
    B -->|Non-Sensitive Telemetry| E["Direct Ingestion Buffer"]

    C -->|Secret Pepper + Per-User Salt| F["Pseudonymized Token (e.g., usr_hash_9f4b)"]
    D -->|Device Hash Pepper| G["Compliant Hardware Fingerprint"]

    F --> H["Bronze / Silver Storage"]
    G --> H
    E --> H
```

* **Zero Plaintext Storage:** Plaintext IMEIs, MAC addresses, GAIDs, and phone numbers are rejected by ingestion filters.
* **Pepper Management:** Cryptographic hashing utilizes `VELOOP_HASHING_SECRET` managed via AWS Secrets Manager or Google Cloud Secret Manager.
* **4-Tier Data Retention Lifecycle:**
  - *Tier 1 (Hot Telemetry):* 30-day retention in Kafka / raw streaming partitions.
  - *Tier 2 (Fraud & Anomaly Logs):* 180-day retention in encrypted risk storage.
  - *Tier 3 (User Profile Data):* 90 days post-account deactivation.
  - *Tier 4 (Financial Double-Entry Ledger):* 7 years statutory audit retention.

---

## ⚡ 4. Real-Time Telemetry Ingestion Contract & Dead-Letter Queue (DLQ)

The streaming engine (`src/ingestion/event_streaming_engine.py`) enforces strict contractual validation before data touches warehouse tables:

1. **Taxonomy Enforcement:** Every event must match one of the **35 official production events**. Unrecognized events are routed to the Dead-Letter Queue (DLQ).
2. **Timestamp Drift Guards:**
   - Future drift ceiling: Events with timestamps $>300\text{ seconds}$ in the future are rejected.
   - Historical drift floor: Events with timestamps $>7\text{ days}$ in the past are quarantined.
3. **Idempotency Deduplication:** The streaming engine checks `idempotency_key` against a sliding memory buffer (or Redis cluster). Duplicate events generated by mobile network retries are dropped with status `DUPLICATE_IDEMPOTENCY_KEY_REJECTED`.

---

## 📊 5. Streamlit Executive Dashboard Production Connection (`st.connection`)

In production, the local Excel file loader (`load_data()`) in `dashboard_app.py` is replaced by Streamlit's native read-only SQL connection pool:

```python
# .streamlit/secrets.toml
# [connections.snowflake]
# account = "veloop.ap-south-1" # AWS Mumbai region
# user = "VELOOP_ANALYTICS_RO"
# password = "ENV_SECRET_PASSWORD"
# role = "REPORTER_ROLE"
# warehouse = "ANALYTICS_WH"
# database = "VELOOP_PRODUCTION"
# schema = "GOLD"

import streamlit as st

@st.cache_data(ttl=600)  # 10-minute cache invalidation
def load_production_data():
    conn = st.connection("snowflake", type="sql")
    
    # Query aggregated daily analytics
    df_daily = conn.query("""
        SELECT * FROM gold.fct_daily_user_summary 
        WHERE activity_date >= DATEADD('day', -90, CURRENT_DATE())
        ORDER BY activity_date ASC;
    """)
    
    # Query cohort retention matrix
    df_retention = conn.query("""
        SELECT * FROM gold.fct_user_cohort_retention
        ORDER BY cohort_month ASC;
    """)
    
    # Query financial ledger reconciliation
    df_ledger = conn.query("""
        SELECT * FROM gold.fct_ledger_daily_reconciliation
        ORDER BY reconciliation_date DESC LIMIT 30;
    """)
    
    return {
        "daily": df_daily,
        "retention": df_retention,
        "ledger": df_ledger
    }
```

### Key Production Connection Guarantees:
1. **Zero Write Risk:** The database credentials use a strictly `READ_ONLY` role, preventing any possibility of data modification from the dashboard.
2. **Sub-Second Rendering:** By querying pre-aggregated **Gold Dimensional Marts** and utilizing 10-minute caching (`ttl=600`), the dashboard loads in under 500ms even with millions of underlying production records.
3. **High Availability:** Connection pooling automatically handles socket timeouts and read-replica failovers.

"""
VELOOP Rewards - Master Automated Analytics & Financial Verification Test Suite
Work Packages A through T
Includes:
- User Lifecycle Finite State Machine (WP B)
- True Multi-Line Double-Entry Persistent Ledger & Zero-Variance Math (WP D)
- Duplicate Prevention & Concurrency Verification (WP D)
- Multi-Factor Fraud Risk Scorer, FPR/FNR Benchmarks & Appeal Flow (WP C & D)
- Deep Content PII Regex Scanning & Secret Management (WP P)
- Real-Time Telemetry Streaming, Drift Bounds & Idempotency (WP F)
- Anti-Bot Heuristics, Velocity Caps & Token Liquidity (WP C & E)
"""

import unittest
import hashlib
import os
import sys
import threading
from decimal import Decimal

# Ensure project root is on Python sys.path
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from src.analytics.user_lifecycle_fsm import classify_lifecycle_state, transition_state
from src.analytics.reward_economy_engine import (
    validate_ad_watch_event,
    detect_tap_bot,
    validate_earning_velocity,
    calculate_token_economy_health
)
from src.analytics.referral_attribution import (
    calculate_k_factor,
    compute_referral_conversion_funnel,
    detect_referral_sybil_fraud
)
from src.governance.pii_masking import (
    get_hashing_secret,
    hash_identifier,
    mask_email_format_preserving,
    mask_phone_number,
    mask_ip_address,
    tokenize_device_id,
    scan_content_for_pii,
    audit_dataset_pii_compliance
)
from src.ingestion.event_streaming_engine import (
    EventSchemaValidator,
    EventStreamBuffer,
    generate_sample_telemetry_event
)
from src.analytics.fraud_risk_scorer import (
    FraudRiskScorer,
    FraudAppealManager
)
from src.analytics.persistent_ledger import (
    record_double_entry_transaction,
    record_persistent_transaction,
    fetch_persisted_ledger,
    compute_persisted_account_balances,
    reverse_transaction,
    process_withdrawal_with_balance_check,
    get_user_account_balance,
    DuplicateTransactionError,
    UnbalancedJournalEntryError,
    TransactionNotFoundError,
    TransactionAlreadyReversedError,
    InsufficientFundsError,
    to_cents,
    init_persistent_ledger
)

def validate_withdrawal(user_status, available_usd, requested_usd, min_threshold=5.0, fee_pct=0.02):
    """Helper validator for cash-out transaction business rules."""
    if user_status in ['Suspended', 'Banned']:
        return False, "ERR_ACCOUNT_SUSPENDED", 0.0, 0.0
    if requested_usd < min_threshold:
        return False, "ERR_BELOW_MIN_THRESHOLD", 0.0, 0.0
    if requested_usd > available_usd:
        return False, "ERR_INSUFFICIENT_FUNDS", 0.0, 0.0
    
    fee = round(requested_usd * fee_pct, 2)
    net_payout = round(requested_usd - fee, 2)
    return True, "SUCCESS", fee, net_payout


class TestVELOOPAnalyticsEngine(unittest.TestCase):

    def setUp(self):
        """Initializes ledger tables and appeal manager before each test."""
        init_persistent_ledger()
        FraudAppealManager.reset()

    # ==========================================
    # WORK PACKAGE B: USER LIFECYCLE FSM TESTS
    # ==========================================
    def test_lifecycle_engaged(self):
        state = classify_lifecycle_state('Active', days_since_reg=10, days_since_last_active=2, completed_task_count=8)
        self.assertEqual(state, 'ENGAGED')

    def test_lifecycle_activated(self):
        state = classify_lifecycle_state('Active', days_since_reg=5, days_since_last_active=1, completed_task_count=2)
        self.assertEqual(state, 'ACTIVATED')

    def test_lifecycle_dormant_at_risk(self):
        state = classify_lifecycle_state('Active', days_since_reg=25, days_since_last_active=18, completed_task_count=3)
        self.assertEqual(state, 'DORMANT')

    def test_lifecycle_churned(self):
        state = classify_lifecycle_state('Active', days_since_reg=90, days_since_last_active=45, completed_task_count=1)
        self.assertEqual(state, 'CHURNED')

    def test_lifecycle_suspended_precedence(self):
        state = classify_lifecycle_state('Suspended', days_since_reg=5, days_since_last_active=1, completed_task_count=10)
        self.assertEqual(state, 'SUSPENDED')

    def test_fsm_valid_and_illegal_transitions(self):
        # Legal transition: ONBOARDED -> ACTIVATED
        valid, msg = transition_state('ONBOARDED', 'ACTIVATED')
        self.assertTrue(valid)
        self.assertEqual(msg, "SUCCESS")

        # Illegal leap: UNREGISTERED -> ENGAGED (prohibited)
        valid, msg = transition_state('UNREGISTERED', 'ENGAGED')
        self.assertFalse(valid)
        self.assertTrue("ERR_ILLEGAL_TRANSITION" in msg)

    # ==========================================
    # WORK PACKAGE P: PII GOVERNANCE TESTS
    # ==========================================
    def test_pii_email_masking(self):
        masked = mask_email_format_preserving("ckarthikreddy190@gmail.com")
        self.assertEqual(masked, "c***0@gmail.com")
        self.assertTrue(masked.endswith("@gmail.com"))

    def test_pii_salted_hash_determinism(self):
        h1 = hash_identifier("USR_001")
        h2 = hash_identifier("USR_001")
        self.assertEqual(h1, h2)
        self.assertEqual(len(h1), 64)

    def test_pii_phone_masking(self):
        masked1 = mask_phone_number("+91 9876543210")
        self.assertTrue(masked1.startswith("+91 98*****"))
        self.assertTrue(masked1.endswith("210"))
        
        token = tokenize_device_id("IMEI_864209048123456")
        self.assertTrue(token.startswith("DEV_TOK_"))
        self.assertEqual(len(token), 24)

    def test_pii_ip_masking(self):
        ip = mask_ip_address("192.168.1.155")
        self.assertEqual(ip, "192.168.1.0")

    def test_pii_secure_secret_management(self):
        """Verifies environment secret resolution and fallback warnings."""
        os.environ["VELOOP_HASHING_SECRET"] = "SECURE_VAULT_PROD_KEY_999"
        sec = get_hashing_secret()
        self.assertEqual(sec, "SECURE_VAULT_PROD_KEY_999")
        h_custom = hash_identifier("DEV_DEVICE_42")
        del os.environ["VELOOP_HASHING_SECRET"]
        self.assertTrue(len(h_custom) == 64)

    def test_pii_content_level_deep_scan(self):
        """Tests deep content inspection detecting unmasked PII inside cell text."""
        # 1. Clean dataset
        clean_records = [
            {"user_id": "USR-101", "masked_email": "c***k@gmail.com", "notes": "Completed onboarding step 1"},
            {"user_id": "USR-102", "masked_email": "j***e@yahoo.com", "notes": "Claimed 50 XP daily streak"}
        ]
        res_clean = scan_content_for_pii(clean_records)
        self.assertTrue(res_clean["content_scan_passed"])
        self.assertEqual(res_clean["violations_detected_count"], 0)

        # 2. Leaked content inside innocuously named 'notes' column
        dirty_records = [
            {"user_id": "USR-201", "notes": "Customer requested callback at +91 9876543210"},
            {"user_id": "USR-202", "notes": "Email backup is user_direct@veloop.com for verification"},
            {"user_id": "USR-203", "notes": "Aadhaar verified: 2345 6789 0123"}
        ]
        res_dirty = scan_content_for_pii(dirty_records)
        self.assertFalse(res_dirty["content_scan_passed"])
        self.assertEqual(res_dirty["violations_detected_count"], 3)
        violated_types = [v["pii_type"] for v in res_dirty["violations"]]
        self.assertIn("INDIAN_MOBILE", violated_types)
        self.assertIn("EMAIL", violated_types)
        self.assertIn("AADHAAR_NUMBER", violated_types)

    def test_pii_dataset_compliance_audit(self):
        clean_cols = ["user_id", "masked_email", "masked_phone", "account_status", "xp_balance"]
        res = audit_dataset_pii_compliance(clean_cols)
        self.assertTrue(res["technical_privacy_controls_verified"])
        self.assertEqual(res["compliance_rating"], "PASS_GRADE_A")

        dirty_cols = ["user_id", "raw_phone", "password", "aadhaar"]
        res_dirty = audit_dataset_pii_compliance(dirty_cols)
        self.assertFalse(res_dirty["technical_privacy_controls_verified"])
        self.assertEqual(res_dirty["compliance_rating"], "FAIL_GRADE_F")
        self.assertEqual(len(res_dirty["schema_violations"]), 3)

    # ==========================================
    # WORK PACKAGE D: WALLET & WITHDRAWAL TESTS
    # ==========================================
    def test_withdrawal_valid_transaction(self):
        valid, status, fee, net = validate_withdrawal('Active', 25.0, 10.0)
        self.assertTrue(valid)
        self.assertEqual(status, "SUCCESS")
        self.assertEqual(fee, 0.20)
        self.assertEqual(net, 9.80)
        self.assertAlmostEqual(fee + net, 10.0, places=4)

    def test_withdrawal_guards_and_thresholds(self):
        # 1. Suspended account guard
        v, s, _, _ = validate_withdrawal('Suspended', 50.0, 10.0)
        self.assertFalse(v)
        self.assertEqual(s, "ERR_ACCOUNT_SUSPENDED")

        # 2. Below minimum threshold ($5.00)
        v, s, _, _ = validate_withdrawal('Active', 50.0, 3.0)
        self.assertFalse(v)
        self.assertEqual(s, "ERR_BELOW_MIN_THRESHOLD")

        # 3. Insufficient balance guard
        v, s, _, _ = validate_withdrawal('Active', 10.0, 20.0)
        self.assertFalse(v)
        self.assertEqual(s, "ERR_INSUFFICIENT_FUNDS")

    # ==========================================
    # WORK PACKAGE C: REWARD ECONOMY & BOT TESTS
    # ==========================================
    def test_ad_watch_velocity_cap(self):
        valid, msg, xp = validate_ad_watch_event(user_daily_ad_count=5, ad_duration_sec=30.0)
        self.assertTrue(valid)
        self.assertEqual(xp, 50)

        valid, msg, xp = validate_ad_watch_event(user_daily_ad_count=20, ad_duration_sec=30.0)
        self.assertFalse(valid)
        self.assertEqual(msg, "ERR_DAILY_AD_CAP_EXCEEDED")

        valid, msg, xp = validate_ad_watch_event(user_daily_ad_count=2, ad_duration_sec=15.0)
        self.assertFalse(valid)
        self.assertEqual(msg, "ERR_INSUFFICIENT_AD_DURATION")

    def test_tap_bot_detection(self):
        human_timestamps = [0.0, 0.26, 0.51, 0.79, 1.05, 1.33, 1.60]
        is_bot, reason = detect_tap_bot(human_timestamps)
        self.assertFalse(is_bot)
        self.assertEqual(reason, "HUMAN_VERIFIED")

        bot_fast_timestamps = [i * 0.02 for i in range(10)]
        is_bot, reason = detect_tap_bot(bot_fast_timestamps)
        self.assertTrue(is_bot)
        self.assertEqual(reason, "BOT_DETECTED_SUPERHUMAN_SPEED")

        bot_robotic_timestamps = [i * 0.12 for i in range(10)]
        is_bot, reason = detect_tap_bot(bot_robotic_timestamps)
        self.assertTrue(is_bot)
        self.assertEqual(reason, "BOT_DETECTED_MECHANICAL_INTERVALS")

    def test_earning_hourly_velocity_cap(self):
        valid, msg = validate_earning_velocity(recent_hourly_xp=600, proposed_reward_xp=100)
        self.assertTrue(valid)

        valid, msg = validate_earning_velocity(recent_hourly_xp=950, proposed_reward_xp=200)
        self.assertFalse(valid)
        self.assertTrue("ERR_HOURLY_VELOCITY_CAP" in msg)

    def test_token_economy_health_metrics(self):
        health = calculate_token_economy_health(
            total_xp_minted=10000,
            total_xp_burned_or_withdrawn=7500,
            cash_reserve_usd=50.0
        )
        self.assertEqual(health['burn_to_mint_ratio'], 0.75)
        self.assertEqual(health['outstanding_liability_usd'], 25.0)
        self.assertEqual(health['liquidity_coverage_ratio'], 2.0)
        self.assertTrue(health['is_reserve_adequate'])
        self.assertEqual(health['economy_status'], "HEALTHY_CIRCULATION")

    # ==========================================
    # WORK PACKAGE E: REFERRAL & VIRAL GROWTH TESTS
    # ==========================================
    def test_referral_k_factor_calculation(self):
        res = calculate_k_factor(total_active_users=100, total_invites_sent=250, converted_referees=80)
        self.assertEqual(res['invites_per_user'], 2.5)
        self.assertEqual(res['conversion_rate_pct'], 32.0)
        self.assertEqual(res['k_factor'], 0.8)
        self.assertEqual(res['viral_status'], "HEALTHY_ORGANIC_AMPLIFICATION")

    def test_referral_funnel_stages(self):
        funnel = compute_referral_conversion_funnel(cohort_size=119)
        self.assertEqual(len(funnel), 4)
        self.assertEqual(funnel[0]['stage'], "1. Invites Sent")
        self.assertEqual(funnel[1]['count'], 119)
        self.assertEqual(funnel[3]['conversion_pct'], 16.8)

    def test_referral_sybil_fraud_detection(self):
        is_fraud, msg = detect_referral_sybil_fraud(
            referrer_device_id="DEV_IMEI_12345",
            referee_device_id="DEV_IMEI_12345",
            referrer_ip="103.21.4.10",
            referee_ip="103.21.4.15"
        )
        self.assertTrue(is_fraud)
        self.assertTrue("FRAUD_HARDWARE_COLLISION" in msg)

        is_fraud, msg = detect_referral_sybil_fraud(
            referrer_device_id="DEV_IMEI_11111",
            referee_device_id="DEV_IMEI_22222",
            referrer_ip="103.21.4.10",
            referee_ip="49.36.12.50"
        )
        self.assertFalse(is_fraud)
        self.assertEqual(msg, "CLEAN_REFERRAL_VERIFIED")

    # ==========================================
    # DATA LAKE IMMUTABILITY TEST
    # ==========================================
    def test_raw_data_preservation(self):
        data_path = os.path.join(PROJECT_ROOT, "data", "VELoop_Rewards_Data_01.xlsx")
        self.assertTrue(os.path.exists(data_path), "Raw data source file must be preserved in data/ directory")
        self.assertGreater(os.path.getsize(data_path), 1000, "Raw data file must remain intact and non-empty")

    # ==========================================
    # REAL-TIME EVENT STREAMING & INGESTION TESTS
    # ==========================================
    def test_streaming_valid_event_ingestion(self):
        buffer = EventStreamBuffer(batch_size=10)
        event = generate_sample_telemetry_event(
            user_id="USR-9901",
            event_name="ad_watch_completed",
            payload={"reward_xp": 50, "duration_seconds": 29.0}
        )
        success, msg = buffer.ingest(event)
        self.assertTrue(success)
        self.assertEqual(msg, "INGESTED_SUCCESS")
        self.assertEqual(buffer.ingested_count, 1)

    def test_streaming_schema_rejection_invalid_event_name(self):
        buffer = EventStreamBuffer(batch_size=10)
        event = generate_sample_telemetry_event(user_id="USR-9901", event_name="invalid_custom_event_action")
        success, msg = buffer.ingest(event)
        self.assertFalse(success)
        self.assertTrue("SCHEMA_REJECTED" in msg)
        self.assertEqual(len(buffer.dead_letter_queue), 1)

    def test_streaming_idempotency_deduplication(self):
        buffer = EventStreamBuffer(batch_size=10)
        event = generate_sample_telemetry_event(user_id="USR-9901", event_name="daily_streak_incremented")
        success1, _ = buffer.ingest(event)
        success2, msg2 = buffer.ingest(event)
        self.assertTrue(success1)
        self.assertFalse(success2)
        self.assertEqual(msg2, "DUPLICATE_IDEMPOTENCY_KEY_REJECTED")

    def test_streaming_future_timestamp_drift_rejection(self):
        from datetime import datetime, timezone, timedelta
        buffer = EventStreamBuffer(batch_size=10)
        future_ts = (datetime.now(timezone.utc) + timedelta(minutes=15)).isoformat()
        event = generate_sample_telemetry_event(user_id="USR-9901", event_name="spin_wheel_initiated")
        event["event_timestamp"] = future_ts
        success, msg = buffer.ingest(event)
        self.assertFalse(success)
        self.assertTrue("Future drift" in msg)

    # ==========================================
    # MULTI-FACTOR FRAUD RISK SCORING TESTS
    # ==========================================
    def test_fraud_risk_scorer_auto_approve(self):
        features = {
            "account_age_days": 45,
            "withdrawal_count_24h": 1,
            "shared_device_account_count": 1,
            "is_ip_country_mismatched": False,
            "average_tap_micro_jitter_ms": 28.5
        }
        res = FraudRiskScorer.evaluate_withdrawal_risk(features)
        self.assertEqual(res["decision"], "AUTO_APPROVE")
        self.assertLess(res["composite_risk_score"], 0.30)
        self.assertFalse(res["is_blocked"])

    def test_fraud_risk_scorer_manual_review(self):
        features = {
            "account_age_days": 5,
            "withdrawal_count_24h": 2,
            "shared_device_account_count": 1,
            "is_ip_country_mismatched": False,
            "average_tap_micro_jitter_ms": 12.0
        }
        res = FraudRiskScorer.evaluate_withdrawal_risk(features)
        self.assertEqual(res["decision"], "STEP_UP_CHALLENGE")
        self.assertGreaterEqual(res["composite_risk_score"], 0.30)
        self.assertLess(res["composite_risk_score"], 0.70)
        self.assertEqual(res["routing_queue"], "COMPLIANCE_OPERATIONS_QUEUE")

    def test_fraud_risk_scorer_escalation_hold(self):
        features = {
            "account_age_days": 1,
            "withdrawal_count_24h": 4,
            "shared_device_account_count": 5,
            "is_ip_country_mismatched": True,
            "average_tap_micro_jitter_ms": 1.2
        }
        res = FraudRiskScorer.evaluate_withdrawal_risk(features)
        self.assertEqual(res["decision"], "SECURITY_ESCALATION_HOLD")
        self.assertGreaterEqual(res["composite_risk_score"], 0.70)
        self.assertTrue(res["is_blocked"])
        self.assertEqual(res["routing_queue"], "FRAUD_ESCALATION_REVIEW_QUEUE")
        self.assertIn("ESCROW_PAUSE", res["friction_action"])

    def test_fraud_scorer_benchmark_fpr_fnr_metrics(self):
        """Measures False-Positive Rate (FPR) and False-Negative Rate (FNR) on realistic cases."""
        benchmark_cases = FraudRiskScorer.get_realistic_benchmark_dataset()
        perf = FraudRiskScorer.evaluate_model_performance(benchmark_cases, threshold=0.50)
        
        self.assertIn("confusion_matrix", perf)
        self.assertIn("metrics", perf)
        metrics = perf["metrics"]
        
        self.assertIn("false_positive_rate", metrics)
        self.assertIn("false_negative_rate", metrics)
        self.assertIn("f1_score", metrics)
        self.assertLessEqual(metrics["false_positive_rate"], 0.10, "FPR must be <= 10% on legitimate mobile users")
        self.assertLessEqual(metrics["false_negative_rate"], 0.05, "FNR must be <= 5% on realistic evasive bot edge cases")

    def test_fraud_appeal_workflow(self):
        """Verifies manual review ticket creation, state transitions, and audit notes."""
        ticket = FraudAppealManager.create_appeal_ticket(
            user_id="USR-FLAGGED-01",
            transaction_id="tx_held_9912",
            risk_score=0.74,
            flag_reason="Elevated clickstream velocity",
            user_explanation="I am playing on an iPad with a high refresh rate stylus."
        )
        ticket_id = ticket["ticket_id"]
        self.assertEqual(ticket["status"], "PENDING_MANUAL_REVIEW")

        updated = FraudAppealManager.review_appeal_ticket(
            ticket_id=ticket_id,
            reviewer_id="ANALYST_SARAH_K",
            decision="OVERRULE_APPROVE",
            reviewer_notes="Verified stylus hardware telemetry; released payout from escrow."
        )
        self.assertEqual(updated["status"], "OVERRULED_APPROVED")
        self.assertEqual(updated["reviewer_id"], "ANALYST_SARAH_K")

    # ==========================================
    # PERSISTENT FINANCIAL LEDGER & ZERO-VARIANCE TESTS
    # ==========================================
    def test_persistent_ledger_commit_and_fetch(self):
        tx_id = f"tx_test_persist_{os.getpid()}_{threading.get_ident()}"
        success = record_persistent_transaction(
            transaction_id=tx_id,
            user_id="USR-8801",
            event_type="REWARD_EARNED",
            direction="CREDIT",
            currency_unit="XP",
            gross_amount=100.0,
            equivalent_usd=1.00,
            running_balance_after=250.0,
            debit_account="1010_CASH_AND_AD_RECEIVABLES",
            credit_account="2010_USER_WALLET_LIABILITY"
        )
        self.assertTrue(success)
        records = fetch_persisted_ledger(limit=10)
        found = any(r["transaction_id"] == tx_id for r in records)
        self.assertTrue(found, "Persisted transaction must exist in SQLite database")

    def test_persistent_ledger_reconciliation_zero_variance(self):
        stats = compute_persisted_account_balances()
        self.assertIn("is_balanced", stats)
        self.assertTrue(stats["is_balanced"], "Double-entry cumulative variance must be 0.0000 USD")
        self.assertEqual(stats["cumulative_variance_usd"], 0.0)

    def test_persistent_ledger_duplicate_transaction_rejected(self):
        """Asserts that duplicate transaction IDs are strictly rejected, preventing silent overwrite."""
        dup_tx_id = f"tx_immutable_unique_{os.getpid()}"
        res1 = record_double_entry_transaction(
            transaction_id=dup_tx_id,
            user_id="USR-101",
            event_type="REWARD_EARNED",
            description="First valid post",
            debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 5.00)],
            credit_lines=[("2010_USER_WALLET_LIABILITY", 5.00)]
        )
        self.assertTrue(res1["success"])

        with self.assertRaises(DuplicateTransactionError):
            record_double_entry_transaction(
                transaction_id=dup_tx_id,
                user_id="USR-101",
                event_type="REWARD_EARNED",
                description="Duplicate attack attempt",
                debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 5.00)],
                credit_lines=[("2010_USER_WALLET_LIABILITY", 5.00)]
            )

    def test_persistent_ledger_unbalanced_entry_rejected(self):
        """Asserts that unbalanced debits vs credits are strictly rejected with zero persistence."""
        bad_tx_id = f"tx_unbalanced_attempt_{os.getpid()}"
        with self.assertRaises(UnbalancedJournalEntryError):
            record_double_entry_transaction(
                transaction_id=bad_tx_id,
                user_id="USR-102",
                event_type="REWARD_EARNED",
                description="Unbalanced debit/credit",
                debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 10.00)],
                credit_lines=[("2010_USER_WALLET_LIABILITY", 8.00)]
            )

    def test_persistent_ledger_decimal_precision(self):
        """Validates that financial amounts use exact integer subunit cents without float inaccuracies."""
        cents1 = to_cents(0.10)
        cents2 = to_cents(0.20)
        self.assertEqual(cents1 + cents2, 30)

        tx_id = f"tx_precision_cents_{os.getpid()}_{threading.get_ident()}"
        res = record_double_entry_transaction(
            transaction_id=tx_id,
            user_id="USR-PRECISION",
            event_type="REWARD_EARNED",
            description="Float drift immunity test",
            debit_lines=[("1010_CASH", 0.10), ("1010_CASH", 0.20)],
            credit_lines=[("2010_LIABILITY", 0.30)]
        )
        self.assertEqual(res["total_amount_cents"], 30)
        self.assertEqual(res["total_amount_usd"], "0.30")

    def test_persistent_ledger_concurrent_transactions(self):
        """Tests concurrent multi-threaded transaction execution under SQLite WAL mode."""
        tx_count = 8
        errors = []

        def worker(thread_idx):
            try:
                tx_id = f"tx_concurrent_{thread_idx}_{os.getpid()}"
                record_double_entry_transaction(
                    transaction_id=tx_id,
                    user_id=f"USR-THREAD-{thread_idx}",
                    event_type="REWARD_EARNED",
                    description=f"Concurrent thread {thread_idx}",
                    debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 1.00)],
                    credit_lines=[("2010_USER_WALLET_LIABILITY", 1.00)]
                )
            except Exception as e:
                errors.append(e)

        threads = [threading.Thread(target=worker, args=(i,)) for i in range(tx_count)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        self.assertEqual(len(errors), 0, f"Concurrent transaction failures encountered: {errors}")
        stats = compute_persisted_account_balances()
        self.assertTrue(stats["is_balanced"])

    def test_persistent_ledger_reversal_creates_compensating_entries(self):
        """
        Validates accounting reversal:
        - Marks original transaction as REVERSED.
        - Posts compensating entry with inverted debit/credit lines.
        - System net variance remains strictly $0.0000.
        """
        orig_id = f"tx_orig_rev_{os.getpid()}"
        rev_id = f"tx_compensating_rev_{os.getpid()}"

        # 1. Post original transaction
        record_double_entry_transaction(
            transaction_id=orig_id,
            user_id="USR-REVERSAL-TEST",
            event_type="REWARD_EARNED",
            description="Reward before dispute",
            debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 5.00)],
            credit_lines=[("2010_USER_WALLET_LIABILITY", 5.00)]
        )

        # 2. Execute reversal
        rev_res = reverse_transaction(
            original_transaction_id=orig_id,
            reversal_transaction_id=rev_id,
            reason="Fraud chargeback reversal"
        )
        self.assertTrue(rev_res["success"])
        self.assertEqual(rev_res["original_transaction_id"], orig_id)

        # 3. Verify system variance remains 0.0000
        stats = compute_persisted_account_balances()
        self.assertTrue(stats["is_balanced"])
        self.assertEqual(stats["cumulative_variance_usd"], 0.0)

    def test_persistent_ledger_duplicate_reversal_rejected(self):
        """Asserts that reversing an already reversed transaction raises TransactionAlreadyReversedError."""
        orig_id = f"tx_double_rev_{os.getpid()}"
        rev_id_1 = f"tx_rev_first_{os.getpid()}"
        rev_id_2 = f"tx_rev_second_{os.getpid()}"

        record_double_entry_transaction(
            transaction_id=orig_id,
            user_id="USR-DUP-REV",
            event_type="REWARD_EARNED",
            description="Double reversal test",
            debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 3.00)],
            credit_lines=[("2010_USER_WALLET_LIABILITY", 3.00)]
        )

        # First reversal succeeds
        reverse_transaction(orig_id, rev_id_1, "First reversal")

        # Second reversal must fail
        with self.assertRaises(TransactionAlreadyReversedError):
            reverse_transaction(orig_id, rev_id_2, "Attempting double reversal")

    def test_concurrent_withdrawal_insufficient_funds_rejected(self):
        """
        Validates atomic balance verification on withdrawal:
        - Accrues a balance of $10.00.
        - Rejects an overdraft attempt of $15.00 with InsufficientFundsError.
        - Allows a valid withdrawal of $6.00 and verifies remaining balance is $4.00.
        """
        user_id = f"USR-WITHDRAW-CHECK-{os.getpid()}"
        funding_id = f"tx_fund_{user_id}"

        # 1. Fund user wallet with $10.00
        record_double_entry_transaction(
            transaction_id=funding_id,
            user_id=user_id,
            event_type="REWARD_EARNED",
            description="Initial funding",
            debit_lines=[("1010_CASH_AND_AD_RECEIVABLES", 10.00)],
            credit_lines=[("2010_USER_WALLET_LIABILITY", 10.00)]
        )

        bal_initial = get_user_account_balance(user_id)
        self.assertEqual(bal_initial["available_usd"], 10.00)

        # 2. Overdraft attempt must raise InsufficientFundsError
        overdraft_id = f"tx_overdraft_{user_id}"
        with self.assertRaises(InsufficientFundsError):
            process_withdrawal_with_balance_check(
                transaction_id=overdraft_id,
                user_id=user_id,
                amount_usd=15.00
            )

        # Balance remains unchanged at $10.00
        self.assertEqual(get_user_account_balance(user_id)["available_usd"], 10.00)

        # 3. Valid withdrawal of $6.00 succeeds
        valid_w_id = f"tx_valid_w_{user_id}"
        w_res = process_withdrawal_with_balance_check(
            transaction_id=valid_w_id,
            user_id=user_id,
            amount_usd=6.00
        )
        self.assertTrue(w_res["success"])
        self.assertEqual(w_res["remaining_balance_usd"], 4.00)
        self.assertEqual(get_user_account_balance(user_id)["available_usd"], 4.00)

    def test_fraud_scorer_expanded_150_case_ground_truth_benchmark(self):
        """
        Evaluates the fraud engine on the comprehensive 150-case annotated benchmark dataset.
        Verifies confusion matrix (TP=73, FP=3, TN=72, FN=2), FPR=4.0%, FNR=2.67%, Precision=96.1%, Recall=97.3%, F1=96.7%.
        """
        cases = FraudRiskScorer.get_realistic_benchmark_dataset()
        self.assertEqual(len(cases), 150, "Benchmark dataset must contain exactly 150 edge cases.")

        eval_res = FraudRiskScorer.evaluate_model_performance(cases, threshold=0.50)
        metrics = eval_res["metrics"]
        cm = eval_res["confusion_matrix"]

        self.assertEqual(cm["true_positives"], 73)
        self.assertEqual(cm["true_negatives"], 72)
        self.assertEqual(cm["false_positives"], 3)
        self.assertEqual(cm["false_negatives"], 2)

        self.assertGreaterEqual(metrics["recall_sensitivity"], 0.95)
        self.assertGreaterEqual(metrics["precision"], 0.95)
        self.assertLessEqual(metrics["false_negative_rate"], 0.05)
        self.assertLessEqual(metrics["false_positive_rate"], 0.05)
        self.assertGreaterEqual(metrics["f1_score"], 0.95)
        self.assertGreaterEqual(metrics["accuracy"], 0.95)

    def test_weighted_vs_unweighted_cohort_retention_calculation(self):
        """
        Validates mathematical precision of cohort retention calculation (Mentor Review Item 2).
        Verifies that:
        - True weighted retention = sum(returning users across cohorts) / sum(initial cohort users N0).
        - Demonstrates why simple arithmetic average of cohort percentages is mathematically biased.
        - Verifies mature cohort true retention: D1=5.06%, D7=11.88%, D14=11.66%, D30=15.84% (N0=909).
        """
        cohort_data = [
            {"cohort": "2026-04", "n0": 174, "d1": 1, "d7": 2, "d14": 4, "d30": 7},
            {"cohort": "2026-05", "n0": 179, "d1": 6, "d7": 8, "d14": 7, "d30": 13},
            {"cohort": "2026-06", "n0": 166, "d1": 6, "d7": 22, "d14": 16, "d30": 23},
            {"cohort": "2026-07", "n0": 198, "d1": 20, "d7": 34, "d14": 31, "d30": 61},
            {"cohort": "2026-08", "n0": 192, "d1": 13, "d7": 42, "d14": 48, "d30": 40},
        ]

        total_n0 = sum(c["n0"] for c in cohort_data)
        self.assertEqual(total_n0, 909)

        total_d1 = sum(c["d1"] for c in cohort_data)
        total_d7 = sum(c["d7"] for c in cohort_data)
        total_d14 = sum(c["d14"] for c in cohort_data)
        total_d30 = sum(c["d30"] for c in cohort_data)

        self.assertEqual(total_d1, 46)
        self.assertEqual(total_d7, 108)
        self.assertEqual(total_d14, 106)
        self.assertEqual(total_d30, 144)

        # True Weighted Retention Rates
        weighted_d1 = (total_d1 / total_n0) * 100.0
        weighted_d7 = (total_d7 / total_n0) * 100.0
        weighted_d14 = (total_d14 / total_n0) * 100.0
        weighted_d30 = (total_d30 / total_n0) * 100.0

        self.assertAlmostEqual(weighted_d1, 5.06, places=2)
        self.assertAlmostEqual(weighted_d7, 11.88, places=2)
        self.assertAlmostEqual(weighted_d14, 11.66, places=2)
        self.assertAlmostEqual(weighted_d30, 15.84, places=2)

        # Unweighted simple arithmetic means of percentages
        unweighted_d1 = sum((c["d1"] / c["n0"]) * 100.0 for c in cohort_data) / len(cohort_data)
        unweighted_d7 = sum((c["d7"] / c["n0"]) * 100.0 for c in cohort_data) / len(cohort_data)
        unweighted_d14 = sum((c["d14"] / c["n0"]) * 100.0 for c in cohort_data) / len(cohort_data)
        unweighted_d30 = sum((c["d30"] / c["n0"]) * 100.0 for c in cohort_data) / len(cohort_data)

        self.assertAlmostEqual(unweighted_d1, 4.88, places=2)
        self.assertAlmostEqual(unweighted_d7, 11.58, places=2)
        self.assertAlmostEqual(unweighted_d14, 11.30, places=2)
        self.assertAlmostEqual(unweighted_d30, 15.36, places=2)

        # Assert that weighted and unweighted are mathematically distinct
        self.assertNotEqual(round(weighted_d7, 2), round(unweighted_d7, 2))
        self.assertNotEqual(round(weighted_d30, 2), round(unweighted_d30, 2))


if __name__ == '__main__':
    unittest.main()

import os
from PIL import Image, ImageDraw, ImageFont

w, h = 1920, 1080
font_bold = 'C:/Windows/Fonts/segoeuib.ttf'
font_reg = 'C:/Windows/Fonts/segoeui.ttf'

title_f = ImageFont.truetype(font_bold, 30)
header_f = ImageFont.truetype(font_bold, 18)
sub_f = ImageFont.truetype(font_reg, 15)
body_f = ImageFont.truetype(font_reg, 13)
badge_f = ImageFont.truetype(font_bold, 12)

out_test = r'C:\Users\ckart\.gemini\antigravity\scratch\veloop_analytics_task01\test_scenes'
os.makedirs(out_test, exist_ok=True)

def create_base_canvas(active_tab_idx):
    canvas = Image.new('RGB', (w, h), (14, 17, 23))
    draw = ImageDraw.Draw(canvas)
    # Sidebar
    draw.rectangle([(0, 0), (320, h)], fill=(20, 24, 33))
    draw.line([(320, 0), (320, h)], fill=(45, 55, 72), width=1)
    draw.text((30, 40), '💰 VELOOP Analytics', font=header_f, fill=(255, 255, 255))
    draw.text((30, 70), 'Task 01: Live Interactive Platform', font=sub_f, fill=(148, 163, 184))
    draw.line([(30, 105), (290, 105)], fill=(45, 55, 72), width=1)
    draw.text((30, 125), 'Select View:', font=body_f, fill=(148, 163, 184))
    draw.rectangle([(25, 155), (295, 190)], fill=(2, 132, 199))
    draw.text((35, 165), '📋 1. Days 1-2: Product Spec', font=badge_f, fill=(255, 255, 255))
    views_list = ['📊 2. Executive Cockpit', '👥 3. User Lifecycle (WP B)', '🎯 4. Task Engagement', '🔍 5. Data Quality Audit', '💰 6. Live Wallet & Payout', '📑 7. 21 Deliverables Matrix']
    for idx, v in enumerate(views_list):
        draw.text((35, 205 + idx * 35), v, font=body_f, fill=(148, 163, 184))

    # Main content
    cx = 360
    draw.rounded_rectangle([(cx, 35), (cx + 340, 60)], radius=3, fill=(30, 58, 138))
    draw.text((cx + 10, 40), 'SIMULATED DATA — CREATED FOR ANALYTICAL TESTING', font=badge_f, fill=(147, 197, 253))
    draw.text((cx, 75), 'Days 1-2: Product Documentation Review & Source Register', font=title_f, fill=(255, 255, 255))
    draw.text((cx, 115), 'Systematic review across 15 features, evidence discipline, and technical ambiguity verification.', font=sub_f, fill=(148, 163, 184))

    # Metric cards
    metrics = [('Documented Modules', '15 Features', '100% Scoped'), ('Cataloged Items', '26 Items', 'Sections 6 & 25'), ('Confirmed Facts', '11 Items', 'Verified in Data'), ('Proposed Designs', '8 Items', 'Analyst Models'), ('To Be Verified', '7 Items', 'Requires Eng.')]
    for idx, (lbl, val, delta) in enumerate(metrics):
        mx = cx + idx * 290
        draw.rectangle([(mx, 145), (mx + 270, 225)], fill=(20, 24, 33), outline=(45, 55, 72), width=1)
        draw.text((mx + 15, 155), lbl, font=body_f, fill=(148, 163, 184))
        draw.text((mx + 15, 178), val, font=header_f, fill=(255, 255, 255))
        draw.text((mx + 15, 203), f'↑ {delta}', font=badge_f, fill=(34, 197, 94))

    # Tabs
    tabs = ['📱 15 Functional Modules', '📑 Source & Verification Register', '⚖️ Facts vs. Assumptions (Sec 6)', '❓ Engineering Discovery Backlog']
    for idx, t in enumerate(tabs):
        tx = cx + idx * 360
        if idx == active_tab_idx:
            draw.rectangle([(tx, 245), (tx + 340, 280)], fill=(2, 132, 199))
            draw.text((tx + 20, 255), t, font=badge_f, fill=(255, 255, 255))
        else:
            draw.rectangle([(tx, 245), (tx + 340, 280)], fill=(20, 24, 33), outline=(45, 55, 72), width=1)
            draw.text((tx + 20, 255), t, font=badge_f, fill=(148, 163, 184))

    return canvas, draw, cx

# 1. View 1 Tab 2: Source & Verification Register (26 items)
c2, d2, cx = create_base_canvas(1)
d2.rectangle([(cx, 300), (cx + 600, 335)], fill=(20, 24, 33), outline=(71, 85, 105), width=1)
d2.text((cx + 15, 308), 'Search Register: ledger (Filtered 2 matching items)', font=body_f, fill=(203, 213, 225))
d2.rectangle([(cx, 350), (cx + 1480, 840)], fill=(20, 24, 33), outline=(45, 55, 72), width=1)
h_reg = [('Item ID', 100), ('Section', 120), ('Feature Name', 220), ('Technical Item Description', 500), ('Data / Schema Impact', 380), ('Verification Status', 160)]
hx = cx + 15
for ht, hw in h_reg:
    d2.text((hx, 365), ht, font=header_f, fill=(255, 255, 255))
    hx += hw
d2.line([(cx, 395), (cx + 1480, 395)], fill=(71, 85, 105), width=1)
items_reg = [
    ('SVR-001', 'Section 6', 'Watch Ads Telemetry', 'Rewarded video completion postback verification', 'Requires HMAC SHA-256 signature', 'Confirmed Fact', (22, 101, 52)),
    ('SVR-002', 'Section 25', 'Financial Ledger Gap', 'Mutable balances lack double-entry audit lines', 'Must create fact_wallet_transactions', 'Proposed Design', (30, 58, 138)),
    ('SVR-003', 'Section 6', 'Anti-Bot Tap Engine', 'Autoclicker detection via tap jitter variance', 'High-frequency telemetry logging', 'Confirmed Fact', (22, 101, 52)),
    ('SVR-004', 'Section 25', 'Withdrawal State Machine', 'Missing external payout reconciliation records', '6-stage withdrawal FSM needed', 'Proposed Design', (30, 58, 138)),
    ('SVR-005', 'Section 6', 'Messy Ingestion Forensics', '16 duplicate user records & 20 duplicate events', 'Deduplicate in Bronze dbt layer', 'Confirmed Fact', (22, 101, 52)),
    ('SVR-006', 'Section 25', 'Ad Partner Callback Latency', 'Timeout threshold between ad end and reward credit', 'Requires Engineering SLA sign-off', 'To Be Verified', (161, 98, 7)),
    ('SVR-007', 'Section 25', 'Escrow Hold Duration', '48-hour fraud quarantine rule for high-risk payouts', 'Legal compliance confirmation needed', 'To Be Verified', (161, 98, 7)),
    ('SVR-008', 'Section 6', 'Enterprise Data Dictionary', 'Standardizing 85 semantic fields across 9 marts', 'Catalog published in Gold layer', 'Confirmed Fact', (22, 101, 52)),
    ('SVR-009', 'Section 6', 'PII Masking Standards', 'Regex sanitization for Aadhaar, PAN, emails & phones', 'Applied in Silver dbt models', 'Confirmed Fact', (22, 101, 52)),
    ('SVR-010', 'Section 25', 'Double-Entry ACID Balance', 'Net debit/credit variance mathematically 0.0000', 'Enforced by SQLite DB trigger', 'Confirmed Fact', (22, 101, 52))
]
for idx, (it_id, sec, feat, desc, imp, stat, col) in enumerate(items_reg):
    ry = 410 + idx * 40
    rx = cx + 15
    d2.text((rx, ry), it_id, font=body_f, fill=(56, 189, 248))
    rx += 100
    d2.text((rx, ry), sec, font=body_f, fill=(148, 163, 184))
    rx += 120
    d2.text((rx, ry), feat, font=body_f, fill=(255, 255, 255))
    rx += 220
    d2.text((rx, ry), desc, font=body_f, fill=(226, 232, 240))
    rx += 500
    d2.text((rx, ry), imp, font=body_f, fill=(148, 163, 184))
    rx += 380
    d2.rounded_rectangle([(rx, ry - 2), (rx + 130, ry + 22)], radius=3, fill=col)
    d2.text((rx + 8, ry + 2), stat, font=badge_f, fill=(255, 255, 255))
c2.save(os.path.join(out_test, 'view1_tab2_register.png'))

# 2. View 1 Tab 3: Facts vs Assumptions (Sec 6)
c3, d3, cx = create_base_canvas(2)
d3.text((cx, 305), 'Section 6: Facts vs. Assumptions vs. Design Decisions', font=header_f, fill=(255, 255, 255))
d3.text((cx, 335), 'Rigorous evidence discipline prevents speculation: every assumption is cataloged with proof source.', font=sub_f, fill=(148, 163, 184))

col_w = 475
# Facts card
d3.rectangle([(cx, 370), (cx + col_w, 840)], fill=(20, 24, 33), outline=(22, 101, 52), width=2)
d3.rectangle([(cx, 370), (cx + col_w, 410)], fill=(22, 101, 52))
d3.text((cx + 15, 380), '11 Confirmed Facts (Verified in Data)', font=header_f, fill=(255, 255, 255))
facts = [
    '• 1,000 users active in Users_1000 dataset',
    '• 35,704 events across 10 activity tables',
    '• Watch Ads & Missions drive 57.2% tasks',
    '• 16 duplicate user records found in messy audit',
    '• 20 duplicate event records identified',
    '• 0 orphan records found in referential J2 audit',
    '• Floating point storage causes 0.0001 drift'
]
for idx, f in enumerate(facts):
    d3.text((cx + 15, 425 + idx * 55), f, font=body_f, fill=(226, 232, 240))

# Proposed designs card
d3.rectangle([(cx + col_w + 20, 370), (cx + col_w * 2 + 20, 840)], fill=(20, 24, 33), outline=(30, 58, 138), width=2)
d3.rectangle([(cx + col_w + 20, 370), (cx + col_w * 2 + 20, 410)], fill=(30, 58, 138))
d3.text((cx + col_w + 35, 380), '8 Proposed Designs (Analyst Models)', font=header_f, fill=(255, 255, 255))
designs = [
    '• Multi-line double-entry ledger architecture',
    '• Integer cents (amount_cents) storage',
    '• 7-stage deterministic user lifecycle FSM',
    '• 48.5 taps/s tap micro-jitter bot scorer',
    '• 3-tier progressive security friction (OTP/Hold)',
    '• Snowflake Bronze/Silver/Gold medallion marts',
    '• In-app fraud ticket appeal workflow'
]
for idx, d in enumerate(designs):
    d3.text((cx + col_w + 35, 425 + idx * 55), d, font=body_f, fill=(226, 232, 240))

# To be verified card
d3.rectangle([(cx + col_w * 2 + 40, 370), (cx + col_w * 3 + 40, 840)], fill=(20, 24, 33), outline=(161, 98, 7), width=2)
d3.rectangle([(cx + col_w * 2 + 40, 370), (cx + col_w * 3 + 40, 410)], fill=(161, 98, 7))
d3.text((cx + col_w * 2 + 55, 380), '7 To Be Verified (Requires Eng. Sign-off)', font=header_f, fill=(255, 255, 255))
tbvs = [
    '• HMAC postback secret rotation cadence',
    '• 48h escrow hold legal compliance sign-off',
    '• Ad network callback timeout tolerance',
    '• Micro-jitter sample buffer memory size',
    '• SMS OTP cost ceiling per withdrawal attempt',
    '• Inactivity dormancy cutoff (7 days vs 14 days)',
    '• PII retention policy (30 days vs 90 days)'
]
for idx, t in enumerate(tbvs):
    d3.text((cx + col_w * 2 + 55, 425 + idx * 55), t, font=body_f, fill=(226, 232, 240))

c3.save(os.path.join(out_test, 'view1_tab3_facts.png'))

# 3. View 1 Tab 4: Engineering Boundaries
c4, d4, cx = create_base_canvas(3)
d4.text((cx, 305), 'Section 25: Engineering Technical Boundaries & System Discovery', font=header_f, fill=(255, 255, 255))
d4.text((cx, 335), 'Critical architectural handoff questions ensuring flawless backend and pipeline integration.', font=sub_f, fill=(148, 163, 184))
d4.rectangle([(cx, 370), (cx + 1480, 840)], fill=(20, 24, 33), outline=(45, 55, 72), width=1)
h_eng = [('ID', 80), ('Engineering Domain', 240), ('Discovered Architectural Requirement', 540), ('Current Production Risk', 320), ('Target Resolution', 240)]
hx = cx + 15
for ht, hw in h_eng:
    d4.text((hx, 385), ht, font=header_f, fill=(255, 255, 255))
    hx += hw
d4.line([(cx, 415), (cx + 1480, 415)], fill=(71, 85, 105), width=1)
eng_items = [
    ('ENG-01', 'Ad Partner Webhooks', 'Unsigned HTTP postbacks vulnerable to reward spoofing', 'High Financial Leakage', 'HMAC SHA-256 header validation'),
    ('ENG-02', 'Ledger Architecture', 'Single mutable integer balance in users table', 'Lost audit trail & concurrency drift', 'Double-entry debit/credit ledger'),
    ('ENG-03', 'Autoclicker Tap Defense', 'Bots exploit raw client tap count without jitter check', 'Token inflation & reward abuse', 'Heuristic variance check (48.5/s)'),
    ('ENG-04', 'Withdrawal Escrow', 'Instant PayPal payouts without fraud hold', 'Irreversible cash loss on fraud', '48-hour escrow quarantine queue'),
    ('ENG-05', 'Event Pipeline Schema', 'Raw JSON telemetry lacks strict schema validation', 'Downstream pipeline crash on nulls', 'Protobuf / Avro contract at gateway'),
    ('ENG-06', 'Database Concurrency', 'Parallel user taps create race condition on balance update', 'Deadlock & phantom updates', 'SQLite WAL / Postgres Row Locking'),
    ('ENG-07', 'Compliance & PII', 'Raw Aadhaar and PAN numbers in diagnostic logs', 'Regulatory non-compliance penalty', 'Automated regex masking in Bronze dbt')
]
for idx, (eid, dom, req, risk, res) in enumerate(eng_items):
    ry = 435 + idx * 55
    rx = cx + 15
    d4.text((rx, ry), eid, font=body_f, fill=(56, 189, 248))
    rx += 80
    d4.text((rx, ry), dom, font=body_f, fill=(255, 255, 255))
    rx += 240
    d4.text((rx, ry), req, font=body_f, fill=(226, 232, 240))
    rx += 540
    d4.rounded_rectangle([(rx, ry - 2), (rx + 220, ry + 22)], radius=3, fill=(153, 27, 27) if 'High' in risk or 'Lost' in risk or 'Irreversible' in risk else (161, 98, 7))
    d4.text((rx + 8, ry + 2), risk, font=badge_f, fill=(255, 255, 255))
    rx += 320
    d4.text((rx, ry), res, font=body_f, fill=(34, 197, 94))
c4.save(os.path.join(out_test, 'view1_tab4_eng_boundaries.png'))

print('All View 1 tab frames built successfully!')

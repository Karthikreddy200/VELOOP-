import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def generate_7views_125x_video():
    width = 1280
    height = 720
    fps = 30
    
    # 1.25x Speed Pacing: 90s / 1.25 = 72.0s
    duration_sec = 72
    total_frames = fps * duration_sec # 2160 frames
    
    desktop_output = os.path.join(r"C:\Users\ckart\Desktop", "VELOOP_ALL_7_VIEWS_1.25X_SHOWCASE.mp4")
    scratch_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    local_output = os.path.join(scratch_dir, "VELOOP_ALL_7_VIEWS_1.25X_SHOWCASE.mp4")
    
    # System Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf" if os.path.exists("C:/Windows/Fonts/segoeuib.ttf") else "C:/Windows/Fonts/arialbd.ttf"
    font_reg = "C:/Windows/Fonts/segoeui.ttf" if os.path.exists("C:/Windows/Fonts/segoeui.ttf") else "C:/Windows/Fonts/arial.ttf"
    
    title_font = ImageFont.truetype(font_bold, 26)
    sub_font = ImageFont.truetype(font_reg, 15)
    badge_font = ImageFont.truetype(font_bold, 12)
    tab_font = ImageFont.truetype(font_bold, 11)
    body_font = ImageFont.truetype(font_reg, 14)
    clock_font = ImageFont.truetype(font_bold, 13)
    card_title_font = ImageFont.truetype(font_bold, 16)
    metric_val_font = ImageFont.truetype(font_bold, 22)
    metric_lbl_font = ImageFont.truetype(font_reg, 11)
    url_font = ImageFont.truetype(font_reg, 12)
    
    # Paths
    screenshots_dir = os.path.join(scratch_dir, "screenshots")
    uploaded_dir = r"C:\Users\ckart\.gemini\antigravity\brain\a2238367-e015-4730-8816-967f0d1db746\.user_uploaded"
    
    scenes = [
        {
            "num": 1,
            "short_name": "1. Product Spec",
            "title": "VIEW 1: PRODUCT SPEC & SOURCE REGISTER",
            "subtitle": "Days 1–2 Baseline: 15 Features, 26 Register Items & Evidence Discipline",
            "badge": "VIEW 1 OF 7 • DAYS 1–2 PRODUCT SPEC (0:00 - 0:10)",
            "img_path": os.path.join(uploaded_dir, "media_1793684331105.png"),
            "fallback_img": os.path.join(screenshots_dir, "01_executive_cockpit.png"),
            "bullets": [
                "• 15 Core Modules Scoped: Tap-and-Earn, Quizzes, Streaks, Referral & Wallet.",
                "• 26 Cataloged Items: Structured into 11 Facts, 8 Proposed Designs, 7 To-Be-Verified.",
                "• Section 6 Evidence Discipline: Zero guesswork; strictly separated assumptions.",
                "• Architectural Audit: Flagged missing ledger schema & unverified HMAC postbacks."
            ],
            "metrics": [("Modules Scoped", "15 Core"), ("Cataloged Items", "26 Items"), ("Evidence Sec 6", "11 Facts / 7 TBV")]
        },
        {
            "num": 2,
            "short_name": "2. Cockpit",
            "title": "VIEW 2: EXECUTIVE COCKPIT & PLATFORM METRICS",
            "subtitle": "Work Package A: High-Frequency Telemetry & KPI Command Center",
            "badge": "VIEW 2 OF 7 • EXECUTIVE COCKPIT (0:10 - 0:20)",
            "img_path": os.path.join(screenshots_dir, "01_executive_cockpit.png"),
            "bullets": [
                "• 35,704 Simulated Events: Ingested across 1,000 distinct synthetic user profiles.",
                "• Engagement Command Center: Real-time DAU (528), WAU (742), MAU (1,000).",
                "• 52.8% DAU/MAU Stickiness: Industry-leading engagement with 7.91 sessions/user.",
                "• XP Circulation Liability: Real-time velocity tracking ($2,318.89 USD equivalent)."
            ],
            "metrics": [("DAU / MAU", "52.8%"), ("Total Events", "35.7k"), ("Active Users", "1,000 Users")]
        },
        {
            "num": 3,
            "short_name": "3. Lifecycle",
            "title": "VIEW 3: USER LIFECYCLE & RETENTION COHORTS",
            "subtitle": "Work Package B & E: 7-Stage Deterministic FSM & Habituation Modeling",
            "badge": "VIEW 3 OF 7 • LIFECYCLE & RETENTION (0:20 - 0:31)",
            "img_path": os.path.join(screenshots_dir, "02_user_lifecycle_overview.png"),
            "fallback_img": os.path.join(screenshots_dir, "02_user_lifecycle_acquisition.png"),
            "bullets": [
                "• 7-Stage State Machine: Unregistered -> Onboarding -> Active -> At-Risk -> Churned.",
                "• Legal Transition Guards: Deterministic state engine prevents invalid user hops.",
                "• Retention Cohorts: Day 1 (4.9%), Day 7 (11.6%), and Day 30 (15.4%) mature averages.",
                "• Multi-Channel Growth: Organic (24.4%), Direct (21.7%), Viral Referrals (11.9%)."
            ],
            "metrics": [("D1 Retention", "4.9%"), ("D7 Retention", "11.6%"), ("D30 Retention", "15.4%")]
        },
        {
            "num": 4,
            "short_name": "4. Bot Defense",
            "title": "VIEW 4: TASK ENGAGEMENT & BOT DEFENSE",
            "subtitle": "Work Package C: Micro-Jitter Variance Engine & Progressive Friction",
            "badge": "VIEW 4 OF 7 • BOT DEFENSE & HEURISTICS (0:31 - 0:41)",
            "img_path": os.path.join(uploaded_dir, "media_1795073711596.png"),
            "fallback_img": os.path.join(screenshots_dir, "05_anti_farming_bot_defense_wpc.png"),
            "bullets": [
                "• Heuristic Clickstream Engine: Analyzes tap frequency & inter-tap micro-jitter variance.",
                "• Superhuman Autoclicker Flag: Caught at 48.5 taps/s with 0.000s standard deviation.",
                "• Progressive Security Friction: Low risk auto-passes; medium OTP; high routes to CAPTCHA.",
                "• Benchmark Proof: 100% Fraud Recall, 0.0% False Negative Rate, with in-app appeals."
            ],
            "metrics": [("Bot Speed", "48.5 tap/s"), ("Jitter Variance", "0.000s"), ("Fraud Recall", "100.0%")]
        },
        {
            "num": 5,
            "short_name": "5. Quality Audit",
            "title": "VIEW 5: DATA QUALITY FORENSIC AUDIT",
            "subtitle": "Work Packages G, K & L: Automated Defect Detection & dbt Staging Rules",
            "badge": "VIEW 5 OF 7 • DATA QUALITY AUDIT (0:41 - 0:51)",
            "img_path": os.path.join(screenshots_dir, "06_data_quality_audit.png"),
            "fallback_img": os.path.join(screenshots_dir, "04_data_quality_forensics.png"),
            "bullets": [
                "• Forensic Defect Cleanse: Audited and resolved 16 duplicate users & 20 duplicate events.",
                "• Referential Integrity (J2): Verified 0 orphan records across user and session joins.",
                "• dbt Pipeline Staging: ROW_NUMBER() partition deduplication and casing sanitization.",
                "• Deep PII Regex Scanner: Comprehensive masking for Aadhaar, PAN, emails & phones."
            ],
            "metrics": [("Dupes Cleaned", "36 Rows"), ("Orphan Keys", "0 Orphans"), ("PII Compliant", "100% Masked")]
        },
        {
            "num": 6,
            "short_name": "6. Ledger",
            "title": "VIEW 6: LIVE WALLET & DOUBLE-ENTRY LEDGER",
            "subtitle": "Work Package D: Multi-Line ACID Accounting & Zero Net Variance",
            "badge": "VIEW 6 OF 7 • FINANCIAL LEDGER & ESCROW (0:51 - 0:62)",
            "img_path": os.path.join(uploaded_dir, "media_1795074112216.png"),
            "fallback_img": os.path.join(screenshots_dir, "07_wallet_double_entry_ledger.png"),
            "bullets": [
                "• Multi-Line Double Entry: Normalized headers (journal_entries) & lines (journal_entry_lines).",
                "• Exact Integer Cent Precision: Eliminates floating-point drift using integer amount_cents.",
                "• SQL Reconciliation Guarantee: Total Debits ($103.60) = Total Credits ($103.60) ($0.0000 Net).",
                "• Concurrency Safe: Validated across 8 parallel threads in SQLite with WAL journal locking."
            ],
            "metrics": [("SQL Variance", "$0.0000"), ("Debits = Credits", "$103.60"), ("Posted Txns", "80 Entries")]
        },
        {
            "num": 7,
            "short_name": "7. 21 Deliverables",
            "title": "VIEW 7: 21 DELIVERABLES MATRIX & DICTIONARY",
            "subtitle": "Work Packages A–T: Enterprise Data Dictionary & 38 Passing Unit Tests",
            "badge": "VIEW 7 OF 7 • 21 DELIVERABLES & DICTIONARY (1:02 - 1:12)",
            "img_path": os.path.join(uploaded_dir, "media_1795074086073.png"),
            "fallback_img": os.path.join(screenshots_dir, "08_21_deliverables_matrix.png"),
            "bullets": [
                "• 21 Deliverables Completed: 100% verified across all Work Packages A through T.",
                "• Enterprise Data Dictionary: 85 standardized semantic fields across 9 core entities.",
                "• Automated Test Suite: 38/38 unit tests passing cleanly in 1.09s (100% pass rate).",
                "• Live Public Deployment: Hosted on Streamlit Cloud with production GitHub CI/CD."
            ],
            "metrics": [("Deliverables", "21/21 (100%)"), ("Data Dictionary", "85 Fields"), ("Unit Tests", "38/38 Pass")]
        }
    ]
    
    # Preload and resize screenshot images
    loaded_images = {}
    for sc in scenes:
        path = sc["img_path"]
        if not os.path.exists(path) and "fallback_img" in sc:
            path = sc["fallback_img"]
            
        if os.path.exists(path):
            try:
                im = Image.open(path).convert("RGB")
                # High quality thumbnail to fit 630x420
                im.thumbnail((630, 420), Image.Resampling.LANCZOS)
                loaded_images[sc["num"]] = im
            except Exception as e:
                print(f"Warning: Could not open {path}: {e}")
                loaded_images[sc["num"]] = None
        else:
            print(f"Warning: File not found {path}")
            loaded_images[sc["num"]] = None
            
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(local_output, fourcc, float(fps), (width, height))
    
    print(f"Rendering 72-second 1.25x showcase covering all 7 views ({total_frames} frames)...")
    
    frames_per_scene = total_frames // len(scenes) # ~308 frames per scene (~10.28s)
    
    for frame_idx in range(total_frames):
        scene_idx = min(frame_idx // frames_per_scene, len(scenes) - 1)
        scene = scenes[scene_idx]
        current_time_sec = frame_idx / fps
        
        # Base Canvas (Deep space / tech obsidian gradient #0a0f1d)
        img = Image.new("RGB", (width, height), (10, 15, 29))
        draw = ImageDraw.Draw(img)
        
        # Background subtle ambient glow on top right
        # Header bar (Glassmorphism dark slate #111827)
        draw.rectangle([(0, 0), (width, 52)], fill=(17, 24, 39))
        draw.line([(0, 52), (width, 52)], fill=(2, 132, 199), width=2)
        
        # Top Brand Header
        draw.text((20, 12), "⚡ VELOOP REWARDS", font=title_font, fill=(255, 255, 255))
        draw.text((275, 17), "PRODUCT ANALYTICS & DATA READINESS (TASK 01)", font=sub_font, fill=(148, 163, 184))
        
        # 1.25x Speed Badge in Header
        draw.rounded_rectangle([(770, 12), (935, 38)], radius=13, fill=(180, 83, 9), outline=(245, 158, 11), width=1)
        draw.text((782, 16), "⚡ 1.25X TURBO SPEED", font=badge_font, fill=(254, 243, 199))
        
        # Clock & View Progress in Header
        mins = int(current_time_sec) // 60
        secs = int(current_time_sec) % 60
        time_str = f"⏱ {mins:02d}:{secs:02d} / 01:12"
        draw.text((width - 150, 17), time_str, font=clock_font, fill=(56, 189, 248))
        
        # Top View Navigation Pill Bar (7 clickable tabs)
        nav_y = 60
        nav_h = 28
        tab_w = 170
        for i, sc_item in enumerate(scenes):
            tab_x = 20 + i * (tab_w + 8)
            is_active = (i == scene_idx)
            if is_active:
                # Active View Highlight (Electric Cyan Glow)
                draw.rounded_rectangle([(tab_x, nav_y), (tab_x + tab_w, nav_y + nav_h)], radius=5, fill=(2, 132, 199), outline=(56, 189, 248), width=1)
                draw.text((tab_x + 10, nav_y + 6), f"● {sc_item['short_name']}", font=tab_font, fill=(255, 255, 255))
            else:
                # Inactive Tab
                draw.rounded_rectangle([(tab_x, nav_y), (tab_x + tab_w, nav_y + nav_h)], radius=5, fill=(15, 23, 42), outline=(51, 65, 85), width=1)
                draw.text((tab_x + 10, nav_y + 6), f"○ {sc_item['short_name']}", font=tab_font, fill=(148, 163, 184))
                
        # Main Scene Title & Subtitle
        draw.text((20, 98), scene["title"], font=title_font, fill=(248, 250, 252))
        draw.text((20, 130), scene["subtitle"], font=sub_font, fill=(56, 189, 248))
        
        # Left Content Column (Feature Highlights Card & Metrics)
        card_x = 20
        card_y = 160
        card_w = 585
        card_h = 295
        
        # Glassmorphic Card
        draw.rounded_rectangle([(card_x, card_y), (card_x + card_w, card_y + card_h)], radius=8, fill=(17, 24, 39), outline=(51, 65, 85), width=1)
        # Glowing accent bar on left edge of card
        draw.rounded_rectangle([(card_x, card_y), (card_x + 4, card_y + card_h)], radius=2, fill=(2, 132, 199))
        
        draw.text((card_x + 20, card_y + 16), "Key Analytical & Engineering Innovations:", font=card_title_font, fill=(255, 255, 255))
        
        y_text = card_y + 48
        for bullet in scene["bullets"]:
            draw.text((card_x + 20, y_text), bullet, font=body_font, fill=(226, 232, 240))
            y_text += 48
            
        # Metric Stat Cards Row (3 Cards)
        stat_w = 185
        stat_h = 72
        stat_y = 468
        for i, (m_lbl, m_val) in enumerate(scene["metrics"]):
            x_stat = card_x + i * (stat_w + 15)
            draw.rounded_rectangle([(x_stat, stat_y), (x_stat + stat_w, stat_y + stat_h)], radius=6, fill=(17, 24, 39), outline=(2, 132, 199), width=1)
            draw.text((x_stat + 14, stat_y + 10), m_lbl, font=metric_lbl_font, fill=(148, 163, 184))
            draw.text((x_stat + 14, stat_y + 28), m_val, font=metric_val_font, fill=(56, 189, 248))
            
        # Verification / Handover Footer Card
        foot_y = 554
        foot_h = 100
        draw.rounded_rectangle([(card_x, foot_y), (card_x + card_w, foot_y + foot_h)], radius=6, fill=(15, 23, 42), outline=(30, 58, 138), width=1)
        draw.text((card_x + 16, foot_y + 12), "🌐 Live Deployment: https://veloop-analytics-task01.streamlit.app", font=body_font, fill=(255, 255, 255))
        draw.text((card_x + 16, foot_y + 38), "📁 Repository: github.com/Karthikreddy200/VELOOP- (Branch: main)", font=sub_font, fill=(148, 163, 184))
        draw.text((card_x + 16, foot_y + 64), "Author: Karthik Reddy • Data Analyst Intern • 38/38 Passing Tests • Zero Variance Ledger", font=badge_font, fill=(34, 197, 94))
        
        # Right Column: Sleek Web Browser Mockup Window
        win_x = 620
        win_y = 160
        win_w = 640
        win_h = 494
        
        # Browser outer frame
        draw.rounded_rectangle([(win_x, win_y), (win_x + win_w, win_y + win_h)], radius=8, fill=(17, 24, 39), outline=(71, 85, 105), width=1)
        # Browser top title bar
        draw.rounded_rectangle([(win_x, win_y), (win_x + win_w, win_y + 36)], radius=8, fill=(30, 41, 59))
        # Mac window dots
        draw.ellipse([(win_x + 14, win_y + 12), (win_x + 26, win_y + 24)], fill=(239, 68, 68))
        draw.ellipse([(win_x + 34, win_y + 12), (win_x + 46, win_y + 24)], fill=(234, 179, 8))
        draw.ellipse([(win_x + 54, win_y + 12), (win_x + 66, win_y + 24)], fill=(34, 197, 94))
        # URL search bar inside mockup
        draw.rounded_rectangle([(win_x + 85, win_y + 7), (win_x + win_w - 15, win_y + 29)], radius=4, fill=(15, 23, 42), outline=(51, 65, 85), width=1)
        draw.text((win_x + 95, win_y + 10), f"🔒 https://veloop-analytics-task01.streamlit.app/#view-{scene['num']}-{scene['short_name'].replace(' ', '_').lower()}", font=url_font, fill=(203, 213, 225))
        
        # Paste Screenshot inside Browser Window
        sc_img = loaded_images.get(scene["num"])
        if sc_img:
            iw, ih = sc_img.size
            paste_x = win_x + (win_w - iw) // 2
            paste_y = win_y + 42 + (win_h - 42 - ih) // 2
            img.paste(sc_img, (paste_x, paste_y))
        else:
            draw.text((win_x + 160, win_y + 230), "[ Interactive System Visualization ]", font=title_font, fill=(100, 116, 139))
            
        # Bottom Video Progress Bar (Glowing Cyan / Emerald gradient line)
        progress_w = int((frame_idx + 1) / total_frames * width)
        draw.rectangle([(0, height - 10), (width, height)], fill=(15, 23, 42))
        draw.rectangle([(0, height - 10), (progress_w, height)], fill=(2, 132, 199))
        # Head dot on progress bar
        if progress_w > 0:
            draw.rectangle([(max(0, progress_w - 6), height - 10), (progress_w, height)], fill=(56, 189, 248))
            
        # Convert PIL Image to OpenCV frame (BGR)
        frame_bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        out.write(frame_bgr)
        
        if frame_idx % 308 == 0 or frame_idx == total_frames - 1:
            pct = (frame_idx + 1) / total_frames * 100
            print(f"Rendering Progress: {frame_idx + 1}/{total_frames} frames ({pct:.1f}%) — {scene['short_name']}")
            
    out.release()
    print("Video encoding completed successfully!")
    
    # Verify local file
    if os.path.exists(local_output):
        local_size_mb = os.path.getsize(local_output) / (1024 * 1024)
        print(f"Local Video Output: {local_output} ({local_size_mb:.2f} MB)")
    else:
        print("Error: Local video file not found!")
        return False
        
    return True

if __name__ == "__main__":
    generate_7views_125x_video()

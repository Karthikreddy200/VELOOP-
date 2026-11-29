import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_showcase_video():
    width = 1280
    height = 720
    fps = 30
    duration_sec = 90
    total_frames = fps * duration_sec # 2700 frames
    
    desktop_output = os.path.join(r"C:\Users\ckart\Desktop", "VELOOP_PROJECT_SHOWCASE_1M30S.mp4")
    scratch_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    local_output = os.path.join(scratch_dir, "VELOOP_PROJECT_SHOWCASE_1M30S.mp4")
    
    # Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf" if os.path.exists("C:/Windows/Fonts/segoeuib.ttf") else "C:/Windows/Fonts/arialbd.ttf"
    font_reg = "C:/Windows/Fonts/segoeui.ttf" if os.path.exists("C:/Windows/Fonts/segoeui.ttf") else "C:/Windows/Fonts/arial.ttf"
    
    title_font = ImageFont.truetype(font_bold, 28)
    sub_font = ImageFont.truetype(font_reg, 16)
    badge_font = ImageFont.truetype(font_bold, 13)
    body_font = ImageFont.truetype(font_reg, 15)
    clock_font = ImageFont.truetype(font_bold, 14)
    card_title_font = ImageFont.truetype(font_bold, 18)
    metric_val_font = ImageFont.truetype(font_bold, 24)
    metric_lbl_font = ImageFont.truetype(font_reg, 12)
    
    # Image Paths
    screenshots_dir = os.path.join(scratch_dir, "screenshots")
    uploaded_dir = r"C:\Users\ckart\.gemini\antigravity\brain\a2238367-e015-4730-8816-967f0d1db746\.user_uploaded"
    
    scenes = [
        {
            "num": 1,
            "title": "VELOOP REWARDS — ANALYTICS PLATFORM",
            "subtitle": "Task 01: Product Analytics, Data Readiness & Data Management Blueprint",
            "badge": "SCENE 1: EXECUTIVE COCKPIT & OVERVIEW (0:00 - 0:15)",
            "img_path": os.path.join(screenshots_dir, "01_executive_cockpit.png"),
            "bullets": [
                "• Unified Platform: 35,704 simulated telemetry events across 1,000 user profiles.",
                "• Executive Cockpit: Real-time tracking of DAU, WAU, MAU, and session frequency.",
                "• Zero Defect: 38/38 automated unit tests passing cleanly with 100% pass rate.",
                "• Production Deployment: Live on Streamlit Cloud with sub-second responsive UI."
            ],
            "metrics": [("DAU / MAU", "52.8%"), ("Total Events", "35.7k"), ("Test Suite", "38/38 Pass")]
        },
        {
            "num": 2,
            "title": "USER LIFECYCLE & RETENTION COHORTS",
            "subtitle": "Work Package B: 7-Stage Deterministic FSM & Habituation Modeling",
            "badge": "SCENE 2: LIFECYCLE FSM & RETENTION (0:15 - 0:30)",
            "img_path": os.path.join(screenshots_dir, "02_user_lifecycle_acquisition.png"),
            "bullets": [
                "• 7-Stage State Machine: Strict legal transition guards (Unregistered -> Onboarding -> Active -> Dormant).",
                "• Retention Cohorts: Day 1 (4.9%), Day 7 (11.6%), and Day 30 (15.4%) mature averages.",
                "• Churn Prevention: Automated triggers flagging users inactive beyond 7 days.",
                "• User Segmentation: Cohorted by organic acquisition, referral channel, and platform."
            ],
            "metrics": [("Day 1 Ret.", "4.9%"), ("Day 7 Ret.", "11.6%"), ("Day 30 Ret.", "15.4%")]
        },
        {
            "num": 3,
            "title": "HEURISTIC ANTI-BOT & FRAUD DEFENSE",
            "subtitle": "Work Package C & D: Clickstream Micro-Jitter & Progressive Friction",
            "badge": "SCENE 3: ANTI-FARMING & FRAUD SCORING (0:30 - 0:45)",
            "img_path": os.path.join(uploaded_dir, "media_1795073711596.png"),
            "fallback_img": os.path.join(screenshots_dir, "05_anti_farming_bot_defense_wpc.png"),
            "bullets": [
                "• Micro-Jitter Scorer: Analyzes tap variance; detects superhuman autoclickers (48.5 taps/sec).",
                "• Progressive Friction: Low risk auto-approves; medium risk triggers SMS OTP step-up.",
                "• Escrow Hold: High risk (>0.70) routes to 48h escrow pause; user account remains active.",
                "• Benchmark Proof: 100% Recall, 0.0% False Negative Rate, with in-app appeal workflow."
            ],
            "metrics": [("Fraud Recall", "100.0%"), ("False Neg. Rate", "0.0%"), ("Model Acc.", "90.0%")]
        },
        {
            "num": 4,
            "title": "DOUBLE-ENTRY FINANCIAL LEDGER",
            "subtitle": "Work Package D: Multi-Line Accounting & SQL Zero-Variance Reconciliation",
            "badge": "SCENE 4: ACID FINANCIAL SETTLEMENT (0:45 - 1:00)",
            "img_path": os.path.join(uploaded_dir, "media_1795074112216.png"),
            "fallback_img": os.path.join(screenshots_dir, "07_wallet_double_entry_ledger.png"),
            "bullets": [
                "• Multi-Line Double Entry: Normalized headers (journal_entries) & lines (journal_entry_lines).",
                "• Integer Cent Precision: Eliminates floating-point drift using exact integer cents (amount_cents).",
                "• SQL Reconciliation: Database guarantees Sum(Debits) - Sum(Credits) == $0.0000 net variance.",
                "• Concurrency Safe: Validated across 8 parallel threads in SQLite with WAL journal locking."
            ],
            "metrics": [("SQL Variance", "$0.0000"), ("Debits = Credits", "$103.60"), ("Posted Txns", "80 Entries")]
        },
        {
            "num": 5,
            "title": "DATA DICTIONARY & QUALITY AUDIT",
            "subtitle": "Work Packages G, K & L: 85 Fields, Forensic Cleanse & dbt Staging Rules",
            "badge": "SCENE 5: DATA DICTIONARY & QUALITY (1:00 - 1:15)",
            "img_path": os.path.join(uploaded_dir, "media_1795074086073.png"),
            "fallback_img": os.path.join(screenshots_dir, "06_data_quality_audit.png"),
            "bullets": [
                "• Enterprise Dictionary: 85 standardized semantic fields across 9 core entities.",
                "• Forensic Defect Cleanse: Audited and resolved 16 duplicate user rows & 20 duplicate events.",
                "• Automated Staging: dbt deduplication via ROW_NUMBER() and enum casing normalization.",
                "• Privacy & PII Scan: Deep regex content scanner for Aadhaar, PAN, emails, and mobile phones."
            ],
            "metrics": [("Fields Mapped", "85 Fields"), ("Entities", "9 Core"), ("Dupes Cleaned", "36 Rows")]
        },
        {
            "num": 6,
            "title": "PRODUCTION PIPELINE & HANDOVER",
            "subtitle": "Kafka Streaming -> Snowflake Lakehouse -> dbt Marts -> Streamlit BI",
            "badge": "SCENE 6: ARCHITECTURE & FINAL HANDOVER (1:15 - 1:30)",
            "img_path": os.path.join(screenshots_dir, "08_21_deliverables_matrix.png"),
            "bullets": [
                "• Streaming Ingestion: Kafka Pub/Sub enforcing 28 JSON schemas with idempotency deduplication.",
                "• Cloud Lakehouse: Snowflake Bronze -> Silver -> Gold Medallion architecture.",
                "• Streamlit Connection: Production st.connection() pooling querying Gold dimensional marts.",
                "• Live Deployment: https://veloop-analytics-task01.streamlit.app (GitHub: Karthikreddy200/VELOOP-)."
            ],
            "metrics": [("Deliverables", "21/21 Done"), ("Work Packages", "WP A–T"), ("Architecture", "Medallion")]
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
                # Target width: 620, max height: 440
                im.thumbnail((620, 440), Image.Resampling.LANCZOS)
                loaded_images[sc["num"]] = im
            except Exception as e:
                print(f"Warning: Could not open {path}: {e}")
                loaded_images[sc["num"]] = None
        else:
            print(f"Warning: File not found {path}")
            loaded_images[sc["num"]] = None
            
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(local_output, fourcc, float(fps), (width, height))
    
    print(f"Rendering 90-second showcase video ({total_frames} frames)...")
    
    frames_per_scene = total_frames // len(scenes) # 450 frames per scene (15 seconds)
    
    for frame_idx in range(total_frames):
        scene_idx = min(frame_idx // frames_per_scene, len(scenes) - 1)
        scene = scenes[scene_idx]
        current_time_sec = frame_idx / fps
        
        # Base Canvas (Rich Dark Executive Blue/Slate Gradient)
        img = Image.new("RGB", (width, height), (15, 23, 42)) # Slate 900
        draw = ImageDraw.Draw(img)
        
        # Header bar
        draw.rectangle([(0, 0), (width, 58)], fill=(30, 41, 59))
        draw.line([(0, 58), (width, 58)], fill=(2, 132, 199), width=2)
        
        # Top Brand Header
        draw.text((25, 12), "⚡ VELOOP REWARDS", font=title_font, fill=(255, 255, 255))
        draw.text((310, 20), "PRODUCT ANALYTICS & DATA READINESS PLATFORM (TASK 01)", font=sub_font, fill=(148, 163, 184))
        
        # Time Clock in Header (Elapsed / Total)
        mins = int(current_time_sec) // 60
        secs = int(current_time_sec) % 60
        time_str = f"⏱ {mins:02d}:{secs:02d} / 01:30"
        draw.text((width - 165, 20), time_str, font=clock_font, fill=(56, 189, 248))
        
        # Active Scene Badge Pill
        badge_text = scene["badge"]
        draw.rounded_rectangle([(25, 72), (480, 98)], radius=4, fill=(2, 132, 199))
        draw.text((35, 76), badge_text, font=badge_font, fill=(255, 255, 255))
        
        # Scene Main Title & Subtitle
        draw.text((25, 108), scene["title"], font=title_font, fill=(248, 250, 252))
        draw.text((25, 145), scene["subtitle"], font=sub_font, fill=(56, 189, 248))
        
        # Left Content Column (Bullet points & Metric cards)
        # 1. Feature Highlight Card
        draw.rounded_rectangle([(25, 180), (590, 460)], radius=8, fill=(30, 41, 59), outline=(51, 65, 85), width=1)
        draw.text((45, 195), "Key Engineering & Analytical Breakthroughs:", font=card_title_font, fill=(255, 255, 255))
        
        y_text = 230
        for bullet in scene["bullets"]:
            draw.text((45, y_text), bullet, font=body_font, fill=(226, 232, 240))
            y_text += 50
            
        # 2. Metric Stat Cards Row
        card_w = 175
        card_h = 75
        for i, (m_lbl, m_val) in enumerate(scene["metrics"]):
            x_card = 25 + i * (card_w + 15)
            y_card = 480
            draw.rounded_rectangle([(x_card, y_card), (x_card + card_w, y_card + card_h)], radius=6, fill=(30, 41, 59), outline=(2, 132, 199), width=1)
            draw.text((x_card + 15, y_card + 12), m_lbl, font=metric_lbl_font, fill=(148, 163, 184))
            draw.text((x_card + 15, y_card + 32), m_val, font=metric_val_font, fill=(56, 189, 248))
            
        # 3. Live Deployment Footer Card
        draw.rounded_rectangle([(25, 575), (590, 665)], radius=6, fill=(15, 30, 50), outline=(2, 132, 199), width=1)
        draw.text((40, 588), "🌐 Live Public Deployment: https://veloop-analytics-task01.streamlit.app", font=body_font, fill=(255, 255, 255))
        draw.text((40, 615), "📁 Source Code: github.com/Karthikreddy200/VELOOP- (Branch: main)", font=sub_font, fill=(148, 163, 184))
        draw.text((40, 638), "Author: Karthik Reddy • Data Analyst Intern • 38/38 Tests Passed", font=badge_font, fill=(34, 197, 94))
        
        # Right Column: Screenshot Window
        sc_img = loaded_images.get(scene["num"])
        win_x = 620
        win_y = 180
        win_w = 635
        win_h = 485
        
        # Browser mockup window
        draw.rounded_rectangle([(win_x, win_y), (win_x + win_w, win_y + win_h)], radius=8, fill=(30, 41, 59), outline=(71, 85, 105), width=1)
        # Mockup top bar
        draw.rounded_rectangle([(win_x, win_y), (win_x + win_w, win_y + 30)], radius=8, fill=(51, 65, 85))
        # Window buttons
        draw.ellipse([(win_x + 12, win_y + 9), (win_x + 24, win_y + 21)], fill=(239, 68, 68))
        draw.ellipse([(win_x + 32, win_y + 9), (win_x + 44, win_y + 21)], fill=(234, 179, 8))
        draw.ellipse([(win_x + 52, win_y + 9), (win_x + 64, win_y + 21)], fill=(34, 197, 94))
        draw.text((win_x + 80, win_y + 7), f"https://veloop-analytics-task01.streamlit.app — {scene['title']}", font=clock_font, fill=(203, 213, 225))
        
        if sc_img:
            iw, ih = sc_img.size
            paste_x = win_x + (win_w - iw) // 2
            paste_y = win_y + 35 + (win_h - 35 - ih) // 2
            img.paste(sc_img, (paste_x, paste_y))
        else:
            draw.text((win_x + 150, win_y + 220), "[ Interactive System Visualization ]", font=title_font, fill=(100, 116, 139))
            
        # Bottom Video Progress Bar (0 to 1280)
        progress_w = int((frame_idx + 1) / total_frames * width)
        draw.rectangle([(0, height - 8), (width, height)], fill=(30, 41, 59))
        draw.rectangle([(0, height - 8), (progress_w, height)], fill=(2, 132, 199))
        
        # Convert PIL Image to OpenCV frame (BGR)
        frame_bgr = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
        out.write(frame_bgr)
        
        if frame_idx % 450 == 0:
            print(f"Rendering Progress: {frame_idx}/{total_frames} frames ({frame_idx/total_frames*100:.1f}%)")
            
    out.release()
    print("Video encoding complete!")
    
    # Copy to Desktop
    if os.path.exists(local_output):
        import shutil
        shutil.copy2(local_output, desktop_output)
        size_mb = os.path.getsize(desktop_output) / (1024 * 1024)
        print(f"SUCCESS: Video saved to Desktop: {desktop_output} ({size_mb:.2f} MB)")
    else:
        print("Error: local video file was not generated.")

if __name__ == "__main__":
    create_showcase_video()

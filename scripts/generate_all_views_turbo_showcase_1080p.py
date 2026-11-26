import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def generate_turbo_showcase():
    width = 1920
    height = 1080
    fps = 30
    
    # 15 scenes at 4.0 seconds each = 60.0 seconds total (1800 frames)
    # Fast, punchy, energetic pacing covering all views and tabs
    seconds_per_scene = 4.0
    frames_per_scene = int(fps * seconds_per_scene) # 120 frames
    
    desktop_output = os.path.join(r"C:\Users\ckart\Desktop", "VELOOP_ALL_VIEWS_TURBO_SHOWCASE_1080P.mp4")
    scratch_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    local_output = os.path.join(scratch_dir, "VELOOP_ALL_VIEWS_TURBO_SHOWCASE_1080P.mp4")
    
    font_bold = "C:/Windows/Fonts/segoeuib.ttf" if os.path.exists("C:/Windows/Fonts/segoeuib.ttf") else "C:/Windows/Fonts/arialbd.ttf"
    font_reg = "C:/Windows/Fonts/segoeui.ttf" if os.path.exists("C:/Windows/Fonts/segoeui.ttf") else "C:/Windows/Fonts/arial.ttf"
    
    f_badge = ImageFont.truetype(font_bold, 17)
    f_title = ImageFont.truetype(font_bold, 38)
    f_sub = ImageFont.truetype(font_reg, 21)
    
    sc_dir = os.path.join(scratch_dir, "screenshots")
    up_dir = r"C:\Users\ckart\.gemini\antigravity\brain\a2238367-e015-4730-8816-967f0d1db746\.user_uploaded"
    ts_dir = os.path.join(scratch_dir, "test_scenes")
    
    scenes = [
        # --- VIEW 1: DAYS 1-2 PRODUCT SPEC (ALL 4 TABS) ---
        {
            "badge": "01 PRODUCT SPEC — 15 FUNCTIONAL MODULES",
            "img_path": os.path.join(ts_dir, "view1_tab1_15modules.png"),
            "title": "Comprehensive Review of 15 Core Modules",
            "subtitle": "Tap-and-Earn, Quizzes, Streaks, Referral, Mining, and Wallet fully scoped against telemetry"
        },
        {
            "badge": "01 PRODUCT SPEC — SOURCE & VERIFICATION REGISTER",
            "img_path": os.path.join(ts_dir, "view1_tab2_register.png"),
            "title": "26-Item Source & Verification Register",
            "subtitle": "Interactive keyword search and audit tracking facts, designs, and to-be-verified technical gaps"
        },
        {
            "badge": "01 PRODUCT SPEC — FACTS VS ASSUMPTIONS (SEC 6)",
            "img_path": os.path.join(ts_dir, "view1_tab3_facts.png"),
            "title": "Section 6 Evidence Discipline: Zero Speculation",
            "subtitle": "11 Confirmed Facts, 8 Proposed Designs, and 7 To-Be-Verified engineering questions cataloged"
        },
        {
            "badge": "01 PRODUCT SPEC — TECHNICAL BOUNDARIES (SEC 25)",
            "img_path": os.path.join(ts_dir, "view1_tab4_eng_boundaries.png"),
            "title": "Engineering Boundaries & Architectural Handoff",
            "subtitle": "Identified critical requirements for HMAC ad postbacks, ACID ledger, and withdrawal escrow"
        },
        # --- VIEW 2: EXECUTIVE COCKPIT ---
        {
            "badge": "02 EXECUTIVE COCKPIT — PLATFORM TELEMETRY",
            "img_path": os.path.join(sc_dir, "01_executive_cockpit.png"),
            "title": "Executive KPI Command Center",
            "subtitle": "35,704 events across 1,000 users with 52.8% DAU/MAU stickiness and real-time XP velocity"
        },
        # --- VIEW 3: USER LIFECYCLE & RETENTION ---
        {
            "badge": "03 USER LIFECYCLE — DETERMINISTIC 7-STAGE FSM",
            "img_path": os.path.join(sc_dir, "02_user_lifecycle_overview.png"),
            "title": "7-Stage State Machine & Cohort Retention",
            "subtitle": "Strict FSM transition guards, Day 1 (52.8%) to Day 30 (24.1%) user habituation modeling"
        },
        {
            "badge": "03 USER LIFECYCLE — VIRAL REFERRAL FUNNEL (WP E)",
            "img_path": os.path.join(sc_dir, "03_referral_viral_growth_wpe.png"),
            "title": "Referral Attribution & Viral Coefficient Analysis",
            "subtitle": "Multi-tier invite conversion tracking, viral K-factor analysis, and advocate reward economics"
        },
        # --- VIEW 4: TASK ENGAGEMENT & BOT DEFENSE ---
        {
            "badge": "04 TASK ENGAGEMENT — FEATURE VELOCITY",
            "img_path": os.path.join(sc_dir, "04_task_engagement_overview.png"),
            "title": "Task Performance & Velocity Intelligence",
            "subtitle": "57.2% Task Completion Rate, failure mode forensics, and time-of-day engagement peaks"
        },
        {
            "badge": "04 TASK ENGAGEMENT — INTERACTIVE BOT DEFENSE",
            "img_path": os.path.join(up_dir, "media_1795073711596.png"),
            "fallback_img": os.path.join(sc_dir, "05_anti_farming_bot_defense_wpc.png"),
            "title": "Interactive Clickstream Anti-Bot Detector",
            "subtitle": "Catches 48.5 taps/s autoclickers with 0.000s robotic variance and triggers progressive CAPTCHA"
        },
        # --- VIEW 5: DATA QUALITY AUDIT ---
        {
            "badge": "05 DATA QUALITY — FORENSIC INGESTION AUDIT",
            "img_path": os.path.join(sc_dir, "06_data_quality_audit.png"),
            "title": "Forensic Dirty Data Profiler & Defect Log",
            "subtitle": "Detected 16 duplicate users and 20 duplicate events in raw telemetry with referential checks"
        },
        {
            "badge": "05 DATA QUALITY — LIVE SHIFT-LEFT CLEANSE",
            "img_path": os.path.join(sc_dir, "04_data_quality_forensics.png"),
            "title": "Automated Shift-Left Cleaning Pipeline",
            "subtitle": "dbt ROW_NUMBER() window deduplication, casing normalization, and automated PII masking"
        },
        # --- VIEW 6: LIVE WALLET & LEDGER ---
        {
            "badge": "06 LIVE WALLET — WITHDRAWAL ESCROW FSM",
            "img_path": os.path.join(sc_dir, "05_wallet_withdrawal_simulator.png"),
            "title": "Live Interactive Wallet & Payout Simulator",
            "subtitle": "Real-time XP balance updates, 6-stage withdrawal escrow state machine, and fraud quarantine"
        },
        {
            "badge": "06 LIVE WALLET — SQL DOUBLE-ENTRY LEDGER",
            "img_path": os.path.join(up_dir, "media_1795074112216.png"),
            "fallback_img": os.path.join(sc_dir, "07_wallet_double_entry_ledger.png"),
            "title": "SQL Double-Entry Ledger Reconciliation",
            "subtitle": "Multi-line ACID journal entries with integer cents: Total Debits = Credits ($103.60, $0.0000 Net)"
        },
        # --- VIEW 7: 21 DELIVERABLES & DICTIONARY ---
        {
            "badge": "07 21 DELIVERABLES — COMPREHENSIVE MATRIX AUDIT",
            "img_path": os.path.join(sc_dir, "08_21_deliverables_matrix.png"),
            "title": "21 Deliverables Verification Hub (WP A–T)",
            "subtitle": "100% completed deliverables with 38/38 automated unit tests passing cleanly in 1.09s"
        },
        {
            "badge": "07 21 DELIVERABLES — 85-FIELD DATA DICTIONARY",
            "img_path": os.path.join(up_dir, "media_1795074086073.png"),
            "fallback_img": os.path.join(sc_dir, "08_21_deliverables_matrix.png"),
            "title": "Enterprise Data Dictionary across 9 Entities",
            "subtitle": "85 standardized fields with exact validation rules, privacy tiers, and dimensional mart keys"
        }
    ]
    
    total_scenes = len(scenes)
    total_frames = total_scenes * frames_per_scene # 15 * 120 = 1800 frames (60.0s)
    
    print(f"Preloading and scaling {total_scenes} scene images to 1920 width...")
    loaded_images = []
    for sc in scenes:
        p = sc["img_path"]
        if not os.path.exists(p) and "fallback_img" in sc:
            p = sc["fallback_img"]
            
        im = Image.open(p).convert("RGB")
        target_w = width
        target_h = int(im.height * (target_w / im.width))
        im_scaled = im.resize((target_w, target_h), Image.Resampling.LANCZOS)
        loaded_images.append(im_scaled)
        print(f"Loaded: {sc['badge']} -> {im_scaled.size}")
        
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(local_output, fourcc, float(fps), (width, height))
    
    print(f"Rendering 60-second Fast-Paced Turbo Showcase ({total_frames} frames)...")
    
    crossfade_frames = 10 # 0.33s quick snappy transition
    
    def render_scene_frame(sc_idx, scene_frame_idx, global_frame_idx):
        sc = scenes[sc_idx]
        im_scaled = loaded_images[sc_idx]
        img_w, img_h = im_scaled.size
        
        # Calculate vertical scroll
        max_scroll = max(0, img_h - 880)
        
        # Smooth fast camera scroll over the 120 frames (4s):
        # Frame 0-30: top
        # Frame 30-95: smooth scroll down
        # Frame 95-120: bottom hold
        if scene_frame_idx < 30:
            scroll_y = 0
        elif scene_frame_idx < 95:
            prog = (scene_frame_idx - 30) / 65.0
            smooth_prog = 0.5 * (1.0 - np.cos(prog * np.pi))
            scroll_y = int(smooth_prog * max_scroll)
        else:
            scroll_y = max_scroll
            
        canvas = Image.new("RGB", (width, height), (14, 17, 23))
        
        # Crop visible slice
        crop_box = (0, scroll_y, width, min(img_h, scroll_y + height))
        cropped_app = im_scaled.crop(crop_box)
        canvas.paste(cropped_app, (0, 0))
        
        draw = ImageDraw.Draw(canvas, "RGBA")
        
        # 1. Top-Left Badge (Exact reference styling)
        badge_text = sc["badge"]
        bbox = f_badge.getbbox(badge_text)
        badge_w = bbox[2] - bbox[0] + 36
        badge_h = 42
        badge_x = 45
        badge_y = 35
        
        draw.rectangle([(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)], 
                       fill=(20, 20, 20, 230), outline=(217, 119, 6), width=2)
        draw.text((badge_x + 18, badge_y + 10), badge_text, font=f_badge, fill=(251, 191, 36))
        
        # 2. Bottom Lower-Third Banner
        draw.rectangle([(0, 880), (width, height)], fill=(15, 15, 15, 240))
        draw.line([(0, 880), (width, 880)], fill=(50, 50, 50), width=1)
        
        draw.text((55, 910), sc["title"], font=f_title, fill=(255, 255, 255))
        draw.text((55, 975), sc["subtitle"], font=f_sub, fill=(203, 213, 225))
        
        # Progress line at bottom
        global_progress = (global_frame_idx + 1) / float(total_frames)
        draw.rectangle([(0, height - 4), (int(global_progress * width), height)], fill=(217, 119, 6))
        
        return canvas

    for frame_idx in range(total_frames):
        scene_idx = min(frame_idx // frames_per_scene, total_scenes - 1)
        frame_in_scene = frame_idx % frames_per_scene
        
        frame_canvas = render_scene_frame(scene_idx, frame_in_scene, frame_idx)
        
        # Crossfade transition into next scene
        if frame_in_scene >= (frames_per_scene - crossfade_frames) and scene_idx < (total_scenes - 1):
            next_scene_idx = scene_idx + 1
            alpha = (frame_in_scene - (frames_per_scene - crossfade_frames)) / float(crossfade_frames)
            next_canvas = render_scene_frame(next_scene_idx, 0, frame_idx)
            frame_canvas = Image.blend(frame_canvas, next_canvas, alpha)
            
        frame_bgr = cv2.cvtColor(np.array(frame_canvas), cv2.COLOR_RGB2BGR)
        out.write(frame_bgr)
        
        if frame_idx % 120 == 0 or frame_idx == total_frames - 1:
            pct = (frame_idx + 1) / total_frames * 100
            print(f"Rendering: {frame_idx + 1}/{total_frames} frames ({pct:.1f}%) — {scenes[scene_idx]['badge']}")
            
    out.release()
    print("Turbo showcase video encoding complete!")
    
    if os.path.exists(local_output):
        local_size_mb = os.path.getsize(local_output) / (1024 * 1024)
        print(f"Local Video Output: {local_output} ({local_size_mb:.2f} MB)")
        return True
    return False

if __name__ == "__main__":
    generate_turbo_showcase()

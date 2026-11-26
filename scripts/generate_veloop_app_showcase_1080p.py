import os
import sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def generate_veloop_app_showcase():
    width = 1920
    height = 1080
    fps = 30
    duration_sec = 90 # Exact 1:30 matching uploaded reference video (2,700 frames)
    total_frames = fps * duration_sec
    
    desktop_output = os.path.join(r"C:\Users\ckart\Desktop", "VELOOP_STREAMLIT_APP_SHOWCASE_1080P.mp4")
    scratch_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    local_output = os.path.join(scratch_dir, "VELOOP_STREAMLIT_APP_SHOWCASE_1080P.mp4")
    
    # System Fonts
    font_bold = "C:/Windows/Fonts/segoeuib.ttf" if os.path.exists("C:/Windows/Fonts/segoeuib.ttf") else "C:/Windows/Fonts/arialbd.ttf"
    font_reg = "C:/Windows/Fonts/segoeui.ttf" if os.path.exists("C:/Windows/Fonts/segoeui.ttf") else "C:/Windows/Fonts/arial.ttf"
    
    f_badge = ImageFont.truetype(font_bold, 18)
    f_title = ImageFont.truetype(font_bold, 40)
    f_sub = ImageFont.truetype(font_reg, 22)
    
    sc_dir = os.path.join(scratch_dir, "screenshots")
    up_dir = r"C:\Users\ckart\.gemini\antigravity\brain\a2238367-e015-4730-8816-967f0d1db746\.user_uploaded"
    
    scenes = [
        {
            "num": 1,
            "badge": "01 PRODUCT SPEC & SOURCE REGISTER",
            "img_path": os.path.join(up_dir, "media_1793684331105.png"),
            "fallback_img": os.path.join(sc_dir, "01_executive_cockpit.png"),
            "title": "Product Specification Review & Source Register",
            "subtitle": "15 documented modules, 26 cataloged items, and Section 6 evidence discipline"
        },
        {
            "num": 2,
            "badge": "02 EXECUTIVE COCKPIT",
            "img_path": os.path.join(sc_dir, "01_executive_cockpit.png"),
            "title": "Executive Overview Cockpit & Real-Time Telemetry",
            "subtitle": "Tracking 35,704 events across 1,000 users with 52.8% DAU/MAU stickiness"
        },
        {
            "num": 3,
            "badge": "03 USER LIFECYCLE & RETENTION",
            "img_path": os.path.join(sc_dir, "02_user_lifecycle_overview.png"),
            "title": "Deterministic 7-Stage Lifecycle & Cohort Habituation",
            "subtitle": "Strict FSM transition guards, Day 1 (52.8%) to Day 30 (24.1%) retention curves"
        },
        {
            "num": 4,
            "badge": "04 TASK ENGAGEMENT & BOT DEFENSE",
            "img_path": os.path.join(up_dir, "media_1795073711596.png"),
            "fallback_img": os.path.join(sc_dir, "05_anti_farming_bot_defense_wpc.png"),
            "title": "Interactive Clickstream Anti-Bot & Fraud Defense",
            "subtitle": "Catches 48.5 taps/s autoclickers via zero-jitter variance with progressive friction"
        },
        {
            "num": 5,
            "badge": "05 DATA QUALITY FORENSIC AUDIT",
            "img_path": os.path.join(sc_dir, "06_data_quality_audit.png"),
            "title": "Forensic Ingestion Audit & Shift-Left Cleanse",
            "subtitle": "Cleansed 16 duplicate users & 20 duplicate events with automated PII masking"
        },
        {
            "num": 6,
            "badge": "06 LIVE WALLET & ACID LEDGER",
            "img_path": os.path.join(up_dir, "media_1795074112216.png"),
            "fallback_img": os.path.join(sc_dir, "07_wallet_double_entry_ledger.png"),
            "title": "SQL-Derived Double-Entry Financial Ledger",
            "subtitle": "Multi-line ACID journal entries with integer cent precision and $0.0000 net variance"
        },
        {
            "num": 7,
            "badge": "07 21 DELIVERABLES MATRIX",
            "img_path": os.path.join(up_dir, "media_1795074086073.png"),
            "fallback_img": os.path.join(sc_dir, "08_21_deliverables_matrix.png"),
            "title": "Enterprise Data Dictionary & 38 Passing Unit Tests",
            "subtitle": "85 standardized fields across 9 entities, 100% pass rate on full test suite"
        }
    ]
    
    # Preload and scale images to 1920 width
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
        print(f"Loaded {sc['badge']}: scaled to {im_scaled.size}")
        
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(local_output, fourcc, float(fps), (width, height))
    
    print(f"Rendering 90-second Full-Screen Streamlit Showcase ({total_frames} frames)...")
    
    frames_per_scene = total_frames // len(scenes) # ~385 frames per scene (~12.85s)
    crossfade_frames = 15 # 0.5s smooth crossfade
    
    def render_scene_frame(sc_idx, scene_frame_idx, global_frame_idx):
        sc = scenes[sc_idx]
        im_scaled = loaded_images[sc_idx]
        img_w, img_h = im_scaled.size
        
        # Calculate vertical scroll
        # Usable height above lower third is 880px
        max_scroll = max(0, img_h - 880)
        
        # Smooth scroll: hold top for 90 frames (3s), scroll for 200 frames (6.6s), hold bottom for rest
        if scene_frame_idx < 90:
            scroll_y = 0
        elif scene_frame_idx < 290:
            # Smooth cosine interpolation
            progress = (scene_frame_idx - 90) / 200.0
            smooth_p = 0.5 * (1.0 - np.cos(progress * np.pi))
            scroll_y = int(smooth_p * max_scroll)
        else:
            scroll_y = max_scroll
            
        # Base canvas
        canvas = Image.new("RGB", (width, height), (14, 17, 23))
        
        # Crop visible slice of app
        crop_box = (0, scroll_y, width, min(img_h, scroll_y + height))
        cropped_app = im_scaled.crop(crop_box)
        canvas.paste(cropped_app, (0, 0))
        
        # Draw Overlays
        draw = ImageDraw.Draw(canvas, "RGBA")
        
        # 1. Top-Left Badge (Exact reference video styling)
        badge_text = sc["badge"]
        bbox = f_badge.getbbox(badge_text)
        badge_w = bbox[2] - bbox[0] + 36
        badge_h = 44
        badge_x = 45
        badge_y = 35
        
        # Translucent dark box with amber/orange border
        draw.rectangle([(badge_x, badge_y), (badge_x + badge_w, badge_y + badge_h)], 
                       fill=(20, 20, 20, 230), outline=(217, 119, 6), width=2)
        draw.text((badge_x + 18, badge_y + 11), badge_text, font=f_badge, fill=(251, 191, 36))
        
        # 2. Bottom Lower-Third Banner (Exact reference video styling)
        # Translucent dark bar across row 880 to 1080
        draw.rectangle([(0, 880), (width, height)], fill=(15, 15, 15, 240))
        draw.line([(0, 880), (width, 880)], fill=(50, 50, 50), width=1)
        
        # Headline & Subtitle
        draw.text((55, 910), sc["title"], font=f_title, fill=(255, 255, 255))
        draw.text((55, 975), sc["subtitle"], font=f_sub, fill=(203, 213, 225))
        
        # Thin Progress Line at bottom
        global_progress = (global_frame_idx + 1) / total_frames
        draw.rectangle([(0, height - 4), (int(global_progress * width), height)], fill=(217, 119, 6))
        
        return canvas

    for frame_idx in range(total_frames):
        scene_idx = min(frame_idx // frames_per_scene, len(scenes) - 1)
        frame_in_scene = frame_idx % frames_per_scene
        
        frame_canvas = render_scene_frame(scene_idx, frame_in_scene, frame_idx)
        
        # Crossfade transition into next scene if near end of current scene
        if frame_in_scene >= (frames_per_scene - crossfade_frames) and scene_idx < (len(scenes) - 1):
            next_scene_idx = scene_idx + 1
            alpha = (frame_in_scene - (frames_per_scene - crossfade_frames)) / float(crossfade_frames)
            next_canvas = render_scene_frame(next_scene_idx, 0, frame_idx)
            frame_canvas = Image.blend(frame_canvas, next_canvas, alpha)
            
        # Convert to BGR for OpenCV
        frame_bgr = cv2.cvtColor(np.array(frame_canvas), cv2.COLOR_RGB2BGR)
        out.write(frame_bgr)
        
        if frame_idx % 385 == 0 or frame_idx == total_frames - 1:
            pct = (frame_idx + 1) / total_frames * 100
            print(f"Rendering Progress: {frame_idx + 1}/{total_frames} frames ({pct:.1f}%) — {scenes[scene_idx]['badge']}")
            
    out.release()
    print("Video encoding completed successfully!")
    
    if os.path.exists(local_output):
        local_size_mb = os.path.getsize(local_output) / (1024 * 1024)
        print(f"Local Video Output: {local_output} ({local_size_mb:.2f} MB)")
        return True
    return False

if __name__ == "__main__":
    generate_veloop_app_showcase()

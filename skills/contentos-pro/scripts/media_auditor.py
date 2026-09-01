#!/usr/bin/env python3
"""
Media Auditor Script for ContentOS Pro
Scans and extracts media metadata from a target folder.
"""

import os
import sys
import json
import subprocess
import shutil

VIDEO_EXTS = {'.mp4', '.mov', '.avi', '.mkv', '.webm'}
IMAGE_EXTS = {'.jpg', '.jpeg', '.png', '.webp', '.gif'}
AUDIO_EXTS = {'.mp3', '.wav', '.aac', '.m4a'}

def audit_directory(dir_path):
    if not os.path.exists(dir_path):
        print(f"Directory not found: {dir_path}", file=sys.stderr)
        sys.exit(1)
        
    has_ffprobe = shutil.which("ffprobe") is not None
    assets = []
    
    for root, _, files in os.walk(dir_path):
        for f in sorted(files):
            if f.startswith('.'):
                continue
            ext = os.path.splitext(f)[1].lower()
            file_path = os.path.join(root, f)
            size_mb = round(os.path.getsize(file_path) / (1024 * 1024), 2)
            
            asset_type = "unknown"
            if ext in VIDEO_EXTS: asset_type = "video"
            elif ext in IMAGE_EXTS: asset_type = "image"
            elif ext in AUDIO_EXTS: asset_type = "audio"
            elif ext in {'.md', '.txt', '.pdf'}: asset_type = "doc"
            
            item = {
                "filename": f,
                "path": file_path,
                "type": asset_type,
                "extension": ext,
                "size_mb": size_mb
            }
            
            if has_ffprobe and asset_type in {"video", "image", "audio"}:
                try:
                    cmd = [
                        "ffprobe", "-v", "quiet", "-print_format", "json",
                        "-show_format", "-show_streams", file_path
                    ]
                    probe_out = subprocess.check_output(cmd, stderr=subprocess.DEVNULL)
                    probe = json.loads(probe_out)
                    
                    fmt = probe.get("format", {})
                    item["duration_sec"] = round(float(fmt.get("duration", 0)), 1)
                    
                    for s in probe.get("streams", []):
                        if s.get("codec_type") == "video":
                            w, h = s.get("width"), s.get("height")
                            item["resolution"] = f"{w}x{h}"
                            if w and h:
                                ratio = w / h
                                if 0.5 <= ratio <= 0.6: item["aspect_ratio"] = "9:16 (Vertical)"
                                elif 1.7 <= ratio <= 1.8: item["aspect_ratio"] = "16:9 (Landscape)"
                                elif 0.95 <= ratio <= 1.05: item["aspect_ratio"] = "1:1 (Square)"
                                elif 0.75 <= ratio <= 0.85: item["aspect_ratio"] = "4:5 (Portrait)"
                                else: item["aspect_ratio"] = f"{w}:{h}"
                            break
                except Exception:
                    pass
            assets.append(item)
            
    print(json.dumps(assets, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    audit_directory(target)

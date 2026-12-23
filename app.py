
import streamlit as st
import pandas as pd
import time, random, math
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(page_title="Virtual Border Surveillance", page_icon="🛰️", layout="wide")

# Entirely synthetic demonstration records. No real people, IDs or government database.
IDENTITIES = {
    "SIM-IN-1025": {"name": "Aarav Mehta", "nationality": "India (simulated)", "country_code": "IN", "valid": True},
    "SIM-IN-2044": {"name": "Kavya Rao", "nationality": "India (simulated)", "country_code": "IN", "valid": True},
    "SIM-NP-3301": {"name": "Nima Sherpa", "nationality": "Nepal (simulated)", "country_code": "NP", "valid": True},
    "SIM-BD-4412": {"name": "Rafiq Hasan", "nationality": "Bangladesh (simulated)", "country_code": "BD", "valid": True},
    "SIM-XX-0000": {"name": "Unregistered credential", "nationality": "Unknown", "country_code": "--", "valid": False},
}

PEOPLE = [
    {"track":"P-001","credential":"SIM-IN-1025","camera":"CAM-01","x":0.18,"y":0.55,"speed":0.0040},
    {"track":"P-002","credential":"SIM-XX-0000","camera":"CAM-01","x":0.72,"y":0.63,"speed":-0.0030},
    {"track":"P-003","credential":"SIM-NP-3301","camera":"CAM-02","x":0.28,"y":0.58,"speed":0.0032},
    {"track":"P-004","credential":"SIM-BD-4412","camera":"CAM-03","x":0.60,"y":0.56,"speed":-0.0028},
    {"track":"P-005","credential":"SIM-IN-2044","camera":"CAM-04","x":0.42,"y":0.60,"speed":0.0036},
]

def draw_scene(camera, people, frame_no, width=640, height=360):
    im = Image.new("RGB", (width,height), (22,31,39))
    d = ImageDraw.Draw(im)
    # synthetic night-vision CCTV environment
    d.rectangle((0,0,width,48), fill=(10,17,23))
    d.text((16,14), f"{camera}  |  VIRTUAL BORDER SECTOR  |  SIMULATION", fill=(160,220,205))
    # horizon and ground
    d.rectangle((0,220,width,height), fill=(38,48,45))
    d.line((0,220,width,220), fill=(105,128,112), width=2)
    # fence
    for x in range(0,width,32):
        d.line((x,100,x,222), fill=(80,104,103), width=2)
    d.line((0,120,width,120), fill=(80,104,103), width=2)
    d.line((0,190,width,190), fill=(80,104,103), width=2)
    # ground markings / virtual boundary
    d.line((0,295,width,295), fill=(210,170,75), width=2)
    d.text((12,300),"VIRTUAL BORDER LINE",fill=(230,190,100))
    for i in range(5):
        x = (i*137 + frame_no*2) % width
        d.ellipse((x,250,x+3,253), fill=(120,135,125))
    for p in people:
        px = int(p["x"]*width)
        py = int(p["y"]*height)
        # stick-person avatar, deliberately synthetic
        box_color = (60,220,130) if p.get("verified") else (255,175,55)
        d.ellipse((px-13,py-65,px+13,py-39), fill=(205,190,165), outline=(245,245,235))
        d.rounded_rectangle((px-17,py-38,px+17,py+24), radius=7, fill=(70,115,150), outline=(210,225,230), width=2)
        d.line((px-10,py+23,px-18,py+58), fill=(210,210,200), width=6)
        d.line((px+10,py+23,px+18,py+58), fill=(210,210,200), width=6)
        d.line((px-15,py-20,px-30,py+5), fill=(210,210,200), width=5)
        d.line((px+15,py-20,px+30,py+5), fill=(210,210,200), width=5)
        # detection rectangle and track label
        d.rectangle((px-34,py-72,px+34,py+64), outline=box_color, width=3)
        d.rectangle((px-34,py-91,px+34,py-73), fill=box_color)
        d.text((px-29,py-88),p["track"],fill=(5,20,15))
    d.text((width-145,height-24),f"FRAME {frame_no:04d}",fill=(165,190,180))
    return im

def verify(credential):
    # Synthetic credential lookup, not face-based nationality inference.
    rec = IDENTITIES.get(credential)
    if not rec or not rec["valid"]:
        return {"status":"MANUAL REVIEW","nationality":"Unknown","name":"No matching synthetic record"}
    return {"status":"VERIFIED","nationality":rec["nationality"],"name":rec["name"]}

st.title("🛰️ Virtual Border Surveillance & Identity Simulation")
st.caption("Computer-generated CCTV scenes • synthetic people • fictional credentials • no live camera or real identity data")

with st.sidebar:
    st.header("Simulation controls")
    duration = st.slider("Simulation duration (seconds)", 5, 30, 12)
    fps = st.slider("Animation speed (frames/second)", 2, 12, 6)
    st.info("All identities and countries are fictional demo records. The system verifies a simulated credential, not nationality from appearance.")
    if st.button("Reset simulation", use_container_width=True):
        st.session_state.pop("events", None)
        st.session_state.pop("ran", None)
        st.rerun()

top = st.columns(4)
top[0].metric("Virtual cameras", "04")
top[1].metric("Simulated persons", "05")
top[2].metric("Credential database", "05 records")
top[3].metric("Real camera input", "OFF")

st.subheader("Virtual CCTV feeds")
feed_slots = st.columns(2)
feed_images = []
for col in feed_slots:
    with col:
        feed_images.append([st.empty(), st.empty()])

status_area = st.empty()
progress_area = st.empty()
run = st.button("▶ Run virtual surveillance simulation", type="primary", use_container_width=True)

if "events" not in st.session_state:
    st.session_state.events = []
if "ran" not in st.session_state:
    st.session_state.ran = False

if run:
    st.session_state.events = []
    people = [p.copy() for p in PEOPLE]
    for frame in range(duration * fps):
        by_cam = {f"CAM-0{i}":[] for i in range(1,5)}
        for p in people:
            p["x"] += p["speed"]
            if p["x"] > 0.88 or p["x"] < 0.12:
                p["speed"] *= -1
            result = verify(p["credential"])
            p["verified"] = result["status"] == "VERIFIED"
            by_cam[p["camera"]].append(p)
        for idx, cam in enumerate(["CAM-01","CAM-02","CAM-03","CAM-04"]):
            slot = feed_images[idx//2][idx%2]
            slot.image(draw_scene(cam, by_cam[cam], frame), use_container_width=True)
        if frame in [int(fps*1.0), int(fps*2.5), int(fps*4.0), int(fps*5.5), int(fps*7.0)]:
            p = people[[int(fps*1.0), int(fps*2.5), int(fps*4.0), int(fps*5.5), int(fps*7.0)].index(frame)]
            result = verify(p["credential"])
            st.session_state.events.append({
                "Track ID":p["track"], "Camera":p["camera"], "Credential":p["credential"],
                "Synthetic identity":result["name"], "Country (simulated)":result["nationality"],
                "Verification":result["status"]
            })
        status_area.info(f"Scanning virtual feeds… frame {frame+1}/{duration*fps}. Person detection and tracking are simulated.")
        progress_area.progress((frame+1)/(duration*fps))
        time.sleep(1/fps)
    st.session_state.ran = True
    status_area.success("Simulation completed. Review the synthetic identity verification events below.")

st.subheader("Identity verification events")
if st.session_state.events:
    df = pd.DataFrame(st.session_state.events)
    st.dataframe(df, use_container_width=True, hide_index=True)
    verified = sum(1 for x in st.session_state.events if x["Verification"]=="VERIFIED")
    review = len(st.session_state.events)-verified
    m1,m2,m3 = st.columns(3)
    m1.metric("Verified credentials", verified)
    m2.metric("Manual review", review)
    m3.metric("Events logged", len(st.session_state.events))
else:
    st.write("No events yet. Run the simulation to generate virtual detections and identity checks.")

with st.expander("What is actually simulated?"):
    st.markdown("""
    - **Virtual CCTV:** four generated surveillance scenes; no webcam or uploaded footage.
    - **Person detection/tracking:** synthetic moving avatars with generated bounding boxes and Track IDs.
    - **Identity verification:** a fictional credential token is looked up in a local synthetic database.
    - **Nationality:** shown only when the fictional credential record contains it. Appearance is never used to infer nationality.
    - **Not production AI:** this starter project simulates the detection and verification pipeline. It does not run a trained YOLO/face-recognition model or connect to government records.
    """)

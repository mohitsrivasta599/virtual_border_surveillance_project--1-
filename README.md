# Virtual Border Surveillance & Identity Simulation

A Streamlit-only synthetic demonstration. It does not use a webcam, real CCTV, real identities, or government databases.

## Run locally
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## What it demonstrates
- Four generated virtual CCTV scenes
- Moving synthetic human avatars
- Simulated detection boxes and track IDs
- Fictional credential lookup against a local synthetic database
- Verified / Manual Review event table

## Important limitation
This is a working simulation of the end-to-end workflow, not a trained computer-vision model. The person detection/tracking is procedurally simulated. Nationality is never inferred from a face or appearance; it is displayed only from a fictional credential record

##URL
https://virtualsurvillancefkh6pvqshbxuykze99rkwx.streamlit.app/

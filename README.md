# NEET Adaptive AI Tutor

A beginner-friendly Streamlit prototype for NEET Biology practice.

## Included in this version

- Two pre-check questions about the heart
- Automatic scoring
- Short explanations for missed concepts
- Two follow-up practice questions
- Approximate per-question response-time tracking
- Simple topic-level review suggestions
- Local session progress saved in `data/progress.json`

## Requirements

- Python 3.9 or newer
- Internet connection for the first installation of Streamlit

## Setup

### Windows

```bash
py -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

Streamlit will print a local URL, usually `http://localhost:8501`. Open it in your browser.

## Project structure

```text
neet_adaptive_ai_tutor/
├── app.py
├── requirements.txt
├── README.md
└── data/
    └── .gitkeep
```

The app creates `data/progress.json` after the first completed session.

## Important notes

- This is a learning prototype, not a validated assessment system.
- Response time is only a supporting clue. Slow answers can reflect careful reading, interruptions, or accessibility needs.
- The current adaptive logic uses simple rules, not machine learning.
- The first version covers only a small part of the heart and blood-flow topic. Verify facts against a trusted NEET Biology textbook.
- No student data is sent to an external service; progress is stored locally in the project folder.

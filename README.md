# 🎬 AnimaLearn — AI-Animated Educational Video Generator

Transforms any topic into a series of **fully animated 1-minute educational videos** using AI animation (Runway API), talking avatars (D-ID API), TTS (edge-tts), and multi-agent orchestration (LangGraph).

## Quick Start (6 Commands)

```bash
git clone <repo> && cd animalearn
pip install -r requirements.txt
cp .env.example .env          # MOCK_MODE=true by default — works without API keys
# Optional: add GEMINI_API_KEY, RUNWAY_API_KEY, DID_API_KEY for real generation
python -m src.ingest_qdrant   # Skip if using MOCK_MODE
streamlit run app.py          # Opens at localhost:8501
```

## Default Topic: Neural Networks

The reference corpus and mock data are pre-configured for **Neural Networks & Deep Learning**. 
Reference paper: `https://en.wikipedia.org/wiki/Neural_network_(machine_learning)`

## AI Animation Tools (Free Tiers)

| Tool | Free Tier | Used For |
|------|-----------|----------|
| **Runway API** | 125 credits (~25s video) | Scene animation (image-to-video) |
| **D-ID API** | 5 min free trial | Talking avatar presenter clips |
| **edge-tts** | Unlimited, no key | Text-to-speech narration |
| **Pillow** | Always available | Fallback frames & title cards |
| **MoviePy/FFmpeg** | Free | Video compositing & subtitles |

## Architecture

```
Streamlit UI → LangGraph Orchestrator
  ├─ Research Agent (RAG + Qdrant)
  ├─ Curriculum Planner (Gemini)
  ├─ Scriptwriter (Gemini + RAG)
  ├─ [HiL Gate — user approves/rejects]
  ├─ Media Producer (TTS + Animation API + Avatar API)
  └─ Post-Production (Subtitles + Intro/Outro)
```

## Tests

```bash
MOCK_MODE=true python -m pytest tests/ -v   # 21 tests, all pass
```

## Mock Mode

Set `MOCK_MODE=true` in `.env` (default) to run the full pipeline with:
- Deterministic mock scripts and RAG passages
- Pillow-generated scene images (no API calls)
- Silent MP3 stubs for audio
- Placeholder MP4 files for video

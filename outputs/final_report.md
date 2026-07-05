# AnimaLearn — Final Report

## 1. Architecture
AnimaLearn uses a LangGraph StateGraph with 7 nodes (receive → research → plan → script → hil_check → produce → postprod) coordinating 5 specialized agents. The two-phase execution model halts at the HiL gate for human script approval before expensive AI animation generation.

## 2. AI Animation Pipeline
Unlike static-image approaches, AnimaLearn generates **fully animated video clips** using:
- **Runway API (Gen-4 Turbo)** for scene animation: takes an animation prompt and generates a 5-10s animated clip
- **D-ID API** for talking-avatar clips: takes narration text and a face image, produces a lip-synced video
- **Pillow fallback** for MOCK_MODE and title cards
- **edge-tts** for free, high-quality TTS narration
- **MoviePy/FFmpeg** for compositing clips + audio into final MP4

## 3. RAG Pipeline
35 reference files in data/references/ are chunked (500 words, 50 overlap), embedded with Gemini embedding-001, and stored in Qdrant. At query time, cosine similarity retrieval (top-5) returns cited passages that ground every script.

## 4. Evaluation (21 tests passing)
| Metric | Result |
|--------|--------|
| Faithfulness | ✅ All scripts cite real passage IDs |
| Topic Coverage | ✅ All subtopics appear in narration |
| Script Coherence | ✅ Scenes ordered, word counts valid |
| HiL Respect | ✅ Rejected scripts excluded |
| Tool-Call Presence | ✅ TTS + animation + compose all invoked |
| End-to-End | ✅ Phase 1 + Phase 2 complete in mock mode |

## 5. Limitations
- Free-tier API credits are limited (Runway: 125 credits, D-ID: 5 min)
- Pillow fallback produces static frames, not true animation
- Video compositing with static frames shows images for scene duration
- Subtitle timing estimated from word count, not actual audio analysis

"""AnimaLearn — Curriculum Planner Agent"""
from __future__ import annotations
import json
from typing import Any
import google.generativeai as genai
from src.settings import GEMINI_API_KEY, GEMINI_MODEL, MOCK_MODE
from src.observability import PipelineTracer
from src.prompts import CURRICULUM_PLANNER_PROMPT

genai.configure(api_key=GEMINI_API_KEY)

def run_curriculum_planner(topic, num_videos, duration_minutes, research_brief, tracer):
    tracer.log("Curriculum Planner", "Planning curriculum", "info")
    if MOCK_MODE:
        plan = _mock_plan(topic, num_videos, research_brief)
    else:
        brief_text = research_brief.get("research_brief","")
        prompt = CURRICULUM_PLANNER_PROMPT.format(num_videos=num_videos, research_brief=brief_text)
        model = genai.GenerativeModel(GEMINI_MODEL)
        resp = model.generate_content(prompt + "\nReturn valid JSON array only.",
            generation_config=genai.GenerationConfig(temperature=0.3, response_mime_type="application/json"))
        try: plan = json.loads(resp.text)
        except: plan = json.loads(resp.text.strip().split("```")[1].replace("json","",1).strip())
        if isinstance(plan, dict): plan = plan.get("videos", [plan])
    for i, v in enumerate(plan):
        v["video_number"] = v.get("video_number", i+1)
        v["target_duration_seconds"] = 60
    tracer.log("Curriculum Planner", f"Plan: {len(plan)} videos", "success")
    return plan

def _mock_plan(topic, num_videos, brief):
    sources = brief.get("sources_used", [])
    templates = [
        {"title":"What Are Neural Networks?","subtopics":["Biological inspiration","Artificial neurons","Layers and connections","Activation functions"]},
        {"title":"How Neural Networks Learn","subtopics":["Forward pass","Loss functions","Backpropagation","Gradient descent and optimizers"]},
        {"title":"Types of Neural Networks","subtopics":["CNNs for images","RNNs and LSTMs for sequences","Transformers and attention","GANs for generation"]},
        {"title":"Neural Networks in Action","subtopics":["Computer vision","Natural language processing","AlphaGo and game playing","Autonomous vehicles"]},
        {"title":"The Future of Neural Networks","subtopics":["Large language models","AI safety and alignment","Neuromorphic computing","Emerging architectures"]},
    ]
    plan = []
    for i in range(min(num_videos, len(templates))):
        t = templates[i]
        plan.append({"video_number":i+1, "title":t["title"], "subtopics":t["subtopics"],
                      "target_duration_seconds":60, "source_ids":sources[:2] if sources else [f"REF-nn_{i}"]})
    return plan

import json
from app.services.llm import call_llm

def run(resume, feedback):
    prompt = f"""
请评估候选人。

简历:
{resume}

面试反馈:
{feedback}

输出JSON:
{{
  "final_score": 0-1,
  "decision": "通过/待定/拒绝",
  "reason": "说明"
}}
"""
    result = call_llm(prompt, 0)
    return json.loads(result)
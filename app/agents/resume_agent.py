import json
from app.services.llm import call_llm

def run(resume, job_desc):
    prompt = f"""
你是HR筛选助手。

岗位:
{job_desc}

简历:
{resume}

输出JSON:
{{
  "match_score": 0-1,
  "summary": "分析"
}}
"""
    result = call_llm(prompt, 0)
    return json.loads(result)
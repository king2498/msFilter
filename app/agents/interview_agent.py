from app.services.llm import call_llm

def run(resume, job_desc):
    prompt = f"""
根据岗位和简历生成5个技术面试问题。

岗位:
{job_desc}

简历:
{resume}
"""
    return call_llm(prompt, 0.7)
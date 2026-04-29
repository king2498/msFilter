from app.agents import resume_agent, interview_agent, evaluation_agent
from app.services.vector_store import VectorStore
from app.services.logger import log_step

vector_db = VectorStore()

def run_pipeline(candidate):
    log_step("START", candidate.name)

    # Step1: Resume分析
    screening = resume_agent.run(candidate.resume, candidate.job_desc)
    log_step("Resume Score", screening)

    # Step2: 存入向量DB
    vector_db.add(candidate.resume)

    # Step3: 相似候选人
    similar = vector_db.search(candidate.resume)
    log_step("Similar Candidates", similar)

    # Step4: 面试问题
    questions = interview_agent.run(candidate.resume, candidate.job_desc)

    # Step5: 模拟面试反馈
    feedback = f"参考历史候选人：{similar}"

    # Step6: 评估
    evaluation = evaluation_agent.run(candidate.resume, feedback)
    log_step("Final Decision", evaluation)

    return {
        "screening": screening,
        "similar_candidates": similar,
        "questions": questions,
        "evaluation": evaluation
    }
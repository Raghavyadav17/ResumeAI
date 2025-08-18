from fastapi import FastAPI, File, UploadFile, HTTPException, Form
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
from typing import Optional, List, Dict, Any
import json
import os
from datetime import datetime

from services.resume_parser import ResumeParser
from services.ats_checker import ATSChecker
from services.keyword_matcher import KeywordMatcher
from services.feedback_engine import FeedbackEngine
from services.scoring_system import ScoringSystem
from models.resume_models import ResumeAnalysisResponse, JobDescription

app = FastAPI(
    title="AI Resume Analyzer",
    description="FAANG-level resume analysis and optimization",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
resume_parser = ResumeParser()
ats_checker = ATSChecker()
keyword_matcher = KeywordMatcher()
feedback_engine = FeedbackEngine()
scoring_system = ScoringSystem()

@app.get("/")
async def root():
    return {"message": "AI Resume Analyzer API", "status": "active"}

@app.post("/health")
async def health_check():
    return {"status": "healthy", "timestamp": datetime.now().isoformat()}

@app.post("/analyze-resume", response_model=ResumeAnalysisResponse)
async def analyze_resume(
    file: UploadFile = File(...),
    job_description: Optional[str] = Form(None)
):
    """
    Main endpoint to analyze a resume file.
    Supports PDF and DOCX formats.
    """
    try:
        # Validate file type
        if not file.filename.lower().endswith(('.pdf', '.docx', '.doc')):
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are supported"
            )

        # Read file content
        file_content = await file.read()

        # Parse resume
        parsed_resume = resume_parser.parse_resume(file_content, file.filename)

        # Perform ATS check
        ats_results = ats_checker.check_ats_compatibility(parsed_resume, file_content)

        # Initialize analysis results
        keyword_analysis = None
        skill_match_score = 0

        # Perform keyword matching if job description provided
        if job_description:
            keyword_analysis = keyword_matcher.analyze_keywords(
                parsed_resume, job_description
            )
            skill_match_score = keyword_analysis.get('overall_match_score', 0)

        # Generate feedback
        feedback = feedback_engine.generate_feedback(parsed_resume, job_description)

        # Calculate overall score
        scores = scoring_system.calculate_scores(
            parsed_resume, ats_results, keyword_analysis, feedback
        )

        # Prepare response
        response = ResumeAnalysisResponse(
            parsed_resume=parsed_resume,
            ats_compatibility=ats_results,
            keyword_analysis=keyword_analysis,
            feedback=feedback,
            scores=scores,
            recommendations=_generate_recommendations(
                ats_results, keyword_analysis, feedback, scores
            )
        )

        return response

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")

@app.post("/extract-job-keywords")
async def extract_job_keywords(job_description: JobDescription):
    """Extract and analyze keywords from a job description."""
    try:
        keywords = keyword_matcher.extract_job_keywords(job_description.text)
        return {"keywords": keywords}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Keyword extraction failed: {str(e)}")

@app.post("/quick-ats-check")
async def quick_ats_check(file: UploadFile = File(...)):
    """Quick ATS compatibility check without full analysis."""
    try:
        if not file.filename.lower().endswith(('.pdf', '.docx', '.doc')):
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are supported"
            )

        file_content = await file.read()
        parsed_resume = resume_parser.parse_resume(file_content, file.filename)
        ats_results = ats_checker.check_ats_compatibility(parsed_resume, file_content)

        return ats_results

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"ATS check failed: {str(e)}")

def _generate_recommendations(ats_results, keyword_analysis, feedback, scores) -> List[str]:
    """Generate actionable recommendations based on analysis results."""
    recommendations = []

    # ATS recommendations
    if ats_results.get('overall_score', 0) < 80:
        recommendations.extend([
            "Improve ATS compatibility by using standard section headings",
            "Avoid tables, images, and complex formatting",
            "Use a simple, professional font like Arial or Calibri"
        ])

    # Keyword recommendations
    if keyword_analysis and keyword_analysis.get('overall_match_score', 0) < 70:
        missing_keywords = keyword_analysis.get('missing_keywords', [])
        if missing_keywords:
            recommendations.append(
                f"Include these important keywords: {', '.join(missing_keywords[:5])}"
            )

    # Experience recommendations
    experience_score = feedback.get('experience', {}).get('score', 0)
    if experience_score < 70:
        recommendations.extend([
            "Use stronger action verbs to start bullet points",
            "Quantify achievements with specific numbers and metrics",
            "Focus on results and impact, not just responsibilities"
        ])

    # Skills recommendations
    skills_score = feedback.get('skills', {}).get('score', 0)
    if skills_score < 70:
        recommendations.append("Update skills section with more relevant technical skills")

    return recommendations[:8]  # Limit to top 8 recommendations

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)

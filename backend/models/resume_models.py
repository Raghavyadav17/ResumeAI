from pydantic import BaseModel
from typing import Optional, List, Dict, Any, Union
from datetime import datetime

class ContactInfo(BaseModel):
    email: Optional[str] = None
    phone: Optional[str] = None
    linkedin: Optional[str] = None
    github: Optional[str] = None
    portfolio: Optional[str] = None
    location: Optional[str] = None

class Education(BaseModel):
    institution: Optional[str] = None
    degree: Optional[str] = None
    field_of_study: Optional[str] = None
    graduation_year: Optional[int] = None
    gpa: Optional[float] = None
    relevant_coursework: List[str] = []

class WorkExperience(BaseModel):
    company: Optional[str] = None
    position: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    duration: Optional[str] = None
    location: Optional[str] = None
    description: List[str] = []
    technologies: List[str] = []

class Project(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    technologies: List[str] = []
    url: Optional[str] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None

class ParsedResume(BaseModel):
    name: Optional[str] = None
    contact_info: ContactInfo = ContactInfo()
    summary: Optional[str] = None
    education: List[Education] = []
    work_experience: List[WorkExperience] = []
    projects: List[Project] = []
    skills: List[str] = []
    certifications: List[str] = []
    languages: List[str] = []
    raw_text: str = ""

class ATSCompatibility(BaseModel):
    overall_score: int
    has_proper_headings: bool
    uses_simple_fonts: bool
    no_tables_images: bool
    proper_file_format: bool
    readable_by_ats: bool
    suggestions: List[str] = []

class KeywordAnalysis(BaseModel):
    job_keywords: List[str] = []
    resume_keywords: List[str] = []
    matching_keywords: List[str] = []
    missing_keywords: List[str] = []
    keyword_density: Dict[str, float] = {}
    overall_match_score: int = 0
    skill_match_score: int = 0

class SectionFeedback(BaseModel):
    score: int
    feedback: str
    suggestions: List[str] = []

class Feedback(BaseModel):
    experience: SectionFeedback
    education: SectionFeedback
    skills: SectionFeedback
    overall_structure: SectionFeedback

class Scores(BaseModel):
    ats_score: int
    relevance_score: int
    clarity_score: int
    overall_score: int
    breakdown: Dict[str, int] = {}

class ResumeAnalysisResponse(BaseModel):
    parsed_resume: ParsedResume
    ats_compatibility: ATSCompatibility
    keyword_analysis: Optional[KeywordAnalysis] = None
    feedback: Feedback
    scores: Scores
    recommendations: List[str] = []
    analysis_timestamp: datetime = datetime.now()

class JobDescription(BaseModel):
    text: str
    company: Optional[str] = None
    position: Optional[str] = None
    required_skills: List[str] = []
    preferred_skills: List[str] = []

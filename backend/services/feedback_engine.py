import re
import spacy
from typing import List, Dict, Any, Optional
from collections import Counter
import logging

from models.resume_models import ParsedResume, Feedback, SectionFeedback

logger = logging.getLogger(__name__)

class FeedbackEngine:
    def __init__(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("Spacy model not found")
            self.nlp = None

        # Strong action verbs for experience descriptions
        self.strong_action_verbs = [
            'achieved', 'accelerated', 'accomplished', 'advanced', 'amplified',
            'built', 'boosted', 'created', 'collaborated', 'delivered', 'designed',
            'developed', 'directed', 'drove', 'enhanced', 'established', 'executed',
            'generated', 'grew', 'improved', 'increased', 'initiated', 'innovated',
            'launched', 'led', 'managed', 'optimized', 'orchestrated', 'pioneered',
            'produced', 'reduced', 'resolved', 'scaled', 'spearheaded', 'streamlined',
            'strengthened', 'succeeded', 'transformed', 'upgraded'
        ]

        # Weak action verbs to flag
        self.weak_action_verbs = [
            'responsible', 'duties', 'worked', 'helped', 'assisted', 'participated',
            'involved', 'contributed', 'handled', 'dealt', 'performed', 'did'
        ]

        # Quantifiable metrics patterns
        self.metric_patterns = [
            r'\d+%', r'\$\d+', r'\d+\+', r'\d+x', r'\d+k', r'\d+m', r'\d+b',
            r'\d+ million', r'\d+ thousand', r'\d+ percent', r'\d+ users',
            r'\d+ customers', r'\d+ projects', r'\d+ teams', r'\d+ hours',
            r'\d+ days', r'\d+ weeks', r'\d+ months', r'\d+ years'
        ]

        # Industry-standard technical skills by category
        self.technical_skills_by_industry = {
            'software_engineering': [
                'python', 'javascript', 'java', 'react', 'node.js', 'git',
                'aws', 'docker', 'kubernetes', 'sql', 'mongodb', 'redis'
            ],
            'data_science': [
                'python', 'r', 'sql', 'pandas', 'numpy', 'scikit-learn',
                'tensorflow', 'pytorch', 'jupyter', 'tableau', 'spark'
            ],
            'product_management': [
                'agile', 'scrum', 'jira', 'confluence', 'analytics', 'sql',
                'a/b testing', 'roadmap', 'stakeholder management'
            ],
            'design': [
                'figma', 'sketch', 'adobe', 'photoshop', 'illustrator',
                'user research', 'prototyping', 'wireframing'
            ]
        }

    def generate_feedback(self, resume: ParsedResume, job_description: Optional[str] = None) -> Feedback:
        """Generate comprehensive feedback for all resume sections."""
        try:
            # Analyze each section
            experience_feedback = self._analyze_experience_section(resume.work_experience)
            education_feedback = self._analyze_education_section(resume.education)
            skills_feedback = self._analyze_skills_section(resume.skills, job_description)
            structure_feedback = self._analyze_overall_structure(resume)

            return Feedback(
                experience=experience_feedback,
                education=education_feedback,
                skills=skills_feedback,
                overall_structure=structure_feedback
            )

        except Exception as e:
            logger.error(f"Error generating feedback: {str(e)}")
            return self._generate_default_feedback()

    def _analyze_experience_section(self, experiences: List) -> SectionFeedback:
        """Analyze work experience section for quality and impact."""
        if not experiences:
            return SectionFeedback(
                score=20,
                feedback="No work experience found. Include relevant work history with achievements.",
                suggestions=[
                    "Add work experience with company names and job titles",
                    "Include internships, projects, or relevant volunteer work",
                    "Use bullet points to describe responsibilities and achievements"
                ]
            )

        total_score = 0
        total_items = 0
        suggestions = []
        issues = []

        for exp in experiences:
            exp_score, exp_issues, exp_suggestions = self._analyze_single_experience(exp)
            total_score += exp_score
            total_items += 1
            issues.extend(exp_issues)
            suggestions.extend(exp_suggestions)

        avg_score = int(total_score / total_items) if total_items > 0 else 0

        # Generate overall feedback
        if avg_score >= 85:
            feedback = "Excellent work experience section with strong action verbs and quantified achievements."
        elif avg_score >= 70:
            feedback = "Good work experience section with room for improvement in metrics and impact."
        elif avg_score >= 50:
            feedback = "Work experience section needs improvement in action verbs and quantified results."
        else:
            feedback = "Work experience section requires significant improvement in clarity and impact."

        # Remove duplicate suggestions
        unique_suggestions = list(set(suggestions[:6]))

        return SectionFeedback(
            score=avg_score,
            feedback=feedback,
            suggestions=unique_suggestions
        )

    def _analyze_single_experience(self, experience) -> tuple[int, List[str], List[str]]:
        """Analyze a single work experience entry."""
        score = 100
        issues = []
        suggestions = []

        # Check if basic information is present
        if not experience.company:
            score -= 20
            issues.append("Missing company name")
            suggestions.append("Include company name")

        if not experience.position:
            score -= 20
            issues.append("Missing job title")
            suggestions.append("Include clear job title")

        if not experience.start_date and not experience.end_date:
            score -= 10
            suggestions.append("Include employment dates")

        # Analyze job descriptions
        if not experience.description:
            score -= 30
            suggestions.append("Add bullet points describing responsibilities and achievements")
        else:
            desc_score, desc_suggestions = self._analyze_experience_descriptions(experience.description)
            score = int((score + desc_score) / 2)
            suggestions.extend(desc_suggestions)

        return score, issues, suggestions

    def _analyze_experience_descriptions(self, descriptions: List[str]) -> tuple[int, List[str]]:
        """Analyze experience bullet points for quality."""
        if not descriptions:
            return 20, ["Add detailed bullet points describing your achievements"]

        score = 70  # Base score
        suggestions = []

        # Check for strong action verbs
        strong_verbs_count = 0
        weak_verbs_count = 0
        has_metrics = 0

        for desc in descriptions:
            desc_lower = desc.lower()

            # Check for strong action verbs
            for verb in self.strong_action_verbs:
                if desc_lower.startswith(verb) or f' {verb}' in desc_lower:
                    strong_verbs_count += 1
                    break

            # Check for weak action verbs
            for verb in self.weak_action_verbs:
                if verb in desc_lower:
                    weak_verbs_count += 1
                    break

            # Check for quantified metrics
            for pattern in self.metric_patterns:
                if re.search(pattern, desc):
                    has_metrics += 1
                    break

        # Score adjustments
        if strong_verbs_count >= len(descriptions) * 0.7:
            score += 15
        elif strong_verbs_count >= len(descriptions) * 0.3:
            score += 5
        else:
            suggestions.append("Start more bullet points with strong action verbs")

        if weak_verbs_count > len(descriptions) * 0.3:
            score -= 15
            suggestions.append("Replace weak phrases like 'responsible for' with action verbs")

        if has_metrics >= len(descriptions) * 0.5:
            score += 15
        elif has_metrics >= len(descriptions) * 0.2:
            score += 5
        else:
            suggestions.append("Add specific numbers and metrics to quantify your achievements")

        # Check bullet point length
        short_bullets = sum(1 for desc in descriptions if len(desc.split()) < 8)
        if short_bullets > len(descriptions) * 0.5:
            score -= 10
            suggestions.append("Expand bullet points with more detail about impact and results")

        return min(score, 100), suggestions[:3]

    def _analyze_education_section(self, education_list: List) -> SectionFeedback:
        """Analyze education section for completeness and relevance."""
        if not education_list:
            return SectionFeedback(
                score=30,
                feedback="No education information found. Include your highest degree.",
                suggestions=[
                    "Add education with degree type and institution",
                    "Include graduation year",
                    "Add relevant coursework if recent graduate"
                ]
            )

        score = 70  # Base score
        suggestions = []

        for edu in education_list:
            # Check completeness
            if not edu.institution:
                score -= 15
                suggestions.append("Include institution name")

            if not edu.degree:
                score -= 15
                suggestions.append("Include degree type (BS, MS, etc.)")

            if not edu.field_of_study:
                score -= 10
                suggestions.append("Include field of study or major")

            if not edu.graduation_year:
                score -= 5
                suggestions.append("Include graduation year")

            # Check for relevant coursework
            if not edu.relevant_coursework and not edu.gpa:
                suggestions.append("Consider adding relevant coursework or GPA if strong (>3.5)")

        if score >= 85:
            feedback = "Education section is complete and well-structured."
        elif score >= 70:
            feedback = "Education section is good with minor gaps."
        else:
            feedback = "Education section needs more complete information."

        return SectionFeedback(
            score=min(score, 100),
            feedback=feedback,
            suggestions=suggestions[:4]
        )

    def _analyze_skills_section(self, skills: List[str], job_description: Optional[str] = None) -> SectionFeedback:
        """Analyze skills section for relevance and completeness."""
        if not skills:
            return SectionFeedback(
                score=20,
                feedback="No skills listed. Add relevant technical and soft skills.",
                suggestions=[
                    "Add technical skills relevant to your target role",
                    "Include programming languages, tools, and frameworks",
                    "Add soft skills like leadership, communication, problem-solving"
                ]
            )

        score = 60  # Base score
        suggestions = []

        # Check skill count
        if len(skills) < 5:
            score -= 20
            suggestions.append("Add more relevant skills (aim for 8-15 skills)")
        elif len(skills) > 20:
            score -= 10
            suggestions.append("Focus on most relevant skills (avoid listing too many)")

        # Check for technical skills
        tech_skills = self._count_technical_skills(skills)
        if tech_skills < 3:
            score -= 15
            suggestions.append("Add more technical skills relevant to your field")

        # Check skill formatting
        formatted_skills = [skill for skill in skills if self._is_well_formatted_skill(skill)]
        if len(formatted_skills) < len(skills) * 0.8:
            score -= 10
            suggestions.append("Remove vague skills and focus on specific, measurable abilities")

        # Job description relevance (if provided)
        if job_description:
            relevance_score = self._calculate_skill_relevance(skills, job_description)
            score = int((score + relevance_score) / 2)
            if relevance_score < 60:
                suggestions.append("Add skills mentioned in the job description")

        if score >= 85:
            feedback = "Excellent skills section with relevant technical abilities."
        elif score >= 70:
            feedback = "Good skills section with room for better job-specific targeting."
        else:
            feedback = "Skills section needs improvement in relevance and specificity."

        return SectionFeedback(
            score=min(score, 100),
            feedback=feedback,
            suggestions=suggestions[:4]
        )

    def _analyze_overall_structure(self, resume: ParsedResume) -> SectionFeedback:
        """Analyze overall resume structure and organization."""
        score = 70  # Base score
        suggestions = []

        # Check essential sections
        essential_sections = {
            'contact_info': bool(resume.contact_info.email),
            'experience': bool(resume.work_experience),
            'education': bool(resume.education),
            'skills': bool(resume.skills)
        }

        missing_sections = [section for section, present in essential_sections.items() if not present]
        score -= len(missing_sections) * 15

        for section in missing_sections:
            suggestions.append(f"Add {section.replace('_', ' ')} section")

        # Check resume length
        total_content = len(resume.raw_text.split())
        if total_content < 200:
            score -= 20
            suggestions.append("Resume appears too short - add more detail")
        elif total_content > 800:
            score -= 10
            suggestions.append("Consider condensing content for better readability")

        # Check for summary/objective
        if not resume.summary:
            score -= 10
            suggestions.append("Add a professional summary or objective")

        # Check contact information completeness
        contact_score = self._evaluate_contact_info(resume.contact_info)
        score = int((score + contact_score) / 2)

        if contact_score < 70:
            suggestions.append("Complete contact information (email, phone, LinkedIn)")

        if score >= 85:
            feedback = "Well-structured resume with all essential sections present."
        elif score >= 70:
            feedback = "Good overall structure with minor improvements needed."
        else:
            feedback = "Resume structure needs significant improvement."

        return SectionFeedback(
            score=min(score, 100),
            feedback=feedback,
            suggestions=suggestions[:5]
        )

    def _count_technical_skills(self, skills: List[str]) -> int:
        """Count technical skills in the skills list."""
        tech_count = 0
        tech_keywords = []

        # Flatten all technical skills
        for category in self.technical_skills_by_industry.values():
            tech_keywords.extend(category)

        for skill in skills:
            skill_lower = skill.lower()
            if any(tech in skill_lower for tech in tech_keywords):
                tech_count += 1
            # Also check for common tech patterns
            elif any(pattern in skill_lower for pattern in [
                'programming', 'software', 'development', 'framework',
                'database', 'cloud', 'api', 'server', 'web'
            ]):
                tech_count += 1

        return tech_count

    def _is_well_formatted_skill(self, skill: str) -> bool:
        """Check if a skill is well-formatted and specific."""
        skill = skill.strip()

        # Too short or too long
        if len(skill) < 2 or len(skill) > 50:
            return False

        # Vague skills to avoid
        vague_skills = [
            'communication', 'leadership', 'problem solving', 'teamwork',
            'hard working', 'fast learner', 'detail oriented', 'organized'
        ]

        return skill.lower() not in vague_skills

    def _calculate_skill_relevance(self, skills: List[str], job_description: str) -> int:
        """Calculate how relevant skills are to the job description."""
        job_desc_lower = job_description.lower()
        relevant_skills = 0

        for skill in skills:
            if skill.lower() in job_desc_lower:
                relevant_skills += 1

        if not skills:
            return 0

        relevance_ratio = relevant_skills / len(skills)
        return min(int(relevance_ratio * 100), 100)

    def _evaluate_contact_info(self, contact_info) -> int:
        """Evaluate completeness of contact information."""
        score = 0

        if contact_info.email:
            score += 30
        if contact_info.phone:
            score += 25
        if contact_info.linkedin:
            score += 20
        if contact_info.github:
            score += 15
        if contact_info.location:
            score += 10

        return min(score, 100)

    def _generate_default_feedback(self) -> Feedback:
        """Generate default feedback when analysis fails."""
        default_section = SectionFeedback(
            score=50,
            feedback="Unable to analyze this section properly.",
            suggestions=["Please ensure your resume is in a supported format"]
        )

        return Feedback(
            experience=default_section,
            education=default_section,
            skills=default_section,
            overall_structure=default_section
        )

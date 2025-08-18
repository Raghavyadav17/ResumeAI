from typing import Dict, Any, Optional, List
import logging

from models.resume_models import ParsedResume, Scores

logger = logging.getLogger(__name__)

class ScoringSystem:
    def __init__(self):
        # Scoring weights for different components
        self.weights = {
            'ats_compatibility': 0.25,      # 25% - Critical for getting past initial screening
            'keyword_relevance': 0.35,      # 35% - Most important for job matching
            'content_quality': 0.25,        # 25% - Quality of experience descriptions
            'structure_completeness': 0.15  # 15% - Overall resume structure
        }

        # Score thresholds for recommendations
        self.score_thresholds = {
            'excellent': 90,
            'good': 75,
            'fair': 60,
            'poor': 40
        }

    def calculate_scores(self, resume: ParsedResume, ats_results: Dict[str, Any],
                        keyword_analysis: Optional[Dict[str, Any]],
                        feedback: Dict[str, Any]) -> Scores:
        """Calculate comprehensive scores for the resume."""
        try:
            # Calculate individual component scores
            ats_score = self._calculate_ats_score(ats_results)
            relevance_score = self._calculate_relevance_score(keyword_analysis)
            clarity_score = self._calculate_clarity_score(feedback)
            structure_score = self._calculate_structure_score(resume, feedback)

            # Calculate weighted overall score
            overall_score = int(
                ats_score * self.weights['ats_compatibility'] +
                relevance_score * self.weights['keyword_relevance'] +
                clarity_score * self.weights['content_quality'] +
                structure_score * self.weights['structure_completeness']
            )

            # Create detailed breakdown
            breakdown = {
                'ats_compatibility': ats_score,
                'keyword_relevance': relevance_score,
                'content_quality': clarity_score,
                'structure_completeness': structure_score,
                'experience_quality': self._get_experience_score(feedback),
                'education_completeness': self._get_education_score(feedback),
                'skills_relevance': self._get_skills_score(feedback),
                'contact_info_completeness': self._calculate_contact_score(resume)
            }

            return Scores(
                ats_score=ats_score,
                relevance_score=relevance_score,
                clarity_score=clarity_score,
                overall_score=overall_score,
                breakdown=breakdown
            )

        except Exception as e:
            logger.error(f"Error calculating scores: {str(e)}")
            return self._generate_default_scores()

    def _calculate_ats_score(self, ats_results: Dict[str, Any]) -> int:
        """Calculate ATS compatibility score."""
        if not ats_results:
            return 50

        return ats_results.get('overall_score', 50)

    def _calculate_relevance_score(self, keyword_analysis: Optional[Dict[str, Any]]) -> int:
        """Calculate keyword relevance score."""
        if not keyword_analysis:
            return 60  # Default score when no job description provided

        # Combine overall match score and skill match score
        overall_match = keyword_analysis.get('overall_match_score', 0)
        skill_match = keyword_analysis.get('skill_match_score', 0)

        # Weight skill matching more heavily
        relevance_score = int(overall_match * 0.6 + skill_match * 0.4)

        return min(relevance_score, 100)

    def _calculate_clarity_score(self, feedback: Dict[str, Any]) -> int:
        """Calculate content clarity and quality score."""
        if not feedback:
            return 50

        # Get scores from different sections
        experience_score = self._get_experience_score(feedback)
        skills_score = self._get_skills_score(feedback)

        # Experience is more important for clarity
        clarity_score = int(experience_score * 0.7 + skills_score * 0.3)

        return min(clarity_score, 100)

    def _calculate_structure_score(self, resume: ParsedResume, feedback: Dict[str, Any]) -> int:
        """Calculate overall structure and completeness score."""
        structure_score = self._get_structure_score(feedback)
        contact_score = self._calculate_contact_score(resume)
        education_score = self._get_education_score(feedback)

        # Weighted combination
        final_score = int(
            structure_score * 0.5 +
            contact_score * 0.3 +
            education_score * 0.2
        )

        return min(final_score, 100)

    def _get_experience_score(self, feedback: Dict[str, Any]) -> int:
        """Extract experience score from feedback."""
        try:
            experience_feedback = feedback.get('experience', {})
            return experience_feedback.get('score', 50)
        except:
            return 50

    def _get_education_score(self, feedback: Dict[str, Any]) -> int:
        """Extract education score from feedback."""
        try:
            education_feedback = feedback.get('education', {})
            return education_feedback.get('score', 50)
        except:
            return 50

    def _get_skills_score(self, feedback: Dict[str, Any]) -> int:
        """Extract skills score from feedback."""
        try:
            skills_feedback = feedback.get('skills', {})
            return skills_feedback.get('score', 50)
        except:
            return 50

    def _get_structure_score(self, feedback: Dict[str, Any]) -> int:
        """Extract overall structure score from feedback."""
        try:
            structure_feedback = feedback.get('overall_structure', {})
            return structure_feedback.get('score', 50)
        except:
            return 50

    def _calculate_contact_score(self, resume: ParsedResume) -> int:
        """Calculate contact information completeness score."""
        score = 0
        contact = resume.contact_info

        # Essential contact information
        if contact.email:
            score += 40
        if contact.phone:
            score += 30

        # Additional professional profiles
        if contact.linkedin:
            score += 20
        if contact.github:
            score += 10

        return min(score, 100)

    def get_score_interpretation(self, overall_score: int) -> Dict[str, Any]:
        """Get interpretation and recommendations based on overall score."""
        if overall_score >= self.score_thresholds['excellent']:
            return {
                'level': 'Excellent',
                'description': 'Your resume is FAANG-ready with strong ATS compatibility and content quality.',
                'color': 'green',
                'recommendations': [
                    'Your resume is well-optimized for top-tier companies',
                    'Consider targeting specific roles with tailored keywords',
                    'Keep updating with latest achievements and skills'
                ]
            }
        elif overall_score >= self.score_thresholds['good']:
            return {
                'level': 'Good',
                'description': 'Your resume is competitive with room for optimization.',
                'color': 'blue',
                'recommendations': [
                    'Enhance keyword matching for specific job descriptions',
                    'Add more quantified achievements in experience section',
                    'Improve ATS compatibility for better parsing'
                ]
            }
        elif overall_score >= self.score_thresholds['fair']:
            return {
                'level': 'Fair',
                'description': 'Your resume needs improvement to be competitive for top companies.',
                'color': 'yellow',
                'recommendations': [
                    'Significantly improve ATS compatibility',
                    'Add more relevant technical skills and keywords',
                    'Rewrite experience bullets with stronger action verbs',
                    'Include quantified metrics and achievements'
                ]
            }
        else:
            return {
                'level': 'Needs Improvement',
                'description': 'Your resume requires substantial improvements for FAANG applications.',
                'color': 'red',
                'recommendations': [
                    'Complete all missing essential sections',
                    'Improve resume formatting for ATS compatibility',
                    'Add relevant technical skills and experience details',
                    'Include contact information and professional profiles',
                    'Focus on quantified achievements and impact'
                ]
            }

    def get_detailed_breakdown(self, scores: Scores) -> Dict[str, Any]:
        """Get detailed breakdown of all scoring components."""
        breakdown = scores.breakdown

        detailed_analysis = {
            'ats_analysis': {
                'score': breakdown.get('ats_compatibility', 0),
                'interpretation': self._get_component_interpretation(
                    breakdown.get('ats_compatibility', 0), 'ATS Compatibility'
                ),
                'focus_areas': self._get_ats_focus_areas(breakdown.get('ats_compatibility', 0))
            },
            'relevance_analysis': {
                'score': breakdown.get('keyword_relevance', 0),
                'interpretation': self._get_component_interpretation(
                    breakdown.get('keyword_relevance', 0), 'Keyword Relevance'
                ),
                'focus_areas': self._get_relevance_focus_areas(breakdown.get('keyword_relevance', 0))
            },
            'content_analysis': {
                'score': breakdown.get('content_quality', 0),
                'interpretation': self._get_component_interpretation(
                    breakdown.get('content_quality', 0), 'Content Quality'
                ),
                'focus_areas': self._get_content_focus_areas(breakdown.get('content_quality', 0))
            },
            'structure_analysis': {
                'score': breakdown.get('structure_completeness', 0),
                'interpretation': self._get_component_interpretation(
                    breakdown.get('structure_completeness', 0), 'Structure'
                ),
                'focus_areas': self._get_structure_focus_areas(breakdown.get('structure_completeness', 0))
            }
        }

        return detailed_analysis

    def _get_component_interpretation(self, score: int, component: str) -> str:
        """Get interpretation for individual component scores."""
        if score >= 85:
            return f"{component} is excellent and meets FAANG standards."
        elif score >= 70:
            return f"{component} is good with minor improvements needed."
        elif score >= 55:
            return f"{component} is fair but needs significant improvement."
        else:
            return f"{component} is poor and requires major improvements."

    def _get_ats_focus_areas(self, score: int) -> List[str]:
        """Get focus areas for ATS improvement."""
        if score >= 85:
            return ["Maintain current formatting standards"]
        elif score >= 70:
            return ["Use more standard section headings", "Avoid complex formatting"]
        else:
            return [
                "Use simple, ATS-friendly formatting",
                "Include standard section headers",
                "Remove tables, images, and graphics",
                "Use simple fonts like Arial or Calibri"
            ]

    def _get_relevance_focus_areas(self, score: int) -> List[str]:
        """Get focus areas for relevance improvement."""
        if score >= 85:
            return ["Continue targeting specific job requirements"]
        elif score >= 70:
            return ["Add more job-specific keywords", "Align skills with job requirements"]
        else:
            return [
                "Research and include industry-specific keywords",
                "Tailor skills section to job requirements",
                "Include relevant technical skills",
                "Match language used in job descriptions"
            ]

    def _get_content_focus_areas(self, score: int) -> List[str]:
        """Get focus areas for content improvement."""
        if score >= 85:
            return ["Keep quantifying achievements and impact"]
        elif score >= 70:
            return ["Add more quantified metrics", "Use stronger action verbs"]
        else:
            return [
                "Rewrite bullets with strong action verbs",
                "Add specific numbers and metrics",
                "Focus on achievements, not responsibilities",
                "Include impact and results of your work"
            ]

    def _get_structure_focus_areas(self, score: int) -> List[str]:
        """Get focus areas for structure improvement."""
        if score >= 85:
            return ["Maintain current organization"]
        elif score >= 70:
            return ["Complete any missing sections", "Improve contact information"]
        else:
            return [
                "Add all essential sections (experience, education, skills)",
                "Include complete contact information",
                "Add professional summary",
                "Organize content logically"
            ]

    def _generate_default_scores(self) -> Scores:
        """Generate default scores when calculation fails."""
        return Scores(
            ats_score=50,
            relevance_score=50,
            clarity_score=50,
            overall_score=50,
            breakdown={
                'ats_compatibility': 50,
                'keyword_relevance': 50,
                'content_quality': 50,
                'structure_completeness': 50
            }
        )

    def calculate_improvement_potential(self, current_scores: Scores) -> Dict[str, Any]:
        """Calculate potential score improvements and prioritize actions."""
        current_overall = current_scores.overall_score
        breakdown = current_scores.breakdown

        # Calculate potential improvements for each component
        improvements = {}

        for component, current_score in breakdown.items():
            if component in ['ats_compatibility', 'keyword_relevance', 'content_quality', 'structure_completeness']:
                potential_gain = min(95 - current_score, 30)  # Cap at 30 point improvement
                weight = self.weights.get(component.replace('_', '_'), 0.25)
                weighted_impact = potential_gain * weight

                improvements[component] = {
                    'current_score': current_score,
                    'potential_gain': potential_gain,
                    'weighted_impact': weighted_impact,
                    'priority': 'high' if weighted_impact > 5 else 'medium' if weighted_impact > 2 else 'low'
                }

        # Sort by weighted impact
        prioritized_improvements = sorted(
            improvements.items(),
            key=lambda x: x[1]['weighted_impact'],
            reverse=True
        )

        return {
            'current_score': current_overall,
            'potential_max_score': min(current_overall + sum(imp[1]['weighted_impact'] for imp in prioritized_improvements), 95),
            'top_priority_areas': [area[0] for area in prioritized_improvements[:2]],
            'detailed_improvements': dict(prioritized_improvements)
        }

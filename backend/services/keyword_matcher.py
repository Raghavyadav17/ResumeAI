import re
import spacy
from typing import List, Dict, Set, Any
from collections import Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from fuzzywuzzy import fuzz
import logging

from models.resume_models import ParsedResume, KeywordAnalysis

logger = logging.getLogger(__name__)

class KeywordMatcher:
    def __init__(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("Spacy model not found. Using basic text processing.")
            self.nlp = None

        # Technical skills categories
        self.tech_skills_categories = {
            'programming_languages': [
                'python', 'javascript', 'java', 'c++', 'c#', 'ruby', 'go', 'rust', 'swift',
                'kotlin', 'scala', 'r', 'matlab', 'php', 'typescript', 'dart', 'perl'
            ],
            'web_technologies': [
                'html', 'css', 'react', 'angular', 'vue', 'node.js', 'express', 'django',
                'flask', 'spring', 'laravel', 'rails', 'nextjs', 'nuxt', 'svelte'
            ],
            'databases': [
                'mysql', 'postgresql', 'mongodb', 'redis', 'elasticsearch', 'cassandra',
                'dynamodb', 'sqlite', 'oracle', 'sql server', 'neo4j', 'influxdb'
            ],
            'cloud_platforms': [
                'aws', 'azure', 'gcp', 'google cloud', 'docker', 'kubernetes', 'heroku',
                'digital ocean', 'cloudflare', 'vercel', 'netlify'
            ],
            'tools_frameworks': [
                'git', 'jenkins', 'circleci', 'travis', 'gitlab', 'jira', 'confluence',
                'slack', 'figma', 'sketch', 'adobe', 'photoshop', 'illustrator'
            ],
            'data_science': [
                'pandas', 'numpy', 'scikit-learn', 'tensorflow', 'pytorch', 'keras',
                'jupyter', 'tableau', 'power bi', 'spark', 'hadoop', 'airflow'
            ]
        }

        # Common action verbs for experience
        self.action_verbs = [
            'achieved', 'improved', 'increased', 'decreased', 'developed', 'created',
            'designed', 'implemented', 'optimized', 'streamlined', 'enhanced', 'reduced',
            'led', 'managed', 'coordinated', 'collaborated', 'delivered', 'launched'
        ]

        # FAANG-specific keywords
        self.faang_keywords = [
            'scale', 'scalability', 'distributed systems', 'microservices', 'apis',
            'machine learning', 'artificial intelligence', 'data structures', 'algorithms',
            'system design', 'performance optimization', 'agile', 'scrum', 'devops',
            'ci/cd', 'testing', 'unit testing', 'integration testing', 'automation'
        ]

    def analyze_keywords(self, resume: ParsedResume, job_description: str) -> KeywordAnalysis:
        """Analyze keyword matching between resume and job description."""
        try:
            # Extract keywords from job description
            job_keywords = self.extract_job_keywords(job_description)

            # Extract keywords from resume
            resume_text = self._get_resume_text(resume)
            resume_keywords = self.extract_resume_keywords(resume_text)

            # Find matching and missing keywords
            matching_keywords = self._find_matching_keywords(job_keywords, resume_keywords)
            missing_keywords = self._find_missing_keywords(job_keywords, resume_keywords)

            # Calculate keyword density
            keyword_density = self._calculate_keyword_density(resume_text, job_keywords)

            # Calculate match scores
            overall_match_score = self._calculate_overall_match_score(
                job_keywords, resume_keywords, matching_keywords
            )
            skill_match_score = self._calculate_skill_match_score(
                job_keywords, resume.skills
            )

            return KeywordAnalysis(
                job_keywords=job_keywords,
                resume_keywords=resume_keywords,
                matching_keywords=matching_keywords,
                missing_keywords=missing_keywords,
                keyword_density=keyword_density,
                overall_match_score=overall_match_score,
                skill_match_score=skill_match_score
            )

        except Exception as e:
            logger.error(f"Error in keyword analysis: {str(e)}")
            return KeywordAnalysis()

    def extract_job_keywords(self, job_description: str) -> List[str]:
        """Extract important keywords from job description."""
        # Clean and preprocess text
        text = self._clean_text(job_description.lower())

        # Extract technical skills
        tech_keywords = self._extract_technical_skills(text)

        # Extract important phrases using TF-IDF
        important_phrases = self._extract_important_phrases(text)

        # Extract requirements keywords
        requirement_keywords = self._extract_requirement_keywords(text)

        # Combine and deduplicate
        all_keywords = list(set(tech_keywords + important_phrases + requirement_keywords))

        # Sort by importance (prioritize technical skills and requirements)
        return self._sort_keywords_by_importance(all_keywords, text)

    def extract_resume_keywords(self, resume_text: str) -> List[str]:
        """Extract keywords from resume text."""
        text = self._clean_text(resume_text.lower())

        # Extract technical skills
        tech_keywords = self._extract_technical_skills(text)

        # Extract action verbs
        action_keywords = self._extract_action_verbs(text)

        # Extract important phrases
        important_phrases = self._extract_important_phrases(text)

        return list(set(tech_keywords + action_keywords + important_phrases))

    def _get_resume_text(self, resume: ParsedResume) -> str:
        """Combine all resume text for analysis."""
        text_parts = []

        if resume.summary:
            text_parts.append(resume.summary)

        # Add work experience
        for exp in resume.work_experience:
            if exp.position:
                text_parts.append(exp.position)
            if exp.company:
                text_parts.append(exp.company)
            text_parts.extend(exp.description)
            text_parts.extend(exp.technologies)

        # Add education
        for edu in resume.education:
            if edu.degree:
                text_parts.append(edu.degree)
            if edu.field_of_study:
                text_parts.append(edu.field_of_study)
            text_parts.extend(edu.relevant_coursework)

        # Add projects
        for project in resume.projects:
            if project.name:
                text_parts.append(project.name)
            if project.description:
                text_parts.append(project.description)
            text_parts.extend(project.technologies)

        # Add skills
        text_parts.extend(resume.skills)
        text_parts.extend(resume.certifications)

        return ' '.join(text_parts)

    def _clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        # Remove special characters but keep important ones
        text = re.sub(r'[^\w\s\-\.\+#]', ' ', text)
        # Normalize whitespace
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def _extract_technical_skills(self, text: str) -> List[str]:
        """Extract technical skills from text."""
        found_skills = []

        for category, skills in self.tech_skills_categories.items():
            for skill in skills:
                # Use fuzzy matching for better detection
                if self._fuzzy_match_skill(skill, text):
                    found_skills.append(skill)

        # Add FAANG-specific keywords
        for keyword in self.faang_keywords:
            if keyword in text:
                found_skills.append(keyword)

        return found_skills

    def _fuzzy_match_skill(self, skill: str, text: str, threshold: int = 85) -> bool:
        """Use fuzzy matching to find skills in text."""
        words = text.split()
        skill_words = skill.split()

        # For single word skills
        if len(skill_words) == 1:
            for word in words:
                if fuzz.ratio(skill, word) >= threshold:
                    return True
        else:
            # For multi-word skills
            if skill in text:
                return True

            # Check for partial matches
            for i in range(len(words) - len(skill_words) + 1):
                phrase = ' '.join(words[i:i+len(skill_words)])
                if fuzz.ratio(skill, phrase) >= threshold:
                    return True

        return False

    def _extract_action_verbs(self, text: str) -> List[str]:
        """Extract action verbs from text."""
        found_verbs = []
        words = text.split()

        for verb in self.action_verbs:
            if verb in words:
                found_verbs.append(verb)

        return found_verbs

    def _extract_important_phrases(self, text: str, max_phrases: int = 20) -> List[str]:
        """Extract important phrases using TF-IDF."""
        try:
            # Use TF-IDF to find important terms
            vectorizer = TfidfVectorizer(
                max_features=max_phrases,
                ngram_range=(1, 3),
                stop_words='english'
            )

            # Fit on the text
            tfidf_matrix = vectorizer.fit_transform([text])
            feature_names = vectorizer.get_feature_names_out()

            # Get TF-IDF scores
            scores = tfidf_matrix.toarray()[0]

            # Get top phrases
            top_indices = np.argsort(scores)[::-1][:max_phrases]
            important_phrases = [feature_names[i] for i in top_indices if scores[i] > 0]

            return important_phrases

        except Exception as e:
            logger.error(f"Error extracting important phrases: {str(e)}")
            return []

    def _extract_requirement_keywords(self, text: str) -> List[str]:
        """Extract keywords from requirement sections."""
        requirement_keywords = []

        # Look for requirement sections
        requirement_patterns = [
            r'requirements?:(.+?)(?:\n|$)',
            r'qualifications?:(.+?)(?:\n|$)',
            r'must have:(.+?)(?:\n|$)',
            r'required:(.+?)(?:\n|$)'
        ]

        for pattern in requirement_patterns:
            matches = re.finditer(pattern, text, re.IGNORECASE | re.DOTALL)
            for match in matches:
                req_text = match.group(1)
                # Extract individual requirements
                requirements = re.split(r'[,;•\n]', req_text)
                for req in requirements:
                    req = req.strip()
                    if req and len(req) < 50:
                        requirement_keywords.append(req)

        return requirement_keywords

    def _find_matching_keywords(self, job_keywords: List[str], resume_keywords: List[str]) -> List[str]:
        """Find keywords that match between job and resume."""
        matching = []

        for job_keyword in job_keywords:
            for resume_keyword in resume_keywords:
                # Exact match
                if job_keyword.lower() == resume_keyword.lower():
                    matching.append(job_keyword)
                    break
                # Fuzzy match
                elif fuzz.ratio(job_keyword.lower(), resume_keyword.lower()) >= 85:
                    matching.append(job_keyword)
                    break

        return list(set(matching))

    def _find_missing_keywords(self, job_keywords: List[str], resume_keywords: List[str]) -> List[str]:
        """Find important keywords missing from resume."""
        missing = []
        resume_keywords_lower = [k.lower() for k in resume_keywords]

        for job_keyword in job_keywords:
            found = False
            for resume_keyword in resume_keywords_lower:
                if (job_keyword.lower() == resume_keyword or
                    fuzz.ratio(job_keyword.lower(), resume_keyword) >= 85):
                    found = True
                    break

            if not found:
                missing.append(job_keyword)

        return missing[:10]  # Return top 10 missing keywords

    def _calculate_keyword_density(self, text: str, keywords: List[str]) -> Dict[str, float]:
        """Calculate keyword density in text."""
        word_count = len(text.split())
        density = {}

        for keyword in keywords:
            count = text.lower().count(keyword.lower())
            density[keyword] = (count / word_count) * 100 if word_count > 0 else 0

        return density

    def _calculate_overall_match_score(self, job_keywords: List[str],
                                     resume_keywords: List[str],
                                     matching_keywords: List[str]) -> int:
        """Calculate overall keyword match score."""
        if not job_keywords:
            return 0

        match_ratio = len(matching_keywords) / len(job_keywords)
        return min(int(match_ratio * 100), 100)

    def _calculate_skill_match_score(self, job_keywords: List[str], resume_skills: List[str]) -> int:
        """Calculate technical skill match score."""
        # Extract technical keywords from job
        tech_keywords = []
        for keyword in job_keywords:
            for category, skills in self.tech_skills_categories.items():
                if keyword.lower() in skills:
                    tech_keywords.append(keyword)

        if not tech_keywords:
            return 0

        # Find matching technical skills
        matching_skills = []
        resume_skills_lower = [s.lower() for s in resume_skills]

        for tech_keyword in tech_keywords:
            if tech_keyword.lower() in resume_skills_lower:
                matching_skills.append(tech_keyword)

        match_ratio = len(matching_skills) / len(tech_keywords)
        return min(int(match_ratio * 100), 100)

    def _sort_keywords_by_importance(self, keywords: List[str], text: str) -> List[str]:
        """Sort keywords by importance based on frequency and category."""
        keyword_scores = {}

        for keyword in keywords:
            score = 0

            # Technical skills get higher priority
            for category, skills in self.tech_skills_categories.items():
                if keyword in skills:
                    score += 10

            # FAANG keywords get priority
            if keyword in self.faang_keywords:
                score += 8

            # Frequency in text
            frequency = text.count(keyword)
            score += frequency

            keyword_scores[keyword] = score

        # Sort by score descending
        sorted_keywords = sorted(keywords, key=lambda k: keyword_scores.get(k, 0), reverse=True)
        return sorted_keywords[:30]  # Return top 30 keywords

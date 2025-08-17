import PyPDF2
import docx
import re
import spacy
from typing import List, Dict, Any, Optional
from io import BytesIO
import logging

from models.resume_models import ParsedResume, ContactInfo, Education, WorkExperience, Project

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ResumeParser:
    def __init__(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("Spacy model not found. Install with: python -m spacy download en_core_web_sm")
            self.nlp = None

        # Common section headers
        self.section_headers = {
            'experience': ['experience', 'work experience', 'employment', 'professional experience', 'career'],
            'education': ['education', 'academic background', 'qualifications', 'academic qualifications'],
            'skills': ['skills', 'technical skills', 'core competencies', 'technologies', 'expertise'],
            'projects': ['projects', 'key projects', 'notable projects', 'personal projects'],
            'certifications': ['certifications', 'certificates', 'professional certifications'],
            'summary': ['summary', 'objective', 'profile', 'about', 'career objective']
        }

        # Email and phone regex patterns
        self.email_pattern = re.compile(r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b')
        self.phone_pattern = re.compile(r'(\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}')
        self.linkedin_pattern = re.compile(r'linkedin\.com/in/[a-zA-Z0-9-]+')
        self.github_pattern = re.compile(r'github\.com/[a-zA-Z0-9-]+')

    def parse_resume(self, file_content: bytes, filename: str) -> ParsedResume:
        """Main method to parse resume from file content."""
        try:
            # Extract text based on file type
            if filename.lower().endswith('.pdf'):
                raw_text = self._extract_text_from_pdf(file_content)
            elif filename.lower().endswith(('.docx', '.doc')):
                raw_text = self._extract_text_from_docx(file_content)
            else:
                raise ValueError("Unsupported file format")

            # Parse sections
            parsed_resume = self._parse_sections(raw_text)
            parsed_resume.raw_text = raw_text

            return parsed_resume

        except Exception as e:
            logger.error(f"Error parsing resume: {str(e)}")
            # Return basic structure with raw text for debugging
            return ParsedResume(raw_text=str(e))

    def _extract_text_from_pdf(self, file_content: bytes) -> str:
        """Extract text from PDF file."""
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)

            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text() + "\n"

            return self._clean_text(text)
        except Exception as e:
            logger.error(f"Error extracting PDF text: {str(e)}")
            return ""

    def _extract_text_from_docx(self, file_content: bytes) -> str:
        """Extract text from DOCX file."""
        try:
            doc_file = BytesIO(file_content)
            doc = docx.Document(doc_file)

            text = ""
            for paragraph in doc.paragraphs:
                text += paragraph.text + "\n"

            return self._clean_text(text)
        except Exception as e:
            logger.error(f"Error extracting DOCX text: {str(e)}")
            return ""

    def _clean_text(self, text: str) -> str:
        """Clean and normalize text."""
        # Remove extra whitespace and normalize line breaks
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'\n+', '\n', text)
        return text.strip()

    def _parse_sections(self, text: str) -> ParsedResume:
        """Parse different sections from the resume text."""
        lines = text.split('\n')
        sections = self._identify_sections(lines)

        # Parse contact info and name
        contact_info, name = self._extract_contact_info(text)

        # Parse each section
        education = self._parse_education(sections.get('education', []))
        experience = self._parse_experience(sections.get('experience', []))
        skills = self._parse_skills(sections.get('skills', []))
        projects = self._parse_projects(sections.get('projects', []))
        certifications = self._parse_certifications(sections.get('certifications', []))
        summary = self._parse_summary(sections.get('summary', []))

        return ParsedResume(
            name=name,
            contact_info=contact_info,
            summary=summary,
            education=education,
            work_experience=experience,
            projects=projects,
            skills=skills,
            certifications=certifications
        )

    def _identify_sections(self, lines: List[str]) -> Dict[str, List[str]]:
        """Identify and separate different sections of the resume."""
        sections = {}
        current_section = None
        current_content = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Check if line is a section header
            section_type = self._get_section_type(line)
            if section_type:
                # Save previous section
                if current_section and current_content:
                    sections[current_section] = current_content

                # Start new section
                current_section = section_type
                current_content = []
            elif current_section:
                current_content.append(line)

        # Add last section
        if current_section and current_content:
            sections[current_section] = current_content

        return sections

    def _get_section_type(self, line: str) -> Optional[str]:
        """Determine if a line is a section header."""
        line_lower = line.lower()

        for section_type, headers in self.section_headers.items():
            for header in headers:
                if header in line_lower and len(line) < 50:
                    return section_type

        return None

    def _extract_contact_info(self, text: str) -> tuple[ContactInfo, Optional[str]]:
        """Extract contact information and name from resume."""
        contact_info = ContactInfo()
        name = None

        # Extract email
        email_match = self.email_pattern.search(text)
        if email_match:
            contact_info.email = email_match.group()

        # Extract phone
        phone_match = self.phone_pattern.search(text)
        if phone_match:
            contact_info.phone = phone_match.group()

        # Extract LinkedIn
        linkedin_match = self.linkedin_pattern.search(text)
        if linkedin_match:
            contact_info.linkedin = linkedin_match.group()

        # Extract GitHub
        github_match = self.github_pattern.search(text)
        if github_match:
            contact_info.github = github_match.group()

        # Extract name (heuristic: first line that looks like a name)
        lines = text.split('\n')
        for line in lines[:5]:  # Check first 5 lines
            line = line.strip()
            if line and len(line.split()) >= 2 and len(line) < 50:
                # Simple heuristic: if it contains letters and is not an email/phone
                if re.match(r'^[A-Za-z\s.]+$', line) and '@' not in line:
                    name = line
                    break

        return contact_info, name

    def _parse_education(self, education_lines: List[str]) -> List[Education]:
        """Parse education section."""
        educations = []
        current_education = Education()

        for line in education_lines:
            line = line.strip()
            if not line:
                continue

            # Look for graduation year
            year_match = re.search(r'\b(19|20)\d{2}\b', line)
            if year_match:
                current_education.graduation_year = int(year_match.group())

            # Look for degree keywords
            degree_keywords = ['bachelor', 'master', 'phd', 'doctorate', 'bs', 'ms', 'mba', 'ba', 'ma']
            for keyword in degree_keywords:
                if keyword in line.lower():
                    current_education.degree = line
                    break

            # Look for GPA
            gpa_match = re.search(r'gpa[\s:]*(\d+\.?\d*)', line.lower())
            if gpa_match:
                try:
                    current_education.gpa = float(gpa_match.group(1))
                except ValueError:
                    pass

            # If we don't have institution yet, this might be it
            if not current_education.institution and len(line.split()) <= 6:
                current_education.institution = line

        if current_education.institution or current_education.degree:
            educations.append(current_education)

        return educations

    def _parse_experience(self, experience_lines: List[str]) -> List[WorkExperience]:
        """Parse work experience section."""
        experiences = []
        current_experience = WorkExperience()

        for line in experience_lines:
            line = line.strip()
            if not line:
                continue

            # Look for date patterns
            date_pattern = r'\b(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec|\d{1,2}/\d{4}|\d{4})\b'
            if re.search(date_pattern, line.lower()):
                # This might be a new job entry
                if current_experience.company:
                    experiences.append(current_experience)
                    current_experience = WorkExperience()

                # Extract dates
                dates = re.findall(r'\b\d{4}\b', line)
                if len(dates) >= 1:
                    current_experience.start_date = dates[0]
                if len(dates) >= 2:
                    current_experience.end_date = dates[1]

            # Look for bullet points (responsibilities/achievements)
            elif line.startswith(('•', '-', '*')) or re.match(r'^\d+\.', line):
                current_experience.description.append(line)

            # Otherwise, this might be company/position
            elif not current_experience.company:
                current_experience.company = line
            elif not current_experience.position:
                current_experience.position = line

        if current_experience.company:
            experiences.append(current_experience)

        return experiences

    def _parse_skills(self, skills_lines: List[str]) -> List[str]:
        """Parse skills section."""
        skills = []

        for line in skills_lines:
            line = line.strip()
            if not line:
                continue

            # Split by common delimiters
            skill_candidates = re.split(r'[,;|•\n]', line)
            for skill in skill_candidates:
                skill = skill.strip()
                if skill and len(skill) < 50:  # Reasonable skill length
                    skills.append(skill)

        return skills

    def _parse_projects(self, project_lines: List[str]) -> List[Project]:
        """Parse projects section."""
        projects = []
        current_project = Project()

        for line in project_lines:
            line = line.strip()
            if not line:
                continue

            # If line contains URL, it's likely a project link
            if 'http' in line or 'github.com' in line:
                current_project.url = line

            # If it's a bullet point, it's likely description
            elif line.startswith(('•', '-', '*')):
                current_project.description = line

            # Otherwise, it might be project name
            elif not current_project.name:
                current_project.name = line

        if current_project.name:
            projects.append(current_project)

        return projects

    def _parse_certifications(self, cert_lines: List[str]) -> List[str]:
        """Parse certifications section."""
        certifications = []

        for line in cert_lines:
            line = line.strip()
            if line and len(line) < 100:
                certifications.append(line)

        return certifications

    def _parse_summary(self, summary_lines: List[str]) -> Optional[str]:
        """Parse summary/objective section."""
        if summary_lines:
            return ' '.join(summary_lines)
        return None

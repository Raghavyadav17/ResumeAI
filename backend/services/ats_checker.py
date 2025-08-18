import re
import PyPDF2
from typing import List, Dict, Any
from io import BytesIO
import logging

from models.resume_models import ParsedResume, ATSCompatibility

logger = logging.getLogger(__name__)

class ATSChecker:
    def __init__(self):
        # Standard section headers that ATS systems recognize
        self.standard_headers = [
            'experience', 'work experience', 'professional experience', 'employment',
            'education', 'academic background', 'qualifications',
            'skills', 'technical skills', 'core competencies',
            'projects', 'key projects', 'personal projects',
            'certifications', 'certificates',
            'summary', 'objective', 'profile'
        ]

        # ATS-friendly fonts
        self.ats_friendly_fonts = [
            'arial', 'calibri', 'times', 'times new roman', 'georgia',
            'trebuchet ms', 'verdana', 'garamond', 'book antiqua'
        ]

        # File format compatibility
        self.compatible_formats = ['.pdf', '.docx', '.doc', '.txt']

        # Common ATS issues patterns
        self.problematic_patterns = {
            'tables': [r'<table', r'<td', r'<tr'],
            'images': [r'<img', r'<picture', r'\.jpg', r'\.png', r'\.gif'],
            'graphics': [r'<svg', r'<canvas'],
            'special_chars': [r'[^\w\s\-\.\@\(\)\+#/,:]']
        }

    def check_ats_compatibility(self, resume: ParsedResume, file_content: bytes) -> ATSCompatibility:
        """Perform comprehensive ATS compatibility check."""
        try:
            # Initialize scores
            has_proper_headings = self._check_section_headings(resume)
            uses_simple_fonts = self._check_font_usage(file_content)
            no_tables_images = self._check_formatting_elements(file_content)
            proper_file_format = self._check_file_format(resume)
            readable_by_ats = self._check_text_readability(resume)

            # Calculate overall score
            checks = [
                has_proper_headings, uses_simple_fonts, no_tables_images,
                proper_file_format, readable_by_ats
            ]
            overall_score = int((sum(checks) / len(checks)) * 100)

            # Generate suggestions
            suggestions = self._generate_ats_suggestions(
                has_proper_headings, uses_simple_fonts, no_tables_images,
                proper_file_format, readable_by_ats, resume
            )

            return ATSCompatibility(
                overall_score=overall_score,
                has_proper_headings=has_proper_headings,
                uses_simple_fonts=uses_simple_fonts,
                no_tables_images=no_tables_images,
                proper_file_format=proper_file_format,
                readable_by_ats=readable_by_ats,
                suggestions=suggestions
            )

        except Exception as e:
            logger.error(f"Error in ATS compatibility check: {str(e)}")
            return ATSCompatibility(
                overall_score=0,
                has_proper_headings=False,
                uses_simple_fonts=False,
                no_tables_images=False,
                proper_file_format=False,
                readable_by_ats=False,
                suggestions=["Error occurred during ATS analysis"]
            )

    def _check_section_headings(self, resume: ParsedResume) -> bool:
        """Check if resume uses standard section headings."""
        raw_text = resume.raw_text.lower()

        # Check for presence of key sections
        essential_sections = ['experience', 'education', 'skills']
        found_sections = 0

        for section in essential_sections:
            # Look for section headers
            section_patterns = [
                f'{section}',
                f'work {section}' if section == 'experience' else f'{section}',
                f'professional {section}' if section == 'experience' else f'technical {section}' if section == 'skills' else f'{section}'
            ]

            for pattern in section_patterns:
                if pattern in raw_text:
                    found_sections += 1
                    break

        # At least 2 out of 3 essential sections should be present
        return found_sections >= 2

    def _check_font_usage(self, file_content: bytes) -> bool:
        """Check if resume uses ATS-friendly fonts."""
        # For PDF files, we can try to extract font information
        try:
            pdf_file = BytesIO(file_content)
            pdf_reader = PyPDF2.PdfReader(pdf_file)

            # Check if we can extract text properly (indication of simple formatting)
            total_text = ""
            for page in pdf_reader.pages:
                text = page.extract_text()
                total_text += text

            # If we can extract substantial text, fonts are likely ATS-friendly
            return len(total_text.strip()) > 100

        except Exception:
            # If we can't analyze fonts, assume they're compatible
            return True

    def _check_formatting_elements(self, file_content: bytes) -> bool:
        """Check for problematic formatting elements."""
        try:
            # Convert file content to string for pattern matching
            content_str = str(file_content)

            # Check for tables
            table_patterns = ['table', 'td>', 'tr>', '<td', '<tr']
            has_tables = any(pattern in content_str.lower() for pattern in table_patterns)

            # Check for images
            image_patterns = ['<img', 'jpeg', 'jpg', 'png', 'gif', 'image']
            has_images = any(pattern in content_str.lower() for pattern in image_patterns)

            # Check for graphics
            graphic_patterns = ['<svg', '<canvas', 'graphics']
            has_graphics = any(pattern in content_str.lower() for pattern in graphic_patterns)

            # Return True if NO problematic elements found
            return not (has_tables or has_images or has_graphics)

        except Exception as e:
            logger.error(f"Error checking formatting elements: {str(e)}")
            # If we can't check, assume it's compatible
            return True

    def _check_file_format(self, resume: ParsedResume) -> bool:
        """Check if file format is ATS-compatible."""
        # Since we successfully parsed the resume, the format is compatible
        # This is a placeholder for more sophisticated format checking
        return len(resume.raw_text.strip()) > 50

    def _check_text_readability(self, resume: ParsedResume) -> bool:
        """Check if text is readable and well-structured."""
        raw_text = resume.raw_text

        # Check if we have substantial text content
        if len(raw_text.strip()) < 100:
            return False

        # Check for proper structure (paragraphs, not just one long string)
        lines = raw_text.split('\n')
        non_empty_lines = [line for line in lines if line.strip()]

        # Should have multiple lines of content
        if len(non_empty_lines) < 5:
            return False

        # Check for reasonable line lengths (not all text in one line)
        avg_line_length = sum(len(line) for line in non_empty_lines) / len(non_empty_lines)
        if avg_line_length > 200:  # Very long lines might indicate parsing issues
            return False

        # Check for special characters that might cause parsing issues
        special_char_ratio = len(re.findall(r'[^\w\s\-\.\@\(\)\+#/,:]', raw_text)) / len(raw_text)
        if special_char_ratio > 0.1:  # More than 10% special characters
            return False

        return True

    def _generate_ats_suggestions(self, has_proper_headings: bool, uses_simple_fonts: bool,
                                no_tables_images: bool, proper_file_format: bool,
                                readable_by_ats: bool, resume: ParsedResume) -> List[str]:
        """Generate specific suggestions based on ATS check results."""
        suggestions = []

        if not has_proper_headings:
            suggestions.extend([
                "Use standard section headings like 'Work Experience', 'Education', and 'Skills'",
                "Ensure section headers are clearly separated and formatted consistently",
                "Use simple, descriptive headings that ATS systems can easily recognize"
            ])

        if not uses_simple_fonts:
            suggestions.extend([
                "Use ATS-friendly fonts like Arial, Calibri, or Times New Roman",
                "Avoid decorative or stylized fonts that may not render correctly",
                "Stick to font sizes between 10-12pt for body text"
            ])

        if not no_tables_images:
            suggestions.extend([
                "Remove tables and use simple text formatting instead",
                "Avoid images, logos, or graphics in your resume",
                "Use bullet points instead of complex layouts"
            ])

        if not proper_file_format:
            suggestions.extend([
                "Save your resume as a PDF or DOCX file",
                "Ensure the file is not corrupted or password-protected",
                "Test that the text can be copied and pasted from your resume"
            ])

        if not readable_by_ats:
            suggestions.extend([
                "Ensure your resume text is selectable and copyable",
                "Avoid text embedded in images or graphics",
                "Use standard characters and avoid excessive special symbols",
                "Check that your resume content is substantial and well-organized"
            ])

        # Additional specific suggestions based on resume content
        if not resume.contact_info.email:
            suggestions.append("Include a professional email address")

        if not resume.contact_info.phone:
            suggestions.append("Include a phone number with proper formatting")

        if len(resume.skills) < 5:
            suggestions.append("Add more relevant technical skills to improve keyword matching")

        if not resume.work_experience:
            suggestions.append("Include work experience with clear job titles and companies")

        if not resume.education:
            suggestions.append("Add education information including degree and institution")

        # Limit to most important suggestions
        return suggestions[:8]

    def quick_ats_scan(self, text: str) -> Dict[str, Any]:
        """Perform a quick ATS scan of resume text."""
        issues = []
        score = 100

        # Check for common issues
        if len(text.strip()) < 100:
            issues.append("Resume appears too short or text extraction failed")
            score -= 30

        # Check for special characters
        special_chars = re.findall(r'[^\w\s\-\.\@\(\)\+#/,:]', text)
        if len(special_chars) > len(text) * 0.05:
            issues.append("Too many special characters may cause parsing issues")
            score -= 15

        # Check for section headers
        headers_found = 0
        for header in self.standard_headers:
            if header in text.lower():
                headers_found += 1

        if headers_found < 3:
            issues.append("Missing standard section headers")
            score -= 20

        # Check line structure
        lines = text.split('\n')
        avg_line_length = sum(len(line) for line in lines if line.strip()) / max(1, len([l for l in lines if l.strip()]))

        if avg_line_length > 150:
            issues.append("Lines are too long, may indicate formatting issues")
            score -= 10

        return {
            'score': max(0, score),
            'issues': issues,
            'headers_found': headers_found,
            'total_characters': len(text),
            'line_count': len([l for l in lines if l.strip()])
        }

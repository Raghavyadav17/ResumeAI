# 🚀 FAANG Resume Analyzer

An AI-powered resume analysis tool designed to help job seekers optimize their resumes for FAANG (Facebook, Apple, Amazon, Netflix, Google) and other top tech companies. Get comprehensive feedback on ATS compatibility, keyword optimization, and content quality.

## ✨ Features

### Core MVP Features
- **📄 Resume Parsing**: Upload PDF/DOCX files with intelligent text extraction
- **🎯 Keyword & Skill Matching**: Compare your resume against job descriptions
- **✅ ATS Compatibility Check**: Ensure your resume passes Applicant Tracking Systems
- **📊 Section-wise Feedback**: Detailed analysis of experience, education, and skills
- **🏆 Comprehensive Scoring**: Overall score with breakdown by category

### Advanced Features
- **🤖 AI-Powered Analysis**: Uses advanced NLP and machine learning
- **📈 FAANG-Specific Optimization**: Tailored for top tech company requirements
- **💡 Actionable Recommendations**: Specific, prioritized improvement suggestions
- **⚡ Real-time Analysis**: Get results in seconds
- **🎨 Modern UI**: Beautiful, responsive interface with smooth animations

## 🛠️ Tech Stack

### Frontend
- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **Framer Motion** - Smooth animations
- **Lucide React** - Modern icons

### Backend
- **FastAPI** - High-performance Python API
- **Pydantic** - Data validation and serialization
- **spaCy** - Advanced NLP processing
- **scikit-learn** - Machine learning algorithms
- **PyPDF2 & python-docx** - Document parsing

### AI/ML Components
- **TF-IDF Vectorization** - Keyword importance analysis
- **Fuzzy Matching** - Intelligent skill detection
- **Cosine Similarity** - Content relevance scoring
- **Custom Scoring Algorithms** - FAANG-optimized evaluation

## 🚀 Quick Start

### Prerequisites
- **Node.js** 18+ and npm
- **Python** 3.8+ and pip
- **Git**

### Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd resume-analyzer
```

2. **Install Frontend Dependencies**
```bash
npm install
```

3. **Set Up Python Backend**
```bash
cd backend
python -m venv venv

# On Windows
venv\\Scripts\\activate

# On macOS/Linux
source venv/bin/activate

pip install -r requirements.txt
```

4. **Install spaCy Language Model**
```bash
python -m spacy download en_core_web_sm
```

### Running the Application

1. **Start the Backend (Terminal 1)**
```bash
cd backend
# Activate virtual environment first
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

2. **Start the Frontend (Terminal 2)**
```bash
npm run dev
```

3. **Open Your Browser**
Navigate to `http://localhost:3000`

The backend API will be available at `http://localhost:8000`

## 📖 Usage Guide

### 1. Upload Your Resume
- Drag and drop or click to select your resume file
- Supports PDF, DOC, and DOCX formats (up to 10MB)
- Files are processed locally and securely

### 2. Add Job Description (Optional)
- Paste the target job description for keyword matching
- Enables tailored feedback and relevance scoring
- Improves recommendation accuracy

### 3. Get Comprehensive Analysis
- **ATS Compatibility**: Format and parsing checks
- **Keyword Analysis**: Match against job requirements
- **Content Quality**: Writing and impact assessment
- **Overall Score**: FAANG-readiness rating

### 4. Review Detailed Feedback
- Section-by-section breakdown
- Prioritized improvement recommendations
- Specific, actionable suggestions

## 🎯 Scoring System

### Overall Score Breakdown
- **ATS Compatibility (25%)**: Format, headings, parsing
- **Keyword Relevance (35%)**: Job description matching
- **Content Quality (25%)**: Writing quality and impact
- **Structure Completeness (15%)**: Organization and sections

### Score Interpretation
- **90-100**: Excellent - FAANG ready
- **75-89**: Good - Minor optimizations needed
- **60-74**: Fair - Significant improvements required
- **Below 60**: Needs major restructuring

## 🔧 API Documentation

### Main Endpoints

#### `POST /analyze-resume`
Comprehensive resume analysis
- **Input**: Multipart form with resume file and optional job description
- **Output**: Complete analysis with scores, feedback, and recommendations

#### `POST /quick-ats-check`
Fast ATS compatibility check
- **Input**: Resume file only
- **Output**: ATS compatibility results

#### `POST /extract-job-keywords`
Extract keywords from job description
- **Input**: Job description text
- **Output**: Prioritized keyword list

### Error Handling
- Comprehensive error messages
- File format validation
- Size limit enforcement
- Graceful fallbacks

## 🧪 Testing

### Run Frontend Tests
```bash
npm test
```

### Run Backend Tests
```bash
cd backend
pytest
```

### Manual Testing
1. Test with various resume formats (PDF, DOCX)
2. Try different job descriptions
3. Test with incomplete resumes
4. Verify error handling

## 🚀 Deployment

### Frontend (Vercel - Recommended)
```bash
npm run build
# Deploy to Vercel, Netlify, or your preferred platform
```

### Backend (Railway/Heroku/AWS)
```bash
# Create Dockerfile or use the provided configuration
# Set environment variables
# Deploy to your preferred cloud platform
```

### Environment Variables
Create a `.env` file in the backend directory:
```env
ALLOWED_ORIGINS=http://localhost:3000,https://your-frontend-domain.com
MAX_FILE_SIZE=10485760
DEBUG=False
```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines
- Follow TypeScript best practices
- Write comprehensive tests
- Use conventional commit messages
- Update documentation for new features

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **spaCy** for advanced NLP capabilities
- **FastAPI** for the excellent Python framework
- **Next.js** for the powerful React framework
- **Tailwind CSS** for the utility-first styling
- **Framer Motion** for smooth animations

## 📞 Support

If you encounter any issues or have questions:

1. Check the [FAQ](#faq) section
2. Search existing [Issues](../../issues)
3. Create a new issue with detailed information
4. Join our community discussions

## 🔮 Roadmap

- [ ] **Multi-language Support**: Support for resumes in different languages
- [ ] **Industry-Specific Analysis**: Tailored feedback for different sectors
- [ ] **Resume Templates**: Generate optimized resume templates
- [ ] **Batch Processing**: Analyze multiple resumes simultaneously
- [ ] **Integration APIs**: Connect with job boards and ATS systems
- [ ] **Mobile App**: Native mobile applications
- [ ] **Advanced AI Models**: Integration with GPT-4 and other LLMs

---

## FAQ

### Q: Is my resume data secure?
A: Yes, all resume processing happens locally on your machine. No resume content is stored or transmitted to external services.

### Q: What file formats are supported?
A: We support PDF, DOC, and DOCX files up to 10MB in size.

### Q: How accurate is the FAANG readiness score?
A: Our scoring algorithm is based on analysis of successful FAANG resumes and ATS requirements. While highly accurate, it should be used as a guide alongside other preparation strategies.

### Q: Can I use this for non-tech roles?
A: While optimized for tech roles, the core analysis principles apply to most professional positions. Keyword matching works best when you provide a specific job description.

### Q: How often should I re-analyze my resume?
A: Re-analyze after making significant changes or when applying to different types of roles to ensure optimal keyword matching.



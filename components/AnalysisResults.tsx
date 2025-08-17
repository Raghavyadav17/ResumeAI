'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import {
  FileText, CheckCircle, AlertTriangle, Target, BarChart3,
  Download, RefreshCw, ChevronDown, ChevronUp, User,
  GraduationCap, Briefcase, Wrench, Award, ExternalLink,
  TrendingUp, TrendingDown, Minus
} from 'lucide-react'

interface AnalysisResultsProps {
  data: any
  onReset: () => void
}

export default function AnalysisResults({ data, onReset }: AnalysisResultsProps) {
  const [activeTab, setActiveTab] = useState('overview')
  const [expandedSections, setExpandedSections] = useState<string[]>(['overview'])

  const toggleSection = (section: string) => {
    setExpandedSections(prev =>
      prev.includes(section)
        ? prev.filter(s => s !== section)
        : [...prev, section]
    )
  }

  const getScoreColor = (score: number) => {
    if (score >= 85) return 'text-green-600 bg-green-100'
    if (score >= 70) return 'text-blue-600 bg-blue-100'
    if (score >= 55) return 'text-yellow-600 bg-yellow-100'
    return 'text-red-600 bg-red-100'
  }

  const getScoreIcon = (score: number) => {
    if (score >= 85) return <TrendingUp className="w-4 h-4" />
    if (score >= 55) return <Minus className="w-4 h-4" />
    return <TrendingDown className="w-4 h-4" />
  }

  const ScoreCard = ({ title, score, description, icon: Icon }: any) => (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg"
    >
      <div className="flex items-center justify-between mb-3">
        <div className="flex items-center gap-3">
          <div className={`p-2 rounded-lg ${getScoreColor(score)}`}>
            <Icon className="w-5 h-5" />
          </div>
          <h3 className="font-semibold text-gray-900">{title}</h3>
        </div>
        <div className={`flex items-center gap-1 px-3 py-1 rounded-full ${getScoreColor(score)}`}>
          {getScoreIcon(score)}
          <span className="font-bold">{score}</span>
        </div>
      </div>
      <p className="text-sm text-gray-600">{description}</p>

      {/* Progress bar */}
      <div className="mt-4">
        <div className="w-full bg-gray-200 rounded-full h-2">
          <motion.div
            initial={{ width: 0 }}
            animate={{ width: `${score}%` }}
            transition={{ duration: 1, delay: 0.5 }}
            className={`h-2 rounded-full ${
              score >= 85 ? 'bg-green-500' :
              score >= 70 ? 'bg-blue-500' :
              score >= 55 ? 'bg-yellow-500' : 'bg-red-500'
            }`}
          />
        </div>
      </div>
    </motion.div>
  )

  return (
    <div className="max-w-7xl mx-auto">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-white/80 backdrop-blur-sm rounded-3xl shadow-2xl p-8 mb-8"
      >
        <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
          <div>
            <h1 className="text-3xl font-bold text-gray-900 mb-2">
              Resume Analysis Complete
            </h1>
            <p className="text-gray-600">
              {data.parsed_resume?.name ? `Analysis for ${data.parsed_resume.name}` : 'Your resume has been analyzed'}
            </p>
          </div>

          <div className="flex gap-3">
            <button
              onClick={onReset}
              className="flex items-center gap-2 px-4 py-2 bg-gray-100 text-gray-700 rounded-lg hover:bg-gray-200 transition-colors"
            >
              <RefreshCw className="w-4 h-4" />
              Analyze New Resume
            </button>
            <button className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors">
              <Download className="w-4 h-4" />
              Download Report
            </button>
          </div>
        </div>

        {/* Overall Score */}
        <div className="mt-8 text-center">
          <div className="inline-flex items-center gap-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white rounded-2xl p-6">
            <div className="text-left">
              <p className="text-blue-100 text-sm">Overall Score</p>
              <p className="text-4xl font-bold">{data.scores?.overall_score || 0}</p>
            </div>
            <div className="text-left">
              <p className="text-blue-100 text-sm">FAANG Readiness</p>
              <p className="text-lg font-semibold">
                {(data.scores?.overall_score || 0) >= 85 ? 'Excellent' :
                 (data.scores?.overall_score || 0) >= 70 ? 'Good' :
                 (data.scores?.overall_score || 0) >= 55 ? 'Fair' : 'Needs Improvement'}
              </p>
            </div>
          </div>
        </div>
      </motion.div>

      {/* Tab Navigation */}
      <div className="bg-white/80 backdrop-blur-sm rounded-2xl shadow-lg mb-8">
        <div className="flex flex-wrap border-b border-gray-200">
          {[
            { id: 'overview', label: 'Overview', icon: BarChart3 },
            { id: 'ats', label: 'ATS Check', icon: CheckCircle },
            { id: 'keywords', label: 'Keywords', icon: Target },
            { id: 'feedback', label: 'Feedback', icon: FileText },
            { id: 'recommendations', label: 'Recommendations', icon: Award }
          ].map(tab => (
            <button
              key={tab.id}
              onClick={() => setActiveTab(tab.id)}
              className={`flex items-center gap-2 px-6 py-4 font-medium transition-colors ${
                activeTab === tab.id
                  ? 'text-blue-600 border-b-2 border-blue-600 bg-blue-50'
                  : 'text-gray-500 hover:text-gray-700'
              }`}
            >
              <tab.icon className="w-4 h-4" />
              {tab.label}
            </button>
          ))}
        </div>
      </div>

      {/* Tab Content */}
      <div className="space-y-8">
        {/* Overview Tab */}
        {activeTab === 'overview' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            {/* Score Cards */}
            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-6">
              <ScoreCard
                title="ATS Compatibility"
                score={data.ats_compatibility?.overall_score || 0}
                description="Resume parsing and format compatibility"
                icon={CheckCircle}
              />
              <ScoreCard
                title="Keyword Relevance"
                score={data.keyword_analysis?.overall_match_score || 60}
                description="Alignment with job requirements"
                icon={Target}
              />
              <ScoreCard
                title="Content Quality"
                score={data.scores?.clarity_score || 0}
                description="Writing quality and impact"
                icon={FileText}
              />
              <ScoreCard
                title="Structure"
                score={data.feedback?.overall_structure?.score || 0}
                description="Organization and completeness"
                icon={BarChart3}
              />
            </div>

            {/* Quick Insights */}
            <div className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg">
              <h2 className="text-xl font-bold text-gray-900 mb-4">Quick Insights</h2>
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <h3 className="font-semibold text-green-800 mb-2">Strengths</h3>
                  <ul className="space-y-1">
                    {data.ats_compatibility?.overall_score >= 80 && (
                      <li className="flex items-center gap-2 text-sm text-green-700">
                        <CheckCircle className="w-4 h-4" />
                        Strong ATS compatibility
                      </li>
                    )}
                    {data.feedback?.experience?.score >= 75 && (
                      <li className="flex items-center gap-2 text-sm text-green-700">
                        <CheckCircle className="w-4 h-4" />
                        Well-written experience section
                      </li>
                    )}
                    {data.feedback?.skills?.score >= 75 && (
                      <li className="flex items-center gap-2 text-sm text-green-700">
                        <CheckCircle className="w-4 h-4" />
                        Relevant skills listed
                      </li>
                    )}
                  </ul>
                </div>
                <div>
                  <h3 className="font-semibold text-orange-800 mb-2">Areas for Improvement</h3>
                  <ul className="space-y-1">
                    {data.ats_compatibility?.overall_score < 70 && (
                      <li className="flex items-center gap-2 text-sm text-orange-700">
                        <AlertTriangle className="w-4 h-4" />
                        Improve ATS compatibility
                      </li>
                    )}
                    {(data.keyword_analysis?.overall_match_score || 0) < 60 && (
                      <li className="flex items-center gap-2 text-sm text-orange-700">
                        <AlertTriangle className="w-4 h-4" />
                        Add more relevant keywords
                      </li>
                    )}
                    {data.feedback?.experience?.score < 70 && (
                      <li className="flex items-center gap-2 text-sm text-orange-700">
                        <AlertTriangle className="w-4 h-4" />
                        Enhance experience descriptions
                      </li>
                    )}
                  </ul>
                </div>
              </div>
            </div>
          </motion.div>
        )}

        {/* ATS Check Tab */}
        {activeTab === 'ats' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg"
          >
            <h2 className="text-xl font-bold text-gray-900 mb-6">ATS Compatibility Check</h2>

            <div className="grid md:grid-cols-2 gap-6 mb-6">
              <div className="space-y-4">
                {[
                  { label: 'Proper Section Headings', value: data.ats_compatibility?.has_proper_headings },
                  { label: 'Simple Font Usage', value: data.ats_compatibility?.uses_simple_fonts },
                  { label: 'No Tables/Images', value: data.ats_compatibility?.no_tables_images },
                  { label: 'Readable Format', value: data.ats_compatibility?.readable_by_ats }
                ].map((check, index) => (
                  <div key={index} className="flex items-center gap-3">
                    {check.value ? (
                      <CheckCircle className="w-5 h-5 text-green-500" />
                    ) : (
                      <AlertTriangle className="w-5 h-5 text-red-500" />
                    )}
                    <span className={check.value ? 'text-green-800' : 'text-red-800'}>
                      {check.label}
                    </span>
                  </div>
                ))}
              </div>

              <div className="bg-blue-50 rounded-lg p-4">
                <h3 className="font-semibold text-blue-800 mb-2">ATS Score</h3>
                <div className="text-3xl font-bold text-blue-600 mb-2">
                  {data.ats_compatibility?.overall_score || 0}%
                </div>
                <p className="text-sm text-blue-600">
                  {(data.ats_compatibility?.overall_score || 0) >= 80
                    ? 'Excellent ATS compatibility'
                    : 'Needs improvement for ATS systems'}
                </p>
              </div>
            </div>

            {/* ATS Suggestions */}
            {data.ats_compatibility?.suggestions?.length > 0 && (
              <div>
                <h3 className="font-semibold text-gray-900 mb-3">Improvement Suggestions</h3>
                <ul className="space-y-2">
                  {data.ats_compatibility.suggestions.map((suggestion: string, index: number) => (
                    <li key={index} className="flex items-start gap-2 text-sm text-gray-700">
                      <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0" />
                      {suggestion}
                    </li>
                  ))}
                </ul>
              </div>
            )}
          </motion.div>
        )}

        {/* Keywords Tab */}
        {activeTab === 'keywords' && data.keyword_analysis && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            <div className="grid md:grid-cols-2 gap-6">
              {/* Matching Keywords */}
              <div className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg">
                <h3 className="font-semibold text-green-800 mb-4 flex items-center gap-2">
                  <CheckCircle className="w-5 h-5" />
                  Matching Keywords ({data.keyword_analysis.matching_keywords?.length || 0})
                </h3>
                <div className="flex flex-wrap gap-2">
                  {data.keyword_analysis.matching_keywords?.map((keyword: string, index: number) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-green-100 text-green-800 rounded-full text-sm"
                    >
                      {keyword}
                    </span>
                  ))}
                </div>
              </div>

              {/* Missing Keywords */}
              <div className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg">
                <h3 className="font-semibold text-red-800 mb-4 flex items-center gap-2">
                  <AlertTriangle className="w-5 h-5" />
                  Missing Keywords ({data.keyword_analysis.missing_keywords?.length || 0})
                </h3>
                <div className="flex flex-wrap gap-2">
                  {data.keyword_analysis.missing_keywords?.slice(0, 10).map((keyword: string, index: number) => (
                    <span
                      key={index}
                      className="px-3 py-1 bg-red-100 text-red-800 rounded-full text-sm"
                    >
                      {keyword}
                    </span>
                  ))}
                </div>
              </div>
            </div>

            {/* Match Score */}
            <div className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg">
              <h3 className="font-semibold text-gray-900 mb-4">Keyword Match Analysis</h3>
              <div className="grid md:grid-cols-2 gap-6">
                <div>
                  <p className="text-sm text-gray-600 mb-2">Overall Match Score</p>
                  <div className="text-2xl font-bold text-blue-600">
                    {data.keyword_analysis.overall_match_score}%
                  </div>
                </div>
                <div>
                  <p className="text-sm text-gray-600 mb-2">Technical Skills Match</p>
                  <div className="text-2xl font-bold text-purple-600">
                    {data.keyword_analysis.skill_match_score}%
                  </div>
                </div>
              </div>
            </div>
          </motion.div>
        )}

        {/* Feedback Tab */}
        {activeTab === 'feedback' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="space-y-6"
          >
            {/* Experience Feedback */}
            <div className="bg-white/80 backdrop-blur-sm rounded-xl shadow-lg">
              <button
                onClick={() => toggleSection('experience')}
                className="w-full p-6 text-left flex items-center justify-between"
              >
                <div className="flex items-center gap-3">
                  <Briefcase className="w-5 h-5 text-blue-600" />
                  <h3 className="font-semibold text-gray-900">Work Experience</h3>
                  <span className={`px-2 py-1 rounded text-sm ${getScoreColor(data.feedback?.experience?.score || 0)}`}>
                    {data.feedback?.experience?.score || 0}
                  </span>
                </div>
                {expandedSections.includes('experience') ?
                  <ChevronUp className="w-5 h-5" /> :
                  <ChevronDown className="w-5 h-5" />
                }
              </button>

              {expandedSections.includes('experience') && (
                <div className="px-6 pb-6 border-t border-gray-200">
                  <p className="text-gray-700 mb-4">{data.feedback?.experience?.feedback}</p>
                  {data.feedback?.experience?.suggestions?.length > 0 && (
                    <div>
                      <h4 className="font-medium text-gray-900 mb-2">Suggestions:</h4>
                      <ul className="space-y-1">
                        {data.feedback.experience.suggestions.map((suggestion: string, index: number) => (
                          <li key={index} className="flex items-start gap-2 text-sm text-gray-600">
                            <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0" />
                            {suggestion}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              )}
            </div>

            {/* Similar sections for Education, Skills, etc. */}
            {[
              { key: 'education', title: 'Education', icon: GraduationCap },
              { key: 'skills', title: 'Skills', icon: Wrench },
              { key: 'overall_structure', title: 'Overall Structure', icon: FileText }
            ].map(section => (
              <div key={section.key} className="bg-white/80 backdrop-blur-sm rounded-xl shadow-lg">
                <button
                  onClick={() => toggleSection(section.key)}
                  className="w-full p-6 text-left flex items-center justify-between"
                >
                  <div className="flex items-center gap-3">
                    <section.icon className="w-5 h-5 text-blue-600" />
                    <h3 className="font-semibold text-gray-900">{section.title}</h3>
                    <span className={`px-2 py-1 rounded text-sm ${getScoreColor(data.feedback?.[section.key]?.score || 0)}`}>
                      {data.feedback?.[section.key]?.score || 0}
                    </span>
                  </div>
                  {expandedSections.includes(section.key) ?
                    <ChevronUp className="w-5 h-5" /> :
                    <ChevronDown className="w-5 h-5" />
                  }
                </button>

                {expandedSections.includes(section.key) && (
                  <div className="px-6 pb-6 border-t border-gray-200">
                    <p className="text-gray-700 mb-4">{data.feedback?.[section.key]?.feedback}</p>
                    {data.feedback?.[section.key]?.suggestions?.length > 0 && (
                      <div>
                        <h4 className="font-medium text-gray-900 mb-2">Suggestions:</h4>
                        <ul className="space-y-1">
                          {data.feedback[section.key].suggestions.map((suggestion: string, index: number) => (
                            <li key={index} className="flex items-start gap-2 text-sm text-gray-600">
                              <div className="w-2 h-2 bg-blue-600 rounded-full mt-2 flex-shrink-0" />
                              {suggestion}
                            </li>
                          ))}
                        </ul>
                      </div>
                    )}
                  </div>
                )}
              </div>
            ))}
          </motion.div>
        )}

        {/* Recommendations Tab */}
        {activeTab === 'recommendations' && (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white/80 backdrop-blur-sm rounded-xl p-6 shadow-lg"
          >
            <h2 className="text-xl font-bold text-gray-900 mb-6">Top Recommendations</h2>

            <div className="space-y-4">
              {data.recommendations?.map((recommendation: string, index: number) => (
                <div key={index} className="flex items-start gap-3 p-4 bg-blue-50 rounded-lg">
                  <div className="w-6 h-6 bg-blue-600 rounded-full flex items-center justify-center text-white text-sm font-bold flex-shrink-0">
                    {index + 1}
                  </div>
                  <p className="text-gray-700">{recommendation}</p>
                </div>
              ))}
            </div>

            {/* Call to Action */}
            <div className="mt-8 p-6 bg-gradient-to-r from-blue-600 to-purple-600 rounded-xl text-white">
              <h3 className="text-lg font-semibold mb-2">Ready to optimize your resume?</h3>
              <p className="text-blue-100 mb-4">
                Apply these recommendations and re-analyze your resume to track improvements.
              </p>
              <button
                onClick={onReset}
                className="bg-white text-blue-600 px-6 py-2 rounded-lg font-semibold hover:bg-blue-50 transition-colors"
              >
                Analyze Updated Resume
              </button>
            </div>
          </motion.div>
        )}
      </div>
    </div>
  )
}

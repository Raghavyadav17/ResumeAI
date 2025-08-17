'use client'

import { motion } from 'framer-motion'
import {
  Upload, FileText, Brain, CheckCircle, Target, BarChart3,
  ArrowRight, Clock, Zap, Award, TrendingUp
} from 'lucide-react'

export default function HowItWorksSection() {
  const steps = [
    {
      step: 1,
      icon: Upload,
      title: 'Upload Your Resume',
      description: 'Simply drag and drop your resume (PDF or DOCX) or click to browse. Our system supports all major formats.',
      details: [
        'PDF, DOC, and DOCX formats supported',
        'Files up to 10MB',
        'Secure, local processing',
        'No data stored on servers'
      ],
      color: 'from-blue-600 to-blue-700',
      bgColor: 'bg-blue-100 dark:bg-blue-900/30'
    },
    {
      step: 2,
      icon: FileText,
      title: 'Add Job Description (Optional)',
      description: 'Paste the job description for targeted analysis. This helps us provide keyword matching and relevance scoring.',
      details: [
        'Paste any job posting',
        'Keyword extraction',
        'Skill gap analysis',
        'Tailored recommendations'
      ],
      color: 'from-purple-600 to-purple-700',
      bgColor: 'bg-purple-100 dark:bg-purple-900/30'
    },
    {
      step: 3,
      icon: Brain,
      title: 'AI Analysis',
      description: 'Our advanced AI analyzes your resume across multiple dimensions using NLP and machine learning.',
      details: [
        'ATS compatibility check',
        'Content quality analysis',
        'Keyword relevance scoring',
        'Structure optimization'
      ],
      color: 'from-green-600 to-green-700',
      bgColor: 'bg-green-100 dark:bg-green-900/30'
    },
    {
      step: 4,
      icon: BarChart3,
      title: 'Get Detailed Results',
      description: 'Receive comprehensive feedback with scores, recommendations, and actionable insights.',
      details: [
        'Overall FAANG readiness score',
        'Section-by-section feedback',
        'Missing keywords identified',
        'Prioritized improvements'
      ],
      color: 'from-orange-600 to-orange-700',
      bgColor: 'bg-orange-100 dark:bg-orange-900/30'
    }
  ]

  const analysisComponents = [
    {
      icon: CheckCircle,
      title: 'ATS Compatibility',
      description: 'Checks formatting, headers, and structure to ensure your resume passes Applicant Tracking Systems.',
      score: '25%',
      items: ['Header recognition', 'Font compatibility', 'Section structure', 'Parse success rate']
    },
    {
      icon: Target,
      title: 'Keyword Relevance',
      description: 'Analyzes how well your resume matches job requirements and identifies missing keywords.',
      score: '35%',
      items: ['Technical skills match', 'Industry keywords', 'Job description alignment', 'Skill gap analysis']
    },
    {
      icon: FileText,
      title: 'Content Quality',
      description: 'Evaluates the quality of your experience descriptions, action verbs, and quantified achievements.',
      score: '25%',
      items: ['Action verb usage', 'Quantified results', 'Impact statements', 'Clarity & readability']
    },
    {
      icon: Award,
      title: 'Structure & Completeness',
      description: 'Assesses overall organization, completeness, and professional presentation.',
      score: '15%',
      items: ['Contact information', 'Essential sections', 'Professional summary', 'Logical flow']
    }
  ]

  const timelineFeatures = [
    {
      icon: Clock,
      title: 'Instant Upload',
      time: '0s',
      description: 'Drag and drop your resume'
    },
    {
      icon: Brain,
      title: 'AI Processing',
      time: '10-30s',
      description: 'Advanced analysis in progress'
    },
    {
      icon: TrendingUp,
      title: 'Results Ready',
      time: '<30s',
      description: 'Comprehensive feedback delivered'
    }
  ]

  return (
    <section id="how-it-works" className="py-20 bg-white dark:bg-gray-900">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <h2 className="text-4xl font-bold text-gray-900 dark:text-gray-100 mb-4">
            How It Works
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
            Get professional resume analysis in four simple steps. Our AI-powered system
            provides insights that help you stand out to FAANG recruiters.
          </p>
        </motion.div>

        {/* Process Timeline */}
        <div className="mb-20">
          <div className="relative">
            {/* Timeline Line */}
            <div className="hidden lg:block absolute top-24 left-0 right-0 h-0.5 bg-gradient-to-r from-blue-600 via-purple-600 via-green-600 to-orange-600"></div>

            <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8">
              {steps.map((step, index) => (
                <motion.div
                  key={step.step}
                  initial={{ opacity: 0, y: 20 }}
                  whileInView={{ opacity: 1, y: 0 }}
                  transition={{ delay: index * 0.2 }}
                  viewport={{ once: true }}
                  className="relative"
                >
                  {/* Step Number Circle */}
                  <div className="relative z-10 mb-6">
                    <div className={`w-16 h-16 bg-gradient-to-r ${step.color} rounded-full flex items-center justify-center mx-auto shadow-lg`}>
                      <step.icon className="w-8 h-8 text-white" />
                    </div>
                    <div className="absolute -top-2 -right-2 w-8 h-8 bg-white dark:bg-gray-900 rounded-full border-4 border-current text-center">
                      <span className={`text-sm font-bold bg-gradient-to-r ${step.color} bg-clip-text text-transparent`}>
                        {step.step}
                      </span>
                    </div>
                  </div>

                  {/* Arrow (hidden on mobile) */}
                  {index < steps.length - 1 && (
                    <div className="hidden lg:block absolute top-24 -right-4 z-20">
                      <ArrowRight className="w-8 h-8 text-gray-400 dark:text-gray-600" />
                    </div>
                  )}

                  {/* Content Card */}
                  <div className="bg-gray-50 dark:bg-gray-800 rounded-xl p-6 h-full">
                    <h3 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-3">
                      {step.title}
                    </h3>
                    <p className="text-gray-600 dark:text-gray-300 mb-4">
                      {step.description}
                    </p>

                    {/* Feature List */}
                    <ul className="space-y-2">
                      {step.details.map((detail, detailIndex) => (
                        <li key={detailIndex} className="flex items-center text-sm text-gray-500 dark:text-gray-400">
                          <CheckCircle className="w-4 h-4 text-green-500 mr-2 flex-shrink-0" />
                          {detail}
                        </li>
                      ))}
                    </ul>
                  </div>
                </motion.div>
              ))}
            </div>
          </div>
        </div>

        {/* Analysis Breakdown */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="mb-20"
        >
          <div className="text-center mb-12">
            <h3 className="text-3xl font-bold text-gray-900 dark:text-gray-100 mb-4">
              What We Analyze
            </h3>
            <p className="text-lg text-gray-600 dark:text-gray-300 max-w-2xl mx-auto">
              Our comprehensive analysis covers every aspect of your resume with weighted scoring
              based on FAANG recruitment priorities.
            </p>
          </div>

          <div className="grid md:grid-cols-2 gap-8">
            {analysisComponents.map((component, index) => (
              <motion.div
                key={component.title}
                initial={{ opacity: 0, x: index % 2 === 0 ? -20 : 20 }}
                whileInView={{ opacity: 1, x: 0 }}
                transition={{ delay: index * 0.1 }}
                viewport={{ once: true }}
                className="bg-white dark:bg-gray-800 rounded-xl p-6 shadow-lg hover:shadow-xl transition-shadow duration-300"
              >
                <div className="flex items-start space-x-4">
                  <div className="w-12 h-12 bg-gradient-to-br from-blue-600 to-purple-600 rounded-lg flex items-center justify-center flex-shrink-0">
                    <component.icon className="w-6 h-6 text-white" />
                  </div>
                  <div className="flex-1">
                    <div className="flex items-center justify-between mb-2">
                      <h4 className="text-lg font-semibold text-gray-900 dark:text-gray-100">
                        {component.title}
                      </h4>
                      <span className="text-sm font-bold text-blue-600 dark:text-blue-400 bg-blue-100 dark:bg-blue-900/30 px-2 py-1 rounded">
                        {component.score}
                      </span>
                    </div>
                    <p className="text-gray-600 dark:text-gray-300 text-sm mb-4">
                      {component.description}
                    </p>
                    <div className="grid grid-cols-2 gap-2">
                      {component.items.map((item, itemIndex) => (
                        <div key={itemIndex} className="flex items-center text-xs text-gray-500 dark:text-gray-400">
                          <div className="w-1.5 h-1.5 bg-blue-600 rounded-full mr-2"></div>
                          {item}
                        </div>
                      ))}
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Speed & Efficiency */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="bg-gradient-to-r from-green-600 to-teal-600 dark:from-green-700 dark:to-teal-700 rounded-2xl p-8 md:p-12"
        >
          <div className="text-center mb-8">
            <h3 className="text-3xl font-bold text-white mb-4">
              Lightning Fast Analysis
            </h3>
            <p className="text-green-100 text-lg max-w-2xl mx-auto">
              Get comprehensive feedback in under 30 seconds. No waiting, no queues, just instant results.
            </p>
          </div>

          <div className="grid md:grid-cols-3 gap-8">
            {timelineFeatures.map((feature, index) => (
              <motion.div
                key={feature.title}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.2 }}
                viewport={{ once: true }}
                className="text-center"
              >
                <div className="w-16 h-16 bg-white/20 rounded-xl flex items-center justify-center mx-auto mb-4">
                  <feature.icon className="w-8 h-8 text-white" />
                </div>
                <div className="text-2xl font-bold text-white mb-2">
                  {feature.time}
                </div>
                <div className="text-lg font-semibold text-green-100 mb-2">
                  {feature.title}
                </div>
                <div className="text-sm text-green-200">
                  {feature.description}
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>
      </div>
    </section>
  )
}

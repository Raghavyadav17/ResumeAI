'use client'

import { motion } from 'framer-motion'
import {
  FileText, CheckCircle, Target, BarChart3, Brain, Shield,
  Zap, Users, Award, TrendingUp, Clock, Star
} from 'lucide-react'

export default function FeaturesSection() {
  const mainFeatures = [
    {
      icon: FileText,
      title: 'Smart Parsing',
      description: 'Extract key information from PDF and DOCX files with AI-powered parsing that understands resume structure.',
      color: 'from-blue-600 to-blue-700',
      bgColor: 'bg-blue-100 dark:bg-blue-900/50'
    },
    {
      icon: CheckCircle,
      title: 'ATS Checker',
      description: 'Ensure your resume passes Applicant Tracking Systems used by FAANG and top tech companies.',
      color: 'from-green-600 to-green-700',
      bgColor: 'bg-green-100 dark:bg-green-900/50'
    },
    {
      icon: Target,
      title: 'Keyword Matching',
      description: 'Match your skills with job descriptions and identify missing keywords to boost your relevance.',
      color: 'from-purple-600 to-purple-700',
      bgColor: 'bg-purple-100 dark:bg-purple-900/50'
    },
    {
      icon: BarChart3,
      title: 'Detailed Scoring',
      description: 'Get comprehensive scores and actionable recommendations for improvement across all sections.',
      color: 'from-orange-600 to-orange-700',
      bgColor: 'bg-orange-100 dark:bg-orange-900/50'
    }
  ]

  const additionalFeatures = [
    {
      icon: Brain,
      title: 'AI-Powered Analysis',
      description: 'Advanced NLP and machine learning for intelligent resume evaluation.'
    },
    {
      icon: Shield,
      title: 'Privacy First',
      description: 'All processing happens locally. Your resume data never leaves your device.'
    },
    {
      icon: Zap,
      title: 'Instant Results',
      description: 'Get comprehensive analysis in under 30 seconds.'
    },
    {
      icon: Users,
      title: 'FAANG Optimized',
      description: 'Specifically designed for top tech company requirements.'
    },
    {
      icon: Award,
      title: 'Industry Standards',
      description: 'Based on analysis of successful FAANG resumes.'
    },
    {
      icon: TrendingUp,
      title: 'Improvement Tracking',
      description: 'Track your progress with detailed before/after comparisons.'
    }
  ]

  const benefits = [
    {
      metric: '95%',
      label: 'ATS Pass Rate',
      description: 'Of resumes optimized with our tool pass initial ATS screening'
    },
    {
      metric: '3x',
      label: 'More Interviews',
      description: 'Users report getting significantly more interview calls'
    },
    {
      metric: '<30s',
      label: 'Analysis Time',
      description: 'Get comprehensive feedback in under 30 seconds'
    },
    {
      metric: '10k+',
      label: 'Resumes Analyzed',
      description: 'Trusted by thousands of job seekers worldwide'
    }
  ]

  return (
    <section id="features" className="py-20 bg-gray-50 dark:bg-gray-800/50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Section Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mb-16"
        >
          <h2 className="text-4xl font-bold text-gray-900 dark:text-gray-100 mb-4">
            Comprehensive Resume Analysis
          </h2>
          <p className="text-xl text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
            ResumeAI provides everything you need to optimize your resume
            for FAANG and top tech companies.
          </p>
        </motion.div>

        {/* Main Features Grid */}
        <div className="grid md:grid-cols-2 lg:grid-cols-4 gap-8 mb-20">
          {mainFeatures.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              viewport={{ once: true }}
              whileHover={{ y: -5 }}
              className="bg-white dark:bg-gray-800 rounded-2xl p-8 shadow-lg hover:shadow-xl transition-all duration-300"
            >
              <div className={`w-14 h-14 ${feature.bgColor} rounded-xl flex items-center justify-center mb-6`}>
                <feature.icon className={`w-7 h-7 bg-gradient-to-r ${feature.color} bg-clip-text text-transparent`} />
              </div>
              <h3 className="text-xl font-semibold text-gray-900 dark:text-gray-100 mb-3">
                {feature.title}
              </h3>
              <p className="text-gray-600 dark:text-gray-300 leading-relaxed">
                {feature.description}
              </p>
            </motion.div>
          ))}
        </div>

        {/* Benefits Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="bg-gradient-to-r from-blue-600 to-purple-600 dark:from-blue-700 dark:to-purple-700 rounded-3xl p-8 md:p-12 mb-20"
        >
          <div className="text-center mb-12">
            <h3 className="text-3xl font-bold text-white mb-4">
              Proven Results
            </h3>
            <p className="text-blue-100 text-lg max-w-2xl mx-auto">
              Users see measurable improvements in their job search success rates.
            </p>
          </div>

          <div className="grid grid-cols-2 md:grid-cols-4 gap-8">
            {benefits.map((benefit, index) => (
              <motion.div
                key={benefit.label}
                initial={{ opacity: 0, scale: 0.9 }}
                whileInView={{ opacity: 1, scale: 1 }}
                transition={{ delay: index * 0.1 }}
                viewport={{ once: true }}
                className="text-center"
              >
                <div className="text-4xl md:text-5xl font-bold text-white mb-2">
                  {benefit.metric}
                </div>
                <div className="text-lg font-semibold text-blue-100 mb-2">
                  {benefit.label}
                </div>
                <div className="text-sm text-blue-200">
                  {benefit.description}
                </div>
              </motion.div>
            ))}
          </div>
        </motion.div>

        {/* Additional Features */}
        <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-8">
          {additionalFeatures.map((feature, index) => (
            <motion.div
              key={feature.title}
              initial={{ opacity: 0, y: 20 }}
              whileInView={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              viewport={{ once: true }}
              className="flex items-start space-x-4 p-6 bg-white dark:bg-gray-800 rounded-xl shadow-md hover:shadow-lg transition-shadow duration-300"
            >
              <div className="w-12 h-12 bg-gradient-to-br from-blue-600 to-purple-600 rounded-lg flex items-center justify-center flex-shrink-0">
                <feature.icon className="w-6 h-6 text-white" />
              </div>
              <div>
                <h4 className="text-lg font-semibold text-gray-900 dark:text-gray-100 mb-2">
                  {feature.title}
                </h4>
                <p className="text-gray-600 dark:text-gray-300 text-sm">
                  {feature.description}
                </p>
              </div>
            </motion.div>
          ))}
        </div>

        {/* CTA Section */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true }}
          className="text-center mt-16"
        >
          <div className="inline-flex items-center space-x-2 bg-yellow-100 dark:bg-yellow-900/30 text-yellow-800 dark:text-yellow-300 px-4 py-2 rounded-full text-sm font-medium mb-6">
            <Star className="w-4 h-4" />
            <span>Free to use • No signup required</span>
          </div>

          <h3 className="text-2xl font-bold text-gray-900 dark:text-gray-100 mb-4">
            Ready to optimize your resume?
          </h3>
          <p className="text-gray-600 dark:text-gray-300 mb-8 max-w-2xl mx-auto">
            Join thousands of job seekers who have improved their chances of landing
            interviews at top tech companies.
          </p>

          <motion.button
            whileHover={{ scale: 1.05 }}
            whileTap={{ scale: 0.95 }}
            onClick={() => {
              const element = document.querySelector('#analysis')
              if (element) {
                element.scrollIntoView({ behavior: 'smooth' })
              }
            }}
            className="inline-flex items-center space-x-2 bg-gradient-to-r from-blue-600 to-purple-600 hover:from-blue-700 hover:to-purple-700 text-white px-8 py-4 rounded-xl font-semibold text-lg shadow-lg hover:shadow-xl transition-all duration-300"
          >
            <FileText className="w-5 h-5" />
            <span>Analyze Your Resume Now</span>
          </motion.button>
        </motion.div>
      </div>
    </section>
  )
}

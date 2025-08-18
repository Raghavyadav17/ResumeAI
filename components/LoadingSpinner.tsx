'use client'

import { motion } from 'framer-motion'
import { Brain, Zap, Target, CheckCircle } from 'lucide-react'

const LoadingSpinner = () => {
  const steps = [
    { icon: Brain, text: "Parsing resume content", delay: 0 },
    { icon: Target, text: "Analyzing ATS compatibility", delay: 0.5 },
    { icon: Zap, text: "Matching keywords", delay: 1.0 },
    { icon: CheckCircle, text: "Generating feedback", delay: 1.5 }
  ]

  return (
    <div className="max-w-2xl mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-3xl shadow-2xl p-8 text-center"
      >
        <h2 className="text-2xl font-bold text-gray-900 dark:text-gray-100 mb-8">
          Analyzing Your Resume
        </h2>

        {/* Main spinner */}
        <div className="relative mb-8">
          <motion.div
            animate={{ rotate: 360 }}
            transition={{ duration: 2, repeat: Infinity, ease: "linear" }}
            className="w-20 h-20 mx-auto"
          >
            <div className="w-full h-full border-4 border-blue-200 dark:border-blue-800 border-t-blue-600 dark:border-t-blue-400 rounded-full"></div>
          </motion.div>

          <motion.div
            animate={{ scale: [1, 1.1, 1] }}
            transition={{ duration: 2, repeat: Infinity }}
            className="absolute inset-0 flex items-center justify-center"
          >
            <Brain className="w-8 h-8 text-blue-600 dark:text-blue-400" />
          </motion.div>
        </div>

        {/* Progress steps */}
        <div className="space-y-4">
          {steps.map((step, index) => (
            <motion.div
              key={index}
              initial={{ opacity: 0, x: -20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: step.delay, duration: 0.5 }}
              className="flex items-center gap-3 p-3 bg-white/60 dark:bg-gray-700/60 rounded-xl"
            >
              <div className="w-8 h-8 bg-blue-100 dark:bg-blue-900/50 rounded-full flex items-center justify-center">
                <step.icon className="w-4 h-4 text-blue-600 dark:text-blue-400" />
              </div>
              <span className="text-gray-700 dark:text-gray-300 font-medium">{step.text}</span>
              <motion.div
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                transition={{ delay: step.delay + 0.3 }}
                className="ml-auto"
              >
                <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse" />
              </motion.div>
            </motion.div>
          ))}
        </div>

        <p className="text-gray-500 dark:text-gray-400 text-sm mt-6">
          This usually takes 10-30 seconds depending on your resume complexity.
        </p>
      </motion.div>
    </div>
  )
}

export default LoadingSpinner

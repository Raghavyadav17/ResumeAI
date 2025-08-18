'use client'

import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, X, AlertCircle } from 'lucide-react'
import { motion } from 'framer-motion'

interface ResumeUploadProps {
  onAnalysisStart: () => void
  onAnalysisComplete: (data: any) => void
  onError: (error: string) => void
}

export default function ResumeUpload({ onAnalysisStart, onAnalysisComplete, onError }: ResumeUploadProps) {
  const [selectedFile, setSelectedFile] = useState<File | null>(null)
  const [jobDescription, setJobDescription] = useState('')
  const [isUploading, setIsUploading] = useState(false)

  const onDrop = useCallback((acceptedFiles: File[]) => {
    const file = acceptedFiles[0]
    if (file) {
      setSelectedFile(file)
    }
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/msword': ['.doc']
    },
    maxFiles: 1,
    maxSize: 10 * 1024 * 1024, // 10MB
  })

  const removeFile = () => {
    setSelectedFile(null)
  }

  const handleAnalyze = async () => {
    if (!selectedFile) {
      onError('Please select a resume file')
      return
    }

    setIsUploading(true)
    onAnalysisStart()

    try {
      const formData = new FormData()
      formData.append('file', selectedFile)
      if (jobDescription.trim()) {
        formData.append('job_description', jobDescription.trim())
      }

      const response = await fetch('/api/backend/analyze-resume', {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        const errorData = await response.json()
        throw new Error(errorData.detail || 'Analysis failed')
      }

      const data = await response.json()
      onAnalysisComplete(data)
    } catch (error) {
      onError(error instanceof Error ? error.message : 'Analysis failed')
    } finally {
      setIsUploading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        className="bg-white/80 dark:bg-gray-800/80 backdrop-blur-sm rounded-3xl shadow-2xl p-8"
      >
        <h2 className="text-2xl font-bold text-gray-900 dark:text-gray-100 mb-6 text-center">
          Upload Your Resume for Analysis
        </h2>

        {/* File Upload Area */}
        <div className="mb-8">
          <div
            {...getRootProps()}
                        className={`
              border-2 border-dashed rounded-2xl p-8 text-center cursor-pointer transition-all duration-300
              ${isDragActive
                ? 'border-blue-400 bg-blue-50 dark:bg-blue-900/20'
                : selectedFile
                  ? 'border-green-400 bg-green-50 dark:bg-green-900/20'
                  : 'border-gray-300 dark:border-gray-600 bg-gray-50 dark:bg-gray-800/50 hover:border-blue-400 hover:bg-blue-50 dark:hover:bg-blue-900/20'
              }
            `}
          >
            <input {...getInputProps()} />

            {selectedFile ? (
              <motion.div
                initial={{ opacity: 0, scale: 0.9 }}
                animate={{ opacity: 1, scale: 1 }}
                className="flex items-center justify-center gap-4"
              >
                <FileText className="w-8 h-8 text-green-600" />
                <div className="flex-1 text-left">
                  <p className="font-semibold text-green-800 dark:text-green-300">{selectedFile.name}</p>
                  <p className="text-sm text-green-600 dark:text-green-400">
                    {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                  </p>
                </div>
                <button
                  onClick={(e) => {
                    e.stopPropagation()
                    removeFile()
                  }}
                  className="p-2 text-red-500 hover:bg-red-100 rounded-full transition-colors"
                >
                  <X className="w-5 h-5" />
                </button>
              </motion.div>
            ) : (
              <div>
                <Upload className="w-12 h-12 text-gray-400 dark:text-gray-500 mx-auto mb-4" />
                <p className="text-lg font-semibold text-gray-700 dark:text-gray-300 mb-2">
                  Drop your resume here, or click to browse
                </p>
                <p className="text-sm text-gray-500 dark:text-gray-400">
                  Supports PDF, DOC, and DOCX files up to 10MB
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Job Description Input */}
        <div className="mb-8">
          <label className="block text-sm font-medium text-gray-700 dark:text-gray-300 mb-3">
            Job Description (Optional)
            <span className="text-gray-500 dark:text-gray-400 font-normal ml-2">
              - Paste the job description to get keyword matching analysis
            </span>
          </label>
          <textarea
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Paste the job description here to analyze keyword relevance and get tailored recommendations..."
            className="w-full h-32 p-4 border border-gray-300 dark:border-gray-600 bg-white dark:bg-gray-800 text-gray-900 dark:text-gray-100 rounded-xl focus:ring-2 focus:ring-blue-500 focus:border-transparent resize-none"
          />
          <p className="text-xs text-gray-500 dark:text-gray-400 mt-2">
            Including a job description will provide more accurate keyword matching and targeted feedback.
          </p>
        </div>

        {/* Analysis Button */}
        <div className="text-center">
          <motion.button
            whileHover={{ scale: 1.02 }}
            whileTap={{ scale: 0.98 }}
            onClick={handleAnalyze}
            disabled={!selectedFile || isUploading}
            className={`
              px-8 py-4 rounded-xl font-semibold text-lg transition-all duration-300
              ${selectedFile && !isUploading
                ? 'bg-gradient-to-r from-blue-600 to-purple-600 text-white hover:from-blue-700 hover:to-purple-700 shadow-lg hover:shadow-xl'
                : 'bg-gray-300 text-gray-500 cursor-not-allowed'
              }
            `}
          >
            {isUploading ? (
              <div className="flex items-center gap-3">
                <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin" />
                Analyzing...
              </div>
            ) : (
              'Analyze Resume'
            )}
          </motion.button>
        </div>

                {/* Info Cards */}
        <div className="grid md:grid-cols-3 gap-4 mt-8">
          <div className="text-center p-4 bg-blue-50 dark:bg-blue-900/20 rounded-xl">
            <div className="w-8 h-8 bg-blue-600 dark:bg-blue-500 rounded-full flex items-center justify-center mx-auto mb-2">
              <span className="text-white font-bold text-sm">1</span>
            </div>
            <h4 className="font-semibold text-blue-800 dark:text-blue-300 mb-1">Upload Resume</h4>
            <p className="text-xs text-blue-600 dark:text-blue-400">PDF or DOCX format</p>
          </div>

          <div className="text-center p-4 bg-purple-50 dark:bg-purple-900/20 rounded-xl">
            <div className="w-8 h-8 bg-purple-600 dark:bg-purple-500 rounded-full flex items-center justify-center mx-auto mb-2">
              <span className="text-white font-bold text-sm">2</span>
            </div>
            <h4 className="font-semibold text-purple-800 dark:text-purple-300 mb-1">Add Job Description</h4>
            <p className="text-xs text-purple-600 dark:text-purple-400">For keyword matching</p>
          </div>

          <div className="text-center p-4 bg-green-50 dark:bg-green-900/20 rounded-xl">
            <div className="w-8 h-8 bg-green-600 dark:bg-green-500 rounded-full flex items-center justify-center mx-auto mb-2">
              <span className="text-white font-bold text-sm">3</span>
            </div>
            <h4 className="font-semibold text-green-800 dark:text-green-300 mb-1">Get Analysis</h4>
            <p className="text-xs text-green-600 dark:text-green-400">Instant AI feedback</p>
          </div>
        </div>
      </motion.div>
    </div>
  )
}

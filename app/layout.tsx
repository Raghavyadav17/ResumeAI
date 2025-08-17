import type { Metadata } from 'next'
import { Inter } from 'next/font/google'
import './globals.css'
import { ThemeProvider } from '@/components/ThemeProvider'

const inter = Inter({ subsets: ['latin'] })

export const metadata: Metadata = {
  title: 'ResumeAI - AI-Powered Resume Optimization',
  description: 'Get your resume FAANG-ready with AI-powered analysis, ATS compatibility checks, and detailed feedback for top tech companies.',
  keywords: ['resume analyzer', 'FAANG', 'ATS checker', 'resume optimization', 'tech jobs'],
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body className={inter.className}>
        <ThemeProvider>
          <div className="min-h-screen bg-gradient-to-br from-blue-50 via-white to-purple-50 dark:from-slate-900 dark:via-slate-800 dark:to-slate-900 transition-colors duration-500">
            {children}
          </div>
        </ThemeProvider>
      </body>
    </html>
  )
}

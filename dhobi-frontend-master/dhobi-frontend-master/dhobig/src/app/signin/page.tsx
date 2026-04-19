'use client'

import React, { useState } from 'react'
import Link from 'next/link'

export default function SignIn() {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')
  const [showPassword, setShowPassword] = useState(false)

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault()
    // handle sign in logic
  }

  return (
    <div className="min-h-screen bg-white flex items-center justify-center px-4 py-20">
      <div className="w-full max-w-5xl grid md:grid-cols-2 gap-16 items-center">

        {/* Left — Branding */}
        <div className="flex flex-col justify-center">
          <h1 className="text-5xl font-semibold tracking-tight text-gray-900 leading-[1.1] mb-5">
            Welcome back !
          </h1>
          <p className="text-gray-500 text-lg leading-relaxed max-w-xs">
            Sign in to your{' '}
            <span className="text-[#037cb4] font-medium">Dhobig</span> account and continue your style journey.
          </p>
          <div className="mt-10 inline-flex items-center rounded-full border border-[#d7e6f5] text-[#037cb4] px-4 py-1 text-xs font-semibold w-fit">
            AI-Powered Fashion
          </div>
        </div>

        {/* Right — Form Card */}
        <div className="rounded-[32px] border border-[#e7ebf0] bg-white p-8 shadow-sm">
          <form onSubmit={handleSubmit} className="space-y-5">

            {/* Email */}
            <div>
              <label className="block text-xs font-semibold text-gray-700 tracking-[0.1em] mb-2 uppercase">
                Email Address
              </label>
              <input
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="you@example.com"
                required
                className="w-full rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] px-4 py-3 text-sm text-gray-900 placeholder-gray-400 outline-none focus:border-[#037cb4] focus:ring-2 focus:ring-[#037cb4]/20 transition"
              />
            </div>

            {/* Password */}
            <div>
              <div className="flex items-center justify-between mb-2">
                <label className="block text-xs font-semibold text-gray-700 tracking-[0.1em] uppercase">
                  Password
                </label>
                <a href="#" className="text-xs text-[#037cb4] hover:underline">
                  Forgot password?
                </a>
              </div>
              <div className="relative">
                <input
                  type={showPassword ? 'text' : 'password'}
                  value={password}
                  onChange={(e) => setPassword(e.target.value)}
                  placeholder="••••••••"
                  required
                  className="w-full rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] px-4 py-3 text-sm text-gray-900 placeholder-gray-400 outline-none focus:border-[#037cb4] focus:ring-2 focus:ring-[#037cb4]/20 transition pr-12"
                />
                <button
                  type="button"
                  onClick={() => setShowPassword(!showPassword)}
                  className="absolute right-4 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600"
                >
                  {showPassword ? <EyeOff size={16} /> : <Eye size={16} />}
                </button>
              </div>
            </div>

            {/* Submit */}
            <button
              type="submit"
              className="w-full bg-[#037cb4] text-white py-3 rounded-full font-semibold hover:bg-[#0269a0] transition shadow-sm mt-2"
            >
              Sign In
            </button>

          </form>

          {/* Divider */}
          <div className="flex items-center gap-4 my-6">
            <div className="flex-1 h-px bg-[#eef1f4]" />
            <span className="text-xs text-gray-400 font-medium">OR CONTINUE WITH</span>
            <div className="flex-1 h-px bg-[#eef1f4]" />
          </div>

          {/* Social */}
          <div className="grid grid-cols-2 gap-3">
            <button className="flex items-center justify-center gap-2 rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] py-3 text-sm font-medium text-gray-700 hover:border-[#037cb4] hover:text-[#037cb4] transition">
              <GoogleIcon />
              Google
            </button>
            <button className="flex items-center justify-center gap-2 rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] py-3 text-sm font-medium text-gray-700 hover:border-[#037cb4] hover:text-[#037cb4] transition">
              <AppleIcon />
              Apple
            </button>
          </div>
        </div>

        {/* Sign up link — spans full width under the form */}
        <p className="md:col-start-2 text-sm text-gray-500 mt-2">
          Don&apos;t have an account?{' '}
          <Link href="/onboarding" className="text-[#037cb4] font-semibold hover:underline">
            Get Started
          </Link>
        </p>

      </div>
    </div>
  )
}

function Eye({ size }: { size: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z" />
      <circle cx="12" cy="12" r="3" />
    </svg>
  )
}

function EyeOff({ size }: { size: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <path d="M17.94 17.94A10.07 10.07 0 0 1 12 20c-7 0-11-8-11-8a18.45 18.45 0 0 1 5.06-5.94" />
      <path d="M9.9 4.24A9.12 9.12 0 0 1 12 4c7 0 11 8 11 8a18.5 18.5 0 0 1-2.16 3.19" />
      <line x1="1" y1="1" x2="23" y2="23" />
    </svg>
  )
}

function GoogleIcon() {
  return (
    <svg width="16" height="16" viewBox="0 0 24 24">
      <path d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z" fill="#4285F4"/>
      <path d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z" fill="#34A853"/>
      <path d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z" fill="#FBBC05"/>
      <path d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z" fill="#EA4335"/>
    </svg>
  )
}

function AppleIcon() {
  return (
    <svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor">
      <path d="M18.71 19.5c-.83 1.24-1.71 2.45-3.05 2.47-1.34.03-1.77-.79-3.29-.79-1.53 0-2 .77-3.27.82-1.31.05-2.3-1.32-3.14-2.53C4.25 17 2.94 12.45 4.7 9.39c.87-1.52 2.43-2.48 4.12-2.51 1.28-.02 2.5.87 3.29.87.78 0 2.26-1.07 3.8-.91.65.03 2.47.26 3.64 1.98-.09.06-2.17 1.28-2.15 3.81.03 3.02 2.65 4.03 2.68 4.04-.03.07-.42 1.44-1.38 2.83M13 3.5c.73-.83 1.94-1.46 2.94-1.5.13 1.17-.34 2.35-1.04 3.19-.69.85-1.83 1.51-2.95 1.42-.15-1.15.41-2.35 1.05-3.11z"/>
    </svg>
  )
}

'use client'

import React, { useEffect, useState } from 'react'
import { Sun } from 'lucide-react'
import { fetchSchedule, type ScheduleItem } from '@/lib/api'

export default function SchedulePage() {
  const [schedule, setSchedule] = useState<ScheduleItem[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true

    const loadSchedule = async () => {
      setLoading(true)
      try {
        const response = await fetchSchedule('demo')
        if (!mounted) return
        setSchedule(response.data)
        setError(null)
      } catch (err) {
        if (!mounted) return
        setError(err instanceof Error ? err.message : 'Unable to load schedule')
      } finally {
        if (mounted) setLoading(false)
      }
    }

    loadSchedule()
    return () => {
      mounted = false
    }
  }, [])

  return (
    <div className="min-h-screen bg-[#fafafc] font-sans text-gray-900">


      {/* Main Content */}
      <main className="max-w-[1500px] mx-auto px-8 py-10">
        <div className="mb-8">
          <h1 className="text-[32px] font-bold tracking-tight text-[#1e293b]">Weekly Schedule</h1>
          <p className="text-[#64748b] text-base mt-0.5">October 23 — October 29, 2023</p>
        </div>

        <div className="flex flex-col lg:flex-row gap-8">
          {/* Left Column */}
          <div className="w-full lg:w-[340px] shrink-0 space-y-6">
            <div className="flex items-center justify-between px-1">
              <div className="flex items-center gap-2 font-bold text-[#1e293b]">
                <Sun className="w-5 h-5 text-[#3b82f6]" />
                Morning Briefing
              </div>
              <span className="text-[11px] font-bold tracking-widest text-[#94a3b8] uppercase">Today</span>
            </div>

            <div className="bg-[#f8fafc] rounded-2xl p-5 border border-[#f1f5f9] shadow-sm">
              <h3 className="font-bold text-gray-900 mb-1 text-sm">Forecast: Sunny, 22°C</h3>
              <p className="text-[13px] text-[#64748b] leading-relaxed">
                Perfect weather for light layers. You have a <span className="text-[#037cb4] cursor-pointer hover:underline font-medium">Board Meeting</span> at 10:00 AM.
              </p>
            </div>

            {/* Selected Outfit Card */}
            <div className="relative rounded-[24px] overflow-hidden aspect-[3/4] shadow-md group">
              <img 
                src="https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=800&auto=format&fit=crop" 
                alt="Executive Charcoal Suite" 
                className="w-full h-full object-cover"
              />
              <div className="absolute inset-0 bg-gradient-to-t from-black/80 via-black/20 to-transparent" />
              <div className="absolute inset-x-0 bottom-0 p-5 flex flex-col gap-2 relative z-10">
                <div className="text-[10px] font-bold tracking-widest text-white/80 uppercase mb-2">
                  Selected Outfit
                </div>
                <h3 className="text-[22px] leading-tight font-bold text-white mb-3">Executive Charcoal Suite</h3>
                <button className="w-full bg-[#037cb4] hover:bg-[#026b9c] text-white py-3 rounded-xl text-sm font-semibold transition-colors shadow-lg shadow-[#037cb4]/20">
                  View Details
                </button>
              </div>
            </div>

            {/* Style Tip */}
            <div className="bg-[#f0f7fb] rounded-2xl p-5 border border-[#e0eef5] shadow-sm">
              <h3 className="text-[11px] font-bold tracking-widest text-[#037cb4] uppercase mb-2">Style Tip</h3>
              <p className="text-[13px] text-[#475569] leading-relaxed">
                The "Executive Charcoal" ensemble projects confidence for your meeting. Add the silver watch for a subtle touch of elegance.
              </p>
            </div>
          </div>

          {/* Right Column: Calendar */}
          <div className="flex-1 bg-white rounded-3xl border border-gray-100 shadow-[0_4px_24px_-10px_rgba(0,0,0,0.05)] overflow-hidden flex flex-col">
            <div className="p-6 border-b border-gray-100">
              <div className="flex items-center justify-between gap-4">
                <div>
                  <h2 className="text-xl font-semibold text-gray-900">Your upcoming schedule</h2>
                  <p className="text-sm text-gray-500">Live calendar events with outfit suggestions.</p>
                </div>
                {loading ? (
                  <span className="text-sm text-gray-500">Loading…</span>
                ) : error ? (
                  <span className="text-sm text-red-500">{error}</span>
                ) : (
                  <span className="text-sm text-gray-500">{schedule.length} event{schedule.length === 1 ? '' : 's'}</span>
                )}
              </div>
            </div>

            <div className="flex-1 overflow-y-auto p-6">
              {loading ? (
                <div className="text-center py-24 text-gray-500">Loading schedule…</div>
              ) : error ? (
                <div className="text-center py-24 text-red-500">{error}</div>
              ) : schedule.length === 0 ? (
                <div className="text-center py-24 text-gray-400">
                  <p className="text-2xl mb-3">📅</p>
                  <p className="text-lg font-semibold text-gray-900">No schedule found</p>
                  <p className="text-sm mt-2">Sync your calendar events to see outfit suggestions here.</p>
                </div>
              ) : (
                <div className="space-y-5">
                  {schedule.map((item) => (
                    <div key={`${item.event}-${item.time}`} className="rounded-3xl border border-[#eef1f4] bg-white p-5 shadow-sm">
                      <div className="flex items-center justify-between gap-4">
                        <div>
                          <p className="text-sm font-semibold text-gray-900">{item.event}</p>
                          <p className="text-xs text-gray-500 mt-1">{item.time}</p>
                        </div>
                        <span className="text-xs font-semibold text-[#037cb4] bg-[#e8f5ff] rounded-full px-3 py-1">Suggestion</span>
                      </div>
                      <div className="mt-4 grid gap-3 sm:grid-cols-2">
                        {item.suggestions.map((suggestion) => (
                          <div key={suggestion.outfit_id} className="rounded-3xl border border-[#eef1f4] bg-[#f8fafc] p-4 text-xs text-gray-600">
                            <div className="font-semibold text-gray-900">Outfit</div>
                            <div className="mt-2">ID: {suggestion.outfit_id}</div>
                            <div className="mt-1 text-gray-500">Confidence: {suggestion.confidence}%</div>
                          </div>
                        ))}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      </main>
    </div>
  )
}

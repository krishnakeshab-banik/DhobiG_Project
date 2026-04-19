'use client'

import React, { useEffect, useState } from 'react'
import { ChevronRight, Calendar, RefreshCcw, ChevronLeft, CalendarDays } from 'lucide-react'
import { fetchSchedule, syncCalendarEvent, type ScheduleItem } from '@/lib/api'

// Simple SVG icon for clothes hanger
function HangerIcon({ className }: { className?: string }) {
  return (
    <svg 
      xmlns="http://www.w3.org/2000/svg" 
      width="24" 
      height="24" 
      viewBox="0 0 24 24" 
      fill="none" 
      stroke="currentColor" 
      strokeWidth="2" 
      strokeLinecap="round" 
      strokeLinejoin="round" 
      className={className}
    >
      <path d="M12 4v4"/>
      <path d="M12 4c-1.1 0-2 .9-2 2s.9 2 2 2 2-.9 2-2-.9-2-2-2z"/>
      <path d="M2.5 16h19c.7 0 1.2-.5 1.4-1.1.2-.7-.1-1.3-.6-1.6L12 8l-10.3 5.3c-.5.3-.8.9-.6 1.6.2.6.7 1.1 1.4 1.1z"/>
    </svg>
  )
}

export default function SyncPage() {
  const [schedule, setSchedule] = useState<ScheduleItem[]>([])
  const [loadingSchedule, setLoadingSchedule] = useState(true)
  const [scheduleError, setScheduleError] = useState<string | null>(null)
  const [syncing, setSyncing] = useState(false)
  const [syncMessage, setSyncMessage] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true

    const loadSchedule = async () => {
      setLoadingSchedule(true)
      try {
        const response = await fetchSchedule('demo')
        if (!mounted) return
        setSchedule(response.data)
        setScheduleError(null)
      } catch (err) {
        if (!mounted) return
        setScheduleError(err instanceof Error ? err.message : 'Unable to load schedule')
      } finally {
        if (mounted) setLoadingSchedule(false)
      }
    }

    loadSchedule()

    return () => {
      mounted = false
    }
  }, [])

  const handleSync = async () => {
    setSyncing(true)
    setSyncMessage(null)

    try {
      await syncCalendarEvent('demo', {
        external_id: 'demo-sync-event',
        title: 'Google Calendar Event',
        start_time: '2025-10-01T09:00:00Z',
        end_time: '2025-10-01T11:00:00Z',
        location: 'Google Meet',
      })
      setSyncMessage('Calendar synced successfully.')
      const response = await fetchSchedule('demo')
      setSchedule(response.data)
      setScheduleError(null)
    } catch (err) {
      setSyncMessage(err instanceof Error ? err.message : 'Sync failed')
    } finally {
      setSyncing(false)
    }
  }

  return (
    <div className="min-h-screen bg-[#fafbfc] font-sans text-gray-900">
      
      {/* Container */}
      <main className="max-w-[1280px] mx-auto px-6 py-12 md:px-12">
        
          {/* Breadcrumbs */}
          <div className="flex items-center gap-2 text-sm text-gray-400 font-medium mb-8">
            <span className="hover:text-gray-900 cursor-pointer transition-colors">Home</span>
            <ChevronRight className="w-3.5 h-3.5 mx-1" />
            <span className="hover:text-gray-900 cursor-pointer transition-colors">Settings</span>
            <ChevronRight className="w-3.5 h-3.5 mx-1" />
            <span className="text-gray-800">Calendar Integration</span>
          </div>

          {/* Page Header */}
          <div className="flex flex-col md:flex-row md:items-start justify-between gap-6 mb-10">
            <div className="max-w-2xl">
              <h1 className="text-[40px] leading-tight font-black tracking-tight text-[#111827] mb-3">
                Sync Your Schedule
              </h1>
              <p className="text-[17px] text-[#64748b] leading-relaxed">
                Let StylePersona AI scan your upcoming events to curate the perfect outfits based on location, weather, and occasion.
              </p>
            </div>
            <button
              onClick={handleSync}
              disabled={syncing}
              className="flex items-center justify-center gap-2 bg-[#037cb4] hover:bg-[#026b9c] disabled:bg-gray-300 disabled:text-gray-500 text-white px-7 py-3 rounded-[14px] font-semibold text-[15px] transition-colors shadow-lg shadow-[#037cb4]/20 shrink-0"
            >
              <RefreshCcw className="w-4 h-4" />
              {syncing ? 'Syncing…' : 'Sync Now'}
            </button>
          </div>

          {syncMessage && (
            <div className="mb-6 rounded-2xl border border-green-100 bg-green-50 px-5 py-4 text-sm text-green-800">
              {syncMessage}
            </div>
          )}

          <div className="grid gap-6 lg:grid-cols-[1.1fr_0.9fr]">
            <div className="bg-white rounded-[24px] p-6 border border-gray-100 shadow-sm">
              <div className="flex items-center justify-between mb-5">
                <div>
                  <h2 className="text-xl font-semibold text-gray-900">Synced Events</h2>
                  <p className="text-sm text-gray-500">Preview calendar events pulled from your account.</p>
                </div>
                <span className="text-sm text-gray-500">{schedule.length} event{schedule.length === 1 ? '' : 's'}</span>
              </div>

              {loadingSchedule ? (
                <div className="rounded-3xl border border-dashed border-gray-200 p-12 text-center text-gray-500">Loading events…</div>
              ) : scheduleError ? (
                <div className="rounded-3xl border border-red-100 bg-red-50 p-12 text-center text-red-600">{scheduleError}</div>
              ) : schedule.length === 0 ? (
                <div className="rounded-3xl border border-dashed border-gray-200 p-12 text-center text-gray-500">
                  <p className="text-lg font-semibold text-gray-900">No events synced yet</p>
                  <p className="text-sm mt-2">Click Sync Now to import a test event from Google Calendar.</p>
                </div>
              ) : (
                <div className="space-y-4">
                  {schedule.map((item) => (
                    <div key={`${item.event}-${item.time}`} className="rounded-3xl border border-gray-100 p-5 shadow-sm">
                      <div className="flex items-center justify-between gap-4 mb-3">
                        <div>
                          <p className="text-sm font-semibold text-gray-900">{item.event}</p>
                          <p className="text-xs text-gray-500">{item.time}</p>
                        </div>
                        <span className="text-xs font-semibold text-[#037cb4] bg-[#eff8ff] rounded-full px-3 py-1">Calendar</span>
                      </div>
                      {item.suggestions.length ? (
                        <div className="grid gap-3 sm:grid-cols-2">
                          {item.suggestions.map((suggestion) => (
                            <div key={suggestion.outfit_id} className="rounded-2xl border border-[#eef1f4] bg-[#f8fafc] p-4 text-xs text-gray-700">
                              <p className="font-semibold text-gray-900">Outfit #{suggestion.outfit_id}</p>
                              <p className="mt-1">Confidence: {suggestion.confidence}%</p>
                            </div>
                          ))}
                        </div>
                      ) : (
                        <p className="text-sm text-gray-500">No outfit suggestions available yet.</p>
                      )}
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="bg-white rounded-[24px] p-8 border border-gray-100 shadow-sm">
              <div className="flex items-center gap-4 mb-6">
                <div className="h-14 w-14 rounded-3xl bg-[#eff6ff] text-[#0c4a6e] flex items-center justify-center">
                  <CalendarDays className="w-6 h-6" />
                </div>
                <div>
                  <p className="text-xs uppercase tracking-[0.3em] text-[#64748b]">Calendar Sync</p>
                  <h3 className="text-xl font-semibold text-gray-900">Auto import events</h3>
                </div>
              </div>
              <p className="text-sm text-gray-500 leading-relaxed mb-6">
                Syncing will import calendar events and surface outfit recommendations from your connected schedule.
              </p>
              <div className="space-y-4 text-sm text-gray-600">
                <div className="flex items-start gap-3">
                  <span className="mt-1 text-[#037cb4]">•</span>
                  <span>Imported events are matched to outfit suggestions automatically.</span>
                </div>
                <div className="flex items-start gap-3">
                  <span className="mt-1 text-[#037cb4]">•</span>
                  <span>Use demo user ID until auth is implemented.</span>
                </div>
              </div>
            </div>
          </div>

        {/* Google Calendar Card */}
        <div className="bg-white rounded-[24px] p-8 border border-gray-100 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.06)] flex flex-col sm:flex-row sm:items-center justify-between gap-6 mb-12 transform hover:border-gray-200 transition-colors">
          <div className="flex items-center gap-6">
            <div className="w-[84px] h-[84px] bg-[#f8fafc] rounded-2xl flex items-center justify-center border border-gray-50 shadow-sm shrink-0">
              <svg viewBox="0 0 512 512" width="44" height="44" xmlns="http://www.w3.org/2000/svg">
                <path fill="#4285f4" d="M128 32v128h256V32z"/>
                <path fill="#34a853" d="M384 160v192h96V160z"/>
                <path fill="#fbbc04" d="M32 160v192h96V160z"/>
                <path fill="#ea4335" d="M128 352v128h256V352z"/>
                <path fill="#1a73e8" d="M128 160v192h256V160z"/>
                <rect width="180" height="110" x="166" y="201" fill="#fff" rx="20"/>
                <text x="256" y="280" fill="#1a73e8" fontFamily="Arial, sans-serif" fontSize="84" fontWeight="bold" textAnchor="middle">31</text>
              </svg>
            </div>
            <div>
              <h2 className="text-[22px] font-bold text-gray-900 mb-1">Google Calendar</h2>
              <p className="text-[#037cb4] font-semibold text-[15px] mb-3 hover:underline cursor-pointer">
                arihant@gmail.com
              </p>
              <div className="flex items-center gap-2">
                <div className="w-2.5 h-2.5 bg-[#22c55e] rounded-full shadow-[0_0_8px_rgba(34,197,94,0.6)]"></div>
                <span className="text-[11px] font-bold tracking-widest text-[#22c55e] uppercase">
                  Active Connection
                </span>
              </div>
            </div>
          </div>
          <button className="bg-[#111827] hover:bg-black text-white px-7 py-3 rounded-[12px] font-semibold text-sm transition-colors shadow-md">
            Disconnect
          </button>
        </div>

        {/* Preview Section Header */}
        <div className="flex items-center justify-between mb-6">
          <div className="flex items-center gap-3">
            <CalendarDays className="w-7 h-7 text-[#037cb4]" />
            <h2 className="text-[26px] font-bold text-gray-900">
              Preview: Your Week Ahead
            </h2>
          </div>
          <div className="flex items-center gap-2">
            <button className="w-10 h-10 rounded-full border border-gray-200 flex items-center justify-center bg-white text-gray-400 hover:text-gray-600 hover:border-gray-300 transition-colors shadow-sm">
              <ChevronLeft className="w-5 h-5" />
            </button>
            <button className="w-10 h-10 rounded-full border border-gray-200 flex items-center justify-center bg-white text-gray-600 hover:text-gray-900 hover:border-gray-300 transition-colors shadow-sm">
              <ChevronRight className="w-5 h-5" />
            </button>
          </div>
        </div>

        {/* Horizontal Week Container */}
        <div className="grid grid-cols-1 md:grid-cols-3 lg:grid-cols-5 gap-5">
          
          {/* Day 1 */}
          <div className="bg-white rounded-[24px] min-h-[460px] p-4 flex flex-col gap-4 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.04)] border border-gray-50">
            <div className="rounded-2xl bg-[#f0f9ff] border-l-4 border-[#037cb4] p-5 shadow-sm hover:-translate-y-0.5 transition-transform cursor-pointer">
              <h3 className="font-bold text-gray-900 text-[15px] leading-tight mb-1.5">StartUp TN Expo</h3>
              <p className="text-[12px] font-bold text-[#037cb4] mb-4">09:00 AM • Main Stage</p>
              
              <div className="flex items-center gap-2 text-[#037cb4] border-t border-[#037cb4]/10 pt-3">
                <HangerIcon className="w-4 h-4" />
                <span className="text-[11px] font-bold tracking-wide">Tuxedo Suggested</span>
              </div>
            </div>
          </div>

          {/* Day 2 */}
          <div className="bg-white rounded-[24px] min-h-[460px] p-4 flex flex-col gap-4 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.04)] border border-gray-50">
            
            <div className="rounded-2xl bg-white border border-[#e2e8f0] border-l-4 border-l-[#037cb4] p-5 shadow-sm hover:-translate-y-0.5 transition-transform cursor-pointer">
              <h3 className="font-bold text-gray-900 text-[15px] leading-tight mb-1.5">DhobiG Meeting</h3>
              <p className="text-[12px] font-bold text-[#037cb4] mb-1">11:30 AM • Zoom</p>
            </div>

            <div className="rounded-2xl bg-[#f0f9ff] border-l-4 border-[#037cb4] p-5 shadow-sm hover:-translate-y-0.5 transition-transform cursor-pointer">
              <h3 className="font-bold text-gray-900 text-[15px] leading-tight mb-1.5">Dinner at Macaw</h3>
              <p className="text-[12px] font-bold text-[#037cb4] mb-4">08:00 PM • OMR</p>
              
              <div className="flex items-center gap-2 text-[#037cb4] border-t border-[#037cb4]/10 pt-3">
                <HangerIcon className="w-4 h-4" />
                <span className="text-[11px] font-bold tracking-wide">Sophisticated Casual</span>
              </div>
            </div>
          </div>

          {/* Day 3 (Empty) */}
          <div className="bg-white rounded-[24px] min-h-[460px] p-4 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.04)] border border-gray-50">
          </div>

          {/* Day 4 */}
          <div className="bg-white rounded-[24px] min-h-[460px] p-4 flex flex-col gap-4 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.04)] border border-gray-50">
            <div className="rounded-2xl bg-[#f0f9ff] border-l-4 border-[#037cb4] p-5 shadow-sm mt-8 hover:-translate-y-0.5 transition-transform cursor-pointer">
              <h3 className="font-bold text-gray-900 text-[15px] leading-tight mb-1.5">Meeting with Abhi</h3>
              <p className="text-[12px] font-bold text-[#037cb4] mb-4">06:30 PM • Guindy</p>
              
              <div className="flex items-start gap-2 text-[#037cb4] border-t border-[#037cb4]/10 pt-3">
                <HangerIcon className="w-4 h-4 shrink-0 mt-0.5" />
                <span className="text-[11px] font-bold tracking-wide leading-tight">Smart Casual / Avant-Garde</span>
              </div>
            </div>
          </div>

          {/* Day 5 */}
          <div className="bg-white rounded-[24px] min-h-[460px] p-4 flex flex-col gap-4 shadow-[0_4px_24px_-12px_rgba(0,0,0,0.04)] border border-gray-50">
            <div className="rounded-2xl bg-[#f0fdf4] border-l-4 border-[#22c55e] p-5 shadow-sm mt-4 hover:-translate-y-0.5 transition-transform cursor-pointer">
              <h3 className="font-bold text-gray-900 text-[15px] leading-tight mb-1.5">Weekend Trip Depa...</h3>
              <p className="text-[12px] font-bold text-[#16a34a] mb-4">04:00 PM • JFK</p>
              
              <div className="flex items-center gap-2 text-[#16a34a] border-t border-[#22c55e]/20 pt-3">
                <HangerIcon className="w-4 h-4" />
                <span className="text-[11px] font-bold tracking-wide">Comfortable Travel Wear</span>
              </div>
            </div>
          </div>

        </div>

      </main>
    </div>
  )
}

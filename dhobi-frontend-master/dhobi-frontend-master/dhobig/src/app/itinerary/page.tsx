'use client'

import React, { useEffect, useState } from 'react'
import { fetchItinerary, type ItineraryDay } from '@/lib/api'

export default function ItineraryPage() {
  const [activeTab, setActiveTab] = useState<'itinerary' | 'packing' | 'suitcase' | 'forecast'>('itinerary')
  const [days, setDays] = useState<ItineraryDay[]>([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true

    const loadDays = async () => {
      setLoading(true)
      try {
        const response = await fetchItinerary(1)
        if (!mounted) return
        setDays(response.data)
        setError(null)
      } catch (err) {
        if (!mounted) return
        setError(err instanceof Error ? err.message : 'Unable to load itinerary')
      } finally {
        if (mounted) setLoading(false)
      }
    }

    loadDays()
    return () => {
      mounted = false
    }
  }, [])

  return (
    <div className="min-h-screen bg-[#f5f7fa]">


      <main className="mx-auto max-w-6xl px-6 py-10 grid gap-8 lg:grid-cols-[1.2fr_0.8fr]">
        <section>
          <div className="text-sm text-gray-500">Trips / Amalfi Coast</div>
          <div className="mt-2 flex flex-wrap items-center gap-4">
            <h1 className="text-3xl font-semibold text-gray-900">Summer in Positano</h1>
            <div className="flex items-center gap-3 text-xs text-gray-500">
              <span className="inline-flex items-center gap-1">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                  <rect x="3" y="4" width="18" height="18" rx="2" />
                  <path d="M16 2v4" />
                  <path d="M8 2v4" />
                </svg>
                Sept 15 - Sept 20
              </span>
              <span className="inline-flex items-center gap-1">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
                  <circle cx="12" cy="12" r="4" />
                  <path d="M12 2v3M12 19v3M4.22 4.22l2.12 2.12M17.66 17.66l2.12 2.12M2 12h3M19 12h3M4.22 19.78l2.12-2.12M17.66 6.34l2.12-2.12" />
                </svg>
                24°C Sunny
              </span>
            </div>
          </div>

          <div className="mt-6 flex flex-wrap gap-6 text-sm text-gray-500 border-b border-[#e7ebf0]">
            <button
              onClick={() => setActiveTab('itinerary')}
              className={
                activeTab === 'itinerary'
                  ? 'pb-3 border-b-2 border-[#0c6cff] text-[#0c6cff] font-semibold'
                  : 'pb-3 hover:text-gray-700'
              }
            >
              5-Day Itinerary
            </button>
            <button
              onClick={() => setActiveTab('packing')}
              className={
                activeTab === 'packing'
                  ? 'pb-3 border-b-2 border-[#0c6cff] text-[#0c6cff] font-semibold'
                  : 'pb-3 hover:text-gray-700'
              }
            >
              AI Packing List
            </button>
            <button
              onClick={() => setActiveTab('suitcase')}
              className={
                activeTab === 'suitcase'
                  ? 'pb-3 border-b-2 border-[#0c6cff] text-[#0c6cff] font-semibold'
                  : 'pb-3 hover:text-gray-700'
              }
            >
              Suitcase View
            </button>
            <button
              onClick={() => setActiveTab('forecast')}
              className={
                activeTab === 'forecast'
                  ? 'pb-3 border-b-2 border-[#0c6cff] text-[#0c6cff] font-semibold'
                  : 'pb-3 hover:text-gray-700'
              }
            >
              Weather Forecast
            </button>
          </div>

          <div className="mt-6">
            {activeTab === 'itinerary' ? (
              <div>
                <div className="flex items-center gap-2 text-sm font-semibold text-gray-700">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                    <path d="M4 7h16" />
                    <path d="M4 12h10" />
                    <path d="M4 17h7" />
                  </svg>
                  Daily Itinerary
                </div>

                <div className="mt-4 space-y-4">
                  {loading ? (
                    <div className="text-center py-16 text-gray-500">Loading itinerary…</div>
                  ) : error ? (
                    <div className="text-center py-16 text-red-500">{error}</div>
                  ) : days.length === 0 ? (
                    <div className="text-center py-16 text-gray-400">
                      <p className="text-lg font-semibold text-gray-900">No itinerary days found</p>
                      <p className="text-sm mt-2">Create a trip in the backend or add itinerary days to view them here.</p>
                    </div>
                  ) : (
                    days.map((day) => (
                      <div key={day.id} className="bg-white border border-[#eef1f4] rounded-2xl p-5 shadow-sm">
                        <div className="flex items-start gap-6">
                          <div className="text-center">
                            <div className="text-xs uppercase text-gray-400">Date</div>
                            <div className="text-xl font-semibold text-[#0c6cff]">{new Date(day.date).toLocaleDateString(undefined, { day: 'numeric', month: 'short' })}</div>
                          </div>
                          <div className="flex-1">
                            <h3 className="text-sm font-semibold text-gray-900">{day.title || 'Planned activity'}</h3>
                            <p className="text-sm text-gray-500 mt-1">{day.activity || 'No activity details available.'}</p>
                            <div className="mt-4 flex items-center gap-2 text-xs text-gray-500">
                              <span className="h-8 w-8 rounded-full border border-[#e7ebf0] flex items-center justify-center text-[#0c6cff]">
                                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
                                  <path d="M8 6h8" />
                                  <path d="M5 9h14" />
                                  <path d="M7 20h10" />
                                </svg>
                              </span>
                              Planned Activity
                              <span className="text-gray-700 font-semibold">{day.activity || 'Not available'}</span>
                            </div>
                          </div>
                        </div>
                      </div>
                    ))
                  )}
                </div>
              </div>
            ) : null}

            {activeTab === 'packing' ? (
              <div className="space-y-4">
                <div className="text-sm font-semibold text-gray-700">AI Packing List</div>
                <div className="bg-white border border-[#eef1f4] rounded-2xl p-5 shadow-sm">
                  <p className="text-sm text-gray-500">Your packing list is organized by category and trip length.</p>
                  <div className="mt-4 grid gap-3 sm:grid-cols-2">
                    <div className="rounded-xl border border-[#eef1f4] p-4 text-sm text-gray-600">Clothing (12)</div>
                    <div className="rounded-xl border border-[#eef1f4] p-4 text-sm text-gray-600">Footwear (4)</div>
                    <div className="rounded-xl border border-[#eef1f4] p-4 text-sm text-gray-600">Toiletries (8)</div>
                    <div className="rounded-xl border border-[#eef1f4] p-4 text-sm text-gray-600">Electronics (5)</div>
                  </div>
                </div>
              </div>
            ) : null}

            {activeTab === 'suitcase' ? (
              <div className="space-y-4">
                <div className="text-sm font-semibold text-gray-700">Suitcase View</div>
                <div className="bg-white border border-[#eef1f4] rounded-2xl p-5 shadow-sm">
                  <div className="grid grid-cols-2 gap-3 text-xs text-gray-500">
                    <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">Tops</div>
                    <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">Shoes</div>
                    <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">Linens</div>
                    <div className="rounded-xl border border-dashed border-[#0c6cff] bg-[#edf4ff] p-4 text-center text-[#0c6cff]">
                      +
                    </div>
                  </div>
                  <p className="mt-3 text-[11px] text-gray-400">Drag items to organize your virtual suitcase layout.</p>
                </div>
              </div>
            ) : null}

            {activeTab === 'forecast' ? (
              <div className="space-y-4">
                <div className="text-sm font-semibold text-gray-700">Weather Forecast</div>
                <div className="bg-white border border-[#eef1f4] rounded-2xl p-5 shadow-sm">
                  <div className="grid gap-4">
                    <div className="rounded-2xl border border-[#eef1f4] p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="text-xs uppercase tracking-[0.2em] text-gray-400">Sept 15 · Tue</p>
                          <p className="text-sm font-semibold text-gray-900">Sunny, clear skies</p>
                        </div>
                        <div className="text-right">
                          <p className="text-lg font-semibold text-gray-900">24° / 18°</p>
                          <p className="text-xs text-gray-500">Feels 25°</p>
                        </div>
                      </div>
                      <div className="mt-3 grid grid-cols-3 gap-3 text-xs text-gray-500">
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Precip: 5%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Humidity: 42%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Wind: 10 km/h</div>
                      </div>
                    </div>

                    <div className="rounded-2xl border border-[#eef1f4] p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="text-xs uppercase tracking-[0.2em] text-gray-400">Sept 16 · Wed</p>
                          <p className="text-sm font-semibold text-gray-900">Breezy, mild sun</p>
                        </div>
                        <div className="text-right">
                          <p className="text-lg font-semibold text-gray-900">22° / 17°</p>
                          <p className="text-xs text-gray-500">Feels 21°</p>
                        </div>
                      </div>
                      <div className="mt-3 grid grid-cols-3 gap-3 text-xs text-gray-500">
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Precip: 10%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Humidity: 48%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Wind: 18 km/h</div>
                      </div>
                    </div>

                    <div className="rounded-2xl border border-[#eef1f4] p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="text-xs uppercase tracking-[0.2em] text-gray-400">Sept 17 · Thu</p>
                          <p className="text-sm font-semibold text-gray-900">Clear afternoon</p>
                        </div>
                        <div className="text-right">
                          <p className="text-lg font-semibold text-gray-900">23° / 16°</p>
                          <p className="text-xs text-gray-500">Feels 23°</p>
                        </div>
                      </div>
                      <div className="mt-3 grid grid-cols-3 gap-3 text-xs text-gray-500">
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Precip: 8%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Humidity: 40%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Wind: 12 km/h</div>
                      </div>
                    </div>

                    <div className="rounded-2xl border border-[#eef1f4] p-4">
                      <div className="flex items-center justify-between">
                        <div>
                          <p className="text-xs uppercase tracking-[0.2em] text-gray-400">Sept 18 · Fri</p>
                          <p className="text-sm font-semibold text-gray-900">Light rain evening</p>
                        </div>
                        <div className="text-right">
                          <p className="text-lg font-semibold text-gray-900">21° / 15°</p>
                          <p className="text-xs text-gray-500">Feels 20°</p>
                        </div>
                      </div>
                      <div className="mt-3 grid grid-cols-3 gap-3 text-xs text-gray-500">
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Precip: 35%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Humidity: 55%</div>
                        <div className="rounded-xl bg-[#f5f7fa] px-3 py-2">Wind: 14 km/h</div>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            ) : null}
          </div>
        </section>

        <aside className="space-y-6">
          <div className="rounded-2xl bg-[#0a1b33] text-white p-5 shadow-sm">
            <div className="text-sm font-semibold">AI Packing Assistant</div>
            <div className="mt-4 space-y-3">
              <div className="flex items-center justify-between rounded-xl bg-white/10 px-3 py-2 text-xs">
                <span>Clothing (12 items)</span>
                <span className="text-[#6cc2ff]">AI Suggested</span>
              </div>
              <div className="flex items-center justify-between rounded-xl bg-white/10 px-3 py-2 text-xs">
                <span>Toiletries (8 items)</span>
                <span className="text-white/60">Optional</span>
              </div>
              <div className="flex items-center justify-between rounded-xl bg-white/10 px-3 py-2 text-xs">
                <span>Electronics (5 items)</span>
                <span className="text-white/60">Optional</span>
              </div>
            </div>
            <button className="mt-5 w-full rounded-xl bg-[#0c6cff] px-4 py-2 text-sm font-semibold">Generate Full List</button>
          </div>

          <div className="bg-white border border-[#eef1f4] rounded-2xl p-5 shadow-sm">
            <div className="text-sm font-semibold text-gray-700">Suitcase View</div>
            <div className="mt-4 grid grid-cols-2 gap-3 text-xs text-gray-500">
              <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">
                Tops
              </div>
              <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">
                Shoes
              </div>
              <div className="rounded-xl border border-dashed border-[#cfd6df] p-4 text-center">
                Linens
              </div>
              <div className="rounded-xl border border-dashed border-[#0c6cff] bg-[#edf4ff] p-4 text-center text-[#0c6cff]">
                +
              </div>
            </div>
            <p className="mt-3 text-[11px] text-gray-400">Drag items to organize your virtual suitcase layout.</p>
          </div>

          <div className="relative overflow-hidden rounded-2xl bg-white border border-[#eef1f4] shadow-sm">
            <div
              className="h-40 bg-cover bg-center"
              style={{
                backgroundImage:
                  'url(https://images.unsplash.com/photo-1507525428034-b723cf961d3e?q=80&w=1600&auto=format&fit=crop)'
              }}
            />
            <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent" />
            <div className="absolute bottom-4 left-4 text-white">
              <div className="text-[10px] uppercase tracking-[0.2em] text-white/70">Destination Map</div>
              <div className="text-sm font-semibold">Positano, Italy</div>
            </div>
          </div>
        </aside>
      </main>
    </div>
  )
}

'use client'

import React, { useState, useEffect, useRef } from 'react'
import { sendChatMessage } from '@/lib/api'

type Message = {
  role: 'user' | 'ai'
  text: string
}

const DEMO_USER_ID = 'demo'
const DEMO_TRIP_ID = 1

export default function ChatbotPage() {
  const [messages, setMessages] = useState<Message[]>([
    { role: 'ai', text: "Bonjour! I'm ready to help you style your looks. Paris in October can be unpredictable. What's on your itinerary so far?" }
  ])
  const [input, setInput] = useState('')
  const [loading, setLoading] = useState(false)
  const chatEndRef = useRef<HTMLDivElement>(null)

  const scrollToBottom = () => {
    chatEndRef.current?.scrollIntoView({ behavior: 'smooth' })
  }

  useEffect(() => {
    scrollToBottom()
  }, [messages])

  const handleSend = async () => {
    if (!input.trim() || loading) return

    const userMsg = input.trim()
    setInput('')
    setMessages(prev => [...prev, { role: 'user', text: userMsg }])
    setLoading(true)

    try {
      const res = await sendChatMessage(userMsg, {
        userId: DEMO_USER_ID,
        tripId: DEMO_TRIP_ID,
      })
      setMessages(prev => [...prev, { role: 'ai', text: res.data.reply }])
    } catch (err) {
      setMessages(prev => [...prev, { role: 'ai', text: "I'm sorry, I'm having trouble connecting right now. Please check your internet or API key." }])
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="min-h-screen bg-[radial-gradient(circle_at_top,_#ffffff_0%,_#f4f6f9_45%,_#eef2f7_100%)]">
      <main className="px-6 pb-10 md:px-8 pt-6">
        <div className="mx-auto max-w-6xl grid gap-8 lg:grid-cols-[1.15fr_0.85fr]">
          <section className="rounded-[30px] border border-white/60 bg-white/90 shadow-[0_20px_50px_-40px_rgba(15,23,42,0.6)] backdrop-blur flex flex-col h-[700px]">
            <div className="flex items-center justify-between px-6 py-5 border-b border-[#eef1f4]">
              <div>
                <h1 className="text-lg font-semibold text-gray-900 font-serif">DhobiAI Assistant</h1>
                <p className="text-xs text-[#38a169]">Active now • Fashion Expert</p>
              </div>
            </div>

            <div className="flex-1 overflow-y-auto px-6 py-6 space-y-6">
              {messages.map((msg, i) => (
                <div key={i} className={`flex items-start gap-3 ${msg.role === 'user' ? 'justify-end' : ''} chat-fade`}>
                  {msg.role === 'ai' && (
                    <div className="h-10 w-10 rounded-full bg-[#037cb4] text-white flex items-center justify-center font-semibold shadow-[0_8px_20px_-12px_rgba(3,124,180,0.9)] shrink-0">
                      <span>AI</span>
                    </div>
                  )}
                  <div className={`rounded-2xl px-4 py-3 text-sm max-w-[80%] shadow-sm ${
                    msg.role === 'user' 
                      ? 'bg-[#037cb4] text-white shadow-[0_18px_40px_-28px_rgba(3,124,180,0.95)]' 
                      : 'bg-[#f1f4f8] text-gray-700'
                  }`}>
                    {msg.text}
                  </div>
                  {msg.role === 'user' && (
                    <div className="h-10 w-10 rounded-full bg-[#e7ebf0] text-gray-500 flex items-center justify-center font-semibold shrink-0">
                      Me
                    </div>
                  )}
                </div>
              ))}
              {loading && (
                <div className="flex items-start gap-3 chat-fade">
                  <div className="h-10 w-10 rounded-full bg-[#037cb4] text-white flex items-center justify-center font-semibold shadow-[0_8px_20px_-12px_rgba(3,124,180,0.9)] animate-pulse">
                    <span>AI</span>
                  </div>
                  <div className="rounded-2xl bg-[#f1f4f8] px-4 py-3 text-sm text-gray-400">
                    Thinking...
                  </div>
                </div>
              )}
              <div ref={chatEndRef} />
            </div>

            <div className="px-6 pb-6">
              <form onSubmit={(e) => { e.preventDefault(); handleSend(); }} className="flex items-center gap-3 rounded-full border border-[#e3e8ef] bg-white px-4 py-3 shadow-sm focus-within:ring-2 focus-within:ring-[#037cb4]/20 transition-all">
                <button type="button" className="h-9 w-9 rounded-full border border-[#e7ebf0] bg-[#f7f9fc] flex items-center justify-center text-gray-400">+</button>
                <input
                  className="flex-1 bg-transparent text-sm text-gray-600 outline-none"
                  placeholder="Ask DhobiAI about your look..."
                  value={input}
                  onChange={(e) => setInput(e.target.value)}
                  disabled={loading}
                />
                <button 
                  type="submit" 
                  disabled={loading || !input.trim()}
                  className="h-9 w-9 rounded-full bg-[#037cb4] text-white flex items-center justify-center shadow-[0_14px_30px_-20px_rgba(3,124,180,0.9)] disabled:opacity-50"
                >
                  ▶
                </button>
              </form>
            </div>
          </section>

          <aside className="space-y-6">
            <div className="rounded-[24px] border border-white/60 bg-white/90 p-5 shadow-[0_18px_45px_-35px_rgba(15,23,42,0.5)] backdrop-blur">
              <div className="flex items-center justify-between mb-3">
                <h2 className="text-sm font-semibold text-gray-700">Recommended Outfit</h2>
              </div>
              <div
                className="h-40 rounded-2xl bg-cover bg-center shadow-[inset_0_-40px_80px_-40px_rgba(0,0,0,0.6)]"
                style={{
                  backgroundImage:
                    'url(https://images.unsplash.com/photo-1502602898657-3e91760cbb34?q=80&w=1600&auto=format&fit=crop)'
                }}
              />
              <div className="mt-3 inline-flex items-center gap-2 rounded-full border border-[#e7ebf0] px-3 py-1 text-[11px] font-semibold text-gray-600">
                <span className="h-2 w-2 rounded-full bg-[#037cb4]" />
                Based on your style
              </div>
            </div>

            <div className="rounded-[24px] border border-white/60 bg-white/90 p-5 shadow-[0_18px_45px_-35px_rgba(15,23,42,0.5)] backdrop-blur">
              <h3 className="text-sm font-semibold text-gray-700">Quick Suggetions</h3>
              <div className="mt-4 flex flex-wrap gap-2">
                {['What to wear today?', 'Packing for 3 days', 'Formal dinner look'].map(s => (
                  <button key={s} onClick={() => setInput(s)} className="rounded-full border border-[#e7ebf0] bg-white px-4 py-2 text-xs font-semibold text-gray-600 hover:border-[#037cb4] hover:text-[#037cb4] transition-all">
                    {s}
                  </button>
                ))}
              </div>
            </div>
          </aside>
        </div>
      </main>
      <style jsx global>{`
        @import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600&family=Playfair+Display:wght@600&display=swap');
        body { font-family: 'Space Grotesk', sans-serif; }
        .chat-fade { animation: chatFade 0.4s ease both; }
        @keyframes chatFade {
          from { opacity: 0; transform: translateY(10px); }
          to { opacity: 1; transform: translateY(0); }
        }
      `}</style>
    </div>
  )
}

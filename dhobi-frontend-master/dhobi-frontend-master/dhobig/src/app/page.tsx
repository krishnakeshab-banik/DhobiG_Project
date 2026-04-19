'use client'

import React from 'react'
import { Play } from 'lucide-react'

export default function Home() {
  return (
    <div className="min-h-screen bg-white">


      {/* Hero Section */}
      <section className="px-8 py-40 my-16 flex items-center justify-center gap-20 max-w-5xl mx-auto">
        <h1 className="text-6xl font-semibold tracking-tight text-gray-900 shrink-0 leading-[1.05]">
          Good Morning,<br />
          <span className="text-[#037cb4]">Arihant</span>
        </h1>
        <div className="flex flex-col">
          <p className="text-gray-500 text-lg leading-relaxed mb-8 max-w-lg">
            Experience the future of fashion with AI-driven outfit curation and digital twin technology. Tailored precisely to your measurements.
          </p>
          <div className="flex gap-4">
            <button onClick={() => window.location.href = '/onboarding'} className="bg-[#037cb4] text-white px-8 py-3 rounded-full hover:bg-[#037cb4] font-medium shadow-sm">
              Get Started
            </button>
            <a href="https://www.youtube.com/watch?v=g5B2VtoXAEY" target="_blank" rel="noopener noreferrer" className="flex items-center gap-2 text-[#037cb4] hover:text-[#037cb4] font-medium">
              <Play size={20} />
              Watch the Film
            </a>
          </div>
        </div>
      </section>

      {/* Trusted By Section */}
      <section className="px-8 py-12 border-y">
        <p className="text-center text-gray-500 text-sm font-medium mb-8">TRUSTED BY TOP COLLAGES IN INDIA</p>
        <div className="flex justify-center items-center gap-12 flex-wrap">
          <span className="text-gray-700 font-semibold">VOGUE</span>
          <span className="text-gray-700 font-semibold">ELLE</span>
          <span className="text-gray-700 font-semibold">GQ</span>
          <span className="text-gray-700 font-semibold">BAZAAR</span>
          <span className="text-gray-700 font-semibold">NYLON</span>
        </div>
      </section>


      {/* Virtual Try Section */}
      <section className="bg-[linear-gradient(135deg,#037cb4_0%,#0b4f7a_70%,#0a2a3f_100%)] text-white px-8 py-20 relative overflow-hidden">
        {/* Bottom fade */}
        <div className="absolute bottom-0 left-0 right-0 h-48 bg-gradient-to-t from-white via-white/60 to-transparent pointer-events-none z-10" />
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold mb-4">Virtual Try-On</h2>
          <p className="text-gray-400 max-w-2xl mx-auto">
            Visualize your next look with accurate precision using our digital twin technology. No more sizing guesswork.
          </p>
        </div>

        <div className="grid md:grid-cols-2 gap-8">
          <div
            className="relative rounded-3xl overflow-hidden h-96 bg-gray-800 group cursor-pointer"
            style={{
              backgroundImage: 'url(https://www.malaymail.com/uploads/imported_images/2020/2020-09/snapchat_avatars_260920.jpg)',
              backgroundSize: 'cover',
              backgroundPosition: 'center'
            }}
          >
            <div className="absolute inset-0 bg-gradient-to-b from-transparent via-black/30 to-black flex flex-col justify-end p-6">
              <span className="bg-[#037cb4] text-white px-3 py-1 rounded text-xs font-medium w-fit mb-3">BEST SELLING</span>
              <h3 className="text-2xl font-bold">Digital Twin Avatar</h3>
              <p className="text-gray-300 text-sm">See yourself in clothes before purchase</p>
            </div>
          </div>

          <div
            className="relative rounded-3xl overflow-hidden h-96 bg-gray-800 group cursor-pointer"
            style={{
              backgroundImage: 'url(https://hips.hearstapps.com/hmg-prod/images/mhl-mens-cloth-huckberry-749-67c1ded533637.jpg?crop=0.213xw:0.426xh;0.402xw,0.135xh&resize=1120:*)',
              backgroundSize: 'cover',
              backgroundPosition: 'center'
            }}
          >
            <div className="absolute inset-0 bg-gradient-to-b from-transparent via-black/30 to-black flex flex-col justify-end p-6">
              <button className="absolute top-4 right-4 bg-gray-700 hover:bg-gray-600 p-2 rounded-full">
                <X size={20} />
              </button>
              <h3 className="text-2xl font-bold">Realistic Visualization</h3>
              <p className="text-gray-300 text-sm">See items in a room context to help your decision</p>
            </div>
          </div>
        </div>
      </section>

      {/* Smart Wardrobe Section */}
      <section className="px-8 py-20 grid md:grid-cols-2 gap-12 items-center">
        <div>
          <div className="inline-flex items-center rounded-full border border-[#d7e6f5] text-[#037cb4] px-4 py-1 text-xs font-semibold mb-5">
            Smart Care
          </div>
          <h2 className="text-4xl font-bold text-gray-900 mb-6">Smart Wardrobe & Laundry</h2>
          <p className="text-gray-600 text-lg mb-10 max-w-xl">
            Standardize how you care for your outfit. Manage instructions for the entire household and for all dimensions the perfect wash cycle for every fabric.
          </p>
          <div className="grid gap-5">
            <div className="rounded-3xl border border-[#e7ebf0] bg-white p-5 shadow-sm">
              <div className="flex items-center gap-4">
                <div className="h-10 w-10 rounded-xl border border-[#d7e6f5] text-[#037cb4] flex items-center justify-center text-sm font-semibold">
                  01
                </div>
                <div>
                  <h3 className="font-semibold text-gray-900 mb-1">Roommate Management</h3>
                  <p className="text-gray-600 text-sm">Manage instructions and duties for the entire family.</p>
                </div>
              </div>
            </div>
            <div className="rounded-3xl border border-[#e7ebf0] bg-white p-5 shadow-sm">
              <div className="flex items-center gap-4">
                <div className="h-10 w-10 rounded-xl border border-[#d7e6f5] text-[#037cb4] flex items-center justify-center text-sm font-semibold">
                  02
                </div>
                <div>
                  <h3 className="font-semibold text-gray-900 mb-1">Automated Wash Cycles</h3>
                  <p className="text-gray-600 text-sm">Get wash tips that match what's right for every outfit.</p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div className="relative rounded-[32px] border border-[#e7ebf0] bg-[#f7f9fc] p-8 shadow-sm">
          <div
            className="h-72 rounded-3xl border border-[#edf1f6]"
            style={{
              backgroundImage: 'url(https://emberhomewares.com.au/cdn/shop/collections/V445-C470491-94280-03.jpg?v=1744675482&width=1296)',
              backgroundSize: 'cover',
              backgroundPosition: 'center'
            }}
          />
          <div className="absolute -left-4 top-10 bg-white rounded-3xl border border-[#e7ebf0] px-4 py-3 shadow-sm">
            <div className="text-xs text-gray-500">Eco Savings</div>
            <div className="text-sm font-semibold text-gray-900">24% Less Water</div>
          </div>
        </div>
      </section>

      {/* CTA Section */}
      <section className="relative overflow-hidden px-8 py-20 rounded-[32px] mx-8 mb-20 bg-[linear-gradient(135deg,#037cb4_0%,#0b4f7a_70%,#0a2a3f_100%)] text-white">
        <div className="absolute -top-20 -right-16 h-56 w-56 rounded-full bg-white/10 blur-2xl" />
        <div className="absolute -bottom-24 -left-20 h-72 w-72 rounded-full bg-white/10 blur-3xl" />
        <div className="relative text-center max-w-3xl mx-auto">
          <p className="text-xs uppercase tracking-[0.3em] text-white/70 mb-4">Style unlocked</p>
          <h2 className="text-4xl md:text-5xl font-semibold mb-5 leading-tight">
            Ready to elevate your<br />personal style
          </h2>
          <p className="text-white/80 mb-8 text-lg">
            Join the fashion revolution today and experience the power of AI styling.
          </p>
          <div className="flex items-center justify-center gap-4">
            <button className="bg-white text-[#037cb4] px-8 py-3 rounded-full hover:bg-white/90 font-semibold">
              Start Your Free Trial
            </button>
            <button className="border border-white/50 px-8 py-3 rounded-full hover:border-white hover:bg-white/10 font-semibold">
              See how it works
            </button>
          </div>
        </div>
      </section>


    </div>
  )
}

// Icon component for close button
function X({ size }: { size: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
      <line x1="18" y1="6" x2="6" y2="18"></line>
      <line x1="6" y1="6" x2="18" y2="18"></line>
    </svg>
  )
}

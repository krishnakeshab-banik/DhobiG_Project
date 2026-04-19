'use client'

import { usePathname } from 'next/navigation'
import Link from 'next/link'

const NAV_LINKS = [
  { href: '/', label: 'Home' },
  { href: '/chatbot', label: 'Chatbot' },
  { href: '/wardrobe', label: 'Wardrobe' },
  { href: '/itinerary', label: 'Itinerary' },
  { href: '/social', label: 'Feed' },
  { href: '/social-hub', label: 'Social' },
  { href: '/sync', label: 'Sync' },
  { href: '/favorites', label: 'Favorites' },
  { href: '/onboarding', label: 'Onboarding' },
]

export default function Navbar() {
  const pathname = usePathname()

  return (
    <header className="px-8 py-6">
      <div className="mx-auto max-w-6xl flex items-center justify-between rounded-full border border-[#e7ebf0] bg-white/90 px-6 py-3 shadow-sm backdrop-blur">
        <div className="flex items-center gap-3">
          <Link href="/">
            <img
              src="https://www.dhobig.com/assets/img/dg-logo-white.png"
              alt="Dhobi logo"
              className="h-9 w-auto"
            />
          </Link>
        </div>

        <nav className="hidden md:flex items-center gap-8 text-sm font-medium text-gray-600">
          {NAV_LINKS.map(({ href, label }) => (
            <Link
              key={href}
              href={href}
              className={
                pathname === href
                  ? 'text-[#037cb4] font-semibold'
                  : 'hover:text-[#037cb4]'
              }
            >
              {label}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-3">
          <Link href="/signin" className="rounded-full border border-[#d7e6f5] px-4 py-2 text-sm font-medium text-[#037cb4] hover:bg-[#f1f7fc]">
            Sign In
          </Link>
          <Link
            href="/onboarding"
            className="bg-[#037cb4] text-white px-5 py-2 rounded-full hover:bg-[#026b9c] text-sm font-medium"
          >
            Get Started
          </Link>
        </div>
      </div>
    </header>
  )
}

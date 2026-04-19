'use client'

import React, { useEffect, useMemo, useState } from 'react'
import { Heart, SlidersHorizontal } from 'lucide-react'
import { fetchFavorites, type Cloth } from '@/lib/api'

const getDaysSince = (label: string) => {
  const normalized = label.toLowerCase()

  if (normalized.includes('today')) {
    return 0
  }

  if (normalized.includes('yesterday')) {
    return 1
  }

  const valueMatch = normalized.match(/\d+/)
  if (!valueMatch) {
    return 0
  }

  const value = Number(valueMatch[0])

  if (normalized.includes('month')) {
    return value * 30
  }

  if (normalized.includes('week')) {
    return value * 7
  }

  return value
}

const isWashDue = (lastWashed: string) => getDaysSince(lastWashed) >= 14

export default function FavoritesPage() {
  const [favorites, setFavorites] = useState<Cloth[]>([])
  const [activeTab, setActiveTab] = useState('All')
  const [isNewCollectionOpen, setIsNewCollectionOpen] = useState(false)
  const [isFilterOpen, setIsFilterOpen] = useState(false)
  const [selectedBrand, setSelectedBrand] = useState('All')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true
    const loadFavorites = async () => {
      setLoading(true)
      try {
        const response = await fetchFavorites()
        if (!mounted) return
        setFavorites(response.data)
        setError(null)
      } catch (err) {
        if (!mounted) return
        setError(err instanceof Error ? err.message : 'Unable to load favorites')
      } finally {
        if (mounted) setLoading(false)
      }
    }

    loadFavorites()
    return () => {
      mounted = false
    }
  }, [])

  const categories = useMemo(
    () => ['All', ...Array.from(new Set(favorites.map((cloth) => cloth.category))).sort()],
    [favorites]
  )

  const brands = useMemo(
    () => ['All', ...Array.from(new Set(favorites.map((cloth) => cloth.brand))).sort()],
    [favorites]
  )

  const filteredFavorites = useMemo(
    () =>
      favorites.filter((cloth) => {
        const categoryMatch = activeTab === 'All' || cloth.category === activeTab
        const brandMatch = selectedBrand === 'All' || cloth.brand === selectedBrand
        return categoryMatch && brandMatch
      }),
    [activeTab, favorites, selectedBrand]
  )

  return (
    <div className="min-h-screen bg-white">
      <section className="px-8 pt-4">
        <div className="mx-auto max-w-6xl">
          <p className="text-sm text-gray-500">
            Your curated selection of style inspiration and high-quality wardrobe essentials.
          </p>
          <h1 className="mt-2 text-3xl font-semibold text-gray-900">Favorites</h1>
        </div>
      </section>

      <section className="px-8 pb-8 pt-6">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center gap-3 text-sm text-gray-500">
          {categories.map((tab) => (
            <button
              key={tab}
              onClick={() => setActiveTab(tab)}
              className={`rounded-full px-4 py-2 transition ${
                activeTab === tab
                  ? 'bg-[#037cb4] text-white shadow-sm'
                  : 'border border-[#e7ebf0] text-gray-600 hover:border-[#037cb4] hover:text-[#037cb4]'
              }`}
            >
              {tab}
            </button>
          ))}
        </div>
      </section>

      <section className="px-8 pb-20">
        <div className="mx-auto max-w-6xl">
          {loading ? (
            <div className="text-center py-24 text-gray-500">Loading favorites…</div>
          ) : error ? (
            <div className="text-center py-24 text-red-500">{error}</div>
          ) : filteredFavorites.length === 0 ? (
            <div className="text-center py-24 text-gray-400">
              <p className="text-5xl mb-4">💙</p>
              <p className="text-lg font-semibold text-gray-600">No favorite items yet</p>
              <p className="text-sm mt-1">Add items to favorites from your wardrobe to populate this view.</p>
            </div>
          ) : (
            <div className="grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
              {filteredFavorites.map((cloth) => (
                <article
                  key={cloth.id}
                  className="group overflow-hidden rounded-3xl border border-[#e7ebf0] bg-white shadow-sm"
                >
                  <div className="relative aspect-[3/4] bg-[#f7f9fc]">
                    <img src={cloth.image} alt={cloth.name} className="h-full w-full object-cover" />
                    {isWashDue(cloth.lastWashed ?? '') ? (
                      <span className="absolute left-3 top-3 rounded-full bg-[#ffe9da] px-3 py-1 text-[11px] font-semibold text-[#b45309]">
                        Wash due
                      </span>
                    ) : null}
                    <button className="absolute right-3 top-3 flex h-9 w-9 items-center justify-center rounded-full bg-white text-[#037cb4] shadow-sm">
                      <Heart size={16} className="fill-current" />
                    </button>
                  </div>
                  <div className="p-4">
                    <h3 className="text-sm font-semibold text-gray-900">{cloth.name}</h3>
                    <p className="text-xs text-gray-500">{cloth.brand}</p>
                    <div className="mt-3 flex flex-wrap gap-2 text-[11px] font-semibold text-gray-500">
                      <span className="rounded-full border border-[#e7ebf0] bg-[#f7f9fc] px-3 py-1">
                        Last worn: {cloth.lastWorn}
                      </span>
                      <span className="rounded-full border border-[#e7ebf0] bg-[#f7f9fc] px-3 py-1">
                        Last washed: {cloth.lastWashed}
                      </span>
                    </div>
                    <div className="mt-3 flex flex-wrap gap-2 text-[11px] font-semibold text-gray-500">
                      <span className="rounded-full border border-[#e7ebf0] bg-white px-3 py-1">{cloth.color}</span>
                      <span className="rounded-full border border-[#e7ebf0] bg-white px-3 py-1">{cloth.fabric}</span>
                    </div>
                  </div>
                </article>
              ))}
            </div>
          )}
        </div>
      </section>

      {isNewCollectionOpen ? (
        <div className="fixed inset-0 z-40 flex items-center justify-center bg-black/40 px-6">
          <div className="w-full max-w-lg rounded-3xl bg-white p-6 shadow-xl">
            <div className="flex items-center justify-between">
              <h2 className="text-xl font-semibold text-gray-900">Create new collection</h2>
              <button
                onClick={() => setIsNewCollectionOpen(false)}
                className="rounded-full border border-[#e7ebf0] px-3 py-1 text-xs font-semibold text-gray-500 hover:bg-[#f7f9fc]"
              >
                Close
              </button>
            </div>
            <p className="mt-2 text-sm text-gray-500">
              Group favorites into a fresh collection so it is easy to share or plan outfits.
            </p>
            <div className="mt-5 space-y-4">
              <label className="block text-sm font-semibold text-gray-700">
                Collection name
                <input
                  type="text"
                  placeholder="Summer Capsule"
                  className="mt-2 w-full rounded-2xl border border-[#e7ebf0] px-4 py-3 text-sm text-gray-700 focus:border-[#037cb4] focus:outline-none"
                />
              </label>
              <label className="block text-sm font-semibold text-gray-700">
                Category
                <select className="mt-2 w-full rounded-2xl border border-[#e7ebf0] px-4 py-3 text-sm text-gray-700 focus:border-[#037cb4] focus:outline-none">
                  {categories.map((tab) => (
                    <option key={tab} value={tab}>
                      {tab}
                    </option>
                  ))}
                </select>
              </label>
              <label className="block text-sm font-semibold text-gray-700">
                Notes
                <textarea
                  rows={3}
                  placeholder="Add a vibe, color story, or occasion..."
                  className="mt-2 w-full resize-none rounded-2xl border border-[#e7ebf0] px-4 py-3 text-sm text-gray-700 focus:border-[#037cb4] focus:outline-none"
                />
              </label>
            </div>
            <div className="mt-6 flex items-center justify-end gap-3">
              <button
                onClick={() => setIsNewCollectionOpen(false)}
                className="rounded-full border border-[#d7e6f5] px-5 py-2 text-sm font-medium text-[#037cb4] hover:bg-[#f1f7fc]"
              >
                Cancel
              </button>
              <button
                onClick={() => setIsNewCollectionOpen(false)}
                className="rounded-full bg-[#037cb4] px-5 py-2 text-sm font-semibold text-white hover:bg-[#037cb4]"
              >
                Create collection
              </button>
            </div>
          </div>
        </div>
      ) : null}

      {isFilterOpen ? (
        <div className="fixed inset-0 z-40 flex items-center justify-center bg-black/40 px-6">
          <div className="w-full max-w-md rounded-3xl bg-white p-6 shadow-xl">
            <div className="flex items-center justify-between">
              <h2 className="text-xl font-semibold text-gray-900">Filter favorites</h2>
              <button
                onClick={() => setIsFilterOpen(false)}
                className="rounded-full border border-[#e7ebf0] px-3 py-1 text-xs font-semibold text-gray-500 hover:bg-[#f7f9fc]"
              >
                Close
              </button>
            </div>
            <p className="mt-2 text-sm text-gray-500">
              Narrow down the current category by brand.
            </p>
            <div className="mt-5 space-y-4">
              <label className="block text-sm font-semibold text-gray-700">
                Brand
                <select
                  value={selectedBrand}
                  onChange={(event) => setSelectedBrand(event.target.value)}
                  className="mt-2 w-full rounded-2xl border border-[#e7ebf0] px-4 py-3 text-sm text-gray-700 focus:border-[#037cb4] focus:outline-none"
                >
                  {brands.map((brand) => (
                    <option key={brand} value={brand}>
                      {brand}
                    </option>
                  ))}
                </select>
              </label>
            </div>
            <div className="mt-6 flex items-center justify-end gap-3">
              <button
                onClick={() => {
                  setSelectedBrand('All')
                }}
                className="rounded-full border border-[#d7e6f5] px-5 py-2 text-sm font-medium text-[#037cb4] hover:bg-[#f1f7fc]"
              >
                Reset
              </button>
              <button
                onClick={() => setIsFilterOpen(false)}
                className="rounded-full bg-[#037cb4] px-5 py-2 text-sm font-semibold text-white hover:bg-[#037cb4]"
              >
                Apply filters
              </button>
            </div>
          </div>
        </div>
      ) : null}
    </div>
  )
}

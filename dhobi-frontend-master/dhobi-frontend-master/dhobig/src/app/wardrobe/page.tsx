'use client'

import React, { useEffect, useMemo, useState } from 'react'
import { Heart, ShoppingBag, Search, Grid3X3, LayoutList, Sparkles, X } from 'lucide-react'
import { fetchWardrobe, toggleBasket, toggleFavorite, type Cloth, deleteCloth } from '@/lib/api'

function WornBadge({ lastWorn }: { lastWorn: string }) {
  const urgent = lastWorn.includes('Today') || lastWorn.includes('Yesterday') || lastWorn.includes('1 day')
  const recent = lastWorn.includes('2 days') || lastWorn.includes('3 days')
  const color = urgent
    ? 'bg-emerald-500/20 text-emerald-300 border-emerald-500/30'
    : recent
    ? 'bg-amber-500/20 text-amber-300 border-amber-500/30'
    : 'bg-white/10 text-white/70 border-white/20'
  return (
    <span className={`rounded-full border px-2.5 py-0.5 text-[10px] font-semibold ${color}`}>
      {lastWorn}
    </span>
  )
}

export default function WardrobePage() {
  const [clothes, setClothes] = useState<Cloth[]>([])
  const [activeCloth, setActiveCloth] = useState<Cloth | null>(null)
  const [isModalVisible, setIsModalVisible] = useState(false)
  const [activeCategory, setActiveCategory] = useState('All')
  const [search, setSearch] = useState('')
  const [compact, setCompact] = useState(false)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  const CATEGORIES = useMemo(
    () => ['All', ...Array.from(new Set(clothes.map((c) => c.category)))],
    [clothes]
  )

  useEffect(() => {
    let mounted = true

    const loadWardrobe = async () => {
      setLoading(true)
      try {
        const response = await fetchWardrobe()
        if (!mounted) return
        setClothes(response.data)
        setError(null)
      } catch (err) {
        if (!mounted) return
        setError(err instanceof Error ? err.message : 'Unable to load wardrobe')
      } finally {
        if (mounted) setLoading(false)
      }
    }

    loadWardrobe()
    return () => {
      mounted = false
    }
  }, [])

  useEffect(() => {
    if (activeCloth) setIsModalVisible(true)
  }, [activeCloth])

  const closeModal = () => {
    setIsModalVisible(false)
    setTimeout(() => setActiveCloth(null), 200)
  }

  const handleToggleFavorite = async (id: string) => {
    try {
      const response = await toggleFavorite(id)
      setClothes((current) =>
        current.map((cloth) =>
          cloth.id === id ? { ...cloth, isFavorite: response.data.isFavorite } : cloth
        )
      )
    } catch (err) {
      console.error(err)
    }
  }

  const handleAddToBasket = async (id: string) => {
    try {
      const response = await toggleBasket(id)
      setClothes((current) =>
        current.map((cloth) =>
          cloth.id === id ? { ...cloth, inBasket: response.data.inBasket } : cloth
        )
      )
    } catch (err) {
      console.error(err)
    }
  }

  const handleDeleteCloth = async (clothId: string) => {
    if (!confirm('Are you sure you want to delete this item? This action cannot be undone.')) {
      return
    }

    try {
      await deleteCloth(clothId)
      setClothes((current) => current.filter((cloth) => cloth.id !== clothId))
      closeModal()
    } catch (err) {
      console.error(err)
      alert('Failed to delete item. Please try again.')
    }
  }

  const filtered = useMemo(() => {
    return clothes.filter((cloth) => {
      const matchCat = activeCategory === 'All' || cloth.category === activeCategory
      const q = search.toLowerCase()
      const matchSearch = !q || cloth.name.toLowerCase().includes(q) || cloth.brand.toLowerCase().includes(q)
      return matchCat && matchSearch
    })
  }, [activeCategory, clothes, search])

  const basket = useMemo(() => clothes.filter((cloth) => cloth.inBasket), [clothes])

  return (
    <div className="min-h-screen bg-[#f7f9fc]">
      <section className="bg-[linear-gradient(135deg,#037cb4_0%,#0b4f7a_70%,#0a2a3f_100%)] px-8 pt-14 pb-20 relative overflow-hidden">
        <div className="absolute -top-10 -right-10 h-48 w-48 rounded-full bg-white/10 blur-2xl pointer-events-none" />
        <div className="absolute -bottom-16 -left-12 h-64 w-64 rounded-full bg-white/10 blur-3xl pointer-events-none" />
        <div className="relative max-w-6xl mx-auto">
          <div className="inline-flex items-center gap-1.5 rounded-full border border-white/20 bg-white/10 px-3 py-1 text-[11px] font-semibold tracking-[0.2em] text-white/80 mb-5">
            <Sparkles size={11} /> VIRTUAL WARDROBE
          </div>
          <h1 className="text-4xl md:text-5xl font-semibold tracking-tight text-white mb-3 leading-tight">
            Your digital closet,<br />
            <span className="text-white/70">synced live.</span>
          </h1>
          <p className="text-white/60 text-base mb-8 max-w-lg">
            {clothes.length} items across {CATEGORIES.length - 1} categories — all in one place.
          </p>

          <div className="flex flex-wrap gap-3">
            {[
              { label: 'Total Items', value: clothes.length },
              { label: 'Favourited', value: clothes.filter((c) => c.isFavorite).length },
              { label: 'In Basket', value: clothes.filter((c) => c.inBasket).length },
              { label: 'Categories', value: CATEGORIES.length - 1 },
            ].map(({ label, value }) => (
              <div key={label} className="rounded-2xl border border-white/15 bg-white/10 px-5 py-3 backdrop-blur-sm">
                <p className="text-2xl font-semibold text-white">{value}</p>
                <p className="text-[11px] text-white/60 font-medium mt-0.5">{label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section className="max-w-6xl mx-auto px-8 -mt-6 relative z-10">
        <div className="rounded-[24px] border border-[#e7ebf0] bg-white shadow-sm px-5 py-4 flex flex-col md:flex-row gap-4 items-start md:items-center justify-between">
          <div className="relative flex-1 max-w-sm">
            <Search size={15} className="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400" />
            <input
              type="text"
              value={search}
              onChange={(e) => setSearch(e.target.value)}
              placeholder="Search by name or brand…"
              className="w-full rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] pl-9 pr-4 py-2.5 text-sm text-gray-900 placeholder-gray-400 outline-none focus:border-[#037cb4] focus:ring-2 focus:ring-[#037cb4]/20 transition"
            />
          </div>

          <div className="flex flex-wrap gap-2">
            {CATEGORIES.map((cat) => (
              <button
                key={cat}
                onClick={() => setActiveCategory(cat)}
                className={`rounded-full px-4 py-1.5 text-xs font-semibold transition ${
                  activeCategory === cat
                    ? 'bg-[#037cb4] text-white shadow-sm'
                    : 'border border-[#e7ebf0] text-gray-600 hover:border-[#037cb4] hover:text-[#037cb4]'
                }`}
              >
                {cat}
              </button>
            ))}
          </div>

          <div className="flex items-center gap-1 rounded-xl border border-[#e7ebf0] p-1">
            <button
              onClick={() => setCompact(false)}
              className={`rounded-lg p-1.5 transition ${!compact ? 'bg-[#037cb4] text-white' : 'text-gray-400 hover:text-gray-600'}`}
            >
              <Grid3X3 size={14} />
            </button>
            <button
              onClick={() => setCompact(true)}
              className={`rounded-lg p-1.5 transition ${compact ? 'bg-[#037cb4] text-white' : 'text-gray-400 hover:text-gray-600'}`}
            >
              <LayoutList size={14} />
            </button>
          </div>
        </div>
      </section>

      <div className="max-w-6xl mx-auto px-8 mt-6 mb-3">
        <p className="text-xs font-semibold text-gray-400 tracking-[0.15em]">
          SHOWING {filtered.length} ITEM{filtered.length !== 1 ? 'S' : ''}
          {activeCategory !== 'All' ? ` IN ${activeCategory.toUpperCase()}` : ''}
        </p>
      </div>

      <section className="max-w-6xl mx-auto px-8 pb-20">
        {loading ? (
          <div className="text-center py-24 text-gray-500">Loading wardrobe…</div>
        ) : error ? (
          <div className="text-center py-24 text-red-500">{error}</div>
        ) : filtered.length === 0 ? (
          <div className="text-center py-24 text-gray-400">
            <p className="text-5xl mb-4">👗</p>
            <p className="text-lg font-semibold text-gray-600">No items found</p>
            <p className="text-sm mt-1">Try a different search or category</p>
          </div>
        ) : compact ? (
          <div className="flex flex-col gap-3">
            {filtered.map((cloth) => {
              const isFavorite = cloth.isFavorite ?? false
              const inBasket = cloth.inBasket ?? false
              return (
                <div
                  key={cloth.id}
                  onClick={() => setActiveCloth(cloth)}
                  className="group flex items-center gap-4 rounded-[20px] border border-[#e7ebf0] bg-white p-4 shadow-sm hover:border-[#037cb4]/40 hover:shadow-md transition cursor-pointer"
                >
                  <div
                    className="h-16 w-16 rounded-2xl shrink-0 bg-gray-200"
                    style={{ backgroundImage: `url(${cloth.image})`, backgroundSize: 'cover', backgroundPosition: 'center' }}
                  />
                  <div className="flex-1 min-w-0">
                    <p className="text-[10px] font-semibold tracking-[0.2em] text-[#037cb4] mb-0.5">{cloth.category}</p>
                    <h3 className="text-sm font-semibold text-gray-900 truncate">{cloth.name}</h3>
                    <p className="text-xs text-gray-500">{cloth.brand} · {cloth.color} · {cloth.fabric}</p>
                  </div>
                  <div className="flex flex-col items-end gap-2 shrink-0">
                    <div className="flex gap-1 text-[10px] text-gray-400">
                      <span className="rounded-full border border-[#e7ebf0] bg-[#f7f9fc] px-2 py-0.5">worn {cloth.lastWorn}</span>
                    </div>
                    <div className="flex gap-2">
                      <button
                        onClick={(e) => { e.stopPropagation(); handleToggleFavorite(cloth.id) }}
                        className={`h-8 w-8 rounded-full flex items-center justify-center border transition ${
                          isFavorite ? 'bg-rose-50 border-rose-200 text-rose-500' : 'border-[#e7ebf0] text-gray-400 hover:text-rose-500'
                        }`}
                      >
                        <Heart size={13} fill={isFavorite ? 'currentColor' : 'none'} />
                      </button>
                      <button
                        onClick={(e) => { e.stopPropagation(); handleAddToBasket(cloth.id) }}
                        className={`h-8 w-8 rounded-full flex items-center justify-center border transition ${
                          inBasket ? 'bg-[#037cb4] border-[#037cb4] text-white' : 'border-[#e7ebf0] text-gray-400 hover:text-[#037cb4]'
                        }`}
                      >
                        <ShoppingBag size={13} />
                      </button>
                    </div>
                  </div>
                </div>
              )
            })}
          </div>
        ) : (
          <div className="grid grid-cols-2 lg:grid-cols-4 gap-5">
            {filtered.map((cloth) => {
              const isFavorite = cloth.isFavorite ?? false
              const inBasket = cloth.inBasket ?? false
              return (
                <div
                  key={cloth.id}
                  onClick={() => setActiveCloth(cloth)}
                  className="group relative rounded-[28px] overflow-hidden aspect-[3/4] shadow-[0_8px_30px_-12px_rgba(15,23,42,0.3)] hover:shadow-[0_20px_50px_-15px_rgba(3,124,180,0.35)] hover:-translate-y-1.5 transition-all duration-300 cursor-pointer"
                >
                  <div
                    className="absolute inset-0 bg-gray-200 transition-transform duration-500 group-hover:scale-105"
                    style={{ backgroundImage: `url(${cloth.image})`, backgroundSize: 'cover', backgroundPosition: 'center' }}
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-black/20 to-transparent" />
                  <div className="absolute top-3 left-3 right-3 flex items-start justify-between">
                    <span className="rounded-full border border-white/20 bg-black/30 backdrop-blur-sm px-2.5 py-0.5 text-[10px] font-semibold tracking-[0.2em] text-white/80">
                      {cloth.category}
                    </span>
                    <button
                      onClick={(e) => { e.stopPropagation(); handleToggleFavorite(cloth.id) }}
                      className={`h-8 w-8 rounded-full flex items-center justify-center backdrop-blur-sm transition-transform hover:scale-110 ${
                        isFavorite ? 'bg-rose-500 text-white' : 'bg-black/30 border border-white/20 text-white'
                      }`}
                    >
                      <Heart size={13} fill={isFavorite ? 'currentColor' : 'none'} />
                    </button>
                  </div>
                  <div className="absolute inset-x-0 bottom-0 p-4">
                    <p className="text-[10px] text-white/60 font-medium mb-0.5">{cloth.brand}</p>
                    <h3 className="text-sm font-semibold text-white leading-snug mb-2">{cloth.name}</h3>
                    <div className="flex items-center justify-between">
                      <WornBadge lastWorn={cloth.lastWorn} />
                      <button
                        onClick={(e) => { e.stopPropagation(); handleAddToBasket(cloth.id) }}
                        className={`h-8 w-8 rounded-full flex items-center justify-center transition-transform hover:scale-110 ${
                          inBasket ? 'bg-white text-[#037cb4]' : 'bg-[#037cb4] text-white'
                        }`}
                      >
                        <ShoppingBag size={13} />
                      </button>
                    </div>
                  </div>
                </div>
              )
            })}
          </div>
        )}
      </section>

      {filtered.length === 0 && !loading && !error && (
        <div className="text-center py-24 text-gray-400">
          <p className="text-5xl mb-4">👗</p>
          <p className="text-lg font-semibold text-gray-600">No items found</p>
          <p className="text-sm mt-1">Try a different search or category</p>
        </div>
      )}

      {basket.length > 0 && (
        <div className="fixed bottom-8 right-8 z-40">
          <button className="flex items-center gap-2.5 rounded-full bg-[#037cb4] text-white px-5 py-3 shadow-lg shadow-[#037cb4]/40 font-semibold text-sm hover:bg-[#0269a0] transition">
            <ShoppingBag size={16} />
            Basket · {basket.length}
          </button>
        </div>
      )}

      {activeCloth && (
        <div
          className={`fixed inset-0 z-50 flex items-center justify-center p-6 transition-all duration-200 ${
            isModalVisible ? 'bg-black/50 opacity-100' : 'bg-black/0 opacity-0'
          }`}
        >
          <div className="absolute inset-0" onClick={closeModal} />
          <div
            className={`relative w-full max-w-[760px] rounded-[32px] border border-[#e7ebf0] bg-white shadow-2xl overflow-hidden transition-all duration-200 ${
              isModalVisible ? 'scale-100 opacity-100' : 'scale-95 opacity-0'
            }`}
          >
            <div className="grid md:grid-cols-[1fr_1fr] h-full">
              <div
                className="relative min-h-[380px]"
                style={{ backgroundImage: `url(${activeCloth.image})`, backgroundSize: 'cover', backgroundPosition: 'center' }}
              >
                <div className="absolute inset-0 bg-gradient-to-t from-black/85 via-black/10 to-transparent" />
                <div className="absolute inset-x-0 bottom-0 p-6 text-white">
                  <span className="rounded-full border border-white/20 bg-white/15 px-3 py-1 text-[10px] font-semibold tracking-[0.25em] text-white/80">
                    {activeCloth.category}
                  </span>
                  <h3 className="mt-3 text-2xl font-semibold">{activeCloth.name}</h3>
                  <p className="text-sm text-white/60 mt-0.5">{activeCloth.brand} · {activeCloth.id}</p>
                  <div className="mt-3 flex flex-wrap gap-1.5">
                    <span className="rounded-full border border-white/20 bg-black/30 px-2.5 py-0.5 text-[10px] text-white/80">{activeCloth.color}</span>
                    <span className="rounded-full border border-white/20 bg-black/30 px-2.5 py-0.5 text-[10px] text-white/80">{activeCloth.fabric}</span>
                  </div>
                </div>
              </div>

              <div className="p-7 flex flex-col gap-5 overflow-y-auto max-h-[520px]">
                <div className="grid grid-cols-2 gap-3">
                  <div className="rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] px-4 py-3">
                    <p className="text-[10px] uppercase tracking-[0.2em] text-gray-400 mb-1">Last Worn</p>
                    <p className="text-sm font-semibold text-gray-800">{activeCloth.lastWorn}</p>
                  </div>
                  <div className="rounded-2xl border border-[#e7ebf0] bg-[#f7f9fc] px-4 py-3">
                    <p className="text-[10px] uppercase tracking-[0.2em] text-gray-400 mb-1">Last Washed</p>
                    <p className="text-sm font-semibold text-gray-800">{activeCloth.lastWashed}</p>
                  </div>
                </div>

                <div className="rounded-2xl border border-[#d7e6f5] bg-[#f0f8ff] p-4 flex gap-3 items-start">
                  <div className="h-8 w-8 rounded-full bg-[#037cb4] flex items-center justify-center shrink-0">
                    <Sparkles size={14} className="text-white" />
                  </div>
                  <p className="text-sm text-[#0b4f7a] leading-relaxed">
                    Smart note: This item is in good condition. Schedule a refresh wash if worn twice in a row.
                  </p>
                </div>

                <div className="rounded-2xl border border-[#e7ebf0] bg-white overflow-hidden">
                  {[
                    ['Color', activeCloth.color],
                    ['Fabric', activeCloth.fabric],
                    ['Brand', activeCloth.brand],
                    ['Item ID', activeCloth.id],
                  ].map(([label, value], i, arr) => (
                    <div key={label} className={`flex items-center justify-between px-4 py-3 ${i < arr.length - 1 ? 'border-b border-[#f0f2f5]' : ''}`}>
                      <span className="text-xs text-gray-400 font-medium">{label}</span>
                      <span className="text-sm font-semibold text-gray-800">{value}</span>
                    </div>
                  ))}
                </div>

                <div className="flex gap-3 mt-auto">
                  <button
                    onClick={() => handleAddToBasket(activeCloth.id)}
                    className={`flex-1 flex items-center justify-center gap-2 py-3 rounded-full font-semibold text-sm transition ${
                      activeCloth.inBasket
                        ? 'bg-[#f0f8ff] text-[#037cb4] border border-[#d7e6f5]'
                        : 'bg-[#037cb4] text-white hover:bg-[#0269a0] shadow-sm'
                    }`}
                  >
                    <ShoppingBag size={15} />
                    {activeCloth.inBasket ? 'In Basket' : 'Add to Basket'}
                  </button>
                  <button
                    onClick={() => handleToggleFavorite(activeCloth.id)}
                    className={`h-12 w-12 rounded-full flex items-center justify-center border transition ${
                      activeCloth.isFavorite
                        ? 'bg-rose-50 border-rose-200 text-rose-500'
                        : 'border-[#e7ebf0] text-gray-400 hover:text-rose-500'
                    }`}
                  >
                    <Heart size={16} fill={activeCloth.isFavorite ? 'currentColor' : 'none'} />
                  </button>
                  <button
                    onClick={() => handleDeleteCloth(activeCloth.id)}
                    className="h-12 w-12 rounded-full flex items-center justify-center border border-red-200 text-red-500 hover:bg-red-50 transition"
                    title="Delete item"
                  >
                    <svg size={16} fill="currentColor" viewBox="0 0 20 20">
                      <path fillRule="evenodd" d="M9 2a1 1 0 00-.894.553L7.382 4H4a1 1 0 000 2v10a2 2 0 002 2h8a2 2 0 002-2V6a1 1 0 100-2h-3.382l-.724-1.447A1 1 0 0011 2H9zM7 8a1 1 0 012 0v6a1 1 0 11-2 0V8zm5-1a1 1 0 00-1 1v6a1 1 0 102 0V8a1 1 0 00-1-1z" clipRule="evenodd" />
                    </svg>
                  </button>
                </div>
              </div>
            </div>

            <button
              onClick={closeModal}
              className="absolute right-4 top-4 h-9 w-9 rounded-full border border-[#e7ebf0] bg-white/90 backdrop-blur-sm text-gray-500 hover:text-[#037cb4] flex items-center justify-center transition z-10"
            >
              <X size={15} />
            </button>
          </div>
        </div>
      )}
    </div>
  )
}



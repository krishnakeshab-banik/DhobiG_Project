'use client'

import React, { useState, useRef, useEffect } from 'react'
import { fetchFeed, type FeedPost } from '@/lib/api'
import {
  Search,
  Home,
  TrendingUp,
  Bookmark,
  Settings,
  UserPlus,
  UserCheck,
  Flame,
  MessageCircle,
  Share2,
  ShoppingBag,
  Send,
  Star,
  ChevronDown,
  ChevronUp,
  X,
  Heart,
  Sparkles,
  CheckCircle2,
  Copy,
  Check
} from 'lucide-react'

// ------------- types ---------------

interface Comment {
  id: number
  name: string
  avatar: string
  time: string
  text: string
  liked: boolean
  likes: number
}

interface Post {
  id: number
  author: string
  avatar: string
  location: string
  time: string
  image: string
  title: string
  description: string
  rating: number
  ratingCount: number
  flames: number
  flamed: boolean
  bookmarked: boolean
  comments: Comment[]
}

// ------------- mock data ---------------

const INITIAL_POSTS: Post[] = [
  {
    id: 1,
    author: 'Arihant Jain',
    avatar: 'https://i.pravatar.cc/150?u=arihant',
    location: 'New York',
    time: 'Posted 2 hours ago',
    image:
      'https://images.unsplash.com/photo-1515347619152-cb6b40209ae6?q=80&w=1200&auto=format&fit=crop',
    title: 'Summer Sunset Look',
    description:
      'Linen blend shirt from Zara, vintage thrifted shorts, and classic loafers. Perfect for golden hour vibes.',
    rating: 4.2,
    ratingCount: 128,
    flames: 45,
    flamed: false,
    bookmarked: false,
    comments: [
      {
        id: 1,
        name: 'Abhiraj',
        avatar: 'https://i.pravatar.cc/150?u=abhiraj',
        time: '1h ago',
        text: 'The texture of that linen shirt looks amazing! Where are the loafers from?',
        liked: false,
        likes: 4
      },
      {
        id: 2,
        name: 'Vidhi',
        avatar: 'https://i.pravatar.cc/150?img=47',
        time: '45m ago',
        text: 'Obsessed with this vibe. Adding to my summer inspo board! ☀️',
        liked: false,
        likes: 7
      }
    ]
  },
  {
    id: 2,
    author: 'Jamie Low',
    avatar: 'https://i.pravatar.cc/150?u=jamie',
    location: 'London',
    time: 'Posted 5 hours ago',
    image:
      'https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=1200&auto=format&fit=crop',
    title: 'Monochrome Business Casual',
    description: 'All-beige everything. Cream trousers, camel blazer, white tee. Understated but powerful.',
    rating: 4.6,
    ratingCount: 57,
    flames: 29,
    flamed: false,
    bookmarked: false,
    comments: []
  }
]

const TRENDING_TAGS = ['#OldMoney', '#SummerLinen', '#Thrifted', '#Gorpcore', '#Y2K']
const RECENTLY_RATED_IMGS = [
  'https://images.unsplash.com/photo-1434389678232-0402e1069ec8?q=80&w=200&auto=format&fit=crop',
  'https://images.unsplash.com/photo-1515886657613-9f3515b0c78f?q=80&w=200&auto=format&fit=crop',
  'https://images.unsplash.com/photo-1554412933-514a83d2f3c8?q=80&w=200&auto=format&fit=crop',
  'https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=200&auto=format&fit=crop',
  'https://images.unsplash.com/photo-1485230895905-efdf232bb46b?q=80&w=200&auto=format&fit=crop'
]

// ------------- sub-components ---------------

function StarRating({ rating }: { rating: number }) {
  return (
    <div className="flex items-center gap-0.5">
      {[1, 2, 3, 4, 5].map((i) => {
        const filled = i <= Math.floor(rating)
        const half = !filled && i === Math.ceil(rating) && rating % 1 !== 0
        return (
          <Star
            key={i}
            className={`w-4 h-4 ${filled || half ? 'fill-[#fbbf24] text-[#fbbf24]' : 'fill-gray-100 text-gray-200'}`}
          />
        )
      })}
    </div>
  )
}

function NotificationToast({ msg, onClose }: { msg: string; onClose: () => void }) {
  useEffect(() => {
    const t = setTimeout(onClose, 2500)
    return () => clearTimeout(t)
  }, [onClose])
  return (
    <div className="fixed bottom-8 left-1/2 -translate-x-1/2 z-50 flex items-center gap-2 bg-[#1a1f2c] text-white px-5 py-3 rounded-2xl shadow-2xl text-sm font-medium animate-slide-up">
      <CheckCircle2 className="w-4 h-4 text-[#5eead4]" />
      {msg}
    </div>
  )
}

// ------------- main PostCard ---------------

function PostCard({ post, onToast }: { post: Post; onToast: (m: string) => void }) {
  const [followed, setFollowed] = useState(false)
  const [flamed, setFlamed] = useState(post.flamed)
  const [flames, setFlames] = useState(post.flames)
  const [bookmarked, setBookmarked] = useState(post.bookmarked)
  const [comments, setComments] = useState<Comment[]>(post.comments)
  const [commentText, setCommentText] = useState('')
  const [expanded, setExpanded] = useState(post.id === 1)
  const [shareOpen, setShareOpen] = useState(false)
  const [copied, setCopied] = useState(false)
  const [showShop, setShowShop] = useState(false)
  const [userRating, setUserRating] = useState(0)
  const [hoverRating, setHoverRating] = useState(0)
  const [commentLikes, setCommentLikes] = useState<Record<number, { liked: boolean; count: number }>>(
    Object.fromEntries(post.comments.map((c) => [c.id, { liked: c.liked, count: c.likes }]))
  )
  const shareRef = useRef<HTMLDivElement>(null)

  useEffect(() => {
    function handler(e: MouseEvent) {
      if (shareRef.current && !shareRef.current.contains(e.target as Node)) setShareOpen(false)
    }
    document.addEventListener('mousedown', handler)
    return () => document.removeEventListener('mousedown', handler)
  }, [])

  function toggleFlame() {
    setFlamed((f) => {
      const next = !f
      setFlames((c) => (next ? c + 1 : c - 1))
      onToast(next ? '🔥 You reacted with fire!' : 'Reaction removed')
      return next
    })
  }

  function toggleFollow() {
    setFollowed((f) => {
      onToast(!f ? `Following ${post.author}` : `Unfollowed ${post.author}`)
      return !f
    })
  }

  function toggleBookmark() {
    setBookmarked((b) => {
      onToast(!b ? 'Saved to your looks ✨' : 'Removed from saved looks')
      return !b
    })
  }

  function handleShare() {
    setShareOpen((o) => !o)
  }

  function copyLink() {
    navigator.clipboard.writeText(window.location.href).catch(() => {})
    setCopied(true)
    setTimeout(() => setCopied(false), 2000)
    onToast('Link copied to clipboard!')
  }

  function submitComment(e: React.FormEvent) {
    e.preventDefault()
    const text = commentText.trim()
    if (!text) return
    const newComment: Comment = {
      id: Date.now(),
      name: 'You',
      avatar: 'https://i.pravatar.cc/150?u=arihant',
      time: 'Just now',
      text,
      liked: false,
      likes: 0
    }
    setComments((c) => [...c, newComment])
    setCommentLikes((prev) => ({ ...prev, [newComment.id]: { liked: false, count: 0 } }))
    setCommentText('')
    onToast('Comment posted!')
  }

  function toggleCommentLike(id: number) {
    setCommentLikes((prev) => {
      const curr = prev[id]
      return { ...prev, [id]: { liked: !curr.liked, count: curr.liked ? curr.count - 1 : curr.count + 1 } }
    })
  }

  function ratePost(r: number) {
    setUserRating(r)
    onToast(`You rated this ${r} star${r > 1 ? 's' : ''}!`)
  }

  const shopItems = [
    { name: 'Linen Blend Shirt', brand: 'Zara', price: '$49.90' },
    { name: 'Vintage Shorts', brand: 'Thrifted', price: '$18.00' },
    { name: 'Classic Loafers', brand: 'Aldo', price: '$89.99' }
  ]

  return (
    <article className={`bg-white rounded-3xl shadow-[0_2px_16px_-6px_rgba(3,124,180,0.10)] border border-gray-100 mb-6 overflow-hidden transition-all duration-300`}>
      {/* Collapsed snippet */}
      {!expanded ? (
        <button
          className="w-full flex items-center justify-between p-4 hover:bg-gray-50 transition-colors group"
          onClick={() => setExpanded(true)}
        >
          <div className="flex items-center gap-4">
            <img src={post.image} alt={post.title} className="w-16 h-16 rounded-xl object-cover" />
            <div className="text-left">
              <div className="flex items-center gap-2 mb-0.5">
                <img src={post.avatar} alt={post.author} className="w-5 h-5 rounded-full" />
                <span className="text-xs text-gray-500">{post.author}</span>
              </div>
              <h4 className="text-sm font-semibold text-gray-900 group-hover:text-[#037cb4] transition-colors">{post.title}</h4>
              <p className="text-xs text-gray-400">Next post in your loop...</p>
            </div>
          </div>
          <ChevronDown className="w-5 h-5 text-gray-400 group-hover:text-[#037cb4] transition-colors" />
        </button>
      ) : (
        <div className="p-6">
          {/* Post header */}
          <header className="flex items-center justify-between mb-5">
            <div className="flex items-center gap-3">
              <img src={post.avatar} alt={post.author} className="w-12 h-12 rounded-full border-2 border-[#e8f3fa]" />
              <div>
                <h2 className="font-semibold text-gray-900 text-sm leading-tight">{post.author}</h2>
                <p className="text-xs text-gray-400">{post.time} · {post.location}</p>
              </div>
            </div>
            <div className="flex items-center gap-2">
              <button
                onClick={toggleBookmark}
                className={`p-2 rounded-xl border transition-all ${bookmarked ? 'border-[#037cb4] bg-[#e8f3fa] text-[#037cb4]' : 'border-gray-200 text-gray-400 hover:border-[#037cb4] hover:text-[#037cb4]'}`}
                title={bookmarked ? 'Remove from saved' : 'Save look'}
              >
                <Bookmark className={`w-4 h-4 ${bookmarked ? 'fill-[#037cb4]' : ''}`} />
              </button>
              <button
                onClick={toggleFollow}
                className={`flex items-center gap-1.5 px-4 py-2 rounded-xl text-xs font-semibold transition-all ${
                  followed
                    ? 'bg-gray-100 text-gray-600 hover:bg-gray-200'
                    : 'bg-[#037cb4] text-white hover:bg-[#026b9c] shadow-md shadow-[#037cb4]/20'
                }`}
              >
                {followed ? <UserCheck className="w-4 h-4" /> : <UserPlus className="w-4 h-4" />}
                {followed ? 'Following' : 'Follow'}
              </button>
              <button
                onClick={() => setExpanded(false)}
                className="p-2 rounded-xl border border-gray-200 text-gray-400 hover:text-gray-600 transition-colors"
                title="Collapse"
              >
                <ChevronUp className="w-4 h-4" />
              </button>
            </div>
          </header>

          {/* Image */}
          <div className="relative rounded-2xl overflow-hidden mb-6 bg-gray-50 cursor-zoom-in group">
            <img
              src={post.image}
              alt={post.title}
              className="w-full aspect-[4/5] object-cover transition-transform duration-500 group-hover:scale-[1.02]"
            />
            {/* hotspots */}
            <div className="absolute top-[38%] left-[28%] group/spot">
              <div className="w-5 h-5 bg-white border-2 border-[#037cb4] rounded-full shadow-lg cursor-pointer hover:scale-125 transition-transform flex items-center justify-center">
                <div className="w-2 h-2 bg-[#037cb4] rounded-full" />
              </div>
              <div className="absolute top-6 left-0 bg-white rounded-xl shadow-xl px-3 py-2 text-xs font-medium text-gray-700 whitespace-nowrap opacity-0 group-hover/spot:opacity-100 transition-opacity z-10 border border-gray-100">
                🧵 Linen Shirt – Zara
              </div>
            </div>
            <div className="absolute top-[63%] left-[52%] group/spot2">
              <div className="w-5 h-5 bg-white border-2 border-[#037cb4] rounded-full shadow-lg cursor-pointer hover:scale-125 transition-transform flex items-center justify-center">
                <div className="w-2 h-2 bg-[#037cb4] rounded-full" />
              </div>
              <div className="absolute bottom-6 left-0 bg-white rounded-xl shadow-xl px-3 py-2 text-xs font-medium text-gray-700 whitespace-nowrap opacity-0 group-hover/spot2:opacity-100 transition-opacity z-10 border border-gray-100">
                👟 Classic Loafers – Aldo
              </div>
            </div>
          </div>

          {/* Title + Rating */}
          <div className="flex justify-between items-start mb-4">
            <div className="flex-1">
              <h3 className="text-xl font-bold text-gray-900 mb-1">{post.title}</h3>
              <p className="text-gray-500 text-sm leading-relaxed">{post.description}</p>
            </div>
            <div className="text-right flex flex-col items-end pl-4 shrink-0">
              <StarRating rating={post.rating} />
              <p className="text-xs text-gray-400 mt-1">{post.rating} ({post.ratingCount} ratings)</p>
            </div>
          </div>

          {/* Rate this look */}
          <div className="flex items-center gap-2 mb-5 bg-[#f8fbff] rounded-2xl px-4 py-3 border border-[#e0eefc]">
            <Sparkles className="w-4 h-4 text-[#037cb4] shrink-0" />
            <span className="text-xs font-medium text-gray-500 mr-1">Rate this look:</span>
            {[1, 2, 3, 4, 5].map((r) => (
              <button
                key={r}
                onMouseEnter={() => setHoverRating(r)}
                onMouseLeave={() => setHoverRating(0)}
                onClick={() => ratePost(r)}
                className="transition-transform hover:scale-125"
              >
                <Star
                  className={`w-5 h-5 transition-colors ${
                    r <= (hoverRating || userRating)
                      ? 'fill-[#fbbf24] text-[#fbbf24]'
                      : 'fill-gray-100 text-gray-200'
                  }`}
                />
              </button>
            ))}
            {userRating > 0 && (
              <span className="ml-auto text-xs font-semibold text-[#037cb4]">You rated {userRating}★</span>
            )}
          </div>

          {/* Action bar */}
          <div className="flex items-center justify-between border-t border-b border-gray-100 py-3 mb-5">
            <div className="flex items-center gap-4">
              <button
                onClick={toggleFlame}
                className={`flex items-center gap-1.5 px-3 py-2 rounded-xl text-sm font-medium transition-all ${
                  flamed
                    ? 'bg-orange-50 text-orange-500 border border-orange-200'
                    : 'text-gray-500 hover:bg-gray-50 hover:text-orange-400'
                }`}
              >
                <Flame className={`w-5 h-5 ${flamed ? 'fill-orange-400' : ''}`} />
                <span>{flames}</span>
              </button>

              <button
                className="flex items-center gap-1.5 px-3 py-2 rounded-xl text-sm font-medium text-gray-500 hover:bg-gray-50 hover:text-[#037cb4] transition-all"
                onClick={() => document.getElementById(`comment-input-${post.id}`)?.focus()}
              >
                <MessageCircle className="w-5 h-5" />
                <span>{comments.length}</span>
              </button>

              <div className="relative" ref={shareRef}>
                <button
                  onClick={handleShare}
                  className={`flex items-center gap-1.5 px-3 py-2 rounded-xl text-sm font-medium transition-all ${shareOpen ? 'bg-[#e8f3fa] text-[#037cb4]' : 'text-gray-500 hover:bg-gray-50 hover:text-[#037cb4]'}`}
                >
                  <Share2 className="w-5 h-5" />
                  <span>Share</span>
                </button>
                {shareOpen && (
                  <div className="absolute left-0 top-12 bg-white border border-gray-100 rounded-2xl shadow-xl px-4 py-3 z-20 min-w-[200px] space-y-2">
                    <p className="text-xs font-bold text-gray-400 uppercase mb-2">Share via</p>
                    <button onClick={copyLink} className="flex items-center gap-2 w-full text-sm text-gray-700 hover:text-[#037cb4] py-1 transition-colors">
                      {copied ? <Check className="w-4 h-4 text-green-500" /> : <Copy className="w-4 h-4" />}
                      {copied ? 'Copied!' : 'Copy link'}
                    </button>
                    <button onClick={() => { onToast('Shared to your stories!'); setShareOpen(false) }} className="flex items-center gap-2 w-full text-sm text-gray-700 hover:text-[#037cb4] py-1 transition-colors">
                      <Sparkles className="w-4 h-4" />
                      Share to stories
                    </button>
                    <button onClick={() => { onToast('Sent via DM!'); setShareOpen(false) }} className="flex items-center gap-2 w-full text-sm text-gray-700 hover:text-[#037cb4] py-1 transition-colors">
                      <Send className="w-4 h-4" />
                      Send via DM
                    </button>
                  </div>
                )}
              </div>
            </div>

            <button
              onClick={() => setShowShop((s) => !s)}
              className={`flex items-center gap-2 px-5 py-2.5 rounded-xl text-sm font-semibold transition-all shadow-md ${
                showShop
                  ? 'bg-white text-[#037cb4] border-2 border-[#037cb4]'
                  : 'bg-[#1a1f2c] text-white hover:bg-black shadow-[#1a1f2c]/20'
              }`}
            >
              <ShoppingBag className="w-4 h-4" />
              {showShop ? 'Close Shop' : 'Shop the Look'}
            </button>
          </div>

          {/* Shop panel */}
          {showShop && (
            <div className="bg-gradient-to-br from-[#f8fbff] to-white border border-[#e0eefc] rounded-2xl p-4 mb-5 space-y-2">
              <h4 className="text-sm font-bold text-gray-800 mb-3 flex items-center gap-2">
                <ShoppingBag className="w-4 h-4 text-[#037cb4]" />
                Items in this look
              </h4>
              {shopItems.map((item) => (
                <div key={item.name} className="flex items-center justify-between bg-white rounded-xl px-4 py-3 border border-gray-100 hover:border-[#037cb4]/30 transition-colors group cursor-pointer">
                  <div>
                    <p className="text-sm font-semibold text-gray-900">{item.name}</p>
                    <p className="text-xs text-gray-400">{item.brand}</p>
                  </div>
                  <div className="flex items-center gap-3">
                    <span className="text-sm font-bold text-[#037cb4]">{item.price}</span>
                    <button
                      onClick={() => onToast(`Added ${item.name} to your basket!`)}
                      className="px-3 py-1.5 bg-[#037cb4] text-white text-xs rounded-lg font-semibold hover:bg-[#026b9c] transition-colors opacity-0 group-hover:opacity-100"
                    >
                      Add
                    </button>
                  </div>
                </div>
              ))}
            </div>
          )}

          {/* Comments */}
          <div className="space-y-3 mb-4">
            {comments.map((c) => (
              <div key={c.id} className="flex gap-3 bg-[#f8fbff] p-3 rounded-2xl border border-[#edf4fb] group">
                <img src={c.avatar} alt={c.name} className="w-8 h-8 rounded-full flex-shrink-0 mt-0.5" />
                <div className="flex-1 min-w-0">
                  <div className="flex items-baseline gap-2 mb-0.5">
                    <span className="text-sm font-semibold text-gray-900">{c.name}</span>
                    <span className="text-xs text-gray-400">{c.time}</span>
                  </div>
                  <p className="text-sm text-gray-600 leading-relaxed">{c.text}</p>
                </div>
                <button
                  onClick={() => toggleCommentLike(c.id)}
                  className={`flex-shrink-0 flex flex-col items-center gap-0.5 transition-all ${commentLikes[c.id]?.liked ? 'text-red-500' : 'text-gray-300 hover:text-red-400'}`}
                >
                  <Heart className={`w-4 h-4 ${commentLikes[c.id]?.liked ? 'fill-red-500' : ''}`} />
                  <span className="text-[10px] font-medium">{commentLikes[c.id]?.count ?? 0}</span>
                </button>
              </div>
            ))}
          </div>

          {/* Comment input */}
          <form onSubmit={submitComment} className="flex items-center gap-3">
            <img src="https://i.pravatar.cc/150?u=arihant" alt="You" className="w-9 h-9 rounded-full flex-shrink-0 border-2 border-[#e8f3fa]" />
            <div className="relative flex-1">
              <input
                id={`comment-input-${post.id}`}
                type="text"
                value={commentText}
                onChange={(e) => setCommentText(e.target.value)}
                placeholder="Add a comment or rate with fire..."
                className="w-full bg-[#f8fbff] border border-[#e0eefc] rounded-full pl-4 pr-12 py-2.5 text-sm focus:outline-none focus:ring-2 focus:ring-[#037cb4]/30 focus:border-[#037cb4] transition-all"
              />
              <button
                type="submit"
                disabled={!commentText.trim()}
                className="absolute right-1.5 top-1/2 -translate-y-1/2 w-8 h-8 flex items-center justify-center rounded-full bg-[#037cb4] text-white disabled:opacity-40 hover:bg-[#026b9c] transition-all"
              >
                <Send className="w-3.5 h-3.5" />
              </button>
            </div>
          </form>
        </div>
      )}
    </article>
  )
}

// ------------- Trending Section ---------------

const TRENDING_POSTS = [
  { rank: 1, title: 'Old Money Summer', author: 'Arihant Jain', avatar: 'https://i.pravatar.cc/150?u=arihant', image: 'https://images.unsplash.com/photo-1515347619152-cb6b40209ae6?q=80&w=400&auto=format&fit=crop', flames: 312, tag: '#OldMoney', badge: '🔥 Viral' },
  { rank: 2, title: 'Gorpcore Hike Fit', author: 'Jamie Low', avatar: 'https://i.pravatar.cc/150?u=jamie', image: 'https://images.unsplash.com/photo-1551232864-3f0890e580d9?q=80&w=400&auto=format&fit=crop', flames: 289, tag: '#Gorpcore', badge: '📈 Rising' },
  { rank: 3, title: 'Thrifted Y2K Drip', author: 'Vidhi', avatar: 'https://i.pravatar.cc/150?img=47', image: 'https://images.unsplash.com/photo-1554412933-514a83d2f3c8?q=80&w=400&auto=format&fit=crop', flames: 201, tag: '#Y2K', badge: '⭐ Top Rated' },
  { rank: 4, title: 'Linen & Loafers', author: 'Abhiraj', avatar: 'https://i.pravatar.cc/150?u=abhiraj', image: 'https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=400&auto=format&fit=crop', flames: 174, tag: '#SummerLinen', badge: '' },
  { rank: 5, title: 'Minimal Monochrome', author: 'Priya S', avatar: 'https://i.pravatar.cc/150?u=priya', image: 'https://images.unsplash.com/photo-1485230895905-efdf232bb46b?q=80&w=400&auto=format&fit=crop', flames: 155, tag: '#OldMoney', badge: '' },
]

function TrendingSection({ onToast }: { onToast: (m: string) => void }) {
  const [flamed, setFlamed] = useState<Record<number, boolean>>({})
  const [flames, setFlames] = useState<Record<number, number>>(Object.fromEntries(TRENDING_POSTS.map(p => [p.rank, p.flames])))
  const [period, setPeriod] = useState<'Today' | 'Week' | 'Month'>('Week')

  function toggleFlame(rank: number) {
    setFlamed(prev => {
      const next = !prev[rank]
      setFlames(f => ({ ...f, [rank]: next ? f[rank] + 1 : f[rank] - 1 }))
      onToast(next ? '🔥 Reacted!' : 'Reaction removed')
      return { ...prev, [rank]: next }
    })
  }

  return (
    <div>
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl font-extrabold text-gray-900">Trending Now</h2>
          <p className="text-sm text-gray-400 mt-0.5">What the community is obsessing over</p>
        </div>
        <div className="flex bg-white rounded-full border border-gray-200 shadow-sm overflow-hidden">
          {(['Today', 'Week', 'Month'] as const).map(p => (
            <button key={p} onClick={() => { setPeriod(p); onToast(`Showing ${p}'s trends`) }}
              className={`px-4 py-2 text-xs font-semibold transition-all ${period === p ? 'bg-[#037cb4] text-white' : 'text-gray-500 hover:text-gray-800'}`}>
              {p}
            </button>
          ))}
        </div>
      </div>

      {/* Top 1 hero */}
      <div className="relative rounded-3xl overflow-hidden mb-5 group cursor-pointer" onClick={() => onToast('Opening #1 trending look...')}>
        <img src={TRENDING_POSTS[0].image} alt={TRENDING_POSTS[0].title} className="w-full h-72 object-cover transition-transform duration-500 group-hover:scale-105" />
        <div className="absolute inset-0 bg-gradient-to-t from-black/70 via-black/20 to-transparent" />
        <div className="absolute top-4 left-4 flex items-center gap-2">
          <span className="bg-[#037cb4] text-white text-xs font-bold px-3 py-1 rounded-full shadow">#1 Trending</span>
          <span className="bg-white/20 backdrop-blur text-white text-xs font-semibold px-3 py-1 rounded-full">{TRENDING_POSTS[0].tag}</span>
        </div>
        <div className="absolute bottom-4 left-4 right-4 flex items-end justify-between">
          <div>
            <h3 className="text-xl font-bold text-white">{TRENDING_POSTS[0].title}</h3>
            <div className="flex items-center gap-2 mt-1">
              <img src={TRENDING_POSTS[0].avatar} className="w-5 h-5 rounded-full border border-white/50" />
              <span className="text-white/80 text-xs">{TRENDING_POSTS[0].author}</span>
            </div>
          </div>
          <button onClick={e => { e.stopPropagation(); toggleFlame(1) }}
            className={`flex items-center gap-1.5 px-4 py-2 rounded-xl text-sm font-bold transition-all ${flamed[1] ? 'bg-orange-500 text-white' : 'bg-white/20 backdrop-blur text-white hover:bg-orange-500'}`}>
            <Flame className={`w-4 h-4 ${flamed[1] ? 'fill-white' : ''}`} />
            {flames[1]}
          </button>
        </div>
      </div>

      {/* Ranked list */}
      <div className="space-y-3">
        {TRENDING_POSTS.slice(1).map(post => (
          <div key={post.rank} className="bg-white rounded-2xl p-4 border border-gray-100 shadow-sm flex items-center gap-4 hover:shadow-md hover:border-[#037cb4]/20 transition-all cursor-pointer group">
            <span className={`text-2xl font-black w-8 shrink-0 text-center ${
              post.rank === 2 ? 'text-[#037cb4]' : post.rank === 3 ? 'text-amber-500' : 'text-gray-300'
            }`}>#{post.rank}</span>
            <img src={post.image} alt={post.title} className="w-14 h-14 rounded-xl object-cover" />
            <div className="flex-1 min-w-0">
              <div className="flex items-center gap-2 mb-0.5">
                <h4 className="text-sm font-bold text-gray-900 group-hover:text-[#037cb4] transition-colors truncate">{post.title}</h4>
                {post.badge && <span className="text-xs bg-[#f0f7ff] text-[#037cb4] px-2 py-0.5 rounded-full font-semibold shrink-0">{post.badge}</span>}
              </div>
              <div className="flex items-center gap-1.5">
                <img src={post.avatar} className="w-4 h-4 rounded-full" />
                <span className="text-xs text-gray-400">{post.author}</span>
                <span className="text-xs text-gray-300">·</span>
                <span className="text-xs text-gray-400 font-medium">{post.tag}</span>
              </div>
            </div>
            <button onClick={() => toggleFlame(post.rank)}
              className={`flex items-center gap-1.5 px-3 py-2 rounded-xl text-sm font-semibold transition-all shrink-0 ${
                flamed[post.rank] ? 'bg-orange-50 text-orange-500 border border-orange-200' : 'text-gray-400 hover:bg-orange-50 hover:text-orange-500'
              }`}>
              <Flame className={`w-4 h-4 ${flamed[post.rank] ? 'fill-orange-400' : ''}`} />
              {flames[post.rank]}
            </button>
          </div>
        ))}
      </div>
    </div>
  )
}

// ------------- Saved Looks Section ---------------

const SAVED_COLLECTIONS = [
  { id: 1, name: 'Summer Capsule', count: 8, cover: 'https://images.unsplash.com/photo-1515347619152-cb6b40209ae6?q=80&w=400&auto=format&fit=crop', tag: 'Summer' },
  { id: 2, name: 'Office Fits', count: 5, cover: 'https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=400&auto=format&fit=crop', tag: 'Work' },
  { id: 3, name: 'Y2K Inspo', count: 12, cover: 'https://images.unsplash.com/photo-1554412933-514a83d2f3c8?q=80&w=400&auto=format&fit=crop', tag: 'Y2K' },
]

const SAVED_ITEMS = [
  { id: 1, title: 'Summer Sunset Look', author: 'Arihant Jain', avatar: 'https://i.pravatar.cc/150?u=arihant', image: 'https://images.unsplash.com/photo-1515347619152-cb6b40209ae6?q=80&w=400&auto=format&fit=crop', rating: 4.2, savedAt: '2h ago', collection: 'Summer Capsule' },
  { id: 2, title: 'Monochrome Business', author: 'Jamie Low', avatar: 'https://i.pravatar.cc/150?u=jamie', image: 'https://images.unsplash.com/photo-1550639525-c97d455acf70?q=80&w=400&auto=format&fit=crop', rating: 4.6, savedAt: '1d ago', collection: 'Office Fits' },
  { id: 3, title: 'Gorpcore Hike Fit', author: 'Abhiraj', avatar: 'https://i.pravatar.cc/150?u=abhiraj', image: 'https://images.unsplash.com/photo-1551232864-3f0890e580d9?q=80&w=400&auto=format&fit=crop', rating: 4.4, savedAt: '3d ago', collection: 'Summer Capsule' },
  { id: 4, title: 'Thrifted Y2K Drip', author: 'Vidhi', avatar: 'https://i.pravatar.cc/150?img=47', image: 'https://images.unsplash.com/photo-1554412933-514a83d2f3c8?q=80&w=400&auto=format&fit=crop', rating: 4.8, savedAt: '5d ago', collection: 'Y2K Inspo' },
]

function SavedLooksSection({ onToast }: { onToast: (m: string) => void }) {
  const [view, setView] = useState<'grid' | 'list'>('grid')
  const [activeCol, setActiveCol] = useState<string>('All')
  const [saved, setSaved] = useState<Record<number, boolean>>(Object.fromEntries(SAVED_ITEMS.map(i => [i.id, true])))
  const [newColOpen, setNewColOpen] = useState(false)
  const [newColName, setNewColName] = useState('')

  const collections = ['All', ...SAVED_COLLECTIONS.map(c => c.name)]
  const filtered = activeCol === 'All' ? SAVED_ITEMS : SAVED_ITEMS.filter(i => i.collection === activeCol)

  function unsave(id: number, title: string) {
    setSaved(prev => ({ ...prev, [id]: false }))
    onToast(`Removed "${title}" from saved`)
  }

  return (
    <div>
      {/* Header */}
      <div className="flex items-center justify-between mb-6">
        <div>
          <h2 className="text-2xl font-extrabold text-gray-900">Saved Looks</h2>
          <p className="text-sm text-gray-400 mt-0.5">{SAVED_ITEMS.length} looks across {SAVED_COLLECTIONS.length} collections</p>
        </div>
        <div className="flex items-center gap-2">
          <button onClick={() => setView(v => v === 'grid' ? 'list' : 'grid')}
            className="p-2.5 rounded-xl border border-gray-200 text-gray-500 hover:border-[#037cb4] hover:text-[#037cb4] transition-all" title="Toggle view">
            {view === 'grid'
              ? <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth={2} viewBox="0 0 24 24"><path d="M4 6h16M4 12h16M4 18h16" /></svg>
              : <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth={2} viewBox="0 0 24 24"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>
            }
          </button>
          <button onClick={() => setNewColOpen(true)}
            className="flex items-center gap-1.5 px-4 py-2.5 bg-[#037cb4] text-white rounded-xl text-sm font-semibold hover:bg-[#026b9c] transition-all shadow-md shadow-[#037cb4]/20">
            <svg className="w-4 h-4" fill="none" stroke="currentColor" strokeWidth={2.5} viewBox="0 0 24 24"><path d="M12 5v14M5 12h14" /></svg>
            New Collection
          </button>
        </div>
      </div>

      {/* Collection pills */}
      <div className="flex gap-2 flex-wrap mb-5">
        {collections.map(c => (
          <button key={c} onClick={() => setActiveCol(c)}
            className={`px-4 py-2 rounded-full text-sm font-semibold transition-all ${
              activeCol === c ? 'bg-[#037cb4] text-white shadow-md shadow-[#037cb4]/20' : 'bg-white text-gray-600 border border-gray-200 hover:border-[#037cb4] hover:text-[#037cb4]'
            }`}>{c}</button>
        ))}
      </div>

      {/* Collection cards row */}
      {activeCol === 'All' && (
        <div className="grid grid-cols-3 gap-3 mb-6">
          {SAVED_COLLECTIONS.map(col => (
            <button key={col.id} onClick={() => setActiveCol(col.name)}
              className="relative rounded-2xl overflow-hidden group text-left h-28">
              <img src={col.cover} alt={col.name} className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-110" />
              <div className="absolute inset-0 bg-gradient-to-t from-black/60 to-transparent" />
              <div className="absolute bottom-2 left-3 right-3">
                <p className="text-white text-sm font-bold leading-tight">{col.name}</p>
                <p className="text-white/70 text-xs">{col.count} looks</p>
              </div>
            </button>
          ))}
        </div>
      )}

      {/* Items */}
      {view === 'grid' ? (
        <div className="grid grid-cols-2 gap-4">
          {filtered.filter(i => saved[i.id]).map(item => (
            <div key={item.id} className="bg-white rounded-2xl overflow-hidden border border-gray-100 shadow-sm hover:shadow-md transition-all group">
              <div className="relative">
                <img src={item.image} alt={item.title} className="w-full h-44 object-cover transition-transform duration-300 group-hover:scale-105" />
                <button onClick={() => unsave(item.id, item.title)}
                  className="absolute top-2 right-2 w-8 h-8 bg-white/90 backdrop-blur rounded-full flex items-center justify-center text-red-400 hover:text-red-600 hover:bg-white transition-all shadow">
                  <Heart className="w-4 h-4 fill-current" />
                </button>
                <span className="absolute bottom-2 left-2 text-xs bg-black/50 text-white px-2 py-0.5 rounded-full backdrop-blur">{item.collection}</span>
              </div>
              <div className="p-3">
                <h4 className="text-sm font-bold text-gray-900 mb-1">{item.title}</h4>
                <div className="flex items-center justify-between">
                  <div className="flex items-center gap-1.5">
                    <img src={item.avatar} className="w-4 h-4 rounded-full" />
                    <span className="text-xs text-gray-400">{item.author}</span>
                  </div>
                  <div className="flex items-center gap-0.5">
                    <Star className="w-3 h-3 fill-[#fbbf24] text-[#fbbf24]" />
                    <span className="text-xs font-semibold text-gray-600">{item.rating}</span>
                  </div>
                </div>
              </div>
            </div>
          ))}
        </div>
      ) : (
        <div className="space-y-3">
          {filtered.filter(i => saved[i.id]).map(item => (
            <div key={item.id} className="bg-white rounded-2xl p-4 border border-gray-100 shadow-sm flex items-center gap-4 hover:shadow-md transition-all group">
              <img src={item.image} alt={item.title} className="w-16 h-16 rounded-xl object-cover" />
              <div className="flex-1 min-w-0">
                <h4 className="text-sm font-bold text-gray-900 group-hover:text-[#037cb4] transition-colors">{item.title}</h4>
                <div className="flex items-center gap-2 mt-1">
                  <img src={item.avatar} className="w-4 h-4 rounded-full" />
                  <span className="text-xs text-gray-400">{item.author}</span>
                  <span className="text-xs text-gray-300">·</span>
                  <span className="text-xs text-[#037cb4] font-medium">{item.collection}</span>
                </div>
              </div>
              <div className="flex items-center gap-1 shrink-0">
                <Star className="w-3.5 h-3.5 fill-[#fbbf24] text-[#fbbf24]" />
                <span className="text-xs font-bold text-gray-700">{item.rating}</span>
              </div>
              <button onClick={() => unsave(item.id, item.title)}
                className="p-2 rounded-xl text-red-400 hover:bg-red-50 hover:text-red-600 transition-all">
                <Heart className="w-4 h-4 fill-current" />
              </button>
            </div>
          ))}
        </div>
      )}
      {filtered.filter(i => saved[i.id]).length === 0 && (
        <div className="text-center py-16 text-gray-400">
          <Bookmark className="w-10 h-10 mx-auto mb-3 opacity-30" />
          <p className="font-medium">No saved looks here yet</p>
          <p className="text-sm mt-1">Browse the Feed and save looks you love</p>
        </div>
      )}

      {/* New collection modal */}
      {newColOpen && (
        <div className="fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center px-4">
          <div className="bg-white rounded-3xl p-8 max-w-sm w-full shadow-2xl relative">
            <button onClick={() => setNewColOpen(false)} className="absolute top-4 right-4 text-gray-400 hover:text-gray-600 p-1"><X className="w-5 h-5" /></button>
            <h3 className="text-xl font-bold text-gray-900 mb-1">New Collection</h3>
            <p className="text-sm text-gray-400 mb-5">Group your saved looks into a collection.</p>
            <input value={newColName} onChange={e => setNewColName(e.target.value)}
              placeholder="e.g. Beach Looks, Date Night..."
              className="w-full border border-gray-200 rounded-2xl px-4 py-3 text-sm focus:outline-none focus:ring-2 focus:ring-[#037cb4]/30 focus:border-[#037cb4] mb-4" />
            <div className="flex gap-3">
              <button onClick={() => setNewColOpen(false)} className="flex-1 py-3 rounded-2xl border border-gray-200 text-sm font-semibold text-gray-600 hover:bg-gray-50">Cancel</button>
              <button onClick={() => { if (newColName.trim()) { onToast(`Collection "${newColName}" created!`); setNewColName(''); setNewColOpen(false) } }}
                className="flex-1 py-3 rounded-2xl bg-[#037cb4] text-white text-sm font-bold hover:bg-[#026b9c] transition-all">Create</button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}



// ------------- main page ---------------

export default function SocialPage() {
  const [posts, setPosts] = useState<Post[]>(INITIAL_POSTS)
  const [activeNav, setActiveNav] = useState('Feed')
  const [activeSection, setActiveSection] = useState<'Latest' | 'Popular'>('Latest')
  const [activeTag, setActiveTag] = useState<string | null>('#SummerLinen')
  const [searchQuery, setSearchQuery] = useState('')
  const [toast, setToast] = useState<string | null>(null)
  const [proOpen, setProOpen] = useState(false)
  const [followedFriends, setFollowedFriends] = useState<Record<string, boolean>>({})
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true

    const loadFeed = async () => {
      setLoading(true)
      try {
        const response = await fetchFeed('demo')
        if (!mounted) return
        const feedItems = response.data.map((item: FeedPost) => ({
          id: item.id,
          author: 'Dhobi Community',
          avatar: `https://i.pravatar.cc/150?u=feed-${item.id}`,
          location: 'Community',
          time: 'Just now',
          image: item.image,
          title: item.description?.slice(0, 50) || 'New look from the feed',
          description: item.description,
          rating: 4.5,
          ratingCount: 0,
          flames: 0,
          flamed: false,
          bookmarked: false,
          comments: [],
        }))
        setPosts(feedItems)
        setError(null)
      } catch (err) {
        if (!mounted) return
        setError(err instanceof Error ? err.message : 'Unable to load feed')
      } finally {
        if (mounted) setLoading(false)
      }
    }

    loadFeed()
    return () => {
      mounted = false
    }
  }, [])

  const showToast = (msg: string) => {
    setToast(msg)
  }

  const sortedPosts =
    activeSection === 'Popular'
      ? [...posts].sort((a, b) => b.flames - a.flames)
      : posts

  const filteredPosts = sortedPosts.filter((p) =>
    searchQuery
      ? p.title.toLowerCase().includes(searchQuery.toLowerCase()) ||
        p.author.toLowerCase().includes(searchQuery.toLowerCase())
      : true
  )

  const friends = [
    { name: 'Abhiraj', rating: 4.7, looks: 24, avatar: 'https://i.pravatar.cc/150?u=abhiraj' },
    { name: 'Vidhi', rating: 4.8, looks: 8, avatar: 'https://i.pravatar.cc/150?img=47' }
  ]

  return (
    <div className="min-h-screen bg-[#f2f7fc] text-gray-900" style={{ fontFamily: "'Inter', sans-serif" }}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
        @keyframes slide-up { from { opacity:0; transform: translate(-50%, 20px); } to { opacity:1; transform: translate(-50%, 0); } }
        .animate-slide-up { animation: slide-up 0.25s ease; }
      `}</style>

      {/* Notification */}
      {toast && <NotificationToast msg={toast} onClose={() => setToast(null)} />}

      {/* Main */}
      <main className="max-w-[1400px] mx-auto px-6 py-8 flex gap-7">

        {/* Left sidebar */}
        <aside className="w-56 shrink-0 space-y-8">
          <nav className="bg-white rounded-2xl p-3 shadow-sm border border-gray-100 space-y-1">
            {[
              { label: 'Feed', icon: Home },
              { label: 'Trending', icon: TrendingUp },
              { label: 'Saved Looks', icon: Bookmark },
            ].map(({ label, icon: Icon }) => (
              <button
                key={label}
                onClick={() => { setActiveNav(label); showToast(`Switched to ${label}`) }}
                className={`flex items-center gap-3 px-4 py-3 w-full rounded-xl font-medium text-sm transition-all ${
                  activeNav === label
                    ? 'bg-[#037cb4] text-white shadow-md shadow-[#037cb4]/20'
                    : 'text-gray-600 hover:bg-gray-50'
                }`}
              >
                <Icon className="w-4 h-4" />
                {label}
              </button>
            ))}
          </nav>

          <div className="bg-white rounded-2xl p-4 shadow-sm border border-gray-100">
            <h3 className="text-xs font-bold text-gray-400 uppercase tracking-wider px-1 mb-4">Friend's Top Picks</h3>
            <div className="space-y-3">
              {friends.map((f) => (
                <div key={f.name} className="flex items-center gap-3 group">
                  <img src={f.avatar} alt={f.name} className="w-10 h-10 rounded-full border-2 border-gray-100" />
                  <div className="flex-1 min-w-0">
                    <p className="text-sm font-semibold text-gray-900 truncate">{f.name}</p>
                    <p className="text-xs text-gray-400">{f.rating}★ · {f.looks} looks</p>
                  </div>
                  <button
                    onClick={() => {
                      setFollowedFriends((prev) => ({ ...prev, [f.name]: !prev[f.name] }))
                      showToast(!followedFriends[f.name] ? `Following ${f.name}` : `Unfollowed ${f.name}`)
                    }}
                    className={`text-xs px-2.5 py-1 rounded-lg font-semibold transition-all ${
                      followedFriends[f.name] ? 'bg-gray-100 text-gray-500' : 'bg-[#e8f3fa] text-[#037cb4] hover:bg-[#037cb4] hover:text-white'
                    }`}
                  >
                    {followedFriends[f.name] ? '✓' : '+'}
                  </button>
                </div>
              ))}
            </div>
          </div>
        </aside>

        {/* Main content — switches by nav */}
        <div className="flex-1 min-w-0 max-w-2xl">
          {/* Search */}
          <div className="relative mb-6">
            <Search className="absolute left-3.5 top-1/2 -translate-y-1/2 text-gray-400 w-4 h-4 pointer-events-none" />
            <input
              type="text"
              value={searchQuery}
              onChange={(e) => setSearchQuery(e.target.value)}
              placeholder="Search posts or authors..."
              className="w-full pl-10 pr-4 py-2.5 bg-white border border-gray-200 rounded-full text-sm focus:outline-none focus:ring-2 focus:ring-[#037cb4]/20 focus:border-[#037cb4] transition-all shadow-sm"
            />
            {searchQuery && (
              <button onClick={() => setSearchQuery('')} className="absolute right-3.5 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600">
                <X className="w-4 h-4" />
              </button>
            )}
          </div>

          {activeNav === 'Feed' && (
            <>
              <div className="flex items-center justify-between mb-6">
                <div className="text-sm">
                  <span className="text-gray-400">Feed / </span>
                  <span className="font-bold text-[#037cb4]">Summer Collections</span>
                </div>
                <div className="flex bg-white rounded-full border border-gray-200 shadow-sm overflow-hidden">
                  {(['Latest', 'Popular'] as const).map((s) => (
                    <button key={s} onClick={() => setActiveSection(s)}
                      className={`px-5 py-2 text-xs font-semibold transition-all ${
                        activeSection === s ? 'bg-[#037cb4] text-white' : 'text-gray-500 hover:text-gray-800'
                      }`}>{s}</button>
                  ))}
                </div>
              </div>
              {searchQuery && (
                <div className="mb-4 px-4 py-3 bg-[#e8f3fa] rounded-2xl text-sm text-[#037cb4] font-medium">
                  {filteredPosts.length > 0
                    ? `Found ${filteredPosts.length} post${filteredPosts.length > 1 ? 's' : ''} for "${searchQuery}"`
                    : `No posts found for "${searchQuery}"`}
                </div>
              )}
              {filteredPosts.map((post) => (
                <PostCard key={post.id} post={post} onToast={showToast} />
              ))}
              {filteredPosts.length === 0 && (
                <div className="text-center py-16 text-gray-400">
                  <Search className="w-10 h-10 mx-auto mb-3 opacity-30" />
                  <p className="font-medium">No matching posts found</p>
                </div>
              )}
            </>
          )}
          {activeNav === 'Trending' && <TrendingSection onToast={showToast} />}
          {activeNav === 'Saved Looks' && <SavedLooksSection onToast={showToast} />}

        </div>

        {/* Right sidebar */}
        <aside className="w-68 shrink-0 space-y-5" style={{ width: '272px' }}>
          {/* Trending */}
          <div className="bg-white rounded-2xl p-5 shadow-sm border border-gray-100">
            <h3 className="font-bold text-gray-900 mb-4 text-sm">Trending Styles</h3>
            <div className="flex flex-wrap gap-2">
              {TRENDING_TAGS.map((tag) => (
                <button
                  key={tag}
                  onClick={() => {
                    setActiveTag(tag === activeTag ? null : tag)
                    showToast(tag === activeTag ? 'Filter cleared' : `Browsing ${tag}`)
                  }}
                  className={`px-3 py-1.5 rounded-full text-xs font-semibold cursor-pointer transition-all ${
                    tag === activeTag
                      ? 'bg-[#037cb4] text-white shadow-md shadow-[#037cb4]/20'
                      : 'bg-gray-50 text-gray-600 hover:bg-[#e8f3fa] hover:text-[#037cb4]'
                  }`}
                >
                  {tag}
                </button>
              ))}
            </div>
          </div>

          {/* Premium */}
          <div className="relative overflow-hidden bg-gradient-to-br from-[#025a83] via-[#037cb4] to-[#05a0e8] rounded-2xl p-5 text-white shadow-xl">
            <div className="absolute -right-8 -top-8 w-32 h-32 bg-white/10 rounded-full blur-2xl pointer-events-none" />
            <div className="absolute -left-4 -bottom-4 w-20 h-20 bg-white/5 rounded-full blur-xl pointer-events-none" />
            <Sparkles className="w-6 h-6 mb-3 opacity-90" />
            <h3 className="font-bold text-lg leading-tight mb-2">Premium Feedback</h3>
            <p className="text-sm text-blue-100 leading-relaxed mb-5 opacity-90">
              Get professional stylist ratings on your weekly outfits.
            </p>
            <button
              onClick={() => setProOpen(true)}
              className="bg-white text-[#037cb4] px-5 py-2.5 rounded-xl text-sm font-bold hover:bg-gray-50 transition-all shadow-sm active:scale-95"
            >
              Go Pro →
            </button>
          </div>

          {/* Recently rated */}
          <div className="bg-white rounded-2xl p-5 shadow-sm border border-gray-100">
            <h3 className="font-bold text-gray-900 mb-4 text-sm">Recently Rated</h3>
            <div className="grid grid-cols-3 gap-2">
              {RECENTLY_RATED_IMGS.map((img, i) => (
                <button
                  key={i}
                  onClick={() => showToast('Opening look details...')}
                  className="group relative overflow-hidden rounded-xl aspect-[3/4] bg-gray-100"
                >
                  <img src={img} alt={`Look ${i + 1}`} className="w-full h-full object-cover transition-transform duration-300 group-hover:scale-110" />
                  <div className="absolute inset-0 bg-black/0 group-hover:bg-black/20 transition-colors flex items-center justify-center">
                    <Star className="w-5 h-5 text-white opacity-0 group-hover:opacity-100 drop-shadow transition-opacity" />
                  </div>
                </button>
              ))}
              <button
                onClick={() => showToast('Opening all rated looks...')}
                className="w-full aspect-[3/4] bg-[#e8f3fa] text-[#037cb4] flex items-center justify-center rounded-xl font-bold text-sm hover:bg-[#037cb4] hover:text-white transition-all"
              >
                +12
              </button>
            </div>
          </div>
        </aside>
      </main>

      {/* Go Pro Modal */}
      {proOpen && (
        <div className="fixed inset-0 z-50 bg-black/50 backdrop-blur-sm flex items-center justify-center px-4">
          <div className="bg-white rounded-3xl p-8 max-w-md w-full shadow-2xl relative">
            <button onClick={() => setProOpen(false)} className="absolute top-4 right-4 text-gray-400 hover:text-gray-600 p-1 rounded-lg hover:bg-gray-100">
              <X className="w-5 h-5" />
            </button>
            <div className="w-12 h-12 bg-gradient-to-br from-[#037cb4] to-[#025280] rounded-2xl flex items-center justify-center mb-5 shadow-lg shadow-[#037cb4]/30">
              <Sparkles className="w-6 h-6 text-white" />
            </div>
            <h2 className="text-2xl font-bold text-gray-900 mb-2">Go Premium</h2>
            <p className="text-gray-500 text-sm mb-6 leading-relaxed">Unlock expert stylist feedback, advanced analytics, and exclusive features.</p>
            <ul className="space-y-3 mb-8">
              {['Weekly stylist outfit reviews', 'Unlimited wardrobe analysis', 'Priority badge & profile boost', 'Exclusive trend reports'].map((f) => (
                <li key={f} className="flex items-center gap-3 text-sm text-gray-700">
                  <CheckCircle2 className="w-4 h-4 text-[#037cb4] shrink-0" />
                  {f}
                </li>
              ))}
            </ul>
            <button
              onClick={() => { showToast('🎉 Welcome to Premium!'); setProOpen(false) }}
              className="w-full bg-gradient-to-r from-[#037cb4] to-[#025280] text-white py-3.5 rounded-2xl text-sm font-bold hover:opacity-95 transition-all shadow-lg shadow-[#037cb4]/30 active:scale-[.98]"
            >
              Start for $9.99 / month
            </button>
            <button onClick={() => setProOpen(false)} className="w-full text-center mt-3 text-xs text-gray-400 hover:text-gray-600 transition-colors">
              Maybe later
            </button>
          </div>
        </div>
      )}
    </div>
  )
}

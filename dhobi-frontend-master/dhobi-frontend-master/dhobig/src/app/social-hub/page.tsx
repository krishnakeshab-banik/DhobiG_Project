'use client'

import { useEffect, useState } from 'react'
import { fetchPendingFriendRequests, followUser, type FriendRequest } from '@/lib/api'
import { 
  Users, 
  UserPlus, 
  Sparkles, 
  UserSearch, 
  Search, 
  SlidersHorizontal,
  MoreHorizontal,
  Check,
  X
} from 'lucide-react'

// Mock Data
const FRIENDS = [
  {
    id: '1',
    name: 'Abhiraj',
    handle: '@abhi.raj',
    location: 'Chennai',
    match: 92,
    avatar: 'https://i.pravatar.cc/150?u=abhi',
    bannerColor: 'bg-orange-100',
    tags: ['GYMWEAR', 'AVANT GARDE']
  },
  {
    id: '2',
    name: 'Harshit',
    handle: '@harshit',
    location: 'Delhi',
    match: 88,
    avatar: 'https://i.pravatar.cc/150?u=harshit',
    bannerColor: 'bg-blue-100',
    tags: ['VINTAGE', 'BOHO']
  },
  {
    id: '3',
    name: 'Krish',
    handle: '@banik',
    location: 'Kolkata',
    match: 95,
    avatar: 'https://i.pravatar.cc/150?u=krish',
    bannerColor: 'bg-pink-100',
    tags: ['CLASSIC', 'IVY LEAGUE']
  }
]

const PENDING_REQUESTS = [
  {
    id: '1',
    name: 'Tanya',
    time: 'Requested 2 days ago',
    avatar: 'https://i.pravatar.cc/150?u=tanya'
  },
  {
    id: '2',
    name: 'Raghav',
    time: 'Requested 5 days ago',
    avatar: 'https://i.pravatar.cc/150?u=raghav'
  }
]

const STYLE_TWINS = [
  {
    id: '1',
    name: 'Vidhi',
    match: 98,
    style: 'Minimalism',
    avatar: 'https://i.pravatar.cc/150?u=vidhi'
  },
  {
    id: '2',
    name: 'Abhiraj',
    match: 94,
    style: 'Streetwear',
    avatar: 'https://i.pravatar.cc/150?u=abhi'
  }
]

export default function SocialHubPage() {
  const [activeTab, setActiveTab] = useState('All Friends')
  const [searchQuery, setSearchQuery] = useState('')
  const [friends, setFriends] = useState(FRIENDS)
  const [requests, setRequests] = useState<FriendRequest[]>(PENDING_REQUESTS)
  const [loadingRequests, setLoadingRequests] = useState(true)
  const [requestsError, setRequestsError] = useState<string | null>(null)

  useEffect(() => {
    let mounted = true

    const loadPending = async () => {
      setLoadingRequests(true)
      try {
        const response = await fetchPendingFriendRequests('demo')
        if (!mounted) return
        setRequests(response.data)
        setRequestsError(null)
      } catch (err) {
        if (!mounted) return
        setRequestsError(err instanceof Error ? err.message : 'Unable to load requests')
      } finally {
        if (mounted) setLoadingRequests(false)
      }
    }

    loadPending()
    return () => {
      mounted = false
    }
  }, [])

  const handleAccept = async (id: string | number) => {
    try {
      await followUser('demo', id)
      setRequests((prev) => prev.filter((req) => req.id !== id))
    } catch (error) {
      console.error('Accept failed', error)
    }
  }

  const handleDecline = (id: string | number) => {
    setRequests((prev) => prev.filter((req) => req.id !== id))
  }

  return (
    <div className="min-h-screen bg-white font-sans text-gray-900">


      {/* Main Layout */}
      <main className="max-w-[1400px] mx-auto px-6 py-10">
        {/* Page Header */}
        <div className="flex items-center justify-between mb-8">
          <div>
            <h1 className="text-3xl font-extrabold text-gray-900 mb-1">Social Hub</h1>
            <p className="text-gray-500">Manage your style circle and connect with your twins.</p>
          </div>
          <button className="flex items-center gap-2 bg-[#037cb4] text-white px-6 py-3 rounded-xl font-bold hover:bg-[#026b9c] transition-all shadow-md shadow-[#037cb4]/20 active:scale-95">
            <UserPlus className="w-5 h-5" />
            Invite Friends
          </button>
        </div>

        <div className="flex gap-8">
          {/* Left Sidebar */}
          <aside className="w-72 shrink-0 space-y-6">
            {/* Navigation Menu */}
            <nav className="bg-white rounded-2xl p-3 shadow-sm border border-gray-100 space-y-1">
              {[
                { label: 'All Friends', icon: Users, count: '128' },
                { label: 'Pending Requests', icon: UserPlus, count: requests.length.toString() },
                { label: 'Style Twins', icon: Sparkles },
                { label: 'Find New People', icon: UserSearch }
              ].map(({ label, icon: Icon, count }) => {
                const isActive = activeTab === label;
                return (
                  <button
                    key={label}
                    onClick={() => setActiveTab(label)}
                    className={`w-full flex items-center justify-between px-4 py-3.5 rounded-xl font-semibold text-sm transition-all ${
                      isActive 
                        ? 'bg-[#037cb4] text-white shadow-md shadow-[#037cb4]/20' 
                        : 'text-gray-600 hover:bg-gray-50 hover:text-[#037cb4]'
                    }`}
                  >
                    <div className="flex items-center gap-3">
                      <Icon className={`w-5 h-5 ${isActive ? 'text-white' : 'text-gray-400'}`} />
                      {label}
                    </div>
                    {count && (
                      <span className={`px-2.5 py-0.5 rounded-full text-xs font-bold ${
                        isActive 
                          ? 'bg-white/20 text-white' 
                          : 'bg-gray-100 text-gray-500'
                      }`}>
                        {count}
                      </span>
                    )}
                  </button>
                )
              })}
            </nav>

            {/* Style Twins Widget */}
            <div className="bg-gradient-to-br from-[#4fa0c5] to-[#71badb] rounded-2xl p-5 shadow-lg text-white">
              <div className="flex items-center gap-2 mb-6">
                <Sparkles className="w-5 h-5" />
                <h3 className="font-bold">Style Twins</h3>
              </div>
              
              <div className="space-y-4 mb-6">
                {STYLE_TWINS.map(twin => (
                  <div key={twin.id} className="flex items-center gap-3">
                    <img src={twin.avatar} alt={twin.name} className="w-10 h-10 rounded-full border-2 border-white/30" />
                    <div>
                      <p className="font-bold text-sm leading-tight">{twin.name}</p>
                      <p className="text-white/80 text-xs">{twin.match}% Match · {twin.style}</p>
                    </div>
                  </div>
                ))}
              </div>

              <button className="w-full py-2.5 bg-white/20 hover:bg-white/30 transition-colors rounded-xl text-sm font-bold backdrop-blur-sm">
                View All Matches
              </button>
            </div>
          </aside>

          {/* Main Content Area */}
          <div className="flex-1 min-w-0">
            
            {activeTab === 'All Friends' && (
              <>
                {/* Search and Filter */}
                <div className="flex gap-4 mb-8">
                  <div className="flex-1 relative group">
                    <div className="absolute inset-y-0 left-4 flex items-center pointer-events-none">
                      <Search className="w-5 h-5 text-gray-400 group-focus-within:text-[#037cb4] transition-colors" />
                    </div>
                    <input
                      type="text"
                      value={searchQuery}
                      onChange={(e) => setSearchQuery(e.target.value)}
                      placeholder="Search friends by name, style handle, or aesthetic..."
                      className="w-full bg-gray-50/50 border border-gray-100 rounded-2xl py-3.5 pl-12 pr-6 text-sm outline-none focus:border-[#037cb4] focus:ring-4 focus:ring-[#037cb4]/10 transition-all shadow-sm"
                    />
                  </div>
                  <button className="flex items-center gap-2 px-6 py-3.5 bg-white border border-gray-100 rounded-2xl shadow-sm text-sm font-bold text-gray-700 hover:bg-gray-50 transition-all">
                    <SlidersHorizontal className="w-4 h-4" />
                    Filter
                  </button>
                </div>

                {/* Friends Grid */}
                <div className="grid grid-cols-3 gap-6 mb-12">
                  {friends.filter(f => f.name.toLowerCase().includes(searchQuery.toLowerCase())).map(friend => (
                    <div key={friend.id} className="bg-white rounded-3xl border border-gray-100 shadow-sm overflow-hidden flex flex-col hover:shadow-md transition-shadow">
                      {/* Card Banner */}
                      <div className={`h-24 ${friend.bannerColor}`}></div>
                      
                      {/* Card Content */}
                      <div className="px-5 pb-5 pt-0 relative flex-1 flex flex-col">
                        {/* Avatar overlaying banner */}
                        <div className="absolute -top-10 left-5">
                          <img 
                            src={friend.avatar} 
                            alt={friend.name} 
                            className="w-20 h-20 rounded-2xl border-4 border-white object-cover bg-white shadow-sm"
                          />
                        </div>
                        
                        <div className="mt-12 mb-4 flex items-start justify-between">
                          <div>
                            <h3 className="font-bold text-gray-900 text-lg leading-tight">{friend.name}</h3>
                            <p className="text-xs text-gray-400 mt-0.5">{friend.handle} · {friend.location}</p>
                          </div>
                          <span className="bg-[#e8f3fa] text-[#037cb4] text-[10px] font-extrabold px-2 py-1 rounded-md tracking-wide">
                            {friend.match}% Match
                          </span>
                        </div>

                        {/* Tags */}
                        <div className="flex flex-wrap gap-1.5 mb-6">
                          {friend.tags.map(tag => (
                            <span key={tag} className="bg-gray-50 border border-gray-100 text-gray-600 text-[10px] font-bold px-2 py-1 rounded-md uppercase tracking-wider">
                              {tag}
                            </span>
                          ))}
                        </div>

                        {/* Actions */}
                        <div className="mt-auto flex gap-2">
                          <button className="flex-1 bg-[#037cb4] hover:bg-[#026b9c] text-white py-2.5 rounded-xl text-sm font-bold transition-colors">
                            Message
                          </button>
                          <button className="p-2.5 bg-gray-50 hover:bg-gray-100 text-gray-600 rounded-xl transition-colors">
                            <MoreHorizontal className="w-5 h-5" />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Pending Requests Section */}
                {requests.length > 0 && (
                  <div>
                    <div className="flex items-center gap-2 mb-6">
                      <UserPlus className="w-5 h-5 text-[#037cb4]" />
                      <h2 className="text-xl font-bold text-gray-900">Pending Requests</h2>
                    </div>

                    <div className="bg-white rounded-3xl border border-gray-100 shadow-sm overflow-hidden">
                      {requests.map((req, i) => (
                        <div key={req.id} className={`p-4 flex items-center justify-between ${i !== requests.length - 1 ? 'border-b border-gray-50' : ''}`}>
                          <div className="flex items-center gap-4">
                            <img src={req.avatar} alt={req.name} className="w-12 h-12 rounded-xl object-cover" />
                            <div>
                              <h4 className="font-bold text-gray-900">{req.name}</h4>
                              <p className="text-xs text-gray-400 mt-0.5">{req.time}</p>
                            </div>
                          </div>
                          <div className="flex items-center gap-2">
                            <button 
                              onClick={() => handleAccept(req.id)}
                              className="bg-[#037cb4] hover:bg-[#026b9c] text-white px-5 py-2 rounded-xl text-sm font-bold transition-colors"
                            >
                              Accept
                            </button>
                            <button 
                              onClick={() => handleDecline(req.id)}
                              className="bg-gray-100 hover:bg-gray-200 text-gray-600 px-5 py-2 rounded-xl text-sm font-bold transition-colors"
                            >
                              Decline
                            </button>
                          </div>
                        </div>
                      ))}
                    </div>
                  </div>
                )}
              </>
            )}

            {activeTab === 'Pending Requests' && (
              <div>
                <div className="flex items-center gap-2 mb-6">
                  <UserPlus className="w-6 h-6 text-[#037cb4]" />
                  <h2 className="text-2xl font-bold text-gray-900">Pending Requests ({requests.length})</h2>
                </div>
                {loadingRequests ? (
                  <div className="rounded-3xl border border-[#eef1f4] bg-white p-8 text-center text-gray-500">
                    Loading pending requests…
                  </div>
                ) : requestsError ? (
                  <div className="rounded-3xl border border-[#fee2e2] bg-[#fff1f2] p-8 text-center text-red-600">
                    {requestsError}
                  </div>
                ) : requests.length === 0 ? (
                  <div className="text-center py-20 text-gray-400">
                    <UserPlus className="w-12 h-12 mx-auto mb-4 opacity-30" />
                    <h3 className="text-xl font-bold text-gray-900 mb-2">No pending requests</h3>
                    <p>You're all caught up!</p>
                  </div>
                ) : (
                  <div className="bg-white rounded-3xl border border-gray-100 shadow-sm overflow-hidden">
                    {requests.map((req, i) => (
                      <div key={req.id} className={`p-6 flex items-center justify-between ${i !== requests.length - 1 ? 'border-b border-gray-50' : ''}`}>
                        <div className="flex items-center gap-5">
                          <img src={req.avatar || `https://i.pravatar.cc/150?u=${req.id}`} alt={req.name || 'Pending request'} className="w-16 h-16 rounded-2xl object-cover" />
                          <div>
                            <h4 className="text-lg font-bold text-gray-900">{req.name || req.sender_name || 'Pending request'}</h4>
                            <p className="text-sm text-gray-500 mt-1">{req.time || 'Requested recently'}</p>
                            <button className="text-sm font-semibold text-[#037cb4] hover:underline mt-1">View Style Profile</button>
                          </div>
                        </div>
                        <div className="flex items-center gap-3">
                          <button 
                            onClick={() => handleAccept(req.id)}
                            className="bg-[#037cb4] hover:bg-[#026b9c] text-white px-6 py-2.5 rounded-xl text-sm font-bold transition-colors"
                          >
                            Accept Request
                          </button>
                          <button 
                            onClick={() => handleDecline(req.id)}
                            className="bg-gray-100 hover:bg-gray-200 text-gray-600 px-6 py-2.5 rounded-xl text-sm font-bold transition-colors"
                          >
                            Decline
                          </button>
                        </div>
                      </div>
                    ))}
                  </div>
                )}
              </div>
            )}

            {activeTab === 'Style Twins' && (
              <div>
                <div className="flex items-center gap-2 mb-6">
                  <Sparkles className="w-6 h-6 text-[#037cb4]" />
                  <h2 className="text-2xl font-bold text-gray-900">Your Style Twins</h2>
                </div>
                <div className="grid grid-cols-2 gap-6">
                  {STYLE_TWINS.map(twin => (
                    <div key={twin.id} className="bg-white rounded-3xl border border-gray-100 shadow-sm p-6 flex flex-col items-center text-center hover:shadow-md transition-all">
                      <div className="relative mb-5">
                        <img src={twin.avatar} alt={twin.name} className="w-24 h-24 rounded-full object-cover border-4 border-white shadow-md mx-auto" />
                        <div className="absolute -bottom-2 -right-2 bg-gradient-to-r from-blue-500 to-cyan-400 text-white text-[10px] font-bold px-2.5 py-1 rounded-full border-2 border-white shadow-sm">
                          {twin.match}%
                        </div>
                      </div>
                      <h3 className="text-xl font-bold text-gray-900">{twin.name}</h3>
                      <p className="text-sm text-[#037cb4] font-semibold mt-1 mb-2">Matching Aesthetic: {twin.style}</p>
                      <p className="text-xs text-gray-500 mb-6 max-w-[200px]">You and {twin.name} have similar outfit patterns and color choices.</p>
                      <button className="w-full bg-gray-50 hover:bg-[#e8f3fa] hover:text-[#037cb4] text-gray-700 py-3 rounded-xl text-sm font-bold transition-colors border border-gray-100">
                        View Profile
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            )}

            {activeTab === 'Find New People' && (
              <div className="text-center py-24 bg-gray-50 rounded-3xl border border-gray-100 border-dashed">
                <UserSearch className="w-16 h-16 mx-auto mb-5 opacity-20 text-[#037cb4]" />
                <h2 className="text-2xl font-bold text-gray-900 mb-3">Discover New Connections</h2>
                <p className="text-gray-500 max-w-md mx-auto mb-8">We're analyzing your wardrobe to find the best style matches in your area. Check back soon for personalized recommendations!</p>
                <button className="bg-[#037cb4] text-white px-8 py-3.5 rounded-xl font-bold hover:bg-[#026b9c] transition-colors shadow-sm">
                  Update Style Preferences
                </button>
              </div>
            )}
            
          </div>
        </div>
      </main>
    </div>
  )
}

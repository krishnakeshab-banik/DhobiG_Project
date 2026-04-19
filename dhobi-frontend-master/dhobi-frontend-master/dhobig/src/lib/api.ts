export type Cloth = {
  id: string
  name: string
  brand: string
  category: string
  color: string
  fabric: string
  image: string
  lastWorn: string
  lastWashed: string
  location?: string
  care?: string
  isFavorite?: boolean
  inBasket?: boolean
  barcode_id?: string
  optional_images?: string[]
  metadata?: Record<string, unknown>
}

export type FeedPost = {
  id: string | number
  image: string
  description: string
}

export type ItineraryDay = {
  id: string | number
  date: string
  title: string
  activity: string
}

export type ScheduleItem = {
  event: string
  time: string
  suggestions: Array<{ outfit_id: string | number; confidence: number }>
}

export type FriendRequest = {
  id: string | number
  name?: string
  sender_name?: string
  sender_id?: string | number
  time?: string
  avatar?: string
}

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL?.replace(/\/$/, '') ?? 'http://localhost:8000'

async function request<T>(path: string, options: RequestInit = {}) {
  const res = await fetch(`${API_BASE}${path}`, {
    headers: {
      ...(options.headers || {}),
    },
    ...options,
  })

  if (!res.ok) {
    const body = await res.text()
    throw new Error(`API request failed: ${res.status} ${body}`)
  }

  return (await res.json()) as T
}

export async function fetchWardrobe() {
  return request<{ success: boolean; data: Cloth[] }>('/api/v1/wardrobe/')
}

export async function detectCloth(formData: FormData) {
  const res = await fetch(`${API_BASE}/api/v1/wardrobe/detect/`, {
    method: 'POST',
    body: formData,
  })

  if (!res.ok) {
    const body = await res.text()
    throw new Error(`Detect request failed: ${res.status} ${body}`)
  }

  return (await res.json()) as { success: boolean; data: Cloth }
}

export async function saveCloth(cloth: Partial<Cloth>) {
  return request<{ success: boolean; data: Cloth }>('/api/v1/wardrobe/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(cloth),
  })
}

export async function fetchFavorites() {
  return request<{ success: boolean; data: Cloth[] }>('/api/v1/wardrobe/favorites/')
}

export async function createUser(user: {
  name: string
  email: string
  phone: string
  room_id: string
  bed_number: string
}) {
  return request<{ success: boolean; data: any }>('/api/v1/users/create/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(user),
  })
}

export async function fetchFeed(userId = 'demo') {
  return request<{ success: boolean; data: FeedPost[] }>(
    `/api/v1/feed/?user_id=${encodeURIComponent(userId)}`
  )
}

export async function fetchItinerary(tripId: string | number) {
  return request<{ success: boolean; data: ItineraryDay[] }>(
    `/api/v1/itinerary/trip/${tripId}/all/`
  )
}

export async function sendChatMessage(message: string, options?: { userId?: string; tripId?: string | number }) {
  return request<{ success: boolean; data: { reply: string } }>('/api/v1/chatbot/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ message, ...options }),
  })
}

export async function deleteCloth(clothId: string) {
  return request<{ success: boolean; data: any }>(`/api/v1/wardrobe/${encodeURIComponent(clothId)}/delete/`, {
    method: 'DELETE',
  })
}

export async function createItineraryTrip(payload: {
  destination: string
  startDate: string
  endDate: string
  occasion?: string
  weather?: string
  specialRequest?: string
}) {
  return request<{ success: boolean; data: { trip_id: number } }>('/api/v1/itinerary/generate/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(payload),
  })
}

export async function fetchSchedule(userId = 'demo') {
  return request<{ success: boolean; data: ScheduleItem[] }>(
    `/api/v1/calendar/schedule/?user_id=${encodeURIComponent(userId)}`
  )
}

export async function syncCalendarEvent(userId = 'demo', eventData: Record<string, unknown>) {
  return request<{ success: boolean; data: { event_id: string } }>(
    '/api/v1/calendar/sync/',
    {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ user_id: userId, event: eventData }),
    }
  )
}

export async function fetchPendingFriendRequests(userId = 'demo') {
  return request<{ success: boolean; data: FriendRequest[] }>(
    `/api/v1/social/friend-request/pending/?user_id=${encodeURIComponent(userId)}`
  )
}

export async function followUser(followerId = 'demo', userId: string | number) {
  return request<{ success: boolean }>(`/api/v1/social/follow/${userId}/`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ follower_id: followerId }),
  })
}

export async function unfollowUser(followerId = 'demo', userId: string | number) {
  return request<{ success: boolean }>(`/api/v1/social/unfollow/${userId}/`, {
    method: 'DELETE',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ follower_id: followerId }),
  })
}

export async function toggleFavorite(clothId: string) {
  return request<{ success: boolean; data: { isFavorite: boolean } }>(`/api/v1/wardrobe/${clothId}/favorite/`, {
    method: 'POST',
  })
}

export async function toggleBasket(clothId: string) {
  return request<{ success: boolean; data: { inBasket: boolean } }>(`/api/v1/wardrobe/${clothId}/basket/`, {
    method: 'POST',
  })
}

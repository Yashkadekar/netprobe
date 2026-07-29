import { create } from 'zustand'

export interface AuditEvent {
  id: string
  timestamp: string
  action: string
  actor: string
  category: 'SECURITY' | 'SCAN' | 'CONNECTOR' | 'AI' | 'REPORT'
  severity: 'INFO' | 'WARNING' | 'CRITICAL'
  details: string
}

interface NotificationState {
  notifications: AuditEvent[]
  unreadCount: number
  addNotification: (event: Omit<AuditEvent, 'id' | 'timestamp'>) => void
  markAllRead: () => void
  clearAll: () => void
}

export const useNotificationStore = create<NotificationState>((set) => ({
  notifications: [],
  unreadCount: 0,
  addNotification: (evt) => {
    const newEvt: AuditEvent = {
      ...evt,
      id: `evt-${Date.now()}-${Math.random().toString(36).substring(2, 6)}`,
      timestamp: new Date().toISOString()
    }
    set((state) => ({
      notifications: [newEvt, ...state.notifications],
      unreadCount: state.unreadCount + 1
    }))
  },
  markAllRead: () => set({ unreadCount: 0 }),
  clearAll: () => set({ notifications: [], unreadCount: 0 })
}))

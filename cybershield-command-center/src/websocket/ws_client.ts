export type MessageHandler = (data: any) => void

export class WebSocketClient {
  private url: string
  private ws: WebSocket | null = null
  private listeners: Map<string, Set<MessageHandler>> = new Map()
  private reconnectInterval: number = 3000
  private isConnected: boolean = false

  constructor(url?: string) {
    const wsProto = window.location.protocol === 'https:' ? 'wss:' : 'ws:'
    const defaultUrl = `${wsProto}//${window.location.host}/api/v1/ws/logs`
    this.url = url || import.meta.env.VITE_WS_URL || defaultUrl
  }

  public connect() {
    if (this.ws && (this.ws.readyState === WebSocket.CONNECTING || this.ws.readyState === WebSocket.OPEN)) {
      return
    }

    try {
      this.ws = new WebSocket(this.url)

      this.ws.onopen = () => {
        this.isConnected = true
        console.log('[WS] Connected to CyberShield Live Stream')
      }

      this.ws.onmessage = (event) => {
        try {
          const parsed = JSON.parse(event.data)
          this.emit('message', parsed)
          if (parsed.channel) {
            this.emit(parsed.channel, parsed)
          }
        } catch (e) {
          this.emit('raw', event.data)
        }
      }

      this.ws.onclose = () => {
        this.isConnected = false
        console.log(`[WS] Disconnected. Reconnecting in ${this.reconnectInterval}ms...`)
        setTimeout(() => this.connect(), this.reconnectInterval)
      }

      this.ws.onerror = (err) => {
        console.warn('[WS] Error encountered:', err)
        this.ws?.close()
      }
    } catch (err) {
      console.warn('[WS] Connection exception:', err)
    }
  }

  public subscribe(channel: string, handler: MessageHandler) {
    if (!this.listeners.has(channel)) {
      this.listeners.set(channel, new Set())
    }
    this.listeners.get(channel)!.add(handler)

    return () => {
      this.listeners.get(channel)?.delete(handler)
    }
  }

  private emit(channel: string, data: any) {
    const channelListeners = this.listeners.get(channel)
    if (channelListeners) {
      channelListeners.forEach(handler => handler(data))
    }
  }

  public send(data: any) {
    if (this.ws && this.ws.readyState === WebSocket.OPEN) {
      this.ws.send(typeof data === 'string' ? data : JSON.stringify(data))
    }
  }
}

export const wsClient = new WebSocketClient()

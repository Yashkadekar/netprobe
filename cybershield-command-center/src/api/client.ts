import axios from 'axios'

const BASE_URL = import.meta.env.VITE_API_URL || '/api/v1'

export const apiClient = axios.create({
  baseURL: BASE_URL,
  timeout: 15000,
  headers: {
    'Content-Type': 'application/json',
    'Accept': 'application/json'
  }
})

// Request Interceptor: Attach JWT token from localStorage/Zustand
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('cybershield_token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => Promise.reject(error)
)

// Response Interceptor: Handle 401 Unauthorized refresh & global error handling
apiClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const originalRequest = error.config
    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true
      try {
        const refreshToken = localStorage.getItem('cybershield_refresh_token')
        if (refreshToken) {
          const res = await axios.post(`${BASE_URL}/auth/refresh`, { refresh_token: refreshToken })
          const newToken = res.data.access_token
          localStorage.setItem('cybershield_token', newToken)
          originalRequest.headers.Authorization = `Bearer ${newToken}`
          return apiClient(originalRequest)
        }
      } catch (refreshErr) {
        localStorage.removeItem('cybershield_token')
        localStorage.removeItem('cybershield_refresh_token')
        window.location.href = '/login'
      }
    }
    return Promise.reject(error)
  }
)

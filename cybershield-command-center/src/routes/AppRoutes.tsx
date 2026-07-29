import React from 'react'
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom'
import MainLayout from '../components/layout/MainLayout'
import ProtectedRoute from './ProtectedRoute'

import LoginPage from '../pages/LoginPage'
import Dashboard from '../pages/Dashboard'
import ScanCenter from '../pages/ScanCenter'
import Topology from '../pages/Topology'
import AssetInventory from '../pages/AssetInventory'
import RiskDashboard from '../pages/RiskDashboard'
import Reports from '../pages/Reports'
import AIInsights from '../pages/AIInsights'
import ASNIntelligencePage from '../pages/ASNIntelligencePage'
import ConnectorHealthPage from '../pages/ConnectorHealthPage'
import ConnectorMetricsPage from '../pages/ConnectorMetricsPage'
import JobCenterPage from '../pages/JobCenterPage'
import DeveloperApiExplorerPage from '../pages/DeveloperApiExplorerPage'
import UsersPage from '../pages/UsersPage'
import SettingsPage from '../pages/SettingsPage'

export default function AppRoutes() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/login" element={<LoginPage />} />

        {/* Protected Command Center Routes */}
        <Route
          path="/"
          element={
            <ProtectedRoute>
              <MainLayout>
                <Dashboard onNavigate={(page) => {}} />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/asn"
          element={
            <ProtectedRoute>
              <MainLayout>
                <ASNIntelligencePage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/discovery"
          element={
            <ProtectedRoute>
              <MainLayout>
                <ScanCenter />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/assets"
          element={
            <ProtectedRoute>
              <MainLayout>
                <AssetInventory />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/surveillance"
          element={
            <ProtectedRoute>
              <MainLayout>
                <RiskDashboard />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/wireless"
          element={
            <ProtectedRoute>
              <MainLayout>
                <AssetInventory />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/ai-summary"
          element={
            <ProtectedRoute>
              <MainLayout>
                <AIInsights />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/reports"
          element={
            <ProtectedRoute>
              <MainLayout>
                <Reports />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/connectors/health"
          element={
            <ProtectedRoute>
              <MainLayout>
                <ConnectorHealthPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/connectors/metrics"
          element={
            <ProtectedRoute>
              <MainLayout>
                <ConnectorMetricsPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/jobs"
          element={
            <ProtectedRoute>
              <MainLayout>
                <JobCenterPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/developer/api-explorer"
          element={
            <ProtectedRoute>
              <MainLayout>
                <DeveloperApiExplorerPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/users"
          element={
            <ProtectedRoute requiredRole="ADMIN">
              <MainLayout>
                <UsersPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />
        <Route
          path="/settings"
          element={
            <ProtectedRoute>
              <MainLayout>
                <SettingsPage />
              </MainLayout>
            </ProtectedRoute>
          }
        />

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  )
}

import React from 'react'
import { Routes, Route, Navigate } from 'react-router-dom'
import NavBar from './components/NavBar'
import Login from './pages/Login'
import Register from './pages/Register'
import BuyerDashboard from './pages/BuyerDashboard'
import SellerDashboard from './pages/SellerDashboard'
import TasksBrowse from './pages/TasksBrowse'
import TaskCreate from './pages/TaskCreate'
import TaskDetail from './pages/TaskDetail'
import Payment from './pages/Payment'
import ProtectedRoute from './components/ProtectedRoute'

export default function App() {
  return (
    <div>
      <NavBar />
      <div style={{ padding: '1rem' }}>
        <Routes>
          <Route path="/" element={<Navigate to="/login" />} />
          <Route path="/login" element={<Login />} />
          <Route path="/register" element={<Register />} />

          <Route
            path="/buyer"
            element={<ProtectedRoute allowedRoles={["buyer"]}><BuyerDashboard /></ProtectedRoute>}
          />
          <Route
            path="/seller"
            element={<ProtectedRoute allowedRoles={["seller"]}><SellerDashboard /></ProtectedRoute>}
          />

          <Route
            path="/tasks/browse"
            element={<ProtectedRoute allowedRoles={["seller"]}><TasksBrowse /></ProtectedRoute>}
          />
          <Route
            path="/tasks/create"
            element={<ProtectedRoute allowedRoles={["buyer"]}><TaskCreate /></ProtectedRoute>}
          />
          <Route
            path="/tasks/:id"
            element={<ProtectedRoute allowedRoles={["buyer", "seller"]}><TaskDetail /></ProtectedRoute>}
          />
          <Route
            path="/pay/:taskId"
            element={<ProtectedRoute allowedRoles={["buyer"]}><Payment /></ProtectedRoute>}
          />
        </Routes>
      </div>
    </div>
  )
}

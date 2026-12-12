import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App.jsx'
import { OfflineBanner } from './studio_v2/OfflineBanner.jsx'
import './index.css'

ReactDOM.createRoot(document.getElementById('root')).render(
  <React.StrictMode>
    <OfflineBanner />
    <App />
  </React.StrictMode>,
)

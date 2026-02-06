import React, { useState, useEffect } from 'react';

import {
  SalesChart,
  UnitsChart,
  InventoryChart,
  AnalyticsChart
} from "./components/Charts";

import { Header, Footer } from "./components/Layout"; // ✅ FIXED
import "./styles/App.css"; // ✅ FIXED


const App = () => {
  const [activeTab, setActiveTab] = useState('sales');

  const renderContent = () => {
    switch (activeTab) {
      case 'sales':
        return (
          <div className="charts-grid">
            <SalesChart />
            <UnitsChart />
          </div>
        );
      case 'analytics':
        return (
          <div className="charts-grid">
            <AnalyticsChart />
          </div>
        );
      case 'inventory':
        return (
          <div className="charts-grid">
            <InventoryChart />
          </div>
        );
      default:
        return null;
    }
  };

  return (
    <div className="app">
      <Header />
      <nav className="app-nav">
        <button
          className={`nav-btn ${activeTab === 'sales' ? 'active' : ''}`}
          onClick={() => setActiveTab('sales')}
        >
          📈 Sales
        </button>
        <button
          className={`nav-btn ${activeTab === 'analytics' ? 'active' : ''}`}
          onClick={() => setActiveTab('analytics')}
        >
          📊 Analytics
        </button>
        <button
          className={`nav-btn ${activeTab === 'inventory' ? 'active' : ''}`}
          onClick={() => setActiveTab('inventory')}
        >
          📦 Inventory
        </button>
      </nav>
      <main className="app-main">{renderContent()}</main>
      <Footer />
    </div>
  );
};

export default App;

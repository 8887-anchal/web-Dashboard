import React, { useState, useEffect } from 'react';
import { healthCheck } from '../services/api';
import '../styles/Header.css';

export const Header = ({ onHealthCheck }) => {
  const [isHealthy, setIsHealthy] = useState(null);

  useEffect(() => {
    checkHealth();
  }, []);

  const checkHealth = async () => {
    try {
      const response = await healthCheck();
      setIsHealthy(response.data.status === 'healthy');
      if (onHealthCheck) onHealthCheck(response.data);
    } catch (err) {
      setIsHealthy(false);
    }
  };

  return (
    <header className="app-header">
      <div className="header-content">
        <h1>📊 Data Visualization Dashboard</h1>
        <div className="health-status">
          <span className={`status-badge ${isHealthy ? 'healthy' : 'unhealthy'}`}>
            {isHealthy ? '✓ Connected' : '✗ Disconnected'}
          </span>
          <button onClick={checkHealth} className="refresh-btn">
            🔄 Refresh
          </button>
        </div>
      </div>
    </header>
  );
};

export const Footer = () => {
  return (
    <footer className="app-footer">
      <p>&copy; 2024 Data Visualization Dashboard. Built with React, FastAPI, and MongoDB.</p>
    </footer>
  );
};

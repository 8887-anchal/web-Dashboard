import axios from 'axios';

const API_BASE_URL =
  import.meta.env.VITE_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 10000,
});

// Sales endpoints
export const salesService = {
  getAll: () => api.get('/sales/'),
  getMonthlySales: (months = 12) =>
    api.get('/sales/monthly', { params: { months } }),
  getSalesTrend: (days = 30) =>
    api.get('/sales/trend', { params: { days } }),
  getSalesSummary: () => api.get('/sales/summary'),
  createSale: (data) => api.post('/sales/', data),
};

// Analytics endpoints
export const analyticsService = {
  getAll: () => api.get('/analytics/'),
  getByMetric: (metricName) =>
    api.get(`/analytics/by-metric/${metricName}`),
  getByCategory: (category) =>
    api.get(`/analytics/by-category/${category}`),
  getDashboard: () => api.get('/analytics/dashboard'),
  createRecord: (data) => api.post('/analytics/', data),
};

// Inventory endpoints
export const inventoryService = {
  getAll: () => api.get('/inventory/'),
  getByLocation: (warehouse) =>
    api.get(`/inventory/by-location/${warehouse}`),
  getSummary: () => api.get('/inventory/summary'),
  getLowStock: (threshold = 50) =>
    api.get('/inventory/low-stock', { params: { threshold } }),
  createRecord: (data) => api.post('/inventory/', data),
};

// Health check
export const healthCheck = () => api.get('/health');

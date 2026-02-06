import React, { useState, useEffect } from 'react';
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js';
import { Line, Bar, Pie, Doughnut } from 'react-chartjs-2';
import { salesService, analyticsService, inventoryService } from '../services/api';
import '../styles/Dashboard.css';

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement
);

export const SalesChart = () => {
  const [chartData, setChartData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchSalesData = async () => {
      try {
        const response = await salesService.getMonthlySales(12);
        if (response.data.data.length > 0) {
          setChartData({
            labels: response.data.data.map((d) => d._id || 'Unknown'),
            datasets: [
              {
                label: 'Revenue ($)',
                data: response.data.data.map((d) => d.total_revenue || 0),
                backgroundColor: 'rgba(75, 192, 192, 0.5)',
                borderColor: 'rgba(75, 192, 192, 1)',
                tension: 0.1,
              },
            ],
          });
        }
        setLoading(false);
      } catch (err) {
        setError('Failed to fetch sales data: ' + err.message);
        setLoading(false);
      }
    };

    fetchSalesData();
  }, []);

  if (loading) return <div className="chart-container"><p>Loading sales data...</p></div>;
  if (error) return <div className="chart-container error"><p>{error}</p></div>;

  return (
    <div className="chart-container">
      <h3>Monthly Sales Revenue</h3>
      {chartData && <Line data={chartData} options={{ responsive: true, maintainAspectRatio: true }} />}
    </div>
  );
};

export const UnitsChart = () => {
  const [chartData, setChartData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await salesService.getMonthlySales(12);
        if (response.data.data.length > 0) {
          setChartData({
            labels: response.data.data.map((d) => d._id || 'Unknown'),
            datasets: [
              {
                label: 'Units Sold',
                data: response.data.data.map((d) => d.total_units || 0),
                backgroundColor: 'rgba(153, 102, 255, 0.5)',
                borderColor: 'rgba(153, 102, 255, 1)',
              },
            ],
          });
        }
        setLoading(false);
      } catch (err) {
        console.error('Error fetching units data:', err);
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div className="chart-container"><p>Loading...</p></div>;

  return (
    <div className="chart-container">
      <h3>Monthly Units Sold</h3>
      {chartData && <Bar data={chartData} options={{ responsive: true, maintainAspectRatio: true }} />}
    </div>
  );
};

export const InventoryChart = () => {
  const [chartData, setChartData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await inventoryService.getSummary();
        if (response.data.summary.length > 0) {
          setChartData({
            labels: response.data.summary.map((d) => d._id || 'Unknown'),
            datasets: [
              {
                label: 'Total Quantity',
                data: response.data.summary.map((d) => d.total_quantity || 0),
                backgroundColor: [
                  'rgba(255, 99, 132, 0.5)',
                  'rgba(54, 162, 235, 0.5)',
                  'rgba(255, 206, 86, 0.5)',
                  'rgba(75, 192, 192, 0.5)',
                  'rgba(153, 102, 255, 0.5)',
                ],
              },
            ],
          });
        }
        setLoading(false);
      } catch (err) {
        console.error('Error fetching inventory data:', err);
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div className="chart-container"><p>Loading...</p></div>;

  return (
    <div className="chart-container">
      <h3>Inventory by Warehouse</h3>
      {chartData && <Doughnut data={chartData} options={{ responsive: true, maintainAspectRatio: true }} />}
    </div>
  );
};

export const AnalyticsChart = () => {
  const [chartData, setChartData] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const response = await analyticsService.getDashboard();
        if (response.data.metrics.length > 0) {
          setChartData({
            labels: response.data.metrics.map((m) => m._id || 'Unknown'),
            datasets: [
              {
                label: 'Average Value',
                data: response.data.metrics.map((m) => m.avg_value || 0),
                backgroundColor: 'rgba(255, 159, 64, 0.5)',
                borderColor: 'rgba(255, 159, 64, 1)',
              },
            ],
          });
        }
        setLoading(false);
      } catch (err) {
        console.error('Error fetching analytics data:', err);
        setLoading(false);
      }
    };

    fetchData();
  }, []);

  if (loading) return <div className="chart-container"><p>Loading...</p></div>;

  return (
    <div className="chart-container">
      <h3>Analytics Metrics</h3>
      {chartData && <Bar data={chartData} options={{ responsive: true, maintainAspectRatio: true }} />}
    </div>
  );
};

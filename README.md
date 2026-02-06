# Data Visualization Dashboard

A full-stack data visualization dashboard application built with React, FastAPI, and MongoDB. Features interactive charts using Chart.js for real-time data visualization across Sales, Analytics, and Inventory domains.

## 🎯 Features

- **Sales Dashboard**: Monthly revenue trends, units sold analysis
- **Analytics Dashboard**: Comprehensive metrics visualization and aggregation
- **Inventory Dashboard**: Warehouse location tracking and stock levels
- **Real-time Data**: RESTful API with MongoDB integration
- **Responsive Design**: Mobile-friendly UI with Tailwind-inspired styling
- **Health Monitoring**: API health check and connection status
- **Chart.js Integration**: Multiple chart types (Line, Bar, Pie, Doughnut)

## 📋 Prerequisites

- **Node.js** 18+ (for frontend)
- **Python** 3.11+ (for backend)
- **MongoDB** 7.0+ or Docker
- **npm** or **yarn** (package manager)
- **pip** (Python package manager)

## 🚀 Quick Start

### Option 1: Using Docker Compose (Recommended)

1. **Clone or navigate to the project**:
   ```bash
   cd path/to/dashboard
   ```

2. **Start all services**:
   ```bash
   docker-compose up --build
   ```

3. **Access the application**:
   - Frontend: http://localhost:5173
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs
   - MongoDB: localhost:27017

4. **Stop services**:
   ```bash
   docker-compose down
   ```

### Option 2: Manual Setup (Development)

#### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   ```

3. **Activate virtual environment**:
   - **Windows**:
     ```bash
     venv\Scripts\activate
     ```
   - **macOS/Linux**:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment**:
   ```bash
   cp .env.example .env
   ```
   
   Edit `.env` file if needed (default works with local MongoDB):
   ```
   MONGODB_URL=mongodb://localhost:27017
   DATABASE_NAME=dashboard_db
   FASTAPI_ENV=development
   ```

6. **Start MongoDB** (if not using Docker):
   ```bash
   mongod
   ```

7. **Run FastAPI server**:
   ```bash
   uvicorn main:app --reload
   ```
   
   Server runs at: http://localhost:8000

#### Frontend Setup

1. **Navigate to frontend directory** (in a new terminal):
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start development server**:
   ```bash
   npm run dev
   ```
   
   Frontend runs at: http://localhost:5173

4. **Build for production**:
   ```bash
   npm run build
   ```

## 📊 API Endpoints

### Sales
- `GET /api/sales/` - Get all sales data
- `GET /api/sales/monthly` - Get monthly aggregation
- `GET /api/sales/trend` - Get sales trend
- `GET /api/sales/summary` - Get summary statistics
- `POST /api/sales/` - Create sales record

### Analytics
- `GET /api/analytics/` - Get all analytics data
- `GET /api/analytics/by-metric/{metric_name}` - Get by metric
- `GET /api/analytics/by-category/{category}` - Get by category
- `GET /api/analytics/dashboard` - Get dashboard data
- `POST /api/analytics/` - Create analytics record

### Inventory
- `GET /api/inventory/` - Get all inventory data
- `GET /api/inventory/by-location/{warehouse}` - Get by warehouse
- `GET /api/inventory/summary` - Get summary by warehouse
- `GET /api/inventory/low-stock` - Get low stock items
- `POST /api/inventory/` - Create inventory record

### Health
- `GET /api/health` - Check API health status

## 📁 Project Structure

```
.
├── backend/
│   ├── main.py                 # FastAPI application entry point
│   ├── requirements.txt         # Python dependencies
│   ├── Dockerfile             # Backend Docker image
│   ├── .env.example           # Environment variables template
│   ├── models/
│   │   ├── __init__.py
│   │   └── models.py          # Pydantic data models
│   └── routes/
│       ├── __init__.py
│       ├── sales.py           # Sales endpoints
│       ├── analytics.py       # Analytics endpoints
│       └── inventory.py       # Inventory endpoints
├── frontend/
│   ├── src/
│   │   ├── main.jsx           # React entry point
│   │   ├── App.jsx            # Main App component
│   │   ├── components/
│   │   │   ├── Charts.jsx     # Chart components
│   │   │   └── Layout.jsx     # Header/Footer components
│   │   ├── services/
│   │   │   └── api.js         # API client
│   │   └── styles/
│   │       ├── index.css
│   │       ├── App.css
│   │       ├── Header.css
│   │       └── Dashboard.css
│   ├── package.json           # Node dependencies
│   ├── vite.config.js         # Vite configuration
│   ├── index.html             # HTML entry point
│   ├── Dockerfile             # Frontend Docker image
│   └── .gitignore
├── docker-compose.yml         # Docker compose orchestration
└── README.md                  # This file
```

## 🔧 Configuration

### Backend Environment Variables

Create `.env` file in backend directory:

```env
# MongoDB connection URL
MONGODB_URL=mongodb://localhost:27017

# Database name
DATABASE_NAME=dashboard_db

# Environment: development or production
FASTAPI_ENV=development
```

### Frontend Configuration

Frontend can be configured in `frontend/vite.config.js`:

```javascript
server: {
  port: 5173,
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    }
  }
}
```

## 📦 Dependencies

### Backend
- **fastapi** - Web framework
- **uvicorn** - ASGI server
- **pymongo** - MongoDB driver
- **pydantic** - Data validation
- **python-dotenv** - Environment management

### Frontend
- **react** - UI library
- **chart.js** - Charting library
- **react-chartjs-2** - React wrapper for Chart.js
- **axios** - HTTP client
- **vite** - Build tool

## 🧪 Sample Data

To populate with sample data, use the API:

```bash
# Create sample sales record
curl -X POST http://localhost:8000/api/sales/ \
  -H "Content-Type: application/json" \
  -d '{
    "month": "January",
    "revenue": 50000,
    "units_sold": 1200,
    "customer_count": 450
  }'

# Create sample analytics record
curl -X POST http://localhost:8000/api/analytics/ \
  -H "Content-Type: application/json" \
  -d '{
    "metric_name": "user_engagement",
    "value": 85.5,
    "date": "2024-01-23",
    "category": "user_activity"
  }'

# Create sample inventory record
curl -X POST http://localhost:8000/api/inventory/ \
  -H "Content-Type: application/json" \
  -d '{
    "product_name": "Widget A",
    "quantity": 500,
    "warehouse_location": "Warehouse-East"
  }'
```

## 🛠 Development

### Add New Chart Type

1. Update `frontend/src/components/Charts.jsx`:
```javascript
export const NewChart = () => {
  // Component logic
};
```

2. Import and use in `frontend/src/App.jsx`

### Add New API Endpoint

1. Create route file in `backend/routes/`
2. Import router in `backend/main.py`
3. Include router: `app.include_router(router, prefix="/api/...")`

## 🐛 Troubleshooting

### MongoDB Connection Error
- Ensure MongoDB is running: `mongod`
- Check connection string in `.env`
- For Docker: `docker-compose logs mongodb`

### API Connection Error (Frontend)
- Verify backend is running on port 8000
- Check CORS configuration in `backend/main.py`
- Ensure API URL in `frontend/vite.config.js` is correct

### Port Already in Use
- Change port in `vite.config.js` (frontend)
- Change port in `docker-compose.yml` or `uvicorn main:app --port 8001` (backend)

### Docker Build Issues
- Clear cache: `docker-compose build --no-cache`
- Rebuild: `docker-compose up --build`

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Chart.js Documentation](https://www.chartjs.org/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Vite Documentation](https://vitejs.dev/)

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📧 Support

For issues and questions, please open an issue in the repository or contact the maintainers.

---

**Built with ❤️ using React, FastAPI, and MongoDB**

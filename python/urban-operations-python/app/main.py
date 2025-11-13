from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Urban Operations Python Service", version="1.0.0")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message": "Urban Operations Python Service is running", "status": "healthy"}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "python-service"}

@app.get("/api/v1/data/analytics")
async def get_analytics():
    return {
        "traffic_data": {"average_speed": 45.5, "congestion_level": "low"},
        "sensor_data": {"active_sensors": 128, "readings_today": 5420},
        "incidents": {"total_today": 5, "resolved": 3, "pending": 2}
    }

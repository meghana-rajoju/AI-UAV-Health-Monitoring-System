from sqlalchemy import create_engine

DATABASE_URL = (
    "postgresql://postgres:Meghana@1302"
    "@localhost:5432/uav_monitoring_db"
)

engine = create_engine(DATABASE_URL)
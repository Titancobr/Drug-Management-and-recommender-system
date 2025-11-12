from fastapi import FastAPI
from .routers import (
    auth, drugs, suppliers, purchases, sales, users,
    customers, messaging, analytics, feedback, recommend
)

app = FastAPI(title="Drug Management & Recommender System")

# ✅ include all routers
app.include_router(auth.router)
app.include_router(drugs.router)
app.include_router(suppliers.router)
app.include_router(purchases.router)
app.include_router(sales.router)
app.include_router(users.router)
app.include_router(customers.router)
app.include_router(messaging.router)
app.include_router(analytics.router)
app.include_router(feedback.router)
app.include_router(recommend.router)

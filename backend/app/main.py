from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from app.db import supabase

app = FastAPI()

IMPACT_THRESHOLD = 3.0
CONFIDENCE_THRESHOLD = 75
active_connections = []

@app.get("/")
def root():
    return {"message": "Alerts system is running"}


@app.post("/alerts/evaluate")
async def evaluate_alert(payload: dict):
    try:
        # Step 1: Extract values from payload
        impact = abs(payload.get("impact_magnitude", 0))
        confidence = payload.get("confidence_score", 0)

        # Step 2: Apply decision logic
        is_triggered = (
            impact >= IMPACT_THRESHOLD and
            confidence >= CONFIDENCE_THRESHOLD
        )

        # Step 3: Add result to payload
        payload["alert_triggered"] = is_triggered

        # 🔥 Send real-time alert
        if is_triggered:
            for connection in active_connections:
                await connection.send_json(payload)

        # Step 4: Store in database
        response = supabase.table("alerts").insert(payload).execute()

        return {
            "status": "stored",
            "alert_triggered": is_triggered,
            "data": response.data
        }

    except Exception as e:
        return {
            "error": str(e)
        }

@app.get("/alerts/triggered")
def get_triggered_alerts():
    try:
        response = (
            supabase
            .table("alerts")
            .select("*")
            .eq("alert_triggered", True)
            .execute()
        )

        return {
            "status": "success",
            "count": len(response.data),
            "alerts": response.data
        }

    except Exception as e:
        return {"error": str(e)}
    

app = FastAPI()

IMPACT_THRESHOLD = 3.0
CONFIDENCE_THRESHOLD = 75
active_connections = []

@app.get("/")
def root():
    return {"message": "Alerts system is running"}


@app.post("/alerts/evaluate")
async def evaluate_alert(payload: dict):
    try:
        # Step 1: Extract values from payload
        impact = abs(payload.get("impact_magnitude", 0))
        confidence = payload.get("confidence_score", 0)

        # Step 2: Apply decision logic
        is_triggered = (
            impact >= IMPACT_THRESHOLD and
            confidence >= CONFIDENCE_THRESHOLD
        )

        # Step 3: Add result to payload
        payload["alert_triggered"] = is_triggered

        # 🔥 Send real-time alert
        if is_triggered:
            for connection in active_connections:
                await connection.send_json(payload)

        # Step 4: Store in database
        response = supabase.table("alerts").insert(payload).execute()

        return {
            "status": "stored",
            "alert_triggered": is_triggered,
            "data": response.data
        }

    except Exception as e:
        return {
            "error": str(e)
        }

@app.get("/alerts/triggered")
def get_triggered_alerts():
    try:
        response = (
            supabase
            .table("alerts")
            .select("*")
            .eq("alert_triggered", True)
            .execute()
        )

        return {
            "status": "success",
            "count": len(response.data),
            "alerts": response.data
        }

    except Exception as e:
        return {"error": str(e)}
    
@app.websocket("/ws/alerts")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    active_connections.append(websocket)

    try:
        while True:
            await websocket.receive_text()  # keep connection alive
    except WebSocketDisconnect:
        active_connections.remove(websocket)  
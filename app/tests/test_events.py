import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app
transport = ASGITransport(app=app, lifespan="on")

@pytest.mark.asyncio
async def test_create_event():
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.post("/events/", json={
            "name": "Test Event 1",
            "location": "Test City",
            "start_time": "2025-08-05T14:00:00+05:30",
            "end_time": "2025-08-05T16:00:00+05:30",
            "max_capacity": 2
        })
    assert response.status_code == 200
    assert response.json()["name"] == "Test Event 1"

@pytest.mark.asyncio
async def test_list_events():
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        response = await ac.get("/events")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

"""Standalone MoveProof FastAPI experiment.

Independent from the coursework site. The API receives validation requests
but does not store them. The server address is selected at startup.
"""
from pathlib import Path
from typing import Literal

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field

BASE = Path(__file__).resolve().parent
app = FastAPI(title="MoveProof FastAPI Demo", version="0.1.0", docs_url="/docs")
app.mount("/static", StaticFiles(directory=BASE / "static"), name="static")


class InspectionItem(BaseModel):
    room: str = Field(min_length=1, max_length=80)
    name: str = Field(min_length=1, max_length=80)
    condition: Literal["Good", "Damaged", "Unsure"] | None = None
    has_photo: bool = False
    has_video: bool = False
    missing_evidence_acknowledged: bool = False
    notes: str = Field(default="", max_length=1000)


class InspectionRequest(BaseModel):
    property_name: str = Field(min_length=1, max_length=100)
    inspection_type: Literal["move-in", "move-out"]
    items: list[InspectionItem] = Field(min_length=1, max_length=100)


@app.get("/", include_in_schema=False)
def homepage():
    return FileResponse(BASE / "static" / "index.html")


@app.get("/api/health")
def health():
    return {"ok": True, "service": "MoveProof FastAPI demo", "storage": "none"}


@app.get("/api/sample", response_model=InspectionRequest)
def sample_inspection():
    return InspectionRequest(
        property_name="Al Sadd Apartment (test data)",
        inspection_type="move-in",
        items=[
            InspectionItem(room="Living Room", name="Wall", condition="Good", has_photo=True),
            InspectionItem(room="Bathroom", name="Sink", condition="Damaged", notes="Loose tap", missing_evidence_acknowledged=False),
        ],
    )


@app.post("/api/validate-inspection")
def validate_inspection(inspection: InspectionRequest):
    """Validate conditions and evidence exceptions without saving anything."""
    results = []
    missing_conditions = []
    missing_evidence = []
    for index, item in enumerate(inspection.items):
        reasons = []
        if item.condition is None:
            reasons.append("Condition not selected")
            missing_conditions.append({"index": index, "room": item.room, "item": item.name})
        elif not (item.has_photo or item.has_video or item.missing_evidence_acknowledged):
            reasons.append("Add a photo/video or explicitly acknowledge missing evidence")
            missing_evidence.append({"index": index, "room": item.room, "item": item.name})
        results.append(
            {"index": index, "room": item.room, "item": item.name,
             "condition": item.condition, "ready": not reasons, "issues": reasons}
        )

    total = len(inspection.items)
    recorded = sum(item.condition is not None for item in inspection.items)
    can_finish = not missing_conditions and not missing_evidence
    return {
        "property_name": inspection.property_name,
        "inspection_type": inspection.inspection_type,
        "can_finish": can_finish,
        "status": "Ready to finish" if can_finish else "Needs attention",
        "total_items": total,
        "recorded_conditions": recorded,
        "missing_conditions": missing_conditions,
        "missing_evidence": missing_evidence,
        "items": results,
        "saved_to_server": False,
    }

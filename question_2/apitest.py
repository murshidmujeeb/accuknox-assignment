from fastapi import FastAPI



app = FastAPI()

scores=[
    {"name": "Alice", "math": 85, "science": 90, "english": 88},
    {"name": "Bob", "math": 78, "science": 82, "english": 85},
    {"name": "Charlie", "math": None, "science": 88, "english": 90},
    {"name": "David", "math": 80, "science": 75, "english": 120},


]


@app.get("/scores")
async def get_scores():
    return {"scores": scores}
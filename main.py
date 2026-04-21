from fastapi import FastAPI

app = FastAPI()

@app.get("/kundali")
def get_kundali(dob: str, tob: str, pob: str):
    return {
        "lagna": "Aries",
        "sun": "Gemini",
        "moon": "Cancer",
        "input": {
            "dob": dob,
            "tob": tob,
            "pob": pob
        }
    }
import pydantic 
import uvicorn
from project.src.app import app # type: ignore

pydantic.arbitrary_types_allowed = True

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
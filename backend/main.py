from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from optimizer import PortfolioOptimizer
import uvicorn

app = FastAPI(title="Quant Portfolio Optimizer API")

# Enable CORS for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"status": "online", "message": "Quant Portfolio Optimizer API is running"}

class AnalysisRequest(BaseModel):
    tickers: List[str]
    start_date: str
    end_date: str
    risk_free_rate: float = 0.02
    manual_weights: Optional[List[float]] = None

@app.post("/analyze")
async def analyze_portfolio(request: AnalysisRequest):
    try:
        optimizer = PortfolioOptimizer(
            tickers=request.tickers,
            start_date=request.start_date,
            end_date=request.end_date,
            risk_free_rate=request.risk_free_rate
        )
        
        analysis = optimizer.get_analysis(manual_weights=request.manual_weights)
        
        if analysis is None:
            raise HTTPException(status_code=400, detail="Failed to fetch data or compute analysis. Please check the tickers and date range.")
            
        return analysis
    except Exception as e:
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

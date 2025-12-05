import logging
from datetime import datetime

from fastapi import FastAPI, HTTPException, Request, Depends
from fastapi.responses import JSONResponse

from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.middleware import SlowAPIMiddleware

from app.config import settings
from app.models import StudyFeatureRequest, StudyPlanResponse, ErrorResponse
from app.services import generate_plan
from app.persistence import save_plan_sqlite


# -------------------------------
# Logging
# -------------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
)
logger = logging.getLogger("lancaster-ai")


# -------------------------------
# FastAPI App
# -------------------------------
app = FastAPI(
    title=settings.app_name,
    description="AI-powered backend to generate study plans using HuggingFace and SQLite logging.",
    version="1.0.0",
)

# Rate limiting
limiter = Limiter(key_func=get_remote_address)
app.state.limiter = limiter
app.add_middleware(SlowAPIMiddleware)


# -------------------------------
# Token authentication (stretch)
# -------------------------------
def verify_token(request: Request):
    expected = settings.api_key_token
    if expected is None:
        # Auth disabled if no token in env
        return
    incoming = request.headers.get("X-API-Key")
    if incoming != expected:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")


# -------------------------------
# Health endpoint
# -------------------------------
@app.get("/health", tags=["system"])
def health():
    return {
        "status": "ok",
        "service": settings.app_name,
        "timestamp": datetime.utcnow().isoformat() + "Z",
    }


# -------------------------------
# AI Feature Endpoint
# -------------------------------
@app.post(
    "/feature",
    response_model=StudyPlanResponse,
    responses={
        400: {"model": ErrorResponse},
        401: {"model": ErrorResponse},
        500: {"model": ErrorResponse},
        502: {"model": ErrorResponse},
    },
    tags=["feature"],
)
@limiter.limit("5/minute")
def feature(
    request: Request,  # <-- add this
    req: StudyFeatureRequest,
    _auth: None = Depends(verify_token),
):
    if not req.programme or not req.workload:
        raise HTTPException(
            status_code=400,
            detail="programme and workload are required.",
        )

    try:
        logger.info("Request /feature programme=%s", req.programme)

        # Call AI service
        plan_text = generate_plan(req)
        plan = StudyPlanResponse(plan=plan_text)

        # Save to SQLite
        save_plan_sqlite(req.programme, req.workload, req.mood, plan_text)

        return {"plan": plan_text}

    except HTTPException:
        raise
    except RuntimeError as e:
        if "AI_SERVICE_ERROR" in str(e):
            logger.exception("HuggingFace service error")
            raise HTTPException(
                status_code=502,
                detail="Upstream AI service failed. Please try again later.",
            )
        logger.exception("Runtime error in /feature")
        raise HTTPException(status_code=500, detail="Internal server error")
    except Exception:
        logger.exception("Unexpected error in /feature")
        raise HTTPException(status_code=500, detail="Internal server error")


# -------------------------------
# Clean error formatting
# -------------------------------
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(
        status_code=exc.status_code,
        content=ErrorResponse(detail=str(exc.detail)).dict(),
    )

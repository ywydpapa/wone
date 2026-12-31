from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from core.deps import templates

router = APIRouter()


@router.get("/", response_class=HTMLResponse)
async def corporate_home(request: Request):
    """코리아웰페어넘버원 · 웰페어넘버원 공식 홈페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/index.html",
        context={
            "request": request,
            "page_title": "코리아웰페어넘버원 | 웰페어넘버원",
            "active_nav": "home",
        },
    )


@router.get("/company", response_class=HTMLResponse)
async def corporate_company(request: Request):
    """회사소개 페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/company.html",
        context={
            "request": request,
            "page_title": "회사소개 | 코리아웰페어넘버원",
            "active_nav": "company",
        },
    )


@router.get("/ceo", response_class=HTMLResponse)
async def corporate_ceo(request: Request):
    """대표자 소개 페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/ceo.html",
        context={
            "request": request,
            "page_title": "대표자 소개 | 코리아웰페어넘버원",
            "active_nav": "company",
        },
    )


@router.get("/office", response_class=HTMLResponse)
async def corporate_office(request: Request):
    """장애인 공유오피스 및 구직활동 지원 페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/office.html",
        context={
            "request": request,
            "page_title": "공유오피스·구직지원 | 코리아웰페어넘버원",
            "active_nav": "office",
        },
    )


@router.get("/business", response_class=HTMLResponse)
async def corporate_business(request: Request):
    """핵심 사업 영역 페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/business.html",
        context={
            "request": request,
            "page_title": "핵심사업영역 | 코리아웰페어넘버원",
            "active_nav": "business",
        },
    )


@router.get("/support", response_class=HTMLResponse)
async def corporate_support(request: Request):
    """고객지원 및 문의 안내 페이지."""
    return templates.TemplateResponse(
        request=request,
        name="corporate/support.html",
        context={
            "request": request,
            "page_title": "고객지원 | 코리아웰페어넘버원",
            "active_nav": "support",
        },
    )

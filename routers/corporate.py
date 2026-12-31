import os
from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from core.deps import templates

router = APIRouter()


def _seo_context(request: Request, page_title: str, active_nav: str, description: str) -> dict:
    base_url = os.getenv("SITE_BASE_URL", "https://www.wno1.kr").rstrip("/")
    return {
        "request": request,
        "page_title": page_title,
        "active_nav": active_nav,
        "meta_description": description,
        "site_base_url": base_url,
        "naver_verification": os.getenv("NAVER_SITE_VERIFICATION", "").strip(),
        "google_verification": os.getenv("GOOGLE_SITE_VERIFICATION", "").strip(),
    }


@router.get("/robots.txt", response_class=PlainTextResponse)
async def robots_txt():
    """네이버(Yeti), 다음(Daumoa), 구글(Googlebot) 등 검색엔진 크롤러 허용 규칙."""
    base_url = os.getenv("SITE_BASE_URL", "https://www.wno1.kr").rstrip("/")
    content = (
        "User-agent: *\n"
        "Allow: /\n"
        "Allow: /company\n"
        "Allow: /ceo\n"
        "Allow: /office\n"
        "Allow: /business\n"
        "Allow: /support\n"
        "Disallow: /login\n"
        "Disallow: /signup\n"
        "Disallow: /api/\n"
        "Disallow: /portal\n"
        "Disallow: /emp_dash\n"
        "Disallow: /manage_dash\n"
        "Disallow: /erp_\n"
        f"\nSitemap: {base_url}/sitemap.xml\n"
    )
    return PlainTextResponse(content=content, media_type="text/plain; charset=utf-8")


@router.get("/sitemap.xml")
async def sitemap_xml():
    """검색엔진 색인용 사이트맵 XML."""
    base_url = os.getenv("SITE_BASE_URL", "https://www.wno1.kr").rstrip("/")
    urls = [
        ("/", "1.0", "weekly"),
        ("/company", "0.9", "monthly"),
        ("/ceo", "0.8", "monthly"),
        ("/office", "0.9", "weekly"),
        ("/business", "0.8", "monthly"),
        ("/support", "0.7", "monthly"),
    ]
    items = "\n".join(
        f"""  <url>
    <loc>{base_url}{path}</loc>
    <lastmod>2026-12-31</lastmod>
    <changefreq>{freq}</changefreq>
    <priority>{prio}</priority>
  </url>"""
        for path, prio, freq in urls
    )
    xml = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"{items}\n"
        "</urlset>\n"
    )
    return Response(content=xml, media_type="application/xml; charset=utf-8")


@router.get("/", response_class=HTMLResponse)
async def corporate_home(request: Request):
    """코리아웰페어넘버원 · 웰페어넘버원 공식 홈페이지."""
    ctx = _seo_context(
        request,
        page_title="코리아웰페어넘버원 | 웰페어넘버원 - 장애인 구직지원·공유오피스",
        active_nav="home",
        description="웰페어넘버원(코리아웰페어넘버원) - 장애인 구직활동 지원과 쾌적한 배리어프리 공유오피스, AI/ERP 장애인 업무지원을 제공하는 사회적 가치 혁신 플랫폼입니다.",
    )
    return templates.TemplateResponse(request=request, name="corporate/index.html", context=ctx)


@router.get("/company", response_class=HTMLResponse)
async def corporate_company(request: Request):
    """회사소개 페이지."""
    ctx = _seo_context(
        request,
        page_title="회사소개 | 코리아웰페어넘버원 · 웰페어넘버원",
        active_nav="company",
        description="코리아웰페어넘버원(웰페어넘버원) · 희망복지영남방송(주) 기업 개요, 사회적기업·벤처기업 인증, WBC복지TV 및 70여 개 기관 MOU 현황 안내.",
    )
    return templates.TemplateResponse(request=request, name="corporate/company.html", context=ctx)


@router.get("/ceo", response_class=HTMLResponse)
async def corporate_ceo(request: Request):
    """대표자 소개 페이지."""
    ctx = _seo_context(
        request,
        page_title="대표자 소개 | 코리아웰페어넘버원 · 웰페어넘버원",
        active_nav="company",
        description="코리아웰페어넘버원(웰페어넘버원) · 희망복지영남방송(주) 김명수 대표이사(공학박사, 부산광역시 사회복지정책고문) 인사말 및 주요 약력.",
    )
    return templates.TemplateResponse(request=request, name="corporate/ceo.html", context=ctx)


@router.get("/office", response_class=HTMLResponse)
async def corporate_office(request: Request):
    """장애인 공유오피스 및 구직활동 지원 페이지."""
    ctx = _seo_context(
        request,
        page_title="장애인 공유오피스·구직지원 | 코리아웰페어넘버원 · 웰페어넘버원",
        active_nav="office",
        description="웰페어넘버원 배리어프리 장애인 공유오피스, 장애인 구직관리(recruit.wno1.kr), AI/ERP 기반 장애인 업무지원(erp.wno1.kr) 안내.",
    )
    return templates.TemplateResponse(request=request, name="corporate/office.html", context=ctx)


@router.get("/business", response_class=HTMLResponse)
async def corporate_business(request: Request):
    """핵심 사업 영역 페이지."""
    ctx = _seo_context(
        request,
        page_title="핵심사업영역 | 코리아웰페어넘버원 · 웰페어넘버원",
        active_nav="business",
        description="코리아웰페어넘버원(웰페어넘버원)의 미디어·콘텐츠(WBC복지TV·한국웰페어뉴스), 사회공헌, 교육·인재양성, 유통·제조 및 복지 인프라 사업 안내.",
    )
    return templates.TemplateResponse(request=request, name="corporate/business.html", context=ctx)


@router.get("/support", response_class=HTMLResponse)
async def corporate_support(request: Request):
    """고객지원 및 문의 안내 페이지."""
    ctx = _seo_context(
        request,
        page_title="고객지원 | 코리아웰페어넘버원 · 웰페어넘버원",
        active_nav="support",
        description="코리아웰페어넘버원(웰페어넘버원) 자주 묻는 질문, 장애인 공유오피스·구직지원 문의 및 연락처 안내.",
    )
    return templates.TemplateResponse(request=request, name="corporate/support.html", context=ctx)

#!/usr/bin/env python3
"""요나고 2026 여행 사이트 정적 페이지 생성기.

python3 build.py 를 실행하면 루트에 *.html 파일을 다시 만든다.
내용(일정·숙소·요금)은 이 파일의 데이터만 고치면 된다.
"""
from urllib.parse import quote
from pathlib import Path
from html import escape

ROOT = Path(__file__).parent

FONTS = ("https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@700"
         "&family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans+KR:wght@400;500;600;700&display=swap")

BACK = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>')
CHEV = ('<svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        'stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>')


def page(filename, title, body, tab, back=None, header=None):
    top = ""
    if header is not None:
        left = (f'<a class="icon-btn" href="{back}" aria-label="뒤로">{BACK}</a>' if back
                else '<span class="icon-btn ghost"></span>')
        top = (f'<header class="topbar">{left}<div class="title">{escape(header)}</div>'
               '<span class="icon-btn ghost"></span></header>')
    html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#22406a">
<title>{escape(title)}</title>
<meta name="description" content="요나고 3박 4일 여행 일정 · 숙소 · 교통 · 예산 (2026.11.29–12.2)">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="/assets/style.css">
<link rel="icon" href="/assets/icon.svg" type="image/svg+xml">
</head>
<body>
<div class="app">
{top}
<main>
{body}
</main>
<footer class="foot">항공권·숙소 금액은 예약할 때 확인한 요금이에요. 실제 결제 금액은 예약 확인서를 보세요. 숙소 사진·평점 출처: Agoda.</footer>
</div>
<nav class="tabbar" data-active="{tab}" aria-label="주요 메뉴"></nav>
<script src="/assets/app.js"></script>
</body>
</html>
"""
    (ROOT / filename).write_text(html, encoding="utf-8")


def won(n):
    return f"₩{n:,}"


# ---------------------------------------------------------------- 숙소 데이터
HOTELS = {
    "dormy": {
        "name": "도미인 익스프레스 마쓰에",
        "jp": "ドーミーインEXPRESS松江",
        "kind": "비즈니스 호텔 · 3.5성급",
        "night": "1·2박째 · 11/29(일)~12/1(화)",
        "price": 152272,  # 싱글룸 2실 1박 (1실 ₩76,136)
        "nights": 2,
        "occ": "1인 1실 × 2실",
        "room": "1인 1실 × 2실 · 싱글룸 (청소 서비스 없음, 금연) · 13㎡ · 욕조",
        "meal": "조식 포함",
        "booked": True,
        "cancel": "예약 완료 · 체크아웃 12/1 11:00 · 11/27까지 무료 취소 · 11/26 자동 결제 · 청소 없는 요금이라 2박 동안 객실 청소를 하지 않아요",
        "addr": "498-1 Asahimachi, Matsue (松江市朝日町498-1)",
        "conv": [("세븐일레븐", "약 50m · 바로 옆 · 24시간", "35.4641199,133.0602557"),
                 ("로손", "약 130m", "35.4639622,133.0588065"),
                 ("로손", "약 200m", "35.4640066,133.0622746"),
                 ("로손", "약 300m", "35.4653421,133.0632126"),
                 ("패밀리마트", "약 500m", "35.4632351,133.0656628")],
        "conv_note": "밤늦게 필요한 게 생겨도 바로 옆 세븐일레븐이면 돼요.",
        "access": "마쓰에역에서 도보 약 5분(350m) · 신오하시 상점가 바로 옆 · 이온 마쓰에점 약 850m",
        "score": 8.3, "reviews": 2479, "label": "우수",
        "bars": [("청결도", 8.7), ("서비스", 8.5), ("객실의 안락함", 8.3), ("위치", 8.2)],
        "pros": [
            "깨끗하고 생각보다 방이 넓으며 조식이 맛있다는 후기가 많아요. 조식에 가쓰카레도 나와요.",
            "밤에는 무료 라멘과 아이스크림, 아침에는 요구르트를 줘요.",
            "어메니티를 필요한 만큼 가져갈 수 있어요.",
            "마쓰에역이 가깝고 주변에 상점가와 편의시설이 모여 있어요.",
        ],
        "cons": [
            "청소 서비스 없는 요금이라 2박 동안 방 청소를 하지 않아요. 수건이나 어메니티가 더 필요하면 프런트에 말하세요.",
            "위치·편의시설 점수(8.2)는 청결도보다 조금 낮아요.",
        ],
        "photos": [
            "https://pix8.agoda.net/hotelImages/411661/0/f472edf63f0f5067817e9b9045af3222.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/411661/3279972/73231288827c5c118040a5ab65cf521c.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/411661/77851141/bb44d319d0d883e61c234b3e8eb8e6eb.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/411661/0/6b7b694f237b98a9dd07d39d83f8b0c5.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/411661/0/71553b9dfa66b0e61f9ea786da0b1143.jpeg?va=1&s=1024x",
        ],
        "agoda": "https://www.agoda.com/ko-kr/dormy-inn-express-matsue/hotel/matsue-jp.html?checkIn=2026-11-29&checkOut=2026-12-01&los=2&adults=2&rooms=2&children=0",
    },
    "washington": {
        "name": "요나고 워싱턴 호텔 플라자",
        "jp": "米子ワシントンホテルプラザ",
        "kind": "비즈니스 호텔 · 3.5성급",
        "night": "3박째 · 12/1(화)",
        "price": 108806,  # 스탠다드 싱글 2실 1박 (1실 ₩54,403)
        "nights": 1,
        "occ": "1인 1실 × 2실",
        "room": "1인 1실 × 2실 · 스탠다드 싱글 (금연) · 14㎡ · 세미더블 침대 · 욕조",
        "meal": "조식 포함",
        "booked": True,
        "cancel": "예약 완료 · 11/29까지 무료 취소 · 11/28 자동 결제",
        "addr": "125 Meiji-cho, Yonago (米子市明治町125)",
        "conv": [("세븐일레븐", "요나고역 안 「가이나 로드」 통로 · 도보 1~2분", "35.4229876,133.3360614"),
                 ("이온 (마트)", "역 앞 이온 요나고에키마에점 · 11/29 ATM 들르는 곳", "イオン米子駅前店"),
                 ("로손", "약 650m · 도보 8분쯤", "35.4270930,133.3300570"),
                 ("패밀리마트", "약 700m · 도보 10분쯤", "35.4261097,133.3433537")],
        "conv_note": "역 안 세븐일레븐은 밤에 일찍 닫을 수 있어요. 필요한 건 저녁에 미리 사 두세요.",
        "access": "요나고역에서 길 건너 도보 약 2분(170m) · 공항 연계버스 7번 승강장과 가까워요",
        "score": 8.1, "reviews": 3292, "label": "우수",
        "bars": [("위치", 8.9), ("서비스", 8.4), ("청결도", 8.2), ("객실의 안락함", 8.0)],
        "pros": [
            "요나고역 바로 앞이라 JR·버스 타기 편하다는 후기가 가장 많아요.",
            "수건과 침대 시트를 매일 갈아 주고, 객실과 침구가 깨끗하다는 평이 많아요.",
            "로비에서 클렌징오일·토너·로션 같은 어메니티를 챙길 수 있어요.",
            "체크인 전과 체크아웃 후에 짐을 맡아 줘요. 다이센산이 보이는 방도 있어요.",
        ],
        "cons": [
            "편의시설 점수(7.7)는 다른 항목보다 낮아요.",
        ],
        "photos": [
            "https://pix8.agoda.net/hotelImages/267440/0/3300945399aff75c170bba84c84e7adf.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/267440/3279806/871f5e3809f947e4a571459e1bdac669.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/267440/3279807/7d95953f482e6c7e815c742cfee1b28e.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/267440/0/c94d522d6361d76136180023740e7cf9.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/267440/0/ee549b859aee20a06ff8fd76d70a1352.jpeg?va=1&ce=2&s=1024x",
            "https://pix8.agoda.net/hotelImages/267440/3279808/5aaf37640adfe383ef3daf34f7fd7f84.jpeg?va=1&ce=2&s=1024x",
        ],
        "agoda": "https://www.agoda.com/ko-kr/yonago-washington-hotel-plaza_4/hotel/yonago-jp.html?checkIn=2026-12-01&checkOut=2026-12-02&los=1&adults=2&rooms=2&children=0",
    },
}

PLAN = ("dormy", "washington")  # 1·2박째, 3박째 (예약 완료)


def stay_total(h):
    return h["price"] * h.get("nights", 1)


def img(src, alt, cls=""):
    c = f' class="{cls}"' if cls else ""
    return (f'<img data-photo{c} src="{escape(src)}" alt="{escape(alt)}" loading="lazy" '
            'referrerpolicy="no-referrer">')


def plan_card():
    n1, n2 = HOTELS[PLAN[0]], HOTELS[PLAN[1]]
    total = stay_total(n1) + stay_total(n2)
    return f"""
<article class="card combo pick">
  <div class="combo-top">
    <div>
      <span class="chip good">예약 완료</span>
      <h3 style="margin-top:8px">마쓰에 2박 + 요나고역 앞 1박</h3>
      <p class="small muted">앞의 두 밤은 공항에서 먼 마쓰에, 마지막 밤은 공항버스 타는 요나고역 앞</p>
    </div>
  </div>
  <div class="nights">
    <a class="night" href="/stay-{PLAN[0]}">{img(n1['photos'][0], n1['name'])}
      <div><div class="when">2박 · 11/29~12/1 · {escape(n1['meal'])}</div><div class="nm">{escape(n1['name'])}</div></div>
      <div class="p">{won(stay_total(n1))}</div></a>
    <a class="night" href="/stay-{PLAN[1]}">{img(n2['photos'][0], n2['name'])}
      <div><div class="when">1박 · 12/1 화 · {escape(n2['meal'])}</div><div class="nm">{escape(n2['name'])}</div></div>
      <div class="p">{won(stay_total(n2))}</div></a>
  </div>
  <div class="total"><span class="small muted">3박 합계 · 금연 1인실 2개 · 세금 포함<br>1인당 {won(round(total / 2))}</span><span class="amt">{won(total)}</span></div>
</article>"""


def carousel(h, cls="", tag=""):
    """사진 여러 장을 넘겨보는 캐러셀 (스와이프 · 화살표 · 점)."""
    n = len(h["photos"])
    slides = "".join(img(p, f"{h['name']} 사진 {i + 1}/{n}") for i, p in enumerate(h["photos"]))
    dots = "".join(f'<button type="button" class="dot" aria-label="{i + 1}번째 사진"></button>' for i in range(n))
    tag_html = f'<span class="tag">{escape(tag)}</span>' if tag else ""
    return f"""<div class="carousel {cls}" aria-roledescription="carousel" aria-label="{escape(h['name'])} 사진">
  <div class="track" tabindex="0">{slides}</div>{tag_html}
  <button type="button" class="nav prev" aria-label="이전 사진"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg></button>
  <button type="button" class="nav next" aria-label="다음 사진"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></button>
  <span class="count num">1 / {n}</span>
  <div class="dots">{dots}</div>
</div>"""


def stay_card(key):
    h = HOTELS[key]
    return f"""
<article class="card stay-card">
  {carousel(h, "photo", h['night'])}
  <a class="card-body" href="/stay-{key}">
    <div class="row">
      <div>
        <div class="tiny">{escape(h['kind'])}</div>
        <h3>{escape(h['name'])}</h3>
      </div>
      {CHEV}
    </div>
    <div class="row">
      <span class="score"><b>{h['score']}</b>{h['label']} · 후기 {h['reviews']:,}건</span>
      <div class="price"><div class="amt">{won(stay_total(h))}</div><div class="per">{h.get('nights', 1)}박 · {h.get('occ', '2인 1실')} · {escape(h['meal'])}</div></div>
    </div>
  </a>
</article>"""


def booking_card():
    """항공권·숙소 예약 현황을 한곳에 모은 카드."""
    d, w = HOTELS["dormy"], HOTELS["washington"]
    rows = [
        ("항공권", "에어서울 RS471/472 · 11/29~12/2 · 성인 2명",
         "직항 · <b>위탁 수하물 미포함</b> · 왕복 2명 ₩421,884 (1인 ₩210,942)",
         "<b>발권 완료 (11/3)</b> · 두 편 모두 CONFIRMED · <b>가는 편 모바일 체크인 · 탑승권 발급 완료</b> · 무료 위탁 수하물 0개", None, True),
        ("1·2박 · 11/29~12/1", d["name"],
         "<b>싱글룸 (청소 서비스 없음, 금연) 2실 · 조식 포함</b> · 2박 " + won(stay_total(d)) + " (1인 " + won(stay_total(d) // 2) + ")",
         "<b>11/27까지 무료 취소 · 11/26 자동 결제</b> · 결제 카드 한도 확인", d["agoda"], True),
        ("3박 · 12/1", w["name"],
         "<b>스탠다드 싱글 (금연) 2실 · 조식 포함</b> · 1박 " + won(stay_total(w)) + " (1인 " + won(stay_total(w) // 2) + ")",
         "<b>11/29까지 무료 취소 · 11/28 자동 결제</b> · 12/1 오전에 짐부터 맡기기", w["agoda"], True),
    ]
    def status(done):
        return '<span class="chip good">예약 완료</span>' if done else '<span class="chip warn">예약 필요</span>'
    def button(url, done):
        if not url:
            return ""
        cls, text = ("btn secondary", "Agoda 숙소 페이지") if done else ("btn", "Agoda에서 예약하기")
        return f'<a class="{cls}" href="{escape(url)}" target="_blank" rel="noopener">{text}</a>'
    items = "".join(f"""
    <li class="book-row">
      <div class="row"><span class="tiny">{label}</span>{status(done)}</div>
      <strong>{name}</strong>
      <p class="small muted">{pick}</p>
      <p class="tiny">{note}</p>
      {button(url, done)}
    </li>""" for label, name, pick, note, url, done in rows)
    return f"""<article class="card card-body" id="booking">
    <div class="row"><strong>예약 현황</strong><span class="chip accent">성인 2명</span></div>
    <ol class="book-list">{items}</ol>
    <div class="note"><span class="mk">!</span><span>금액은 예약할 때 Agoda에서 확인한 요금이에요. 실제 결제 금액과 취소 기한은 예약 확인서를 기준으로 보세요.</span></div>
  </article>"""


# ---------------------------------------------------------------- 홈
home = f"""
<section class="hero">
  <svg class="mount" viewBox="0 0 200 90" aria-hidden="true"><path fill="#fff" d="M0 90 L70 20 L84 30 L100 8 L118 28 L130 22 L200 90 Z"/><path fill="#22406a" d="M92 18 L100 8 L108 19 L103 24 L100 20 L96 25 Z" opacity=".4"/></svg>
  <div class="eyebrow">SAN'IN · TOTTORI</div>
  <h1>요나고 3박 4일</h1>
  <p class="dates">2026. 11. 29 (일) — 12. 2 (수)</p>
  <div class="dday"><b data-dday>D-</b><span>에어서울 RS471 · 13:20 인천 출발</span></div>
</section>

<div class="stats">
  <div class="stat"><span class="label">항공</span><span class="value">에어서울</span><span class="tiny">직항 1시간 30분</span></div>
  <div class="stat"><span class="label">1·2박</span><span class="value">마쓰에</span><span class="tiny">도미인 익스프레스</span></div>
  <div class="stat"><span class="label">3박</span><span class="value">요나고역 앞</span><span class="tiny">워싱턴 호텔 플라자</span></div>
</div>

<section class="section">
  <div class="section-head"><h2>일정</h2><a href="/day1">자세히</a></div>
  <div class="card">
    <a class="day-link" href="/day1"><div class="day-badge"><span class="d">DAY</span><span class="n">1</span></div>
      <div><h3>도착 · 마쓰에로</h3><p>11/29 일 · 14:50 도착, 요나고역 ATM, JR로 마쓰에 도미인</p></div>{CHEV}</a>
  </div>
  <div class="card">
    <a class="day-link" href="/day2"><div class="day-badge"><span class="d">DAY</span><span class="n">2</span></div>
      <div><h3>마쓰에 · 보겔파크 · 유람선 · 노을</h3><p>11/30 월 · 해산물 점심, 보겔파크, 호리카와 유람선, 신지호 노을</p></div>{CHEV}</a>
  </div>
  <div class="card">
    <a class="day-link" href="/day3"><div class="day-badge"><span class="d">DAY</span><span class="n">3</span></div>
      <div><h3>고토역 점심 · 요나고성터 · 돈키호테</h3><p>12/1 화 · 고토역 점심, 흰 벽 창고 거리 · 요나고성터 산책, 저녁에 GU · MEGA 돈키호테</p></div>{CHEV}</a>
  </div>
  <div class="card">
    <a class="day-link" href="/day4"><div class="day-badge"><span class="d">DAY</span><span class="n">4</span></div>
      <div><h3>요나고역 앞 · 귀국</h3><p>12/2 수 · 여유 있는 오전, 13:35 역 앞 버스, 15:50 출발</p></div>{CHEV}</a>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>숙소</h2><a href="/stay">자세히</a></div>
  {plan_card()}
</section>

<section class="section">
  <div class="section-head"><h2>날씨와 옷차림</h2></div>
  <div class="card card-body">
    <div class="row"><span class="muted small">11/29~12/2 평년</span><span class="num">최고 14° / 최저 5~6°</span></div>
    <div class="row"><span class="muted small">하늘</span><span class="small">흐린 날이 많고 하루 해 약 3시간</span></div>
    <div class="row"><span class="muted small">1개월 예보 (10/29)</span><span class="small">평년보다 따뜻할 확률 60% · 11월 말 흐리거나 비 오는 날 많음</span></div>
    <p class="small muted">아침저녁은 5°까지 내려가고 가이케 바닷가 · 신지호 호숫가는 바람이 차요. 겹쳐 입고, 우산과 방수 겉옷은 매일 들고 다니세요. 11/22쯤부터 주간 예보를 확인하세요. (기상청 요나고 일별 평년값 1991~2020 · 중국지방 1개월 예보)</p>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>바로가기</h2></div>
  <div class="btn-row">
    <a class="btn secondary" href="/checklist">준비물 체크</a>
    <a class="btn secondary" href="/food">먹거리</a>
  </div>
  <a class="btn" href="/stay#booking">예약 현황 보기</a>
  <a class="btn secondary" href="/budget#cash">현금 · ATM 안내</a>
</section>
"""
page("index.html", "요나고 3박 4일", home, "home")


# ---------------------------------------------------------------- 일정
def day_tabs(active):
    items = [("day1", "1 · 11/29"), ("day2", "2 · 11/30"), ("day3", "3 · 12/1"), ("day4", "4 · 12/2")]
    cur = ' aria-current="page"'
    return '<nav class="day-tabs" aria-label="날짜 선택">' + "".join(
        f'<a href="/{k}"{cur if k == active else ""}>{v}</a>' for k, v in items) + "</nav>"


def tl(time, title, text="", kind=""):
    return (f'<li class="tl {kind}"><span class="t">{time}</span><span class="dot"></span>'
            f'<div class="c"><h3>{title}</h3>{f"<p>{text}</p>" if text else ""}</div></li>')


def guide_card(gid, title, chip, steps, note, source):
    """길 안내 카드. steps: (시간, 제목, 설명[, (일본어, 뜻)], [강조])"""
    items = ""
    for st in steps:
        t, head, text = st[0], st[1], st[2]
        ph = ""
        if len(st) > 3 and st[3]:
            jp, ko = st[3]
            ph = f'<div class="phrase"><span class="jp" lang="ja">{jp}</span><span class="ko">{ko}</span></div>'
        key = " key" if len(st) > 4 and st[4] else ""
        items += (f'<li class="tl{key}"><span class="t">{t}</span><span class="dot"></span>'
                  f'<div class="c"><h3>{head}</h3><p>{text}</p>{ph}</div></li>')
    return f"""<article class="card card-body guide" id="{gid}">
    <div class="row"><strong>{title}</strong><span class="chip accent">{chip}</span></div>
    <ol class="timeline">{items}</ol>
    <div class="note"><span class="mk">!</span><span>{note}</span></div>
    <p class="tiny">근거: {source} 일본어 문장은 화면을 그대로 보여 주면 돼요.</p>
  </article>"""


GUIDE_DAY1 = guide_card(
    "airport-guide", "공항 → 요나고역 → 도미인 마쓰에 가는 길", "11/29",
    [
        ("14:50", "입국 심사 · 세관", "위탁 수하물이 없어서 짐 찾는 곳은 그냥 지나가요. 끝나면 1층 도착 로비로 나가요."),
        ("~15:40", "버스 승강장 7번 찾기", "터미널 밖 버스 승강장에서 7번을 찾아요. 모르겠으면 안내 데스크에 아래 문장을 보여 주세요.",
         ("ソウル便の連絡バスはどこですか？", "서울편 연계버스는 어디서 타나요?")),
        ("15:50", "인천 노선 연계버스 승차", "정류장은 공항 → 가이케 온천 → 요나고역 북口, 딱 3곳이에요. 가이케 온천 다음 정류장(두 번째 정류장)에서 내려요. 가이케 온천 16:15 → 요나고역 16:35, 약 45분 · ¥640 현금. 일요일에도 다니고, 비행기가 늦으면 버스도 기다려요.",
         ("米子駅で降ります。", "요나고역에서 내려요."), True),
        ("16:35", "요나고역 북口 하차 → 이온 ATM", "역 앞 이온 요나고에키마에점 1층 ATM(도보 약 4분, 9:00–23:00)에서 현금 약 ¥30,000을 뽑아요."),
        ("17:00", "JR 요나고 → 마쓰에", "산인본선 마쓰에 방면 보통열차 약 30분 · ¥510. 요나고 → 야스기 → 아라시마 → 이야 → 히가시마쓰에 → 마쓰에, 다섯 번째 역에서 내려요(중간 4개 역). 특급 야쿠모는 특급권이 따로 들어요. 승강장을 모르면 역무원에게 아래 문장을 보여 주세요.",
         ("松江に行く電車は何番線ですか？", "마쓰에 가는 열차는 몇 번 승강장인가요?"), True),
        ("17:40", "마쓰에역 → 도미인 걷기", "도보 약 5분(350m). 신오하시 상점가 바로 옆이에요. 길을 모르겠으면 아래 문장을 보여 주세요.",
         ("ドーミーインEXPRESS松江はどこですか？", "도미인 익스프레스 마쓰에는 어디인가요?")),
    ],
    "버스는 서울편이 결항하면 운행하지 않고, 만차면 못 탈 수 있어요. 놓치면 JR 사카이선(요나고공항역 16:12·17:03, 약 30분 · ¥240)이나 택시(약 30분 · 약 ¥5,500)로 요나고역까지 가요. 요나고→마쓰에 특급(약 20분)은 요금이 더 들어요.",
    "요나고 공항 서울편 연계버스 시간표(2026.03 게시), JR 사카이선 평일 시간표, Agoda 숙소 위치 정보(마쓰에역 350m).",
)

ALT_DAY1 = """<article class="card card-body guide" id="matsue-bus">
    <div class="row"><strong>대안 · 공항 → 마쓰에역 직행 버스</strong><span class="chip">갈아타기 없음</span></div>
    <ol class="timeline">
      <li class="tl"><span class="t">도착</span><span class="dot"></span><div class="c"><h3>공항 버스 승강장에서 마쓰에행 찾기</h3><p>요나고 기타로 공항 연락버스(米子鬼太郎空港連絡バス)예요. 마쓰에 이치바타 교통과 히노마루 하이어가 같이 운행해요. 비행기 도착에 맞춰 출발하니, 도착 로비 안내판에서 다음 차 시간을 확인하세요.</p><div class="phrase"><span class="jp" lang="ja">松江駅行きのバスはどこから出ますか？</span><span class="ko">마쓰에역 가는 버스는 어디서 타나요?</span></div></div></li>
      <li class="tl key"><span class="t">45분</span><span class="dot"></span><div class="c"><h3>JR 마쓰에역 하차</h3><p>공항 → JR 마쓰에역 직행이고, 약 45분 걸려요. 요금은 약 ¥1,200 현금이에요(예약 사이트 표시, 정가는 확인 못 함). 내리면 도미인까지 도보 약 5분이에요.</p></div></li>
    </ol>
    <div class="note"><span class="mk">!</span><span>이 버스로 가면 요나고역 이온 ATM에 들르지 못해요. 엔화 현금은 마쓰에역 근처나 이온 마쓰에점(도미인에서 약 850m)에서 뽑으세요. 서울편 도착에 맞춘 차가 있는지는 확인하지 못했어요. 차가 없거나 너무 늦게 출발하면 위의 기본 경로(7번 연계버스 → 요나고역 → JR)로 가세요.</span></div>
    <p class="tiny">근거: Jorudan 공항 연락버스 정보(소요 45분, 문의 마쓰에 이치바타 교통 0852-22-3681 · 히노마루 하이어 0859-22-3231), 버스히카쿠 노선 페이지(요금 표시). 정확한 시간과 요금은 현지에서 다시 확인하세요.</p>
  </article>"""

GUIDE_DAY2 = guide_card(
    "lake-guide", "해산물 점심 → 보겔파크 → 호리카와 유람선 → 신지호 노을", "11/30",
    [
        ("11:00", "마쓰에역 근처 해산물 점심", "와라쿠(和らく, 북口 도보 약 4분 · 신지호 7진미 세이로 정식 약 ¥3,300) 또는 료시고야 무기호(漁師小屋 麦穂, 도보 약 7분 · 그날의 해산물 덮밥 약 ¥1,080). 월요일 영업은 구글 지도에서 확인하세요.",
         ("今日のランチはやっていますか？", "오늘 점심 영업하나요?")),
        ("12:15", "버스 → 마쓰에신지코온센역", "마쓰에역 버스 터미널에서 「松江しんじ湖温泉」 방면 버스로 약 10분. 택시도 약 10분이에요.",
         ("松江しんじ湖温泉駅に行きますか？", "마쓰에신지코온센역에 가나요?")),
        ("12:40", "이치바타 전철 → 보겔파크역", "이즈모시 방면 열차로 약 20분. 신지호 북쪽 호숫가를 따라 달려요. 역에서 공원 입구까지 바로예요. 열차는 한 시간에 1~2대라 돌아오는 시간을 먼저 확인하세요.",
         ("フォーゲルパーク駅で降ります。", "보겔파크역에서 내려요."), True),
        ("13:00", "마쓰에 보겔파크", "대형 온실(실내)에 꽃이 가득하고 부엉이 · 새 쇼가 있어요. 전망대에서 신지호가 보여요. 입장료 약 ¥1,750 · 9:00–17:00.", None, True),
        ("14:45", "이치바타 전철 → 마쓰에신지코온센역", "약 20분. 역에서 유람선 「후레아이 광장」 승선장까지 걸어서 약 10분."),
        ("15:15", "호리카와 유람선", "성 해자를 지붕 있는 배로 한 바퀴 · 약 50분. 성 안에는 안 들어가요. 겨울에는 마지막 배가 일찍 끝날 수 있으니 15:30 전에 타세요.",
         ("大人二人、お願いします。", "어른 두 명이요."), True),
        ("16:15", "택시 → 시마네 현립 미술관 앞 호숫가", "유람선 내리는 곳에서 택시로 약 10분(약 ¥1,000). 16:30까지 호숫가에 도착해요.",
         ("島根県立美術館までお願いします。", "시마네 현립 미술관으로 가 주세요.")),
        ("16:55", "신지호 노을", "요메가시마 섬 뒤로 해가 져요. 끝나면 도미인까지 걸어서 약 15분.", None, True),
    ],
    "이치바타 전철은 한 시간에 1~2대라 열차 시간이 일정을 좌우해요. 늦어지면 유람선을 빼고 바로 미술관 앞으로 가세요. 보겔파크는 12~3월 둘째 · 넷째 금요일 휴무(월요일은 영업). 요금과 시간은 여행 사이트 기준이라 현장에서 확인하세요.",
    "Walkerplus · Mapple(보겔파크 요금 · 시간), 이치바타 전철 안내, 호리카와 유람선 안내, macaro-ni · Mapple(마쓰에 해산물 점심), 시마네현 보도자료(미술관).",
)

GUIDE_DAY3 = guide_card(
    "yokai-guide", "도미인 → 워싱턴 호텔(짐) → 고토역 점심 → 옛 거리 · 요나고성터 → 저녁 GU · 돈키호테", "12/1",
    [
        ("11:00", "도미인 체크아웃", "캐리어를 들고 마쓰에역으로 (도보 약 5분)."),
        ("11:36", "JR 마쓰에 → 요나고 (보통)", "12:13 요나고 도착 · ¥510. 11:07 특급 야쿠모는 전석 지정에 특급권이 따로 들어서 타지 않아요."),
        ("12:15", "워싱턴 호텔에 짐 맡기기", "요나고역에서 길 건너 도보 약 2분. 체크인 전이라 프런트에 짐만 맡기고 바로 역으로.",
         ("チェックインまで荷物を預かってください。", "체크인 전까지 짐을 맡아 주세요."), True),
        ("12:37", "JR 사카이선 → 고토역", "요나고역 0번 승강장(기타로 동상 · 요괴 장식이 있는 「레이번선」) 사카이미나토행 · 하쿠로초 · 후지미초 다음 세 번째 역 · 약 6분 · ¥150. 놓치면 택시(약 10분 · 약 ¥1,500).",
         ("後藤駅で降ります。", "고토역에서 내려요."), True),
        ("12:45", "점심: 고메구라 (こめ蔵)", "제철 해산물 덮밥 · 다이센 닭 가쓰동 · ¥1,000~2,000. 고토역에서 걸어서 약 8분(立町4-247-1). 점심은 14:00에 끝나고 목요일 휴무예요. 자리가 없으면 반류켄(중화) · 헤치칸(라멘).",
         ("こめ蔵はどこですか？", "고메구라는 어디인가요?")),
        ("13:45", "구 가모가와 · 흰 벽 창고 거리", "옛 상인 마을 운하를 따라 흰 벽 창고와 절이 늘어선 산책길(旧加茂川・白壁土蔵, 寺町). 천신바시(天神橋) 쪽부터 걸어요. 국가 중요문화재 고토가 주택(後藤家住宅)은 바깥만 볼 수 있어요. 무료."),
        ("14:45", "요나고성터 (米子城跡)", "미나토야마 공원(湊山公園) 쪽 입구에서 천수각 터까지 걸어서 약 20분. 석벽 위에서 나카우미 호수 · 다이센산 · 시내가 한눈에 보여요. 늘 열려 있고 무료. 해가 17시 전에 지니 16시 전후가 빛이 좋아요.",
         ("米子城跡はどこから登りますか？", "요나고성터는 어디서 올라가나요?")),
        ("16:00", "택시 → 워싱턴 호텔 · 체크인", "성터 입구(미나토야마 공원)에서 택시로 약 5분 · 약 ¥800. 지나가는 택시가 드물어서 히노마루 하이어(0859-22-3231)에 전화하거나, 공원 앞 큰길로 나가 잡아요. 걸으면 15~20분이에요.",
         ("米子ワシントンホテルプラザまでお願いします。", "요나고 워싱턴 호텔 플라자로 가 주세요.")),
        ("17:30", "역 앞 저녁", "대게 이자카야 다이헤이키 · 라멘, 또는 이온 할인 초밥."),
        ("18:45", "택시 → GU 요나고요나하라점", "빈손으로. 역 북쪽 출구 택시 승강장에서 약 10분 · 약 ¥1,500. GU는 20:00까지예요.",
         ("ジーユー米子米原店までお願いします。", "GU 요나고요나하라점으로 가 주세요.")),
        ("19:30", "걸어서 MEGA 돈키호테", "GU에서 약 370m, 5~6분 · 24:00까지 · 면세는 여권 필요. 식품 코너 초밥은 이 시간엔 거의 없어요. 다 사면 직원에게 택시를 불러 달라고 해요.",
         ("タクシーを呼んでください。", "택시를 불러 주세요."), True),
        ("20:45", "택시 → 워싱턴 호텔", "약 10분 · 약 ¥1,500.",
         ("米子ワシントンホテルプラザまでお願いします。", "요나고 워싱턴 호텔 플라자로 가 주세요.")),
    ],
    "가모가와 · 나카우미 유람선은 12~3월 정기 운항을 쉬어요(타려면 관광안내소 0859-22-6317에 예약 문의). 산인 역사관은 화요일 휴관이에요. 성터 등산로는 해가 지면 어두우니 16:30 전에 내려와요. 택시가 안 잡히면 히노마루 하이어(0859-22-3231).",
    "JR 서일본 시간표, 요나고 관광 내비 · japan.travel(요나고성터 · 구 가모가와), 국토교통성 데라마치 자료, GU 매장 검색, MEGA 돈키호테 안내, 타베로그(こめ蔵).",
)

GUIDE_DAY4 = guide_card(
    "airport-return-guide", "요나고역 → 공항 가는 길", "12/2",
    [
        ("13:20", "호텔에서 짐 찾기", "체크아웃 때 맡겨 둔 짐을 찾아요."),
        ("13:25", "요나고역 북쪽 출구 7번 승강장", "호텔에서 도보 약 2분. 버스 승강장 7번에서 기다려요. 못 찾겠으면 아래 문장을 보여 주세요.",
         ("ソウル便の連絡バスの乗り場はどこですか？", "서울편 연계버스 타는 곳이 어디인가요?")),
        ("13:35", "인천 노선 연계버스 승차", "요나고역 → 가이케 온천 13:55 → 공항 14:20, 가이케 온천 다음 정류장이 공항이에요. 약 45분 · ¥640 현금. 탈 때 아래 문장으로 확인하세요.",
         ("米子空港まで行きますか？", "요나고 공항까지 가나요?"), True),
        ("14:20", "요나고 공항 도착", "에어서울 카운터에서 체크인하고 출국 수속을 해요. 남은 엔화는 공항 매점·면세점에서 써요.", None, True),
        ("15:50", "RS472 요나고 출발", "17:40 인천 제2터미널 도착"),
    ],
    "버스를 놓치면 JR 사카이선 요나고역 13:38 열차로 요나고공항역까지 약 30분(¥240), 역에서 터미널까지 도보 약 5분이에요. 택시는 약 30분 · 약 ¥5,500.",
    "요나고 공항 서울편 연계버스 시간표(2026.03 게시), JR 사카이선 평일 시간표, 요나고 공항 택시·열차 안내.",
)


def map_url(h):
    return "https://www.google.com/maps/search/?api=1&amp;query=" + quote(h["jp"])


def map_btn(h, label="지도에서 숙소 보기"):
    return f'<a class="btn secondary" href="{map_url(h)}" target="_blank" rel="noopener">{label} (구글 지도)</a>'


def today_stay(key, label):
    h = HOTELS[key]
    return f"""<a class="card stay-card" href="/stay-{key}" style="display:grid;grid-template-columns:96px 1fr;align-items:center">
    <div style="height:96px">{img(h['photos'][0], h['name'])}</div>
    <div class="card-body"><div class="tiny">{label}</div><strong>{escape(h['name'])}</strong><span class="small muted">{escape(h['meal'])} · {h.get('nights', 1)}박 {won(stay_total(h))} (1인 {won(stay_total(h) // 2)})</span></div>
  </a>
  {map_btn(h, escape(h['name']) + ' 지도')}"""


day1 = day_tabs("day1") + f"""
<section class="section">
  <div><div class="eyebrow">DAY 1 · 11월 29일 일요일</div><h2 style="font-size:24px;margin-top:4px">도착해서 마쓰에로</h2></div>
  <div class="card card-body">
  <ol class="timeline">
    {tl("11:00", "인천공항 제2터미널 도착", "하나은행 공항 지점에서 신청한 엔화 수령(여권 · 신청 내역). 모바일 체크인 완료 · 위탁 수하물이 없어 카운터 없이 바로 출국장으로. 여권과 모바일 탑승권 QR을 보여 주면 돼요. 탑승은 13:10 마감이에요.")}
    {tl("13:20", "RS471 인천 출발", "비행 1시간 30분", "key")}
    {tl("14:50", "요나고 기타로 공항 도착", "입국 심사 후 7번 승강장으로. 버스비는 한국에서 바꿔 온 엔화 현금으로")}
    {tl("15:50", "인천 노선 연계버스 탑승", "현지 이름: ソウル便連絡バス · 공항 7번 → 가이케 온천 16:15 → 요나고역 북口 16:35(두 번째 정류장) · ¥640 · 현금", "move")}
    {tl("16:40", "이온 ATM에서 현금 인출", "요나고역 앞 이온 1층 ATM 코너(도보 약 4분, 9:00–23:00). 남은 일정 현금 약 ¥30,000", "key")}
    {tl("17:00", "JR 요나고 → 마쓰에", "산인본선 보통열차 약 30분 · ¥510 · 다섯 번째 역(야스기 · 아라시마 · 이야 · 히가시마쓰에 다음)", "move")}
    {tl("17:40", "도미인 익스프레스 마쓰에 체크인", "마쓰에역에서 도보 약 5분. 싱글룸 2실 · 2박 · 조식 포함", "key")}
    {tl("18:30", "마쓰에역 주변 저녁", "신오하시 상점가와 역 주변 식당. 시마네 명물 이즈모 소바도 좋아요")}
    {tl("21:30", "도미인 무료 야식 라멘", "밤에 무료 라멘과 아이스크림을 줘요. 시간은 체크인 때 확인하세요")}
  </ol>
  </div>
  {GUIDE_DAY1}
  {today_stay("dormy", "오늘부터 2박 · 싱글룸 2실")}
</section>
"""
page("day1.html", "요나고 DAY 1", day1, "plan", back="/", header="일정")

day2 = day_tabs("day2") + f"""
<section class="section">
  <div><div class="eyebrow">DAY 2 · 11월 30일 월요일</div><h2 style="font-size:24px;margin-top:4px">보겔파크, 유람선, 신지호 노을</h2></div>
  <div class="card card-body">
  <ol class="timeline">
    {tl("07:30", "도미인 조식", "가쓰카레도 나와요")}
    {tl("11:00", "해산물 점심", "마쓰에역 북쪽 · 와라쿠(신지호 7진미) 또는 무기호(해산물 덮밥)", "key")}
    {tl("12:15", "버스 → 마쓰에신지코온센역", "약 10분", "move")}
    {tl("12:40", "이치바타 전철 → 보겔파크", "호숫가를 따라 약 20분", "move")}
    {tl("13:00", "마쓰에 보겔파크", "실내 꽃 온실 · 부엉이 · 새 쇼 · 신지호 전망 · 약 ¥1,750", "key")}
    {tl("14:45", "전철 → 마쓰에신지코온센역", "약 20분 + 승선장까지 도보 약 10분", "move")}
    {tl("15:15", "호리카와 유람선", "성 해자를 배로 한 바퀴 · 약 50분", "key")}
    {tl("16:15", "택시 → 미술관 앞 호숫가", "약 10분 · 약 ¥1,000", "move")}
    {tl("16:55", "신지호 노을", "요메가시마 섬 뒤로 지는 해", "key")}
    {tl("18:00", "저녁", "마쓰에역 주변 · 도미인까지 도보 약 15분")}
    {tl("21:30", "도미인 무료 야식 라멘", "")}
  </ol>
  </div>
  {GUIDE_DAY2}
  {today_stay("dormy", "오늘 숙소 · 2박째")}
</section>
"""
page("day2.html", "요나고 DAY 2", day2, "plan", back="/", header="일정")

day3 = day_tabs("day3") + f"""
<section class="section">
  <div><div class="eyebrow">DAY 3 · 12월 1일 화요일</div><h2 style="font-size:24px;margin-top:4px">고토역 점심, 옛 거리 · 요나고성터, 저녁 GU · 돈키호테</h2></div>
  <div class="card card-body">
  <ol class="timeline">
    {tl("07:30", "도미인 조식", "")}
    {tl("11:00", "체크아웃", "캐리어를 들고 마쓰에역으로 (도보 약 5분)")}
    {tl("11:36", "JR 마쓰에 → 요나고", "보통열차 · 12:13 도착 · ¥510", "move")}
    {tl("12:15", "워싱턴 호텔에 짐 맡기기", "요나고역에서 길 건너 도보 약 2분 · 짐만 맡기고 바로 역으로", "key")}
    {tl("12:37", "JR 요나고 → 고토", "사카이선 0번 승강장(기타로 동상) · 세 번째 역 · 약 6분 · ¥150", "move")}
    {tl("12:45", "점심: 고메구라 (こめ蔵)", "해산물 덮밥 · 닭 가쓰동 · 고토역 도보 약 8분 · 14:00까지", "key")}
    {tl("13:45", "구 가모가와 · 흰 벽 창고 거리", "운하 따라 흰 벽 창고 · 절 거리 산책 · 고토가 주택(바깥) · 무료")}
    {tl("14:45", "요나고성터", "천수각 터 전망 · 나카우미 호수 · 다이센산 · 무료 · 왕복 약 1시간", "key")}
    {tl("16:00", "택시 → 호텔 체크인", "성터 입구에서 약 5분 · 약 ¥800 · 히노마루 하이어 0859-22-3231", "move")}
    {tl("17:30", "역 앞 저녁", "대게 이자카야 다이헤이키 · 라멘, 또는 이온 할인 초밥")}
    {tl("18:45", "택시 → GU 요나고요나하라점", "빈손으로 · 약 10분 · 약 ¥1,500 · GU는 20:00까지", "move")}
    {tl("19:30", "걸어서 MEGA 돈키호테", "GU에서 5~6분 · 24:00까지 · 면세는 여권 필요", "key")}
    {tl("20:45", "택시 → 호텔", "산 짐은 택시에 싣고 · 약 ¥1,500", "move")}
  </ol>
  </div>
  {GUIDE_DAY3}
  <div class="card card-body">
    <div class="row"><strong>오늘 둘러볼 곳</strong><span class="chip accent">무료</span></div>
    <dl class="kv">
      <dt>요나고성터</dt><dd>米子城跡 · 요나고 시내 명소 1순위. 천수각 터 석벽 위 전망(나카우미 · 다이센산). 늘 개방 · 역에서 걸어서 15~20분</dd>
      <dt>흰 벽 창고 거리</dt><dd>旧加茂川・白壁土蔵, 寺町 · 운하 따라 옛 상인 마을 산책. 고토가 주택(後藤家住宅, 중요문화재)은 바깥만</dd>
      <dt>요나고역 0번 승강장</dt><dd>米子駅 0番のりば · 기타로 동상 · 요괴 장식. 사카이선 타는 곳이라 12:37 열차 탈 때 보면 돼요</dd>
    </dl>
    <p class="tiny">유람선은 12~3월 쉬고, 산인 역사관은 화요일 휴관이라 뺐어요. 요나고시 미술관(화요일 개관, ¥330)은 성터 옆이라 시간이 남으면 들러도 돼요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>GU 요나고요나하라점</strong><span class="chip accent">쇼핑</span></div>
    <dl class="kv">
      <dt>현지 이름</dt><dd>ジーユー 米子米原店</dd>
      <dt>위치</dt><dd>米子市米原6丁目7-12 · MEGA 돈키호테에서 약 370m (걸어서 5~6분)</dd>
      <dt>영업</dt><dd>평일 11:00–20:00 · 주말 10:00–20:00</dd>
      <dt>면세</dt><dd>확인 못 함 · 계산할 때 여권을 보여 주고 물어보세요</dd>
    </dl>
    <p class="tiny">GU 앱 쿠폰은 일본 앱 계정만 된다는 후기가 있어요. 20:00에 닫으니 돈키호테보다 먼저 가요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>MEGA 돈키호테 요나고점</strong><span class="chip accent">쇼핑</span></div>
    <dl class="kv">
      <dt>위치</dt><dd>米子市米原2丁目1-1 · JR 고토(後藤)역 바로 옆 (요나고역에서 사카이선 세 번째 역, 약 6분 · ¥150)</dd>
      <dt>영업</dt><dd>9:00–24:00 · 연중무휴</dd>
      <dt>면세</dt><dd>가능 (여권 필요)</dd>
      <dt>결제</dt><dd>신용카드, 은련, ICOCA·Suica 등 교통카드</dd>
      <dt>가는 법</dt><dd>요나고역에서 JR 사카이선 세 번째 역(고토) · GU에서 걸어서 5~6분 · 짐이 많으면 택시로 호텔까지 약 10분(약 ¥1,500)</dd>
    </dl>
    <p class="tiny">기내 수하물은 1인 10kg까지예요. 호텔에 돌아와서 무게를 나눠 담으세요. 택시는 직원에게 「タクシーを呼んでください」를 보여 주면 불러 줘요.</p>
  </div>
  {today_stay("washington", "오늘 숙소 · 1박 · 싱글룸 2실")}
</section>
"""
page("day3.html", "요나고 DAY 3", day3, "plan", back="/", header="일정")

day4 = day_tabs("day4") + f"""
<section class="section">
  <div><div class="eyebrow">DAY 4 · 12월 2일 수요일</div><h2 style="font-size:24px;margin-top:4px">요나고역 앞에서 여유 있게, 공항으로</h2></div>
  <div class="card card-body">
  <ol class="timeline">
    {tl("07:30", "워싱턴 호텔 조식", "")}
    {tl("09:00", "자유 시간", "역 앞 이온 구경, 또는 JR 6분 거리 MEGA 돈키호테에서 못 산 것 마저 사기")}
    {tl("11:00", "체크아웃 · 짐 맡기기", "체크아웃하고 프런트에 짐을 맡겨요", "key")}
    {tl("12:00", "점심: 규코쓰 라멘", "라멘 야마토 또는 니쿠곳초 요나고역 앞점 (둘 다 수요일 영업)")}
    {tl("13:20", "호텔에서 짐 찾기", "")}
    {tl("13:35", "인천 노선 연계버스 탑승", "현지 이름: ソウル便連絡バス · 요나고역 북口 7번 → 공항 14:20 · ¥640 · 현금", "move")}
    {tl("14:20", "요나고 공항 도착", "출국 수속, 기념품")}
    {tl("15:50", "RS472 요나고 출발", "", "key")}
    {tl("17:40", "인천 제2터미널 도착", "")}
  </ol>
  </div>
  {GUIDE_DAY4}
  <div class="note info"><span class="mk">i</span><span>13:35 버스를 놓쳐도 13:38 JR 열차가 있어요. 체크아웃 시간은 체크인 때 확인하세요.</span></div>
</section>
"""
page("day4.html", "요나고 DAY 4", day4, "plan", back="/", header="일정")


# ---------------------------------------------------------------- 숙소 목록
stay = f"""
{booking_card()}
<section class="section">
  <div><div class="eyebrow">숙소 예약 완료 · 마쓰에 2박 + 요나고역 앞 1박</div><h2 style="font-size:24px;margin-top:4px">예약한 숙소</h2>
  <p class="small muted" style="margin-top:6px">성인 2명 · 두 곳 모두 금연 1인실 2개 · 조식 포함 · 세금 포함 · 실제 금액은 예약 확인서 기준</p></div>
  {plan_card()}
  <div class="list">{''.join(stay_card(k) for k in PLAN)}</div>
</section>
"""
page("stay.html", "요나고 숙소", stay, "stay", header="숙소")


def hotel_page(key):
    h = HOTELS[key]
    bars = "".join(
        f'<div class="bar"><span>{n}</span><span class="track"><span class="fill" style="width:{v * 10:.0f}%;display:block"></span></span><span class="v">{v:.1f}</span></div>'
        for n, v in h["bars"])
    pros = "".join(f'<li class="plus"><span class="mk">+</span><span>{escape(p)}</span></li>' for p in h["pros"])
    cons = "".join(f'<li class="minus"><span class="mk">−</span><span>{escape(p)}</span></li>' for p in h["cons"])
    body = f"""
<div>
  {carousel(h, "gallery")}
  <p class="credit">사진: <a href="{escape(h['agoda'])}" target="_blank" rel="noopener">Agoda 숙소 페이지</a></p>
</div>
<section class="section">
  <div>
    <div class="chips"><span class="chip sea">{escape(h['night'])}</span><span class="chip">{escape(h['kind'])}</span></div>
    <h2 style="font-size:24px;margin-top:10px">{escape(h['name'])}</h2>
    <p class="small muted">{escape(h['jp'])}</p>
  </div>
  <div class="card card-body">
    <div class="row">
      <div><div class="tiny">{h.get('nights', 1)}박 · {h.get('occ', '2인 1실')} · 세금 포함</div><div class="num" style="font-size:26px;font-weight:600">{won(stay_total(h))}</div><div class="tiny">{'1박 ' + won(h['price']) + (' (2실)' if h.get('occ') else '') + ' · ' if h.get('nights', 1) > 1 else ''}1인당 약 {won(round(stay_total(h) / 2))}</div></div>
      <span class="chip good">{escape(h['meal'])}</span>
    </div>
    <dl class="kv">
      <dt>객실</dt><dd>{escape(h['room'])}</dd>
      <dt>{"예약" if h.get("booked") else "취소"}</dt><dd>{escape(h['cancel'])}</dd>
      <dt>위치</dt><dd>{escape(h['access'])}</dd>
      <dt>주소</dt><dd>{escape(h['addr'])}</dd>
    </dl>
    {map_btn(h)}
  </div>
</section>
<section class="section">
  <div class="section-head"><h2>근처 편의점</h2><span class="tiny">누르면 구글 지도</span></div>
  <div class="card card-body">
    <dl class="kv">{''.join(f'<dt>{escape(n)}</dt><dd><a href="https://www.google.com/maps/search/?api=1&amp;query={quote(q)}" target="_blank" rel="noopener">{escape(d)}</a></dd>' for n, d, q in h.get('conv', []))}</dl>
    <p class="tiny">{escape(h.get('conv_note', ''))}</p>
  </div>
</section>
<section class="section">
  <div class="section-head"><h2>이용 후기</h2><span class="tiny">Agoda {h['reviews']:,}건</span></div>
  <div class="card card-body" style="gap:16px">
    <div class="big-score"><span class="s">{h['score']}</span><div><strong>{h['label']}</strong><p class="small muted">10점 만점 · 투숙객 평점</p></div></div>
    <div class="bars">{bars}</div>
  </div>
  <div class="card card-body">
    <strong>투숙객들이 말하는 장점</strong>
    <ul class="pros">{pros}</ul>
    <strong style="margin-top:6px">알아둘 점</strong>
    <ul class="pros">{cons}</ul>
    <p class="tiny">한국인 투숙객 후기를 요약한 내용이에요.</p>
  </div>
</section>
<a class="btn" href="{escape(h['agoda'])}" target="_blank" rel="noopener">{"Agoda 숙소 페이지" if h.get("booked") else "Agoda에서 요금 보기"}</a>
"""
    page(f"stay-{key}.html", h["name"], body, "stay", back="/stay", header="숙소 상세")


for k in HOTELS:
    hotel_page(k)


# ---------------------------------------------------------------- 교통
transport = """
<section class="section">
  <div class="section-head"><h2>항공권</h2><span class="chip sea">에어서울 · 월수목금일 운항</span></div>
  <div class="card card-body" style="gap:14px">
    <div class="tiny">가는 편 · 11/29 일 · RS471</div>
    <div class="boarding">
      <div><div class="code">ICN</div><div class="time">13:20</div><div class="city">인천 제2터미널</div></div>
      <div class="mid"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 15.5 13.5 12V5.5a1.5 1.5 0 0 0-3 0V12L3 15.5V17l7.5-2v3.5L8.5 20v1.2l3.5-.9 3.5.9V20l-2-1.5V15l7.5 2z" transform="rotate(90 12 12)"/></svg><span>1시간 30분</span></div>
      <div class="end"><div class="code">YGJ</div><div class="time">14:50</div><div class="city">요나고 기타로</div></div>
    </div>
    <div class="perf"></div>
    <div class="tiny">오는 편 · 12/2 수 · RS472</div>
    <div class="boarding">
      <div><div class="code">YGJ</div><div class="time">15:50</div><div class="city">요나고 기타로</div></div>
      <div class="mid"><svg width="22" height="22" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M21 15.5 13.5 12V5.5a1.5 1.5 0 0 0-3 0V12L3 15.5V17l7.5-2v3.5L8.5 20v1.2l3.5-.9 3.5.9V20l-2-1.5V15l7.5 2z" transform="rotate(90 12 12)"/></svg><span>1시간 50분</span></div>
      <div class="end"><div class="code">ICN</div><div class="time">17:40</div><div class="city">인천 제2터미널</div></div>
    </div>
    <div class="perf"></div>
    <div class="row"><span class="small muted"><b>발권 완료 · CONFIRMED</b> · 왕복 2명 · 세금 포함<br>1인 ₩210,942 (예약 전 조회 요금)</span><span class="num" style="font-size:20px;font-weight:600">₩421,884</span></div>
    <a class="btn secondary" href="/stay#booking">예약 현황 보기</a>
    <p class="tiny"><b>위탁 수하물 미포함 요금</b>으로 예약했어요(기내 수하물만). 기내 수하물 무게·크기 규정은 에어서울에서 확인하세요.</p>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>공항 ↔ 시내</h2></div>
  <a class="card card-body" href="/day1#airport-guide" style="text-decoration:none">
    <div class="row"><strong>공항 → 요나고역 → 도미인 마쓰에</strong><svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></div>
    <p class="small muted">7번 승강장 연계버스, 요나고역 ATM, JR 마쓰에까지 단계별 안내와 보여 주기용 일본어 문장</p>
  </a>
  <a class="card card-body" href="/day2#lake-guide" style="text-decoration:none">
    <div class="row"><strong>해산물 점심 → 보겔파크 → 유람선 → 신지호 노을</strong><svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></div>
    <p class="small muted">버스로 신지코온센역, 이치바타 전철로 보겔파크, 호리카와 유람선, 택시로 미술관 앞 호숫가</p>
  </a>
  <a class="card card-body" href="/day3#yokai-guide" style="text-decoration:none">
    <div class="row"><strong>도미인 → 고토역 점심 → 옛 거리 · 요나고성터 → GU · 돈키호테</strong><svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></div>
    <p class="small muted">11:00 체크아웃 → 마쓰에 11:36 열차 → 호텔에 짐 맡기고 12:37 사카이선으로 고토역 점심 → 걸어서 흰 벽 창고 거리 · 요나고성터 → 저녁에 택시로 GU · 돈키호테</p>
  </a>
  <a class="card card-body" href="/day4#airport-return-guide" style="text-decoration:none">
    <div class="row"><strong>요나고역 → 공항 가는 길</strong><svg class="chev" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg></div>
    <p class="small muted">북쪽 출구 7번 승강장 13:35 연계버스, 놓쳤을 때 JR 13:38</p>
  </a>
  <div class="card card-body">
    <div class="row"><strong>인천 노선 연계버스</strong><span class="chip accent">추천</span></div>
    <p class="small muted">현지 정식 이름은 국제선(서울편) 연락버스(国際線 ソウル便連絡バス)예요. 에어서울 인천↔요나고 편 시간에 맞춰 히노마루 버스가 운행해요. 정류장 안내판에서는 「ソウル便」을 찾으세요.</p>
    <dl class="kv">
      <dt>도착일</dt><dd>공항 7번 15:50 → 가이케 온천 16:15 → <b>요나고역 북口 16:35 하차</b></dd>
      <dt>귀국일</dt><dd><b>요나고역 북口 7번 13:35 승차</b> → 가이케 온천 13:55 → 공항 14:20</dd>
      <dt>요금</dt><dd>요나고역 ↔ 공항 ¥640 · 현금 (도착일 ¥640 + 귀국일 ¥640)</dd>
    </dl>
    <p class="small muted">정류장은 <b>공항 · 가이케 온천 · 요나고역 북口</b> 3곳뿐이에요. 공항에서 타면 가이케 온천 다음, <b>두 번째 정류장이 요나고역</b>이에요. 가이케 온천 안에서 정확히 어디 서는지는 공식 안내에 없어요.</p>
    <p class="tiny">요나고 공항 공식 시간표(2026-27 동계) 기준. 인천 노선 항공편이 결항하면 운행하지 않고, 만차면 못 탈 수 있어요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>JR 사카이선 열차</strong><span class="chip">약 30분 · ¥240</span></div>
    <p class="small muted">터미널에서 JR 요나고공항역까지 도보 약 5분. 도착일 오후 요나고행은 14:53, 16:12, 17:03, 17:52 (평일). 14:53은 입국 심사 때문에 타기 어려워요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>택시</strong><span class="chip">대략</span></div>
    <p class="small muted">공항 → 요나고역 약 30분 · 약 ¥5,500 (공항 공식 안내)<br>요나고역 ↔ MEGA 돈키호테 약 10분 · 약 ¥1,500<br>공항 택시는 대수가 적어 미리 예약을 권해요. 日ノ丸ハイヤー 0859-22-3231</p>
  </div>
</section>

<section class="section">
  <div class="section-head"><h2>시내 이동</h2></div>
  <div class="card">
    <div class="table-wrap" style="padding:4px 16px">
    <table class="money">
      <tr><td>요나고 ↔ 마쓰에 (JR 산인본선 보통)<div class="tiny">약 30분 · 11/29, 11/30 왕복, 12/1<br>요나고 → 야스기 → 아라시마 → 이야 → 히가시마쓰에 → 마쓰에 (다섯 번째 역)</div></td><td>¥510</td></tr>
      <tr><td>요나고역 ↔ 가이케 온천 (가이케선 버스)<div class="tiny">약 20분 · 평일 시간당 2–4편 · 막차 20:45</div></td><td>약 ¥300</td></tr>
    </table>
    </div>
  </div>
  <div class="note info"><span class="mk">i</span><span>버스는 현금 위주예요. 차내에서는 1,000엔권까지만 바꿀 수 있으니 동전과 천 엔짜리를 넉넉히 준비하세요.</span></div>
</section>
"""
page("transport.html", "요나고 교통", transport, "move", header="교통")


# ---------------------------------------------------------------- 예산
budget = """
<section class="section" id="budget">
  <div><div class="eyebrow">성인 2명 기준</div><h2 style="font-size:24px;margin-top:4px">여행 예산</h2></div>
  <div class="card card-body">
    <label class="row small" for="rate"><span class="muted">환율 (100엔당 원)</span>
      <input id="rate" type="number" inputmode="decimal" value="854.4" min="500" max="2000" step="0.1"
        style="width:96px;height:36px;border-radius:10px;border:1px solid var(--line);background:var(--surface-2);color:var(--ink);padding:0 10px;font:600 15px var(--num);text-align:right"></label>
    <p class="tiny" id="rate-src">2026-11-09 기준 환율 (100엔 ≈ 854.4원)</p>
  </div>
  <div class="card">
    <div class="table-wrap" style="padding:4px 16px">
    <table class="money">
      <tr><td>항공권 왕복 2명 · 예약 완료 (에어서울 · 위탁 수하물 미포함)</td><td id="flight-amt" data-won="421884">₩421,884</td></tr>
      <tr><td>숙소 3박 · 예약 완료 (도미인 마쓰에 싱글룸 2실 2박 ₩304,544 + 워싱턴 스탠다드 싱글 2실 1박 ₩108,806 · 모두 조식 포함)<div class="tiny">1인 ₩206,675 (도미인 ₩152,272 + 워싱턴 ₩54,403)</div></td><td id="stay-amt" data-won="413350">₩413,350</td></tr>
      <tr><td class="muted">예약 소계 (항공권 + 숙소)<div class="tiny">1인 ₩417,617 · 남은 결제: 11/26 도미인 ₩304,544 · 11/28 워싱턴 ₩108,806 자동 결제</div></td><td class="muted">₩835,234</td></tr>
      <tr><td>공항 연계버스 2명 (도착 ¥640 + 귀국 ¥640)</td><td data-yen="2560">-</td></tr>
      <tr><td>JR 요나고 → 마쓰에 2명 (11/29)</td><td data-yen="1020">-</td></tr>
      <tr><td>버스 · 이치바타 전철 · 택시 (11/30 · 약)</td><td data-yen="3600">-</td></tr>
      <tr><td>보겔파크 2명 (약 ¥1,750)</td><td data-yen="3500">-</td></tr>
      <tr><td>호리카와 유람선 2명 (약)</td><td data-yen="3200">-</td></tr>
      <tr><td>요나고 → 고토 JR 2명 · 성터 → 호텔 택시 · 저녁 GU · 돈키호테 택시 왕복 (약)</td><td data-yen="4100">-</td></tr>
      <tr><td>JR 마쓰에 → 요나고 2명 (12/1)</td><td data-yen="1020">-</td></tr>
      <tr><td>저녁 3번 2명 (1인 1끼 약 ¥3,000)</td><td data-yen="18000">-</td></tr>
      <tr><td>점심 3번 · 간식 2명 (1인 1끼 약 ¥1,500)</td><td data-yen="14000">-</td></tr>
      <tr><td class="muted">현지 지출 합계</td><td id="yen-sum" class="muted">-</td></tr>
      <tr class="sum"><td>2명 합계</td><td id="total">-</td></tr>
      <tr><td class="muted">1인당</td><td id="total-2" class="muted">-</td></tr>
    </table>
    </div>
  </div>

<section class="section" id="cash">
  <div class="section-head"><h2>현금 · ATM</h2><span class="chip sea">2명 기준</span></div>
  <div class="card">
    <div class="table-wrap" style="padding:4px 16px">
    <table class="money">
      <tr><td><b>꼭 현금</b><div class="tiny">인천 노선 연계버스 (도착 ¥640 + 귀국 ¥640) · 공항 시간표에 "기본 현금"</div></td><td data-cash-yen="2560">¥2,560 · ₩21,873</td></tr>
      <tr><td><b>현금 또는 ICOCA</b><div class="tiny">JR(마쓰에), 가이케 노선버스 · 트래블월렛 카드로는 못 내요</div></td><td data-cash-yen="5280">¥5,280 · ₩45,112</td></tr>
      <tr><td><b>카드 확인 못 함 → 현금 준비</b><div class="tiny">GU · 돈키호테 왕복 택시 (카드 되는 택시가 많아요)</div></td><td data-cash-yen="3000">¥3,000 · ₩25,632</td></tr>
      <tr><td><b>일부 현금</b><div class="tiny">점심 · 저녁 · 라멘 · 간식 (작은 식당은 현금만 받는 곳이 많아요)</div></td><td data-cash-yen="20000" data-approx="1">약 ¥20,000 · ₩170,880</td></tr>
      <tr class="sum"><td>준비할 현금<div class="tiny">필요 ¥32,160(<span data-won-of="32160">약 ₩274,775</span>) + 여유 · 하나은행 환전 ¥5,000(신청 완료) + ATM 인출 ¥30,000</div></td><td data-cash-yen="35000">¥35,000 · ₩299,040</td></tr>
    </table>
    </div>
    <p class="tiny" style="padding:0 16px 12px">원화는 위 예산의 환율로 계산해요. 환율을 바꾸면 같이 바뀌어요.</p>
  </div>
  <div class="card card-body">
    <strong>카드로 내도 되는 곳</strong>
    <p class="small muted">MEGA 돈키호테(신용카드·은련), 편의점, 이온. 숙소는 Agoda에서 자동 결제돼요(도미인 11/26, 워싱턴 11/28). 체인 식당은 카드가 되는 곳이 많지만 소액 현금은 들고 다니세요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>이온은행 ATM (트래블월렛)</strong><span class="chip good">해외 카드 가능</span></div>
    <dl class="kv">
      <dt>추천</dt><dd><b>이온 요나고에키마에점 1층 ATM 코너</b> (米子市末広町311)</dd>
      <dt>시간</dt><dd>9:00–23:00</dd>
      <dt>거리</dt><dd>요나고역에서 도보 약 4분(280m) · 첫날 버스에서 내리자마자 들러요</dd>
      <dt>다른 곳</dt><dd>이온 마쓰에점(9:00–22:00, 도미인에서 약 850m) · JU 요나고 다카시마야(米子市角盤町1-30)</dd>
    </dl>
    <p class="tiny">공항과 가이케 온천에는 이온은행 ATM이 없어요. 공항 1층 세븐일레븐에 세븐은행 ATM이 있지만 수수료가 붙을 수 있어요. 트래블월렛 수수료는 출발 전에 앱에서 확인하세요.</p>
  </div>
  <div class="card card-body">
    <strong>인출 계획</strong>
    <ol class="timeline">
      <li class="tl key"><span class="t">출발 전</span><span class="dot"></span><div class="c"><h3>하나은행 엔화 환전 신청 완료 (¥5,000 · <span data-won-of="5000">약 ₩42,720</span>)</h3><p>11/29 인천공항 제2터미널 하나은행에서 수령해요(여권 · 신청 내역). 첫날 공항 연계버스(2명 ¥1,280)와 비상금으로 써요. 요나고 공항에는 이온 ATM이 없어요.</p></div></li>
      <li class="tl key"><span class="t">11/29</span><span class="dot"></span><div class="c"><h3>16:40 이온 요나고에키마에점 ATM</h3><p>연계버스로 요나고역에 내리면 바로 들러서 약 ¥30,000(<span data-won-of="30000">약 ₩256,320</span>) 인출. 일요일에도 열어요. 천 엔 단위로 뽑으면 1,000엔권이 섞여 나와 버스 요금 내기 편해요.</p></div></li>
      <li class="tl"><span class="t">이후</span><span class="dot"></span><div class="c"><h3>부족하면 이온 마쓰에점 · 요나고역 앞 이온</h3><p>마쓰에에서는 이온 마쓰에점, 12/1 이후 요나고에서는 요나고역 앞 이온. 1만 엔권은 돈키호테·편의점에서 깨 두세요.</p></div></li>
    </ol>
  </div>
  <div class="note info"><span class="mk">i</span><span>ICOCA: 요나고 일대 JR과 노선버스(2026년 3월부터)에서 쓸 수 있고 운임은 현금과 같아요. 사려면 요나고역에서 현금으로 사요(보통 ¥2,000, 보증금 ¥500 포함). 이번 일정은 현금만으로도 충분해요.</span></div>
</section>
  <p class="tiny">숙소는 조식만 포함이라 점심·저녁 식비를 넣었어요. 대게 코스처럼 비싼 식사를 하면 더 들어요. 항공권·숙소는 예약할 때 확인한 요금이라 실제 결제 금액과 조금 다를 수 있어요. 환율은 페이지를 열 때 최신값으로 바뀌고, 직접 고쳐 넣을 수도 있어요.</p>
</section>
"""
page("budget.html", "요나고 예산", budget, "money", header="예산")


# ---------------------------------------------------------------- 먹거리
food = """
<section class="section">
  <div><div class="eyebrow">요나고·마쓰에에서 먹을 것</div><h2 style="font-size:24px;margin-top:4px">규코쓰 라멘과 대게</h2></div>
  <div class="section-head" style="margin-top:4px"><h2>마쓰에 (첫째·둘째 날 밤)</h2></div>
  <div class="card card-body">
    <div class="row"><strong>도미인 무료 야식 라멘</strong><span class="chip good">무료</span></div>
    <p class="small muted">도미인에서 밤에 라멘과 아이스크림을 무료로 줘요. 시간은 체크인 때 확인하세요. 저녁은 신오하시 상점가와 마쓰에역 주변 식당에서 먹어요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>이즈모 소바</strong><span class="chip">出雲そば</span></div>
    <p class="small muted">메밀 껍질째 갈아 색이 짙은 시마네 소바. 3단 둥근 찬합에 담아 국물을 부어 먹는 「와리고 소바」가 대표예요. 마쓰에역 · 마쓰에성 주변에 소바집이 많아요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>신지호 재첩 · 신지호 7진미</strong><span class="chip accent">シジミ</span></div>
    <p class="small muted">신지호는 일본 대표 재첩(시지미) 산지예요. 재첩 된장국과 빙어 · 농어 같은 「신지호 7진미(宍道湖七珍)」를 마쓰에역 주변 향토 요리집에서 먹을 수 있어요. 둘째 날 저녁.</p>
  </div>
  <div class="section-head" style="margin-top:8px"><h2>요나고역 앞 (셋째 날 점심 ~ 넷째 날)</h2></div>
  <div class="card card-body">
    <div class="row"><strong>라멘 야마토</strong><span class="chip">ラーメン大和</span></div>
    <p class="small muted">요나고의 명물 규코쓰(소뼈) 라멘. 역 앞 야요이초. 한 그릇 ¥550, 11:00–22:45, 일요일 휴무라 12/1(화) 점심이나 12/2(수) 점심에 가기 좋아요. 영업시간은 가기 전에 구글 지도로 확인하세요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>라멘 반라이</strong><span class="chip">ラーメンばんらい</span></div>
    <p class="small muted">요나고역 도보 2분. 간장·소금 규코쓰 라멘 약 ¥650 (가격 변동 가능).</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>니쿠곳초 요나고역앞점</strong><span class="chip">肉ごっつお</span></div>
    <p class="small muted">규코쓰 라멘(하루 100그릇 한정)과 스테이크 덮밥. 11:00–15:00, 17:00–22:00, 일요일 휴무.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>다이헤이키</strong><span class="chip accent">대게</span></div>
    <p class="small muted">역 도보 3분 이자카야(太平記). 마쓰바가니 5품 코스 ¥9,800, 일반 코스 ¥3,300부터. 17:00–24:00, 연중무휴. 12/1(화) 저녁에 좋아요.</p>
  </div>
  <div class="section-head" style="margin-top:8px"><h2>가이케 온천가 (둘째 날 점심)</h2></div>
  <div class="card card-body">
    <div class="row"><strong>오션 레스토랑</strong><span class="chip">연중무휴</span></div>
    <p class="small muted">당일치기 온천 시설 안 식당. 10:00–24:00, 산인 지역 식재료 요리. 영업 정보는 바뀔 수 있어요.</p>
  </div>
  <div class="section-head" style="margin-top:8px"><h2>고토역 주변 (셋째 날 점심)</h2></div>
  <p class="small muted">고토역에서 걸어서 10분 안. 화요일 점심 영업 기준(타베로그 등), 거리는 직선거리예요.</p>
  <div class="card card-body">
    <div class="row"><strong>고메구라 (추천)</strong><span class="chip">こめ蔵</span></div>
    <p class="small muted">덮밥 식당. 제철 해산물 덮밥 · 다이센 닭 가쓰동. 고토역 약 440m(8분). 11:00–14:00 · 목요일 휴무 · ¥1,000~2,000. 점심이 14:00에 딱 끝나요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>반류켄</strong><span class="chip">中華飯店萬龍軒</span></div>
    <p class="small muted">동네 중화 정식집. 가라아게 · 탕수육 · 짬뽕. 약 430m(6분). 월–토 11:30–14:00 · ¥1,000 이하.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>요나고 헤치칸</strong><span class="chip">米子丿貫</span></div>
    <p class="small muted">니보시(멸치) 국물 라멘. 가장 가까운 라멘집, 약 390m(5분). 매일 11:00–14:30(주문 14:00까지) · 임시 휴무가 있어요 · ¥1,000~1,200.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>소바 겐야</strong><span class="chip">蕎麦愿屋</span></div>
    <p class="small muted">소힘줄 소바(牛すじ蕎麦)가 대표 메뉴. 요나고시 공회당 1층, 약 730m(10분). 화 11:00–14:30 · 수요일 휴무.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>스마일키친 논카페</strong><span class="chip">ノンカフェ</span></div>
    <p class="small muted">소힘줄 와규 카레 · 프렌치토스트. GU 바로 옆, 약 520m(7분). 화 9:00–16:00 · 월 · 금 휴무.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>마루가메 제면 (무난한 대안)</strong><span class="chip">丸亀製麺 米子店</span></div>
    <p class="small muted">우동 체인. 빠르고 싸요. 약 530m(7분). 평일 10:30–23:00 · ¥1,000 이하.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>간식 · 카페</strong><span class="chip"></span></div>
    <p class="small muted">돈키호테 당고, 스타벅스 TSUTAYA 가쿠반초점(약 390m). 케이크 가게 「르 파티시에 미엘」은 화 · 수 쉬는 날이 많아 전화 확인이 필요해요.</p>
  </div>
  <div class="section-head" style="margin-top:8px"><h2>역 앞 · 호텔 근처 간단히</h2></div>
  <div class="card card-body">
    <div class="row"><strong>이온 요나고에키마에</strong><span class="chip">호텔 바로 앞</span></div>
    <p class="small muted">식품 매장에서 초밥 · 도시락 · 반찬을 사서 호텔에서 먹어도 좋아요. 저녁 늦게는 할인 스티커가 붙어요(블로그 후기). 돈키호테 식품 코너 초밥은 19시만 넘어도 다 팔린다는 후기가 있어요.</p>
  </div>
  <div class="card card-body">
    <div class="row"><strong>로손 · 세븐일레븐</strong><span class="chip">편의점</span></div>
    <p class="small muted">로손 「모찌뿌요」(쫀득한 빵 디저트)가 유명해요. 역 안 세븐일레븐은 밤에 일찍 닫을 수 있어요.</p>
  </div>
  <div class="note info"><span class="mk">i</span><span>마쓰바가니(대게) 시즌은 2026년 11월 6일부터 2027년 3월 20일까지예요.</span></div>
</section>
"""
page("food.html", "요나고 먹거리", food, "home", back="/", header="먹거리")


# ---------------------------------------------------------------- 체크리스트
ITEMS = [
    ("여권 (유효기간 6개월 이상 권장)", "p1"), ("항공권 e-티켓 발권 확인 · 인천 제2터미널", "p2"), ("숙소 예약 확인서 2곳 (도미인 · 워싱턴)", "p3"),
    ("도미인 11/26 자동 결제 · 11/27까지 무료 취소", "p22"), ("워싱턴 11/28 자동 결제 · 결제 카드 한도 확인", "p23"),
    ("에어서울 모바일 체크인 완료 · 모바일 탑승권 QR 캡처해 두기", "p25"), ("Visit Japan Web 등록 완료 · 입국심사·세관 QR 캡처해 두기", "p4"), ("하나은행 엔화 환전 신청 완료 · 11/29 인천 제2터미널 지점에서 수령 (여권 지참)", "p5"), ("트래블월렛 이온은행 ATM 수수료 확인", "p16"),
    ("해외 결제 카드", "p6"), ("돈키호테 쇼핑 목록 · 면세용 여권", "p13"), ("기내 수하물 규정 확인 (위탁 수하물 없음)", "p14"), ("eSIM 또는 로밍", "p7"), ("110V 돼지코 어댑터", "p8"),
    ("방수 되는 겉옷 (바람막이·얇은 패딩) · 접이식 우산", "p9"), ("겹쳐 입을 니트·긴팔 (아침 5°, 낮 14°)", "p19"), ("젖어도 되는 편한 신발 · 여벌 양말", "p20"),
    ("도미인은 청소 없는 요금 · 수건·어메니티는 프런트에 요청", "p24"),
    ("연계버스 동계 시간표 확인", "p11"), ("11/22쯤부터 요나고 주간 예보 확인", "p21"), ("여행자 보험", "p12"),
]
PERSONAL = [
    ("세면 & 세안", [
        ("클렌징 오일 · 클렌징 폼", "q1"),
        ("제로이드 보습제 - 용량이 100ml를 넘으면 기내 반입이 안 돼요", "q2"),
        ("치약 · 칫솔", "q3"),
        ("여행용 펌핑 용기 - 아래 액체류 규정 때문에 꼭 필요해요", "q4"),
    ]),
    ("몸단장", [
        ("면도기", "q5"),
        ("코털깎기 - 전동이면 건전지 확인", "q18"),
        ("왁스", "q6"),
        ("썬쿠션 - 바닷가 · 섬 바람에 겨울에도 햇볕이 꽤 세요", "q7"),
    ]),
    ("옷 & 신발", [
        ("속옷 · 양말 - 3박이라 4벌씩이면 넉넉해요", "q8"),
        ("잘 때 입을 옷", "q9"),
        ("반바지 · 츄리닝 바지", "q10"),
        ("크록스 - 숙소 · 온천용. 걷는 신발은 따로 신으세요", "q11"),
    ]),
    ("약 & 전자", [
        ("당뇨약 - 아래 반입 규정 확인", "q12"),
        ("기타 상비약 - 소화제 · 해열진통제 · 지사제 · 밴드", "q13"),
        ("노트북 · 노트북 충전기 - 기내로, 보안 검색 때 꺼낼 수 있게", "q19"),
        ("충전기 · 보조배터리 (보조배터리는 기내 수하물로만)", "q14"),
        ("건전지 - 쓰는 기기에 맞는 크기로 여분 챙기기", "q17"),
        ("멀티어댑터 - 일본은 100V · 2핀 A타입", "q15"),
    ]),
]
N_ALL = len(ITEMS) + sum(len(v) for _, v in PERSONAL)
def _checks(items):
    return ''.join(f'<label for="{i}"><input type="checkbox" id="{i}"><span>{escape(t)}</span></label>' for t, i in items)
personal_html = ''.join(
    f'<h3 style="font-size:15px;margin:18px 0 8px">{escape(g)}</h3><div class="card check">{_checks(v)}</div>'
    for g, v in PERSONAL)
checklist = f"""
<section class="section">
  <div class="row"><div><div class="eyebrow">출발 전</div><h2 style="font-size:24px;margin-top:4px">준비물 체크</h2></div>
  <span class="chip sea num" id="check-progress">0 / {N_ALL}</span></div>
  <div class="card check">
    {_checks(ITEMS)}
  </div>
</section>
<section class="section">
  <div class="eyebrow">PACK</div><h2 style="font-size:24px;margin-top:4px">개인 준비물</h2>
  {personal_html}
  <div class="card" style="padding:16px;margin-top:18px;font-size:14px;line-height:1.7">
    <p><b>액체류가 이 목록의 절반이에요.</b> 클렌징 오일 · 클렌징 폼 · 제로이드 · 썬쿠션 · 왁스 · 치약이 전부 액체 · 분무 · 겔류로 잡혀요.
    이번 항공권은 <b>무료 위탁 수하물이 없어서</b> 기내에 들고 타면 <b>개별 100ml 이하, 합쳐서 1L 이하</b>로 투명 지퍼백 하나에 담아야 해요.
    큰 통은 두고 펌핑 용기에 소분해 가세요. 제로이드는 100ml 넘는 제품이 많으니 특히 확인하세요.
    위탁을 부칠 거면 에어서울 앱 · 홈페이지에서 미리 결제해 두는 게 공항보다 싸요.</p>
    <p style="margin-top:10px"><b>당뇨약은 이렇게 챙기세요.</b> 본인이 쓸 <b>1개월분 이내 처방약</b>은 별도 절차 없이 반입돼요. 다만 세 가지만 지키세요.
    첫째, <b>약국에서 받은 원래 포장 그대로</b> 가져가기. 둘째, <b>처방전 사본</b> 같이 넣기. 셋째, <b>반드시 기내 수하물</b>에 넣기.
    주사제나 바늘을 쓰면 <b>영문 소견서</b>를 꼭 받아 가세요 - 보안검색에서 실제로 물어봐요.</p>
    <p style="margin-top:10px"><b>면도기 · 건전지 · 어댑터.</b> 면도날 단품이나 날이 분리되는 안전면도기는 기내 반입이 막힐 수 있어요 - <b>전기면도기나 일회용 · 카트리지형</b>으로 가져가세요.
    AA · AAA 같은 일반 건전지는 기내에 들고 타도 되고, 여분은 <b>단자가 닿지 않게</b> 원래 포장이나 지퍼백에 따로 담으세요.
    일본 콘센트는 <b>100V · 2핀(A타입)</b>이라 돼지코만 있으면 되는데, 기기가 <b>프리볼트(100~240V)</b>인지 한 번 보세요. 220V 전용 기기는 어댑터만으로는 안 돌아가요.</p>
  </div>
  <p class="tiny">체크 상태는 이 기기의 브라우저에만 저장돼요.</p>
</section>
"""
page("checklist.html", "요나고 준비물", checklist, "home", back="/", header="준비물")

print("built:", sorted(p.name for p in ROOT.glob("*.html")))

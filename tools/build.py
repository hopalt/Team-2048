# Builds the site's pages from the text below.
#   python tools/build.py                       (home pages, icon review page)
#   python tools/build.py path/to/reading.html  (also refreshes /script/)
# The pages are plain files; edit the text here and run it again.
import html
import io
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://team2048.hopalt.com'

ERA_COLORS = ['#72c67e', '#00ffcc', '#33b4ff', '#cc66ff', '#ffb648', '#ff7a8a']

KO = {
    'lang': 'ko', 'base': '', 'other': ('EN', 'en/', 'English'),
    'title': '2048 디펜스 팀 — 서버실을 지키는 이야기 SRPG',
    'desc': '평범한 회사의 지하 전산실 팀이 1986년부터 AI 시대까지, 실제로 있었던 악성코드를 숫자 타일로 막아 내는 턴제 이야기 SRPG.',
    'nav': [('story', '이야기'), ('play', '전투'), ('eras', '연대기'), ('team', '팀'), ('screens', '화면'), ('script/', '스토리 읽기')],
    'read': ('스토리 읽기', '1장부터 7장까지 대사 전체. 결말까지 다 나옵니다.'),
    'h1': '2048 디펜스 팀', 'name': '2048 DEFENSE TEAM',
    'line': '최초의 바이러스가 나온 날부터<br>우리는 서버실을 지켜 왔다.',
    'sub': '평범한 회사의 지하 전산실. 숫자 타일을 합쳐, 실제로 있었던 악성코드를 한 해씩 막아 내는 턴제 이야기 SRPG.',
    'cta': [('story', '이야기 보기'), ('screens', '화면 보기'), ('script/', '스토리 읽기')],
    'status': '개발 중 · Android · 한국어판 먼저, 영어판 준비 중',
    'hero_alt': '서버실 앞에 선 전산팀 여섯 명. 뒤에는 초록빛 숫자 타일이 쌓여 있고 붉은 도트 악성코드가 몰려온다.',
    'story_k': '이야기', 'story_h': '아무 일도 없게 만드는 게<br>일이다.',
    'story_p': [
        '서버가 잘 돌아가면 <strong>“하는 일도 없는데”</strong>라는 말을 듣고, 멈추면 <strong>“뭐 하는 거야”</strong>라는 말을 듣는다. 지하 2층 전산실은 그런 곳이다.',
        '1986년, 신입 사원 행크가 그 전산실로 첫 출근을 한다. 그때부터 40년. 디스켓으로 옮겨 다니던 바이러스가 메일을 타고, 봇넷이 되고, 몸값을 요구하고, 마침내 사람 목소리를 흉내 낸다. 팀은 그때마다 서버실 문 앞에 선다.',
        '이긴 날에는 아무 일도 일어나지 않는다. 그래서 아무도 모른다.',
    ],
    'story_alt': '이야기 장면. 1990년 1월, 지하 2층 전산실.',
    'play_k': '전투', 'play_h': '같은 숫자를 합치는 규칙이<br>그대로 전투 규칙이다.',
    'rules': [
        ('숫자 타일이 유닛이다', '같은 값의 프로세스 타일 둘을 붙이면 하나로 합쳐지고 값이 두 배가 된다. 넓게 서서 막을지, 뭉쳐서 강해질지 턴마다 고른다.'),
        ('악성코드마다 규칙이 다르다', 'Cascade는 아군 타일을 판 아래로 쏟아 내린다. Jerusalem은 13번째 턴에 파일을 지운다. WannaCry는 판 반대편 킬 스위치에 닿으면 멈춘다. 실제로 했던 짓이 그 판의 규칙이 된다.'),
        ('팀원마다 맡은 일이 있다', '프로세스를 띄우는 관리자, 감염을 치료하는 백신 담당, 포트를 닫는 방화벽 담당, 숨은 적을 찾아내는 관제 담당. 누구를 어디에 세우느냐로 판이 갈린다.'),
        ('회의실도 전장이다', '장 사이 예산 회의에서 대답을 고른다. 굽신거리거나, 맞받아치거나, 우리 없이 한번 해 보라고 하거나. 대답에 따라 예산과 평판, 팀의 사기가 달라진다.'),
        ('오늘 누가 출근했나', '새벽 2시에 터진 사고에는 당직자만 있다. 나머지는 집에서 전화로 거든다.'),
        ('시대가 바뀌면 화면도 바뀐다', '1980년대 초록 인광 모니터에서 시작해 컬러, 도트 그림, 전신 캐릭터로. 장마다 그 시대의 화면으로 그렸다.'),
    ],
    'eras_k': '연대기', 'eras_h': '7개 장, 30개 스테이지.<br>스테이지마다 악성코드 하나.',
    'eras': [
        ('1986–1989', 'CH1 · BIT', '지하 전산실', '신입 행크가 앞으로 40년 동안 들을 질문을 처음 듣는다. “백업은?”', ['Creeper', 'Brain', 'Cascade', 'Jerusalem', 'Morris Worm']),
        ('1990–1999', 'CH2 · BYTE', '컬러 모니터', '책상마다 PC가 놓인다. 미리 막으면 정말 아무 일도 없고, 그러면 괜히 야근했다는 말을 듣는다.', ['Michelangelo', 'Concept', 'Melissa', 'CIH']),
        ('2000–2004', 'CH3 · KB', '메일과 웜', '아무리 막아도 누군가는 첨부 파일을 연다.', ['ILOVEYOU', 'Code Red / Nimda', 'SQL Slammer', 'Blaster', 'MyDoom']),
        ('2008–2016', 'CH4 · MB', '봇넷과 DDoS', '연결된 것은 모두 적이 될 수 있다. 사무실 카메라도, 총무팀이 꺼 버린 에어컨도.', ['Conficker', '7·7 DDoS', 'Stuxnet', '서버실 과열', 'Mirai']),
        ('2013–2020', 'CH5 · GB', '랜섬웨어와 정보 탈취', '파일이 인질로 잡힌다. 몸값을 낼 것인가.', ['CryptoLocker', 'WannaCry', 'NotPetya', 'Emotet']),
        ('2025–2026', 'CH6 · TB', 'AI 시대', '진짜와 가짜를 가려내는 건 결국 사람이다.', ['AI 피싱', '딥페이크 음성', 'AI 변종', '적응형 AI']),
    ],
    'era7': ('2027', 'CH7 · 번외', '본편을 끝내면 열린다', '여기서는 말하지 않는다.', ['LOCKED']),
    'team_k': '팀', 'team_h': '전산실 사람들',
    'team': [
        ('han', 'SYSOP', '행크', '투덜대지만 할 일은 한다. 1986년 신입, 2026년 고문.'),
        ('seo', 'SUPPORT', '세이디', '첫날부터 백업이 몸에 뱄다. 막내로 들어와 팀장이 된다.'),
        ('gu', 'VACCINE', '거스', '뭐든 일단 “치료!”'),
        ('mun', 'FIREWALL', '모나', '일단 다 막고 본다.'),
        ('bae', 'BACKUP', '벤', '백업은 세 군데, 도시락은 두 개.'),
        ('chu', 'SOC', '클로이', '모니터 열두 대. 밤낮이 바뀐 지 오래다.'),
        ('dom', 'VERIFY', '돔', '디스켓을 본 적이 없다. 6시면 퇴근한다.'),
        ('aljal', 'AI', '알잘딱', '회사 AI 비서. 틀린 말도 “확실합니다!”'),
    ],
    'office_h': '그리고 위층 사람들',
    'office': [
        ('낸시 · 인사팀', '“검토 중입니다.”'),
        ('월트 · 총무팀', '“반값!”'),
        ('크레이그 · 영업팀', '“첨부 파일은 일단 열어 봐야지.”'),
        ('회장', '“이러니 전산실이 필요하냐? 주판 가져와!”'),
    ],
    'screens_k': '화면', 'screens_h': '개발 중인 화면',
    'shots': [
        ('title', '타이틀'), ('story', '이야기'), ('ch1', '1986 · Brain'), ('ch3', '2003 · SQL Slammer'),
        ('ch4', '2008 · Conficker'), ('ch5', '2020 · Emotet'), ('duty', '오늘의 근무표'), ('gear', '비품 구매 요청'),
    ],
    'shots_note': '개발 중인 빌드의 화면이라 출시 때는 달라질 수 있습니다.',
    'foot': ['등장하는 회사와 인물은 모두 지어낸 것입니다. 악성코드의 이름과 연도는 실제 사건에서 가져왔습니다.', '© 2026 hopalt'],
}

EN = {
    'lang': 'en', 'base': '../', 'other': ('KO', '../', '한국어'),
    'title': '2048 Defense Team — a story SRPG about guarding the server room',
    'desc': 'A turn-based story SRPG. An ordinary company\'s IT team merges number tiles to stop real malware from history, from 1986 to the age of AI.',
    'nav': [('story', 'Story'), ('play', 'Battle'), ('eras', 'Timeline'), ('team', 'Team'), ('screens', 'Screens')],
    'h1': '2048 Defense Team', 'name': 'STORY SRPG · 1986 → 2027',
    'line': 'Since the day the first virus appeared,<br>we have guarded the server room.',
    'sub': 'An ordinary company. A machine room in the basement. A turn-based story SRPG where you merge number tiles to stop real malware from history, one year at a time.',
    'cta': [('story', 'THE STORY'), ('screens', 'SCREENS')],
    'status': 'In development · Android · Korean first, English edition planned',
    'hero_alt': 'Six members of an IT team stand in front of a server room. Glowing green number tiles are stacked behind them while red pixel-art malware closes in.',
    'story_k': 'STORY', 'story_h': 'The job is making sure<br>nothing happens.',
    'story_p': [
        'When the servers run, people say the IT room <strong>has nothing to do</strong>. When they stop, people ask <strong>what the IT room has been doing</strong>. That is life on basement level two.',
        'In 1986 a new hire named Hank walks into that room for his first day. Forty years follow. Viruses that once travelled on floppy disks learn to ride email, turn into botnets, demand ransom and finally imitate a human voice. Each time, the team stands in front of the server room door.',
        'On the days they win, nothing happens. So nobody knows.',
    ],
    'story_alt': 'A story scene from the Korean build: January 1990, the machine room on basement level two.',
    'play_k': 'BATTLE', 'play_h': 'The rule of merging equal numbers<br>is the rule of battle.',
    'rules': [
        ('Number tiles are your units', 'Put two process tiles of the same value side by side and they merge into one with double the value. Each turn you choose: spread out to hold the line, or stack up to hit harder.'),
        ('Every malware plays by its own rule', 'Cascade drops your tiles to the bottom of the board. Jerusalem deletes files on turn 13. WannaCry stops cold when you reach the kill switch on the far side. What each one really did becomes the rule of its battle.'),
        ('Everyone on the team has a job', 'The admin who spawns processes, the vaccine engineer who cures infections, the firewall lead who shuts ports, the analyst who finds what is hiding. Where you put them decides the fight.'),
        ('The meeting room is a battlefield too', 'Between chapters you answer the budget meeting: bow, push back, or dare them to run the company without you. Your answers move the budget, the team\'s reputation and its morale.'),
        ('Who came in today?', 'When an incident breaks at 2 a.m., only the one on night duty is there. Everyone else helps over the phone from home.'),
        ('The screen ages with the story', 'It starts on a green phosphor monitor in the 1980s, then colour, then pixel art, then full characters. Each chapter is drawn the way its decade looked.'),
    ],
    'eras_k': 'TIMELINE', 'eras_h': 'Seven chapters, thirty stages.<br>One piece of malware per stage.',
    'eras': [
        ('1986–1989', 'CH1 · BIT', 'The basement machine room', 'New hire Hank hears, for the first time, the question he will hear for forty years: “Backup?”', ['Creeper', 'Brain', 'Cascade', 'Jerusalem', 'Morris Worm']),
        ('1990–1999', 'CH2 · BYTE', 'Colour monitors', 'A PC lands on every desk. Stop the attack early enough and truly nothing happens, and then you are told the overtime was for nothing.', ['Michelangelo', 'Concept', 'Melissa', 'CIH']),
        ('2000–2004', 'CH3 · KB', 'Mail and worms', 'However well you defend, someone opens the attachment.', ['ILOVEYOU', 'Code Red / Nimda', 'SQL Slammer', 'Blaster', 'MyDoom']),
        ('2008–2016', 'CH4 · MB', 'Botnets and DDoS', 'Anything that is connected can turn on you. The office cameras. Even the air conditioner that General Affairs switched off.', ['Conficker', 'July 7 DDoS', 'Stuxnet', 'Server room overheat', 'Mirai']),
        ('2013–2020', 'CH5 · GB', 'Ransomware and data theft', 'The files are taken hostage. Do you pay?', ['CryptoLocker', 'WannaCry', 'NotPetya', 'Emotet']),
        ('2025–2026', 'CH6 · TB', 'The age of AI', 'Telling real from fake still comes down to people.', ['AI phishing', 'Deepfake voice', 'AI variants', 'Adaptive AI']),
    ],
    'era7': ('2027', 'CH7 · EXTRA', 'Opens when the main story ends', 'We are not saying anything here.', ['LOCKED']),
    'team_k': 'TEAM', 'team_h': 'The people in the IT room',
    'team': [
        ('han', 'SYSOP', 'Hank', 'Grumbles, then does the work. New hire in 1986, adviser in 2026.'),
        ('seo', 'SUPPORT', 'Sadie', 'Made backups a habit on day one. Joins as the youngest and ends up leading the team.'),
        ('gu', 'VACCINE', 'Gus', 'Whatever it is: “Cure it!”'),
        ('mun', 'FIREWALL', 'Mona', 'Blocks everything first.'),
        ('bae', 'BACKUP', 'Ben', 'Three copies of every backup. Two lunch boxes.'),
        ('chu', 'SOC', 'Chloe', 'Twelve monitors. Day and night swapped long ago.'),
        ('dom', 'VERIFY', 'Dom', 'Has never seen a floppy disk. Leaves at six.'),
        ('aljal', 'AI', 'Aljalttak', 'The company\'s AI assistant. Even its wrong answers come with “I\'m certain!”'),
    ],
    'office_h': 'AND THE PEOPLE UPSTAIRS',
    'office': [
        ('Nancy · HR', '“It\'s under review.”'),
        ('Walt · General Affairs', '“Half price!”'),
        ('Craig · Sales', '“You open the attachment first, obviously.”'),
        ('The Chairman', '“Is this what we keep an IT room for? Bring me my abacus!”'),
    ],
    'screens_k': 'SCREENS', 'screens_h': 'Screens in development',
    'shots': [
        ('title', 'Title'), ('story', 'Story'), ('ch1', '1986 · Brain'), ('ch3', '2003 · SQL Slammer'),
        ('ch4', '2008 · Conficker'), ('ch5', '2020 · Emotet'), ('duty', 'Today\'s roster'), ('gear', 'Equipment requests'),
    ],
    'shots_note': 'Screens are from the Korean build in development and may change before release.',
    'foot': ['The company and every person in the game are fictional. The names and years of the malware come from real incidents.', '© 2026 hopalt'],
}


def head(t, path, extra=''):
    b = t['base']
    url = f"{SITE}/{path}"
    return f'''<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(t['title'])}</title>
<meta name="description" content="{html.escape(t['desc'])}">
<meta name="theme-color" content="#040806">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="ko" href="{SITE}/">
<link rel="alternate" hreflang="en" href="{SITE}/en/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(t['title'])}">
<meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{b}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;700&display=swap">
<link rel="stylesheet" href="{b}assets/css/site.css">
{extra}</head>
'''


def home(t):
    b = t['base']
    e = html.escape
    # A nav target with a slash is another page; the rest are sections of this one.
    nav = ''.join(f'<a href="{b + i if "/" in i else "#" + i}">{e(n)}</a>' for i, n in t['nav'])
    read = ''
    if 'read' in t:
        read = (f'<div class="cta read"><a class="btn" href="{b}script/">{e(t["read"][0])}</a>'
                f'<span>{e(t["read"][1])}</span></div>')
    code, href, label = t['other']
    cta = ''.join(
        f'<a class="btn{"" if k == 0 else " ghost"}" href="{b + i if "/" in i else "#" + i}">{e(n)}</a>'
        for k, (i, n) in enumerate(t['cta']))
    rules = ''.join(
        f'<article class="rule"><div class="no">{k:02d}</div><h3>{e(h)}</h3><p>{e(p)}</p></article>'
        for k, (h, p) in enumerate(t['rules'], 1))
    eras = ''
    for k, (when, tag, name, line, chips) in enumerate(t['eras'], 1):
        li = ''.join(f'<li>{e(c)}</li>' for c in chips)
        eras += (f'<article class="era" style="--c:{ERA_COLORS[k - 1]}">'
                 f'<img class="bg" src="{b}assets/img/era{k}.jpg" alt="" loading="lazy" width="960" height="640">'
                 f'<div class="when">{when}<small>{e(tag)}</small></div>'
                 f'<div><h3>{e(name)}</h3><p>{e(line)}</p><ul class="chips">{li}</ul></div></article>')
    when, tag, name, line, chips = t['era7']
    eras += (f'<article class="era locked"><div class="when">{when}<small>{e(tag)}</small></div>'
             f'<div><h3>{e(name)}</h3><p>{e(line)}</p><ul class="chips">'
             + ''.join(f'<li>{e(c)}</li>' for c in chips) + '</ul></div></article>')
    team = ''.join(
        f'<article class="member"><img src="{b}assets/img/p-{k}.png" alt="" width="84" height="84" loading="lazy">'
        f'<div><div class="sign">{sign}</div><h3>{e(n)}</h3><p>{e(p)}</p></div></article>'
        for k, sign, n, p in t['team'])
    office = ''.join(f'<li><span>{e(w)}</span>{e(q)}</li>' for w, q in t['office'])
    shots = ''.join(
        f'<figure><div class="phone"><img src="{b}assets/img/shot-{k}.webp" alt="{e(c)}" width="540" height="1110" loading="lazy"></div>'
        f'<figcaption>{e(c)}</figcaption></figure>' for k, c in t['shots'])
    story = ''.join(f'<p class="lede">{p}</p>' for p in t['story_p'])
    path = '' if t['lang'] == 'ko' else 'en/'
    return head(t, path) + f'''<body>
<header class="top"><div class="wrap">
  <a class="brand" href="#top">2048 <b>DEFENSE TEAM</b></a>
  <nav class="nav" aria-label="{'섹션' if t['lang'] == 'ko' else 'Sections'}">{nav}</nav>
  <a class="lang" href="{href}" hreflang="{code.lower()}" lang="{code.lower()}" aria-label="{label}">{code}</a>
</div></header>

<main id="top">
<div class="hero">
  <picture>
    <source media="(max-width: 760px)" srcset="{b}assets/img/hero-tall.jpg">
    <img src="{b}assets/img/hero-wide.jpg" alt="{e(t['hero_alt'])}" width="1536" height="1024" fetchpriority="high">
  </picture>
  <div class="wrap"><div class="hero-copy">
    <ul class="tiles" aria-hidden="true"><li>2<small>BIT</small></li><li>0<small>BYTE</small></li><li>4<small>KB</small></li><li>8<small>MB</small></li></ul>
    <h1>{e(t['h1'])}</h1>
    <p class="hero-name">{e(t['name'])}</p>
    <p class="hero-line">{t['line']}</p>
    <p class="hero-sub">{e(t['sub'])}</p>
    <div class="cta">{cta}</div>
    <p class="status"><i></i>{e(t['status'])}</p>
  </div></div>
</div>

<section id="story" class="premise"><div class="wrap">
  <div>
    <p class="kicker">{e(t['story_k'])}</p>
    <h2>{t['story_h']}</h2>
    {story}
    {read}
  </div>
  <div class="phone"><img src="{b}assets/img/shot-story.webp" alt="{e(t['story_alt'])}" width="540" height="1110" loading="lazy"></div>
</div></section>

<section id="play"><div class="wrap">
  <p class="kicker">{e(t['play_k'])}</p>
  <h2>{t['play_h']}</h2>
  <div class="rules">{rules}</div>
</div></section>

<section id="eras"><div class="wrap">
  <p class="kicker">{e(t['eras_k'])}</p>
  <h2>{t['eras_h']}</h2>
  <div class="eras">{eras}</div>
</div></section>

<section id="team"><div class="wrap">
  <p class="kicker">{e(t['team_k'])}</p>
  <h2>{e(t['team_h'])}</h2>
  <div class="team">{team}</div>
  <div class="office"><h3>{e(t['office_h'])}</h3><ul class="quotes">{office}</ul></div>
</div></section>

<section id="screens">
  <div class="wrap">
    <p class="kicker">{e(t['screens_k'])}</p>
    <h2>{e(t['screens_h'])}</h2>
    <p class="note">{e(t['shots_note'])}</p>
  </div>
  <div class="shots" tabindex="0" aria-label="{e(t['screens_h'])}">{shots}</div>
</section>
</main>

<footer><div class="wrap">
  <span class="brand">2048 <b>DEFENSE TEAM</b></span>
  <p>{e(t['foot'][0])}</p>
  <p>{e(t['foot'][1])}</p>
</div></footer>
</body>
</html>
'''


DRAFTS4 = [
    ('icon4_d6_virus_a', 'D6-가 · 방패 모니터 + 악성코드', '굵은 D6 위에 큰 악성코드가 올라앉았다. 방패와 2048이 다 보인다.'),
    ('icon4_d6_virus_b', 'D6-나 · 더 크게', '악성코드를 더 키워 화면 위까지 덮친다. 작게 줄여도 붉은 얼굴이 남는다.'),
    ('icon4_d2_virus_a', 'D2-가 · 웃는 모니터 + 악성코드', '웃는 모니터의 오른쪽 위 모서리에 큰 악성코드가 매달렸다.'),
    ('icon4_d2_virus_b', 'D2-나 · 더 크게', '악성코드가 화면 위쪽을 덮치는데도 모니터는 웃고 있다.'),
]

DRAFTS3 = [
    ('icon3_d1_shield_only', 'D1 · 방패만', '숫자 없이 화면 가득 방패 하나. 가장 단순하다. 보안 앱처럼 보일 수 있다.'),
    ('icon3_d2_smile', 'D2 · 웃는 모니터', '화면에 초록 도트로 웃는 얼굴. 모니터가 마스코트가 된다. 키 아트 구석의 그 모니터다.'),
    ('icon3_d3_inside', 'D3 · 화면 속 방어막', '화면 안에 갇힌 악성코드와 방어막, 받치는 타일 2·4.'),
    ('icon3_d4_tiles_guard', 'D4 · 타일 벽', '타일 2·4·8·16의 벽과 방패, 바깥에서 튕기는 악성코드 둘. D안과 가장 가깝다.'),
    ('icon3_d5_hank_phosphor', 'D5 · 인광 초상', '초록 인광 한 색으로 그린 도트 초상. 1980년대 터미널 느낌. 콧수염이 붙어 행크와 다르게 나왔다.'),
    ('icon3_d6_bold', 'D6 · 굵은 D안', 'D안을 더 굵고 통통하게. 방패 안의 2048, 모니터 위에 올라앉은 악성코드.'),
]

DRAFTS2 = [
    ('icon2_g_hank_guard', 'G · 행크와 방어막', '머그잔을 든 행크, 뒤에서 다가오는 악성코드가 방어막에 막힌다. 인물과 “지킨다”가 한눈에 보인다.'),
    ('icon2_h_glasses', 'H · 안경', '얼굴 초근접. 안경에 터미널과 악성코드가 비친다. 작게 줄여도 얼굴이 가장 크게 남는다.'),
    ('icon2_i_duo', 'I · 행크와 세이디', '두 사람이 등을 맞대고 선다. 팀 이야기라는 점이 드러난다. 작은 크기에서는 조금 복잡하다.'),
    ('icon2_j_server_door', 'J · 서버실 문 앞', '서버실로 몰려오는 악성코드를 마주 선 세 사람의 뒷모습. 분위기는 좋지만 얼굴이 없다.'),
    ('icon2_k_badge', 'K · 사원증', '행크의 사원증을 악성코드가 물고 늘어진다. 회사 코미디 느낌이 가장 강하다.'),
    ('icon2_l_pixel_hank', 'L · 도트 행크', '방패를 든 도트 그림 행크. 고전 SRPG의 초상 느낌.'),
]

DRAFTS = [
    ('icon_a_tile_shield', 'A · 타일 방패', '방패 모양의 2048 타일에 악성코드가 부딪혀 튕겨 나간다. 가장 단순해서 작게 줄여도 잘 읽힌다.'),
    ('icon_b_hank', 'B · 행크', '머그잔을 든 행크와 타일 2·4·8. 이야기 게임이라는 점이 가장 잘 드러난다. 작은 크기에서는 얼굴이 뭉개질 수 있다.'),
    ('icon_c_dome_a', 'C-1 · 방어막 돔 (인광)', '돔 안에 타일 2·4·8·16, 밖에 악성코드 둘. 키 아트와 가장 닮았다.'),
    ('icon_c_dome_b', 'C-2 · 방어막 돔 (밝은 타일)', '같은 구도에 타일을 밝고 통통하게. 스토어 목록에서 눈에 더 잘 띈다.'),
    ('icon_d_crt', 'D · CRT 모니터', '옛날 모니터 화면에 뜬 2048 타일과 방패. 1986년에서 시작하는 이야기와 맞는다.'),
    ('icon_e_pixel', 'E · 도트 그림', '도트 악성코드가 2048 타일에 튕긴다. 게임 속 적의 모습 그대로다.'),
    ('icon_f_floppy', 'F · 디스켓', '디스켓 라벨 자리에 2048 타일, 모서리를 갉는 악성코드. “백업은?”과 이어진다.'),
]


def icons():
    t = dict(KO, base='../', title='앱 아이콘 초안 — 2048 디펜스 팀', desc='앱 아이콘 초안 검토용 페이지.')
    def card(key, name, note):
        return (f'<article class="draft"><img class="big" src="img/{key}_512.webp" alt="{html.escape(name)}" width="512" height="512">'
                  f'<div class="sizes"><img src="img/{key}_192.png" alt="" width="96" height="96">'
                  f'<img src="img/{key}_192.png" alt="" width="64" height="64">'
                  f'<img class="round" src="img/{key}_192.png" alt="" width="64" height="64">'
                  f'<img src="img/{key}_192.png" alt="" width="40" height="40"></div>'
                  f'<h3>{html.escape(name)}</h3><p>{html.escape(note)}</p></article>')

    cards4 = ''.join(card(*d) for d in DRAFTS4)
    cards3 = ''.join(card(*d) for d in DRAFTS3)
    cards2 = ''.join(card(*d) for d in DRAFTS2)
    cards = ''.join(card(*d) for d in DRAFTS)
    return head(t, 'icons/', '<meta name="robots" content="noindex, nofollow">\n') + f'''<body>
<header class="top"><div class="wrap">
  <a class="brand" href="../">2048 <b>DEFENSE TEAM</b></a>
</div></header>
<main class="review"><div class="wrap">
  <p class="kicker">검토용</p>
  <h1>앱 아이콘 초안</h1>
  <p class="lede">큰 그림 아래의 작은 그림들은 홈 화면에서 보이는 크기(96·64·40픽셀)와 둥글게 잘렸을 때의 모습입니다. 마음에 드는 것을 고르거나, 섞고 싶은 부분을 알려 주세요.</p>
  <h2 style="margin-top:48px">4차 · 악성코드를 크게</h2>
  <p class="lede">D6과 D2에 악성코드를 크게 올렸습니다. 새로 그린 것이 아니라 E안의 도트 악성코드를 오려 붙인 시안이고, 그림이 아이콘을 꽉 채우도록 여백도 줄였습니다.</p>
  <div class="drafts">{cards4}</div>
  <h2 style="margin-top:64px">3차 · D안(CRT 모니터)의 변주</h2>
  <p class="lede">D안의 옛날 모니터를 그대로 두고 화면 속 내용과 주변만 바꿨습니다.</p>
  <div class="drafts">{cards3}</div>
  <h2 style="margin-top:64px">2차 · 사람과 서버실</h2>
  <p class="lede">1차가 숫자 퍼즐 게임으로만 보여서, 인물과 서버실을 앞에 세워 다시 그렸습니다. 숫자는 뺐습니다.</p>
  <div class="drafts">{cards2}</div>
  <h2 style="margin-top:64px">1차 · 숫자 타일</h2>
  <div class="drafts">{cards}</div>
</div></main>
</body>
</html>
'''


FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
<rect width="64" height="64" rx="14" fill="#040806"/>
<rect x="7" y="7" width="50" height="50" rx="10" fill="#12331f" stroke="#8ff5a8" stroke-width="3"/>
<text x="32" y="40" text-anchor="middle" font-family="Arial, sans-serif" font-weight="700" font-size="19" fill="#8ff5a8">2048</text>
</svg>
'''

NOT_FOUND = '''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>404 — 2048 디펜스 팀</title><meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/css/site.css"></head>
<body><main class="review"><div class="wrap">
<p class="kicker">404</p><h1>FILE NOT FOUND</h1>
<p class="lede">찾는 페이지가 없습니다. 백업은 해 두셨나요?<br>This page does not exist. Did you keep a backup?</p>
<div class="cta"><a class="btn" href="/">HOME</a></div>
</div></main></body></html>
'''


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with io.open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)
    print('wrote', rel, len(text))


write('index.html', home(KO))
write('en/index.html', home(EN))
write('icons/index.html', icons())
write('favicon.svg', FAVICON)
write('404.html', NOT_FOUND)
write('CNAME', 'team2048.hopalt.com\n')
write('.nojekyll', '')
write('robots.txt', 'User-agent: *\nAllow: /\n')

if len(sys.argv) > 1:
    # The reading copy of the script: one self-contained page, kept out of search.
    src = io.open(sys.argv[1], encoding='utf-8').read()
    mark = '<head>'
    assert mark in src, 'reading page has no <head>'
    src = src.replace(mark, mark + '\n<meta name="robots" content="noindex, nofollow">', 1)
    # Review marks: tap a line, write a note, copy the list (assets/js/review.js).
    end = '</head>'
    assert end in src and '<nav>' in src, 'reading page has no </head> or <nav>'
    src = src.replace(end, '<link rel="stylesheet" href="../assets/css/review.css?v=1">\n'
                           '<script defer src="../assets/js/review.js?v=1"></script>\n' + end, 1)
    src = src.replace('<nav>', '<nav><a href="../">홈</a>', 1)
    write('script/index.html', src)

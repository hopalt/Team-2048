# team2048.hopalt.com

「2048 디펜스 팀」 홈페이지. 정적 파일만 있고, GitHub Pages가 `main` 브랜치의 루트를 그대로 내보낸다.

| 경로 | 내용 |
|---|---|
| `/` | 홈페이지(한국어) |
| `/en/` | 홈페이지(영어) |
| `/script/` | 대본 읽기용 페이지(검토용, 검색 제외, 홈페이지에서 링크하지 않음) |
| `/icons/` | 앱 아이콘 초안(검토용, 검색 제외, 홈페이지에서 링크하지 않음) |

## 고치는 법

글은 `tools/build.py` 안에 한국어(`KO`)와 영어(`EN`)로 나란히 들어 있다. 고친 뒤 다시 만든다.

```
python tools/build.py
python tools/build.py <게임 저장소>/docs/reading/web/index.html   # 대본 페이지까지 새로 받기
```

모양은 `assets/css/site.css`, 그림은 `assets/img/`에 있다.

## 배포

- GitHub: Settings → Pages → Source "Deploy from a branch", Branch `main` / `/ (root)`.
- 도메인: `CNAME` 파일이 `team2048.hopalt.com`을 가리킨다. DNS에는 `team2048` CNAME → `hopalt.github.io`.

# 수맥(數脈) 설계 도우미

2022 개정 수학과 교육과정 성취기준을 바탕으로 수업 초안(카드 6장)과 학생 활동지를 만드는 웹 도구입니다.
AI는 **Google Gemini** 또는 **OpenAI GPT** 중 하나를 골라 쓰며, API 키는 각 사용자의 브라우저(localStorage)에만 저장됩니다.

## 구조
- `public/index.html` — 사이트 전체(HTML 한 파일, 빌드 필요 없음)
- `vercel.json` — Vercel 배포 설정(정적 사이트, 출력 폴더 `public`)
- `tools/convert-from-original.py` — 원본(Gemini 전용) 페이지를 Gemini·GPT 겸용으로 바꾼 변환 스크립트(기록용)

## 배포
Vercel에서 이 저장소를 Import 하면 설정 없이 배포됩니다(Framework: Other, Build Command 없음).

## 키 발급
- Gemini: Google AI Studio → Get API key
- GPT: platform.openai.com → API keys (결제 등록 필요)

배포 주소: https://sumaek-design-helper.vercel.app (`main`에 푸시하면 Vercel이 자동 배포)

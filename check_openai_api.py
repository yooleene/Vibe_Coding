"""OpenAI API 모델 목록을 조회해 연결과 인증을 확인합니다."""
import json, os, sys
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

api_key = os.environ.get("OPENAI_API_KEY", "").strip()
if not api_key:
    print("OPENAI_API_KEY 환경 변수를 설정해 주세요.", file=sys.stderr)
    sys.exit(1)

req = Request("https://api.openai.com/v1/models",
              headers={"Authorization": f"Bearer {api_key}"})
with urlopen(req, timeout=10) as res:
    data = json.load(res)
print(f"OpenAI API 연결 성공 (조회된 모델 {len(data['data'])}개)")

import os
from dotenv import load_dotenv

# .env 파일이 있으면 로드, 없으면 무시
load_dotenv()

# 환경변수 우선, 없으면 생성된 키 사용
APP_NAME = "python-with-cursor-gw"
#생성된 키
SECRET_KEY = os.getenv("SECRET_KEY") or "r616bNF_fguWSNT2a_PgDIfPZvf-rdeGAXE8WBdIfSM"
ALGORITHM = os.getenv("ALGORITHM") or "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES") or "30")
DATABASE_URL = os.getenv("DATABASE_URL") or "sqlite:///./app.db"
PORT =  os.getenv("PORT") or "8090"

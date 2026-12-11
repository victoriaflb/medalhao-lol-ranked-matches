from pathlib import Path
import os
import boto3
from dotenv import load_dotenv

RAIZ = Path(__file__).resolve().parent.parent
load_dotenv(RAIZ / "docker" / ".env")

ORIGEM = RAIZ / "data" / "raw"
BUCKET = "landing"
PREFIXO = "lol_ranked_matches"

s3 = boto3.client(
    "s3",
    endpoint_url="http://localhost:9000",
    aws_access_key_id=os.environ["MINIO_USER"],
    aws_secret_access_key=os.environ["MINIO_PASSWORD"],
    region_name="us-east-1",
)

arquivos = sorted(ORIGEM.glob("*.csv"))
if not arquivos:
    raise SystemExit(f"Nenhum CSV em {ORIGEM}. Copie os arquivos para data/raw.")

for arq in arquivos:
    chave = f"{PREFIXO}/{arq.name}"
    s3.upload_file(str(arq), BUCKET, chave)  # mesma chave = sobrescreve, sem duplicar
    tamanho_remoto = s3.head_object(Bucket=BUCKET, Key=chave)["ContentLength"]
    ok = tamanho_remoto == arq.stat().st_size
    print("OK   " if ok else "ERRO ", f"s3://{BUCKET}/{chave}", f"{tamanho_remoto / 1024 / 1024:.1f} MB")
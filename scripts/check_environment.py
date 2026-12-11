import os, shutil, sys
import boto3
from dotenv import load_dotenv
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent  # pasta do projeto
load_dotenv(RAIZ / "docker" / ".env")

ok = True


def linha(nome, cond, dica=""):
    global ok
    ok = ok and bool(cond)
    print("OK " if cond else "FALTA", nome, "" if cond else f"-> {dica}")


linha("Java", shutil.which("java") or os.environ.get("JAVA_HOME"),
      "instale o JDK 17 e confira o JAVA_HOME")

try:
    import pyspark
    linha(f"PySpark {pyspark.__version__}", True)
except ImportError:
    linha("PySpark", False, "pip install -r requirements.txt")

try:
    s3 = boto3.client(
        "s3",
        endpoint_url="http://localhost:9000",
        aws_access_key_id=os.environ["MINIO_USER"],
        aws_secret_access_key=os.environ["MINIO_PASSWORD"],
        region_name="us-east-1",
    )
    nomes = [b["Name"] for b in s3.list_buckets()["Buckets"]]
    linha("MinIO (buckets landing e warehouse)",
          {"landing", "warehouse"} <= set(nomes),
          "rode: python scripts/create_buckets.py")
except Exception as e:
    linha("MinIO", False, f"suba o MinIO com docker compose ({type(e).__name__})")

try:
    import tempfile
    from pyspark.sql import SparkSession

    os.environ["PYSPARK_PYTHON"] = sys.executable
    os.environ["PYSPARK_DRIVER_PYTHON"] = sys
import os, sys
from pathlib import Path
from dotenv import load_dotenv
from pyspark.sql import SparkSession


def achar_raiz():
    """Sobe as pastas até achar docker/.env (funciona em script e em notebook)."""
    atual = Path.cwd().resolve()
    for pasta in [atual, *atual.parents]:
        if (pasta / "docker" / ".env").exists():
            return pasta
    raise FileNotFoundError("Não achei docker/.env: abra a PASTA DO PROJETO no VS Code.")


RAIZ = achar_raiz()
load_dotenv(RAIZ / "docker" / ".env")

# Precisam existir ANTES de o Spark iniciar a JVM
if os.name == "nt":  # Windows (ver Passo 8.2)
    os.environ.setdefault("HADOOP_HOME", r"C:\hadoop")
    os.environ["PATH"] = r"C:\hadoop\bin;" + os.environ["PATH"]
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable


def criar_spark(app="pipeline", endpoint="http://localhost:9000"):
    return (SparkSession.builder.master("local[*]").appName(app)
            .config("spark.driver.memory", "2g")  # 4g se a máquina tiver 16 GB ou mais
            .config("spark.sql.shuffle.partitions", "8")
            .config("spark.driver.bindAddress", "127.0.0.1")
            .config("spark.driver.host", "127.0.0.1")
            .config("spark.ui.enabled", "false")
            .config("spark.jars.packages", "org.apache.hadoop:hadoop-aws:3.3.4")
            .config("spark.hadoop.fs.s3a.endpoint", endpoint)
            .config("spark.hadoop.fs.s3a.access.key", os.environ["MINIO_USER"])
            .config("spark.hadoop.fs.s3a.secret.key", os.environ["MINIO_PASSWORD"])
            .config("spark.hadoop.fs.s3a.path.style.access", "true")
            .config("spark.hadoop.fs.s3a.connection.ssl.enabled", "false")
            .config("spark.hadoop.fs.s3a.impl", "org.apache.hadoop.fs.s3a.S3AFileSystem")
            .getOrCreate())


if __name__ == "__main__":
    spark = criar_spark("teste-minio")
    df = spark.range(1, 4).selectExpr("id", "concat('v', id) as v")
    destino = "s3a://warehouse/teste/parquet_ola"
    df.write.mode("overwrite").parquet(destino)
    n = spark.read.parquet(destino).count()
    print("OK Spark gravou e leu no MinIO:" if n == 3 else "FALTA", n, "linhas")
    spark.stop()
    sys.exit(0 if n == 3 else 1)
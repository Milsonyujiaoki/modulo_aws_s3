import boto3
from pathlib import Path
import logging

def upload_arquivo_s3(
    arquivo: Path,
    bucket: str,
    chave_destino: str,
    aws_access_key_id: str = None,
    aws_secret_access_key: str = None,
    aws_region: str = "us-east-1"
) -> bool:
    """
    Faz upload de um arquivo para o S3 de forma estruturada.
    Args:
        arquivo: Path do arquivo local
        bucket: Nome do bucket S3
        chave_destino: Caminho/Chave no S3
        aws_access_key_id: Credencial AWS (opcional)
        aws_secret_access_key: Credencial AWS (opcional)
        aws_region: Região AWS (default: us-east-1)
    Returns:
        True se upload bem-sucedido, False caso contrário
    """
    logger = logging.getLogger(__name__)
    try:
        s3 = boto3.client(
            "s3",
            aws_access_key_id=aws_access_key_id,
            aws_secret_access_key=aws_secret_access_key,
            region_name=aws_region
        )
        s3.upload_file(str(arquivo), bucket, chave_destino)
        logger.info(f"Upload S3 concluído: {arquivo} -> s3://{bucket}/{chave_destino}")
        return True
    except Exception as e:
        logger.error(f"Erro no upload S3: {e}")
        return False
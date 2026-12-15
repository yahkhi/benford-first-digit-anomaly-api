from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy.engine import URL


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    postgres_user: str = "benford"
    postgres_password: str = "benford"
    postgres_db: str = "benford"
    postgres_host: str = "localhost"
    postgres_port: int = 5432

    rabbitmq_user: str = "benford"
    rabbitmq_password: str = "benford"
    rabbitmq_host: str = "localhost"
    rabbitmq_port: int = 5672

    min_observations: int = 110  # Cerqueti, R., & Lupi, C. (2023). Severe testing of Benford’s law: R. Cerqueti, C. Lupi. Test, 32(2), 677-694
    mad_min_n: int = 1000  # Monte Carlo simulation
    chi2_alpha: float = 0.05  # convention
    mad_nonconformity: float = 0.015  #  Nigrini, M. J. (2012). Benford's Law: Applications for forensic accounting, auditing, and fraud detection. John Wiley & Sons)
    upload_dir: str = "data/uploads"

    embedding_model: str = "BAAI/bge-small-en-v1.5"
    embedding_dim: int = 384  # 384 match the model above
    embedding_cache_dir: str | None = None
    rag_top_k: int = 5

    llm_enabled: bool = True
    llm_model: str = ""
    google_api_key: SecretStr = SecretStr("")
    llm_timeout: float = 10
    llm_max_retries: int = 1

    @property
    def database_url(self) -> str:
        url = URL.create(
            "postgresql+psycopg",
            username=self.postgres_user,
            password=self.postgres_password,
            host=self.postgres_host,
            port=self.postgres_port,
            database=self.postgres_db,
        )
        return url.render_as_string(hide_password=False)

    @property
    def broker_url(self) -> str:
        return (
            f"amqp://{self.rabbitmq_user}:{self.rabbitmq_password}"
            f"@{self.rabbitmq_host}:{self.rabbitmq_port}//"
        )


settings = Settings()

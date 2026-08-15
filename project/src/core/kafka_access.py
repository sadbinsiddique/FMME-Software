import json
from datetime import datetime, timezone
from pathlib import Path

from kafka import KafkaAdminClient, KafkaProducer

from .config import settings


def _validate_kafka_config() -> None:
    required = {
        "KAFKA_BOOTSTRAP_SERVERS": settings.KAFKA_BOOTSTRAP_SERVERS,
        "KAFKA_USERNAME": settings.KAFKA_USERNAME,
        "KAFKA_PASSWORD": settings.KAFKA_PASSWORD,
        "KAFKA_SSL_CA_FILE": settings.KAFKA_SSL_CA_FILE,
    }

    missing = [name for name, value in required.items() if not value]
    if missing:
        missing_list = ", ".join(missing)
        raise ValueError(f"Missing required Kafka settings: {missing_list}")

    ca_file = Path(settings.KAFKA_SSL_CA_FILE)
    if not ca_file.exists():
        raise FileNotFoundError(
            f"Kafka CA certificate not found at '{settings.KAFKA_SSL_CA_FILE}'."
        )


def main() -> None:
    _validate_kafka_config()

    admin_client = KafkaAdminClient(
        bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
        client_id=settings.KAFKA_CLIENT_ID,
        security_protocol=settings.KAFKA_SECURITY_PROTOCOL,
        sasl_mechanism=settings.KAFKA_SASL_MECHANISM,
        sasl_plain_username=settings.KAFKA_USERNAME,
        sasl_plain_password=settings.KAFKA_PASSWORD,
        ssl_cafile=settings.KAFKA_SSL_CA_FILE,
    )

    try:
        metadata = admin_client.describe_cluster()
        print("Kafka cluster connected")
        print(f"cluster_id={metadata.get('cluster_id')}")
        print(f"controller={metadata.get('controller')}")

        producer = KafkaProducer(
            bootstrap_servers=settings.KAFKA_BOOTSTRAP_SERVERS,
            client_id=settings.KAFKA_CLIENT_ID,
            security_protocol=settings.KAFKA_SECURITY_PROTOCOL,
            sasl_mechanism=settings.KAFKA_SASL_MECHANISM,
            sasl_plain_username=settings.KAFKA_USERNAME,
            sasl_plain_password=settings.KAFKA_PASSWORD,
            ssl_cafile=settings.KAFKA_SSL_CA_FILE,
            value_serializer=lambda value: json.dumps(value).encode("utf-8"),
        )

        try:
            payload = {
                "event": "healthcheck",
                "source": "fmme-software",
                "timestamp": datetime.now(timezone.utc).isoformat(),
            }
            future = producer.send(settings.KAFKA_TOPIC, payload)
            record_metadata = future.get(timeout=10)
            producer.flush()
            print(
                "Produced test event "
                f"topic={record_metadata.topic} partition={record_metadata.partition} "
                f"offset={record_metadata.offset}"
            )
        finally:
            producer.close()
    finally:
        admin_client.close()


if __name__ == "__main__":
    main()

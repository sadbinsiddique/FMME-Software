import psycopg2

from project.src.core.config import settings


def main() -> None:
    database_url = settings.DATABASE_URL

    if not database_url.startswith(("postgres://", "postgresql://")):
        raise ValueError("DATABASE_URL must be a Postgres connection string.")

    with psycopg2.connect(database_url) as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT VERSION()")
            version = cur.fetchone()[0]
            print(version)


if __name__ == "__main__":
    main()

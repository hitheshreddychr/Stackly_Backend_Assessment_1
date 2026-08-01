# File: env.py - Configures the Alembic migration environment. Responsible for loading the database configuration, SQLAlchemy metadata, and executing migrations in both offline and online modes.


# Import Required Libraries
from logging.config import fileConfig

from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

from core.database import Base
from models.user import User
from core.database import DATABASE_URL


# Alembic Configuration - Loads the Alembic configuration from the alembic.ini file. This configuration includes database connection settings and other migration-related options.
config = context.config


# Set Database URL - Configures Alembic to use the application's database URL for migrations. This ensures that Alembic uses the same database connection settings as the FastAPI application.
config.set_main_option("sqlalchemy.url", DATABASE_URL)


# Configure Logging - Sets up logging based on the configuration defined in the alembic.ini file. This allows Alembic to log migration operations and any errors that occur during the migration process.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)


# SQLAlchemy Metadata - Provides Alembic with the metadata of the SQLAlchemy models. This metadata is used by Alembic to detect model changes and generate database migrations.
target_metadata = Base.metadata


# Offline Migration - Executes migrations without creating a live database connection. This mode generates SQL scripts that can be run later against the database.
def run_migrations_offline() -> None:
    """Run migrations in offline mode."""

    url = config.get_main_option("sqlalchemy.url")

    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={
            "paramstyle": "named"
        },
    )

    with context.begin_transaction():
        context.run_migrations()


# Online Migration - Executes migrations using a live database connection. This mode applies the migrations directly to the database.
def run_migrations_online() -> None:
    """Run migrations in online mode."""

    connectable = engine_from_config(
        config.get_section(
            config.config_ini_section,
            {}
        ),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata
        )

        with context.begin_transaction():
            context.run_migrations()


# Execute Migration Mode - Runs either offline or online migrations based on the current Alembic execution mode.
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from infrastructure.settings import settings

engine = create_async_engine(settings.db_url, echo=False)

SessionFactory = async_sessionmaker(
    bind=engine,
    expire_on_commit=False,
)

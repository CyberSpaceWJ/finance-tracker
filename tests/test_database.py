
from unittest.mock import MagicMock, patch

from app.database import get_db


def test_get_db_closes_session():
    mock_db = MagicMock()

    with patch("app.database.SessionLocal", return_value=mock_db):
        db_generator = get_db()

        # Verify that the dependency provides a database session
        db = next(db_generator)

        assert db is mock_db

        # Finish the generator to execute its finally block
        try:
            next(db_generator)
        except StopIteration:
            pass

        # Verify that the database session is closed
        mock_db.close.assert_called_once()

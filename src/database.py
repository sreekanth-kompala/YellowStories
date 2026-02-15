"""
YellowStories Database Module

Handles content history tracking and storage using SQLite.
"""

import sqlite3
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict
from dataclasses import dataclass
from loguru import logger


@dataclass
class ContentHistory:
    """Content history record"""
    id: int
    title: str
    genre: str
    ai_provider: str
    ai_model: str
    story_json: str
    story_file: str
    video_file: Optional[str] = None
    thumbnail_file: Optional[str] = None
    youtube_url: Optional[str] = None
    youtube_id: Optional[str] = None
    created_at: str = None
    updated_at: str = None


class Database:
    """Database handler for YellowStories"""

    def __init__(self, db_path: str = "data/yellowstories.db"):
        """
        Initialize database

        Args:
            db_path: Path to SQLite database file
        """
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)

        # Create tables
        self._create_tables()

    def _create_tables(self):
        """Create database tables if they don't exist"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            # Content history table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS content_history (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    genre TEXT NOT NULL,
                    ai_provider TEXT NOT NULL,
                    ai_model TEXT NOT NULL,
                    story_json TEXT NOT NULL,
                    story_file TEXT NOT NULL,
                    video_file TEXT,
                    thumbnail_file TEXT,
                    youtube_url TEXT,
                    youtube_id TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            # Analytics table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS analytics (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content_id INTEGER,
                    event_type TEXT NOT NULL,
                    event_data TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (content_id) REFERENCES content_history(id)
                )
            """)

            conn.commit()
            logger.info(f"Database initialized at {self.db_path}")

    def save_content(
        self,
        title: str,
        genre: str,
        ai_provider: str,
        ai_model: str,
        story_json: str,
        story_file: str,
    ) -> int:
        """
        Save new content to database

        Args:
            title: Story title
            genre: Story genre
            ai_provider: AI provider used
            ai_model: AI model used
            story_json: Story JSON data
            story_file: Path to story file

        Returns:
            Content ID
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO content_history
                (title, genre, ai_provider, ai_model, story_json, story_file)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (title, genre, ai_provider, ai_model, story_json, story_file))

            content_id = cursor.lastrowid
            conn.commit()

            logger.info(f"Saved content to database: {title} (ID: {content_id})")
            return content_id

    def update_content(
        self,
        content_id: int,
        video_file: Optional[str] = None,
        thumbnail_file: Optional[str] = None,
        youtube_url: Optional[str] = None,
        youtube_id: Optional[str] = None,
    ):
        """
        Update existing content record

        Args:
            content_id: Content ID
            video_file: Path to video file (optional)
            thumbnail_file: Path to thumbnail file (optional)
            youtube_url: YouTube video URL (optional)
            youtube_id: YouTube video ID (optional)
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            updates = []
            params = []

            if video_file:
                updates.append("video_file = ?")
                params.append(video_file)

            if thumbnail_file:
                updates.append("thumbnail_file = ?")
                params.append(thumbnail_file)

            if youtube_url:
                updates.append("youtube_url = ?")
                params.append(youtube_url)

            if youtube_id:
                updates.append("youtube_id = ?")
                params.append(youtube_id)

            updates.append("updated_at = CURRENT_TIMESTAMP")

            if updates:
                params.append(content_id)
                query = f"UPDATE content_history SET {', '.join(updates)} WHERE id = ?"
                cursor.execute(query, params)
                conn.commit()

                logger.info(f"Updated content ID: {content_id}")

    def get_content(self, content_id: int) -> Optional[ContentHistory]:
        """
        Get content by ID

        Args:
            content_id: Content ID

        Returns:
            ContentHistory object or None
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM content_history WHERE id = ?", (content_id,))
            row = cursor.fetchone()

            if row:
                return self._row_to_content(row)
            return None

    def get_all_content(
        self,
        limit: Optional[int] = None,
        genre: Optional[str] = None,
        provider: Optional[str] = None,
    ) -> List[ContentHistory]:
        """
        Get all content with optional filters

        Args:
            limit: Maximum number of records
            genre: Filter by genre
            provider: Filter by AI provider

        Returns:
            List of ContentHistory objects
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            query = "SELECT * FROM content_history WHERE 1=1"
            params = []

            if genre:
                query += " AND genre = ?"
                params.append(genre)

            if provider:
                query += " AND ai_provider = ?"
                params.append(provider)

            query += " ORDER BY created_at DESC"

            if limit:
                query += " LIMIT ?"
                params.append(limit)

            cursor.execute(query, params)
            rows = cursor.fetchall()

            return [self._row_to_content(row) for row in rows]

    def get_recent_content(self, limit: int = 10) -> List[ContentHistory]:
        """
        Get recent content

        Args:
            limit: Number of records to return

        Returns:
            List of ContentHistory objects
        """
        return self.get_all_content(limit=limit)

    def get_content_count(self) -> int:
        """Get total content count"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM content_history")
            return cursor.fetchone()[0]

    def get_uploaded_count(self) -> int:
        """Get count of uploaded videos"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM content_history WHERE youtube_url IS NOT NULL")
            return cursor.fetchone()[0]

    def delete_content(self, content_id: int):
        """Delete content by ID"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM content_history WHERE id = ?", (content_id,))
            conn.commit()
            logger.info(f"Deleted content ID: {content_id}")

    def log_analytics(self, content_id: int, event_type: str, event_data: Dict = None):
        """
        Log analytics event

        Args:
            content_id: Content ID
            event_type: Event type (e.g., 'generated', 'uploaded', 'viewed')
            event_data: Additional event data (optional)
        """
        import json

        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO analytics (content_id, event_type, event_data)
                VALUES (?, ?, ?)
            """, (content_id, event_type, json.dumps(event_data) if event_data else None))

            conn.commit()

    def _row_to_content(self, row: tuple) -> ContentHistory:
        """Convert database row to ContentHistory object"""
        return ContentHistory(
            id=row[0],
            title=row[1],
            genre=row[2],
            ai_provider=row[3],
            ai_model=row[4],
            story_json=row[5],
            story_file=row[6],
            video_file=row[7],
            thumbnail_file=row[8],
            youtube_url=row[9],
            youtube_id=row[10],
            created_at=row[11],
            updated_at=row[12],
        )

    def get_stats(self) -> Dict:
        """Get database statistics"""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()

            stats = {}

            # Total content
            cursor.execute("SELECT COUNT(*) FROM content_history")
            stats["total_content"] = cursor.fetchone()[0]

            # Uploaded count
            cursor.execute("SELECT COUNT(*) FROM content_history WHERE youtube_url IS NOT NULL")
            stats["uploaded_count"] = cursor.fetchone()[0]

            # By genre
            cursor.execute("SELECT genre, COUNT(*) FROM content_history GROUP BY genre")
            stats["by_genre"] = dict(cursor.fetchall())

            # By provider
            cursor.execute("SELECT ai_provider, COUNT(*) FROM content_history GROUP BY ai_provider")
            stats["by_provider"] = dict(cursor.fetchall())

            return stats


# Example usage
if __name__ == "__main__":
    db = Database()
    print("Database initialized successfully")
    print(f"Stats: {db.get_stats()}")

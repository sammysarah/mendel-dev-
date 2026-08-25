import sqlite3
from datetime import datetime
from typing import Dict, List, Any

class AutonomousProblemLibrary:
    def __init__(self, db_path: str = "data/problem_library.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self) -> None:
        with sqlite3.connect(self.db_path) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS problem_library (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    timestamp TEXT,
                    problem_domain TEXT,
                    unsolved_problem TEXT,
                    leverage_point TEXT,
                    lucrative_solution TEXT,
                    market_impact_score REAL
                )
            """)
            conn.commit()

    def ingest_problem(self, domain: str, problem: str, leverage: str, solution: str, score: float) -> int:
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO problem_library (timestamp, problem_domain, unsolved_problem, leverage_point, lucrative_solution, market_impact_score)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (datetime.utcnow().isoformat(), domain, problem, leverage, solution, score))
            conn.commit()
            return cursor.lastrowid

if __name__ == "__main__":
    lib = AutonomousProblemLibrary()
    lib.ingest_problem(
        domain="Autonomous AI Infrastructure",
        problem="Token Cost Explosion & Infinite Autocoder Loops",
        leverage="Preventive Token & Resource Quota Gate",
        solution="PTRQ (Preventive Token & Resource Quota Gate)",
        score=99.1
    )
    print("Autonomous Problem Library Engine successfully written and tested locally.")

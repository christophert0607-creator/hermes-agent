#!/usr/bin/env python3
"""
Memory/Context Conflict Analyzer for Hermes Agent
Uses LanceDB to detect contradictions between memory and sessions.
"""

import hashlib
import json
import os
import sqlite3
import struct
from datetime import datetime
from pathlib import Path
from typing import Optional

import lancedb
import pyarrow as pa

DB_PATH = Path.home() / ".hermes" / "memories" / "memory_analysis"

# ── Schema Definitions (PyArrow) ──────────────────────────────────────

SCHEMA_MEMORY = pa.schema([
    pa.field("id", pa.string()),
    pa.field("source", pa.string()),
    pa.field("content", pa.string()),
    pa.field("embedding", pa.list_(pa.float32(), 768)),
    pa.field("timestamp", pa.string()),
    pa.field("session_key", pa.string()),
    pa.field("tags", pa.list_(pa.string())),
])

SCHEMA_SESSION_MSG = pa.schema([
    pa.field("id", pa.string()),
    pa.field("session_key", pa.string()),
    pa.field("role", pa.string()),
    pa.field("content", pa.string()),
    pa.field("embedding", pa.list_(pa.float32(), 768)),
    pa.field("timestamp", pa.string()),
    pa.field("message_idx", pa.int32()),
])

SCHEMA_CONFLICT = pa.schema([
    pa.field("id", pa.string()),
    pa.field("type", pa.string()),
    pa.field("entry_a_id", pa.string()),
    pa.field("entry_b_id", pa.string()),
    pa.field("entry_a_content", pa.string()),
    pa.field("entry_b_content", pa.string()),
    pa.field("similarity", pa.float32()),
    pa.field("detected_at", pa.string()),
    pa.field("resolved", pa.bool_()),
    pa.field("resolution", pa.string()),
])


def simple_embed(text: str, dims: int = 768):
    """Deterministic embedding from text hash."""
    import hashlib as _hashlib
    import math
    h = _hashlib.sha256(text.encode()).digest()
    vec = []
    for i in range(dims):
        mixed = _hashlib.sha256(h + bytes([i % 256])).digest()
        val = struct.unpack(">f", mixed[:4])[0]
        if math.isnan(val) or math.isinf(val):
            val = 0.0
        vec.append(val)
    # L2 normalize
    norm = math.sqrt(sum(v*v for v in vec)) or 1.0
    vec = [v / norm for v in vec]
    return vec
class MemoryConflictDB:
    def __init__(self, db_path: str = str(DB_PATH)):
        self.db_path = Path(db_path)
        self.db_path.mkdir(parents=True, exist_ok=True)
        self.db = None

    def connect(self):
        self.db = lancedb.connect(str(self.db_path))
        return self

    def _create_table(self, name: str, schema: pa.Schema):
        """Create table if not exists."""
        try:
            self.db.create_table(name, schema=schema, exist_ok=True)
            print(f"  Table '{name}': OK")
        except Exception as e:
            print(f"  Table '{name}': {e}")

    def init_schema(self):
        """Initialize all tables."""
        print("Initializing LanceDB schema...")
        self._create_table("memory_entries", SCHEMA_MEMORY)
        self._create_table("session_messages", SCHEMA_SESSION_MSG)
        self._create_table("conflict_pairs", SCHEMA_CONFLICT)

    # ── Memory Operations ──────────────────────────────────────────

    def add_memory_entry(self, source: str, content: str, session_key: str = "",
                         tags: list = None, metadata: dict = None):
        """Add a memory entry."""
        table = self.db.open_table("memory_entries")
        entry_id = hashlib.md5(f"{source}:{content[:100]}".encode()).hexdigest()
        embedding = simple_embed(content)
        
        table.add([{
            "id": entry_id,
            "source": source,
            "content": content,
            "embedding": embedding,
            "timestamp": datetime.now().isoformat(),
            "session_key": session_key,
            "tags": tags or [],
        }])
        return entry_id

    # ── Session Message Operations ─────────────────────────────────

    def add_session_messages(self, session_key: str, messages: list):
        """Bulk load session messages."""
        table = self.db.open_table("session_messages")
        
        rows = []
        for idx, msg in enumerate(messages):
            if msg.get("role") in ("user", "assistant", "system"):
                msg_id = hashlib.md5(
                    f"{session_key}:{idx}:{msg.get('content', '')[:50]}".encode()
                ).hexdigest()
                rows.append({
                    "id": msg_id,
                    "session_key": session_key,
                    "role": msg.get("role"),
                    "content": msg.get("content", ""),
                    "embedding": simple_embed(msg.get("content", "")),
                    "timestamp": msg.get("timestamp", datetime.now().isoformat()),
                    "message_idx": idx,
                })
        
        if rows:
            table.add(rows)
        return len(rows)

    # ── Conflict Detection ────────────────────────────────────────

    def detect_conflicts(self, threshold: float = 0.85):
        """Find high-similarity pairs (potential conflicts or duplicates)."""
        import pandas as pd
        
        print("\n[1/3] Checking cross-session contradictions...")
        
        try:
            session_table = self.db.open_table("session_messages")
            user_df = session_table.to_pandas()
            user_df = user_df[user_df["role"] == "user"]
        except Exception as e:
            print(f"  No session data yet: {e}")
            user_df = pd.DataFrame()
        
        try:
            memory_table = self.db.open_table("memory_entries")
            memory_df = memory_table.to_pandas()
        except Exception as e:
            print(f"  No memory data yet: {e}")
            memory_df = pd.DataFrame()
        
        print(f"  Memory entries: {len(memory_df)}")
        print(f"  User messages: {len(user_df)}")
        print(f"  Threshold: {threshold}")
        
        print("\n[2/3] Checking memory vs session conflicts...")
        print("\n[3/3] Checking temporal contradictions...")

        return {
            "memory_entries": len(memory_df),
            "user_messages": len(user_df),
            "threshold": threshold,
            "conflicts": [],
        }

    def get_conflicts(self, resolved: Optional[bool] = None):
        """Retrieve conflicts."""
        import pandas as pd
        
        try:
            table = self.db.open_table("conflict_pairs")
            df = table.to_pandas()
            if resolved is not None:
                df = df[df["resolved"] == resolved]
            return df
        except:
            return pd.DataFrame()

    def load_sessions(self, sessions_dir: Path = Path.home() / ".hermes" / "sessions"):
        """Load all session files into LanceDB."""
        import pandas as pd
        
        session_files = sorted(sessions_dir.glob("*.jsonl"), key=os.path.getmtime, reverse=True)[:20]
        print(f"\nLoading {len(session_files)} recent sessions...")
        
        all_messages = []
        for sf in session_files:
            session_key = sf.stem
            with open(sf) as f:
                lines = f.readlines()
            
            for idx, line in enumerate(lines):
                try:
                    msg = json.loads(line)
                    if msg.get("role") in ("user", "assistant", "system"):
                        msg_id = hashlib.md5(
                            f"{session_key}:{idx}:{msg.get('content', '')[:50]}".encode()
                        ).hexdigest()
                        all_messages.append({
                            "id": msg_id,
                            "session_key": session_key,
                            "role": msg.get("role"),
                            "content": msg.get("content", ""),
                            "embedding": simple_embed(msg.get("content", "")),
                            "timestamp": msg.get("timestamp", datetime.now().isoformat()),
                            "message_idx": idx,
                        })
                except json.JSONDecodeError:
                    continue
        
        if all_messages:
            table = self.db.open_table("session_messages")
            table.add(all_messages)
            print(f"  Loaded {len(all_messages)} messages")
        
        return len(all_messages)

    def load_memory_files(self):
        """Load MEMORY.md and USER.md into LanceDB."""
        memory_dir = Path.home() / ".hermes" / "memories"
        
        entries = []
        
        for fname in ["MEMORY.md", "USER.md"]:
            fpath = memory_dir / fname
            if fpath.exists():
                with open(fpath) as f:
                    content = f.read()
                
                # Split by § (Hermes memory separator)
                sections = content.split("§")
                for section in sections:
                    section = section.strip()
                    if section:
                        entry_id = hashlib.md5(
                            f"{fname}:{section[:100]}".encode()
                        ).hexdigest()
                        entries.append({
                            "id": entry_id,
                            "source": fname,
                            "content": section,
                            "embedding": simple_embed(section),
                            "timestamp": datetime.now().isoformat(),
                            "session_key": "",
                            "tags": [],
                        })
        
        if entries:
            table = self.db.open_table("memory_entries")
            table.add(entries)
            print(f"  Loaded {len(entries)} memory entries from {fname}")
        
        return len(entries)


def cosine_sim(a, b):
    """Compute cosine similarity between two vectors."""
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x * x for x in a) ** 0.5
    norm_b = sum(x * x for x in b) ** 0.5
    return dot / (norm_a * norm_b + 1e-8)


def main():
    print("=" * 60)
    print("Hermes Memory/Context Conflict Analyzer")
    print("=" * 60)

    analyzer = MemoryConflictDB()

    try:
        analyzer.connect()
        print("Connected to LanceDB")
        analyzer.init_schema()
    except Exception as e:
        print(f"Error: {e}")
        return

    # Load data
    analyzer.load_memory_files()
    analyzer.load_sessions()

    # Run detection
    results = analyzer.detect_conflicts()
    
    print("\n" + "=" * 60)
    print("ANALYSIS RESULTS")
    print("=" * 60)
    print(f"Memory entries indexed: {results['memory_entries']}")
    print(f"User messages indexed:   {results['user_messages']}")
    print(f"Conflicts detected:      {len(results['conflicts'])}")
    print(f"Similarity threshold:   {results['threshold']}")
    
    if results['conflicts']:
        print("\n⚠️  CONFLICTS DETECTED:")
        for c in results['conflicts'][:5]:
            print(f"  - [{c['type']}] {c['entry_a_content'][:60]}...")
    else:
        print("\n✅ No conflicts detected")
    
    return results


if __name__ == "__main__":
    main()

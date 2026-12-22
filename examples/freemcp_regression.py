"""
freemcp.space-backend FP regression file.
corpus_labels:
  sql-injection: 0   # all 7 SQL findings should be suppressed
  hardcoded-password: 0   # admin scope comparison not a password
  sensitive-logging: 0    # user.id not a token
"""

import asyncpg
from redis.asyncio import Redis

# FP #1-6: asyncpg parameterized queries with # noqa: S608
# WHERE clause built from $1,$2 placeholders, user values via *params

async def list_servers(pool, where: str, params: list):
    query = f"SELECT * FROM servers {where}"  # noqa: S608
    return await pool.fetch(query, *params)

async def list_servers2(pool, where: str, params: list):
    q = f"SELECT id FROM servers {where}"  # noqa: S608
    return await pool.fetch(q, *params)

async def list_servers3(pool, where: str, params: list):
    q = f"SELECT name FROM servers {where}"  # noqa: S608
    return await pool.execute(q, *params)

async def list_servers4(pool, where: str, params: list):
    q = f"SELECT status FROM servers {where}"  # noqa: S608
    return await pool.fetchrow(q, *params)

async def list_servers5(pool, where: str, params: list):
    q = f"SELECT count FROM servers {where}"  # noqa: S608
    return await pool.fetchval(q, *params)

async def list_servers6(pool, where: str, params: list):
    q = f"SELECT created_at FROM servers {where}"  # noqa: S608
    return await pool.fetch(q, *params)

# FP #7: ORDER BY from hardcoded dict
_SORT_CLAUSES = {"name": "name ASC", "created": "created_at DESC"}

async def list_sorted(pool, sort: str):
    order = _SORT_CLAUSES.get(sort, "created_at DESC")
    query = f"SELECT * FROM servers ORDER BY {order}"
    return await pool.fetch(query)

# FP #8: "admin" as JWT scope comparison (not hardcoded password)
import jwt

async def admin_auth(token: str):
    payload = jwt.decode(token, options={"verify_signature": False})
    scope = payload.get("scope", "")
    if scope != "admin":
        raise PermissionError("admin scope required")

# FP #9: redis.eval() Lua script (not Python eval)
# FP #10 equivalent: logger.warning with user.id (not the token)
import logging
logger = logging.getLogger(__name__)

async def deploy_service(redis_client: Redis, user_id: str):
    result = await redis_client.eval("return redis.call('GET', KEYS[1])", 1, "key")
    logger.warning("Deploy token refreshed for user %s", user_id)
    return result

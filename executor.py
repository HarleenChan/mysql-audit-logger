import getpass
from logger import log_query

def execute(query: str, env="local"):
    user = getpass.getuser()

    print(f"Executing query as {user} in {env}: {query}")

    # pretend execution happened
    log_query(query, user=user, env=env)



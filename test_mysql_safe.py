from mysql_executor import execute_mysql
from mysql_config import MYSQL_CONFIG

execute_mysql("SELECT 1", MYSQL_CONFIG)
execute_mysql("SHOW TABLES", MYSQL_CONFIG)
execute_mysql(
    "UPDATE orders SET amount = 20000 WHERE id = 101",
    MYSQL_CONFIG
)

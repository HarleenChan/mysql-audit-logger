from executor import execute

execute("SELECT * FROM users")
execute("UPDATE users SET active = 1 WHERE id = 5")
execute("DELETE FROM orders WHERE id = 10")


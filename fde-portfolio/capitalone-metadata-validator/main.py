import sqlite3

ROWS = [("customer_id", "int", "data"), ("balance", "decimal", ""),
        ("opened", "datee", "data"), ("customer_id", "int", "data")]

def validate(rows):
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE meta (name TEXT, type TEXT, owner TEXT)")
    db.executemany("INSERT INTO meta VALUES (?,?,?)", rows)
    def names(sql):
        return [r[0] for r in db.execute(sql)]
    result = {
        "duplicate": names("SELECT name FROM meta GROUP BY name HAVING COUNT(*) > 1"),
        "no_owner": names("SELECT name FROM meta WHERE TRIM(COALESCE(owner,'')) = ''"),
        "bad_type": names("SELECT name FROM meta WHERE type NOT IN ('int','decimal','date','text')"),
    }
    db.close()
    return result

if __name__ == "__main__":
    print(validate(ROWS))

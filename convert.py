import re

with open("bincom_test.sql", "r", encoding="utf-8") as f:
    content = f.read()

# Remove backticks
content = content.replace("`", '"')

# Remove ALL MySQL-specific SET statements
content = re.sub(r"SET\s+\w+\s*=.*?;\n", "", content)

# Remove comments
content = re.sub(r"/\*.*?\*/;?\n?", "", content, flags=re.DOTALL)
content = re.sub(r"--.*?\n", "\n", content)

# Replace MySQL AUTO_INCREMENT with PostgreSQL SERIAL
content = re.sub(r"int\(\d+\) NOT NULL AUTO_INCREMENT", "SERIAL NOT NULL", content)
content = re.sub(r"int\(\d+\) AUTO_INCREMENT", "SERIAL", content)
content = re.sub(r"\s*AUTO_INCREMENT=\d+", "", content)
content = re.sub(r"\s*AUTO_INCREMENT", "", content)

# Replace MySQL data types
content = re.sub(r"int\(\d+\)", "INTEGER", content)
content = re.sub(r"tinyint\(\d+\)", "SMALLINT", content)
content = content.replace("datetime", "TIMESTAMP")

# Fix invalid MySQL zero dates
content = content.replace("'0000-00-00 00:00:00'", "NULL")
content = content.replace("'0000-00-00'", "NULL")

# Make date_entered nullable (remove NOT NULL constraint from date columns)
content = re.sub(r'"date_entered" TIMESTAMP NOT NULL', '"date_entered" TIMESTAMP', content)

# Remove ENGINE and CHARSET declarations
content = re.sub(r"ENGINE=\w+[^;]*", "", content)
content = re.sub(r"DEFAULT CHARSET=\w+", "", content)
content = re.sub(r"COLLATE\s+\w+", "", content)

with open("bincom_test_pg.sql", "w", encoding="utf-8") as f:
    f.write(content)

print("Done! File saved as bincom_test_pg.sql")
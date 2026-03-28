# 1

from pathlib import Path

def copy_file(source: str, destination: str) -> bool:
    try:
        src = Path(source)
        dst = Path(destination)
        data = src.read_bytes()
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_bytes(data)
        return dst.exists() and dst.stat().st_size == src.stat().st_size
    except Exception:
        return False
    

#  3

from datetime import datetime, date

def age_calculator(birth_date_str: str) -> int:
    b = datetime.strptime(birth_date_str, '%d/%m/%Y').date()
    t = date.today()
    return t.year - b.year - ((t.month, t.day) < (b.month, b.day))

# 5

from typing import Callable

def password_checker(correct_password: str) -> Callable[[str], bool]:
    def check(password: str) -> bool:
        return password == correct_password
    return check
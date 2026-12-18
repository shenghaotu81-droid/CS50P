def main() -> None:
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    # f-string 格式：{变量:格式}，.2f 表示保留两位小数
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d:str) -> float:
    """
    Accept a str as input (formatted as $##.##, wherein each # is a decimal digit), remove the leading $, and return the amount as a float.
    """
    return float(d.removeprefix("$"))

def percent_to_float(p:str) -> float:
    """
    Accept a str as input (formatted as ##%, wherein each # is a decimal digit), remove the trailing %, and return the percentage as a float.
    """
    return float(p.removesuffix("%")) / 100

if __name__ == "__main__" :
    main()

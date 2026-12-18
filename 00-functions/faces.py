def convert(put_in:str) -> str:
    """
    Accepts a str as input and returns that same input with any :) converted to 🙂 and any :( converted to 🙁. All other text should be returned unchanged.
    """

    mid = put_in.replace(":)","🙂")
    put_out = mid.replace(":(","🙁")
    return put_out

def main() -> None:
    put_in = input("Please input something: ")

    print(convert(put_in))

main()

# 适当优化版本
# def convert(put_in: str) -> str:
#     """
#     Accepts a str as input and returns that same input with any :) converted to 🙂 and any :( converted to 🙁. All other text should be returned unchanged.
#     """
#     # 链式调用：replace 返回新字符串，可直接继续 .replace，省掉中间变量
#     return put_in.replace(":)", "🙂").replace(":(", "🙁")

# def main() -> None:
#     put_in = input("Please input something: ")
#     print(convert(put_in))

# # 直接运行才调 main，被 import 当库用时不跑
# if __name__ == "__main__":
#     main()

# 终端敲python3进解释器：
# from faces import convert
# help(convert)

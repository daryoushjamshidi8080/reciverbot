from reciverbot.sql_helpers import select_proxy
from reciverbot.checkproxy import check_proxy
import asyncio

session_string = "BAHABXgArjOGsaZrg99t1odW0g888GRv42Nc0VtEGpV4cxSQEb1752CQW5ec0VQjTDgCo4lcfcn1io5Gq1R6sKxvCN0G70_JJKoTM-AwZN6UsV_fwr3ao2qD6lEkrD0SuYlY8IH-TAWvCFTmm0cnZl01LMv0SuG2lxhMdua5UehEv08IrVwQ_3QCgfFDZzbI1avGQ_Ne212YnCZKmKwXpt2fEKtW7f3Q9dpnqDzlMmWqvuDYp0dV-YAsUFZZHcbTZwXn60wNIKAgvw44u9dhhuYjaYsDJf6FpNqq4O1KwiSYtgZgjn4i745d60pfI2GhdHSzNV4pS-kT3FwKrkxdYJ0141yTWQAAAAGcTSxLAA"

proxy_id = "1"

async def main():
    result = await check_proxy(proxy_id, session_string)
    print(result)

asyncio.run(main())
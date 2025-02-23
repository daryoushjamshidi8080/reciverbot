from pyrogram import Client
from pyrogram.errors import AuthKeyDuplicated
import asyncio
from reciverbot.sql_helpers import select_proxy, proxy_count, set_proxy, update_account_proxy, delete_proxy

async def check_proxy(proxy_id, session_string, time_to_wait=12):
    result = select_proxy(proxy_id)
    if not result:
        result = proxy_count()
        if result == 0:
            return 0, "PROXY NOT FOUND"
        result = set_proxy()
        (proxy_id, result_p) = result
        update_account_proxy(proxy_id, session_string)
        return await check_proxy(proxy_id, session_string)
    else:
        result_p = result
    if len(result_p.split(":")) == 2:
        proxy = {
            "scheme": "socks5",
            "hostname": result_p.split(":")[0],
            "port": int(result_p.split(":")[1]),
        }
    elif len(result_p.split(":")) == 4:
        proxy = {
            "scheme": "socks5",
            "hostname": result_p.split(":")[0],
            "port": int(result_p.split(":")[1]),
            "username": result_p.split(":")[2],
            "password": result_p.split(":")[3],
        }
    try:
        client = Client(":memory:", session_string=session_string, in_memory=True, proxy=proxy)
        await asyncio.wait_for(client.connect(), time_to_wait)
    except AuthKeyDuplicated:
        return 0, "AUTH KEY DUPLICATED"
    except Exception as e:
        # delete expired proxy
        delete_proxy("0", proxy_id=proxy_id)
        # save deleted proxies list
        with open("delete_proxy.txt", "a", encoding="utf-8") as f:
            f.write(f"{result_p}\n")

        result = proxy_count()
        if result == 0:
            return 0, "PROXY NOT FOUND"
        
        result = set_proxy(just_proxy_id=True)
        (proxy_id, ) = result
        
        update_account_proxy(proxy_id, session_string)
        return await check_proxy(proxy_id, session_string)
    finally:
        try:
            await client.disconnect()
        except Exception as e:
            pass
    return (1, proxy)              
                    

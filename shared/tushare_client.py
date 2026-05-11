"""
Tushare API 统一初始化入口

用法:
    from shared.tushare_client import get_tushare_api

    pro = get_tushare_api()
    df = pro.daily(ts_code='000001.SZ', ...)

通过 .env 控制行为:
    TUSHARE_TOKEN  — token（必填）
    TUSHARE_API_URL — 代理地址；留空或不设置则走官方 API
"""
import os
import tushare as ts


def get_tushare_api(token: str = None):
    """
    返回已初始化的 tushare pro API 实例。

    若 TUSHARE_API_URL 已配置，则覆盖默认请求地址（用于代理版 token）。
    """
    resolved_token = token or os.environ.get('TUSHARE_TOKEN', '')
    pro = ts.pro_api(resolved_token)

    api_url = os.environ.get('TUSHARE_API_URL', '').strip()
    if api_url:
        pro._DataApi__http_url = api_url

    return pro

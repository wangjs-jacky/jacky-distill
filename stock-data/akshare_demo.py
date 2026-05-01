"""
AkShare 行情查询示例
覆盖：A 股历史 K 线、A 股实时行情、港股历史 K 线

注意：AkShare 东方财富源存在间歇性 RemoteDisconnected，
      所有调用东方财富 API 的函数均内置 3 次重试。
"""

import time
import akshare as ak

MAX_RETRIES = 3
RETRY_DELAY = 2  # 秒


def _retry(func, *args, **kwargs):
    """带重试的函数调用，用于应对东方财富源的间歇性断连"""
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            return func(*args, **kwargs)
        except Exception as e:
            print(f"  [重试 {attempt}/{MAX_RETRIES}] {func.__name__} 失败: {e}")
            if attempt < MAX_RETRIES:
                time.sleep(RETRY_DELAY)
    raise RuntimeError(f"{func.__name__} 重试 {MAX_RETRIES} 次后仍然失败")


def a_stock_hist(symbol="000001", start_date="20260401"):
    """A 股单只股票历史日 K 线（东方财富源，有重试）"""
    df = _retry(ak.stock_zh_a_hist, symbol=symbol, period="daily", start_date=start_date)
    print(f"=== A 股历史 K 线: {symbol} ===")
    print(df.tail())
    return df


def a_stock_realtime():
    """A 股实时行情（新浪源，稳定）"""
    # 注意：不要用 stock_zh_a_spot_em()（东方财富源，国内直连可能失败）
    df = ak.stock_zh_a_spot()
    print(f"=== A 股实时行情（共 {len(df)} 只）===")
    print(df.head())
    return df


def hk_stock_hist(symbol="00700", start_date="20260401"):
    """港股单只股票历史 K 线（东方财富源，有重试）"""
    df = _retry(ak.stock_hk_hist, symbol=symbol, period="daily", start_date=start_date)
    print(f"=== 港股历史 K 线: {symbol} ===")
    print(df.tail())
    return df


if __name__ == "__main__":
    # 1. A 股历史 K 线（平安银行）
    a_stock_hist("000001", "20260401")

    # 2. A 股实时行情（新浪源）
    a_stock_realtime()

    # 3. 港股历史 K 线（腾讯控股）
    hk_stock_hist("00700", "20260401")

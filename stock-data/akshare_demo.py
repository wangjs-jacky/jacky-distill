"""
AkShare 行情查询示例
覆盖：A 股历史 K 线、A 股实时行情、港股历史 K 线
"""

import akshare as ak


def a_stock_hist(symbol="000001", start_date="20260401"):
    """A 股单只股票历史日 K 线"""
    df = ak.stock_zh_a_hist(symbol=symbol, period="daily", start_date=start_date)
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
    """港股单只股票历史 K 线"""
    df = ak.stock_hk_hist(symbol=symbol, period="daily", start_date=start_date)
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

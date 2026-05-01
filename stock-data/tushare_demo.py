"""
Tushare Pro 行情查询示例

注意：Tushare Pro 采用积分制，注册后默认积分仅支持 stock_basic() 等免费接口，
      daily()（日K线）、trade_cal()（交易日历）等核心接口需要积分。
      如需使用，请先在 https://tushare.pro 注册并获取足够积分。
"""

import tushare as ts

# 替换为你自己的 token（从 https://tushare.pro 获取）
TOKEN = "your_token_here"


def setup(token=None):
    """初始化 Tushare Pro"""
    ts.set_token(token or TOKEN)
    return ts.pro_api()


def stock_list(pro):
    """股票列表（免费接口，低权限即可用）"""
    df = pro.stock_basic(exchange="", list_status="L", fields="ts_code,symbol,name,area,industry")
    print(f"=== 股票列表（共 {len(df)} 只）===")
    print(df.head(10))
    return df


def daily_kline(pro, ts_code="002714.SZ", start_date="20260401", end_date="20260501"):
    """A 股历史日 K 线（需要积分）"""
    try:
        df = pro.daily(ts_code=ts_code, start_date=start_date, end_date=end_date)
        print(f"=== {ts_code} 日K线 ===")
        print(df)
        return df
    except Exception as e:
        print(f"daily() 接口无权限: {e}")
        print("提示: 日K线接口需要积分，免费替代方案见 baostock_demo.py")
        return None


if __name__ == "__main__":
    pro = setup()

    # 1. 股票列表（免费）
    stock_list(pro)

    # 2. 日K线（需积分）
    daily_kline(pro, "002714.SZ")

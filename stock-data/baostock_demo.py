"""
Baostock 行情查询示例
注意：必须 login/logout 配对调用
"""

import baostock as bs


def a_stock_hist(symbol="sh.600519", start_date="2026-04-01", end_date="2026-04-30"):
    """A 股历史 K 线（贵州茅台）"""
    lg = bs.login()
    print(f"login respond error_code: {lg.error_code}")
    print(f"login respond error_msg: {lg.error_msg}")

    rs = bs.query_history_k_data_plus(
        symbol,
        fields="date,open,high,low,close,volume",
        start_date=start_date,
        end_date=end_date,
        frequency="d",
    )

    print(f"=== Baostock 历史K线: {symbol} ===")
    print(f"query respond error_code: {rs.error_code}")
    print(f"query respond error_msg: {rs.error_msg}")

    rows = []
    while rs.next():
        rows.append(rs.get_row_data())
        print(rs.get_row_data())

    bs.logout()
    print("已 logout")
    return rows


if __name__ == "__main__":
    a_stock_hist("sh.600519", "2026-04-01", "2026-04-30")

# stock-data

A 股 / H 股行情查询脚本，对应 [[A股H股行情数据接口对比]] 选型文章。

## 依赖

```bash
pip install akshare baostock tushare pandas
```

## 脚本

| 文件 | 说明 |
|------|------|
| `akshare_demo.py` | AkShare 行情查询示例（A 股 + 港股） |
| `baostock_demo.py` | Baostock 行情查询示例 |
| `tushare_demo.py` | Tushare Pro 行情查询示例（需 token + 积分） |

## 快速验证

```bash
# AkShare：A 股历史 K 线 + 实时行情 + 港股 K 线
python akshare_demo.py

# Baostock：A 股历史 K 线
python baostock_demo.py
```

## 踩坑备忘

- AkShare 实时行情用 `stock_zh_a_spot()`（新浪源），不要用 `stock_zh_a_spot_em()`（东方财富源，国内直连可能失败）
- Baostock 必须配对调用：`bs.login()` → 查询 → `bs.logout()`
- Tushare Pro 注册后仅 `stock_basic()` 免费可用，`daily()` 等核心接口需积分

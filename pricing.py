from decimal import Decimal, ROUND_HALF_UP

cont = Decimal("0.01")

def end_total(
        item_price=Decimal,      # 商品价格
        delivery_fee: Decimal = Decimal("0"),    # 配送费
        bag_fee: Decimal = Decimal("0"),     # 打包费
        discont: Decimal = Decimal("0"),     # 优惠
) -> Decimal:      # 返回这个类型的结果
    if min(item_price, delivery_fee, bag_fee, discont) < 0:
        raise ValueError("prices and discount must not be negative")
    total = item_price + delivery_fee + bag_fee - delivery_fee
    if total < 0:
        return Decimal("0.00")
    return total.quantize(cont, rounding=ROUND_HALF_UP) # quantize(cont)保留两位小数 ROUND_HALF_UP四舍五入处理第三位小数


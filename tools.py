# tools.py —— 工具模块：菜单数据与点餐计算
# 职责：存放菜单、价格，提供查询和计价函数，不做输入输出

menu = {"1": "宫保鸡丁", "2": "牛肉面", "3": "套餐A", "4": "可乐"}
price = {"宫保鸡丁": 25, "牛肉面": 18, "套餐A": 32, "可乐": 5}


def get_dish(code):
    """根据编号返回菜名，编号无效返回 None"""
    if code in menu:
        return menu[code]
    return None


def get_price(dish):
    """根据菜名返回单价，菜名无效返回 0"""
    if dish in price:
        return price[dish]
    return 0


def calc_total(dish_list):
    """遍历点餐列表，累加总价"""
    total = 0
    for dish in dish_list:
        total += get_price(dish)
    return total

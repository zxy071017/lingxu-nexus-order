# history.py —— 记录模块：保存与管理点餐历史
# 职责：只负责记录的增、查、清空，不打印、不接收输入

records = []  # 列表：保存本次运行中成功的点餐记录


def add_record(dish, money):
    """添加一条成功点餐记录"""
    records.append(dish)
    return dish + "（" + str(money) + "元）"


def get_records():
    """返回全部记录"""
    return records


def clear():
    """清空记录"""
    records.clear()

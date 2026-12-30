# main.py —— 主程序：输入接收、指令路由、循环交互、结果输出
# 启动方式：python main.py

import tools
import history


def show_menu():
    """展示菜单"""
    print("======= 灵枢点餐菜单 =======")
    for k, v in tools.menu.items():
        print(k, ".", v, tools.price[v], "元")


def order_dish(code):
    """处理一次点餐：查菜、计价、记录"""
    dish = tools.get_dish(code)
    if dish is None:
        return "输入有误，请重新选择编号"
    money = tools.get_price(dish)
    record = history.add_record(dish, money)
    return "已为您点上 " + record


def checkout():
    """结账：统计份数与总价"""
    records = history.get_records()
    total = tools.calc_total(records)
    print("本次共点餐", len(records), "份：", records)
    print("总计花费：", total, "元")
    print("感谢光临，再见！")


def main():
    print("欢迎使用灵枢点餐助手！")
    while True:
        show_menu()
        user = input("请输入菜品编号（输入 结账 退出）：")
        if user == "结账":
            checkout()
            break
        else:
            print(order_dish(user))


if __name__ == "__main__":
    main()

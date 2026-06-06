def add_person_info(people_info):
    """
    添加一个人的信息到字典中
    """
    name = input("请输入姓名：")
    age = input("请输入年龄：")
    gender = input("请输入性别：")
    occupation = input("请输入职业：")
    contact = input("请输入联系方式：")

    # 创建一个人的信息字典
    person_info = {
        "年龄": age,
        "性别": gender,
        "职业": occupation,
        "联系方式": contact
    }

    # 将这个人的信息存储到总字典中
    people_info[name] = person_info  # 字典嵌套字典
    print(f"已添加 {name} 的信息。")


def display_all_info(people_info):
    """
    显示所有人信息
    """
    print("\n所有人信息：")
    for name, info in people_info.items():
        print(f"姓名：{name}")
        for key, value in info.items():
            print(f"    {key}：{value}")
        print()


def main():
    # 创建一个空字典来存储所有人的信息
    people_info = {}

    while True:
        print("\n1. 添加个人信息")
        print("2. 显示所有人信息")
        print("3. 退出")
        choice = input("请选择操作（1/2/3）：")

        if choice == "1":
            add_person_info(people_info)
        elif choice == "2":
            display_all_info(people_info)
        elif choice == "3":
            print("退出程序。")
            break
        else:
            print("无效的选择，请重新输入。")


if __name__ == "__main__":
    main()

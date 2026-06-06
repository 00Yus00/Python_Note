user_0 = {
    'li': '001',
    'zhang': '002',
    'jin': '003'
}
print(f"{user_0}")
print("********")
for k, v in user_0.items():  # 输出键值对
    print(k.title())
    print(f"{v}\n")
print("********")
for k in user_0.keys():  # 输出键
    print(k.title())
print("********")
for v in user_0.values():  # 输出值
    print(v)

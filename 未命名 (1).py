# -*- coding: utf-8 -*-
# @Time    : 2020/5/27 16:05
#初始化
shuru = None
shuru2 = None
jieguo = None

#开根号计算
def work_out(v,a = 30):
    t1 = 1
    t2 = 1
    m = 0
    run = True
    
    while run == True:
        if t1*t1 == v:  # 完全平方数直接返回
            t2 = t1     # 修复：给t2赋值，保证返回值正确
            run = False   
        elif t1*t1 < v:
            t2 = t1
            t1 = t1 + 1
            if t1*t1 > v:  # 找到整数区间后进入牛顿迭代
                t1 = t2    # 修复：重置t1为下界，避免迭代起点错误
                for i in range(a):  # 按精度次数迭代
                    m = v / t1     # 修复：value→v（变量名错误）
                    t1 = (m + t1)/2
                t2 = t1    # 迭代结果赋值给t2
                run = False
        else:  # 修复：处理t1² > v的边界情况（比如输入1）
            t1 = t1 - 1
    return t2
#询问
if __name__ == '__main__':
    print("欢迎使用开根号计算器")
    language = input("选择语言：1.中文 2.English :  ")
    if language == "1":
        shuru = "请输入需要开根号的数字："
        shuru2 = "请输入计算精度的数字："
        shuchu = "结果为："
    elif language == "2":
        shuru = "Please enter the number you need to take the square root of:"
        shuru2 = "Please enter the number of decimal places:"
        shuchu = "The result is:"
    value = int(input(shuru))
    Accuracy = int(input(shuru2))
    jieguo = work_out(value,Accuracy)
    # 修复：移除无效的str(jieguo)，直接打印
    print(f"{shuchu}{jieguo}")

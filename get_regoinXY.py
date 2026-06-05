# -*- coding: UTF-8 -*-

import timesai_commonfunction as cf
import traceback
import matplotlib.pyplot as plt
import cv2
import copy

errinfo = {
    -1: "运行失败",
    0: "运行成功",
    201: "输入参数数目不对",
}

def _err_result_fun1(flag: int, info: str) -> dict:
    dict_result = {
        "0": flag,
        "1": info,
        "2": []
    }
    return dict_result

def _err_result_fun2(flag: int, info: str) -> dict:
    dict_result = {
        "0": flag,
        "1": info,
        "2": [],
        "3": [],
    }
    return dict_result

def get_regoinXY(listrect,PointX,PointY,bool) -> dict:
    dict_result = {
        "0": 0,
        "1": "ok",
        "2": []
    }

    if  bool == True:

        for index,group in enumerate(listrect):
            if not group:
                continue

            for num in group:
                if not num:
                    print("here")
                    while len(dict_result["2"]) <= index:
                        dict_result["2"].append([[4,PointX,PointY]])
                    continue

                x = num[1]
                y = num[2]
                w = num[3]
                w = num[3]
                h = num[4]


                # 计算中心点
                cx = x + w / 2
                cy = y + h / 2

                # 自动扩容，防止 index 越界
                while len(dict_result["2"]) <= index:
                    dict_result["2"].append([])

                # 加入对应 index 位置
                dict_result["2"][index].append([4, cx, cy])

        return dict_result
    else:
        for index, group in enumerate(listrect):
            if not group:
                continue

            for num in group:
                if not num:
                    print("here")
                    while len(dict_result["2"]) <= index:
                        dict_result["2"].append([[4, PointX, PointY]])
                    continue

                x = num[1]
                y = num[2]
                w = num[3]
                w = num[3]
                h = num[4]

                # 计算中心点
                cx = x + w / 2
                cy = y + h / 2

                # 自动扩容，防止 index 越界
                while len(dict_result["2"]) <= index:
                    dict_result["2"].append([])

                # 加入对应 index 位置
                dict_result["2"][index].append([4, cx, cy])
                break
        return dict_result
if __name__ == "__main__":
    print("start")
    listrect = [[[2,124,240,31,34,0],[2,100,100,100,100,0]]]
    dict_result = get_regoinXY(listrect,1,2,0)
    print(dict_result)
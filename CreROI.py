# -*- coding: UTF-8 -*-
from dash.html import Form

import timesai_commonfunction as cf
import traceback
import matplotlib.pyplot as plt
import cv2
import copy
import math
import numpy as np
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

def CreROI(ListPoints,Xoffset,Yoffset,Height,Width,Angle,XpIndex,XnIndex,YpIndex,YnIndex,XstepSize,YstepSize)-> dict:
    dict_result = {
        "0": 0,  # int
        "1": "ok",  # string
        "2": [],  # [[Rect]]
        "3": [],  # [[point2D]]
    }
    for index, group in enumerate(ListPoints):
        print(index)
        if not group:
            continue
        baseX = group[0][1]+Xoffset
        baseY = group[0][2]+Yoffset
        # 原点加到结果
        Rect = [2, baseX, baseY, Width, Height, Angle]
        center = [4, baseX + Width / 2, 4, baseY + Height / 2]
        dict_result["2"].append([])
        dict_result["3"].append([])
        dict_result["2"][index].append(Rect)
        dict_result["3"][index].append(center)

        for numYp in range(YpIndex):
            MpointsX = baseX
            MpointsY = baseY + (numYp + 1) * YstepSize
            Rect = [2, MpointsX, MpointsY, Width, Height, Angle]
            center = [4, MpointsX + Width / 2, 4, MpointsY + Height / 2]
            dict_result["2"][index].append(Rect)
            dict_result["3"][index].append(center)

        for numYn in range(YnIndex):
            MpointsX = baseX
            MpointsY = baseY - (numYn + 1) * YstepSize
            Rect = [2, MpointsX, MpointsY, Width, Height, Angle]
            center = [4, MpointsX + Width / 2, 4, MpointsY + Height / 2]
            dict_result["2"][index].append(Rect)
            dict_result["3"][index].append(center)


        #x正向
        for numXp in range(XpIndex):

            NpointsX = baseX+(numXp+1)*XstepSize
            NpointsY = baseY
            Rect = [2, NpointsX, NpointsY, Width, Height, Angle]
            center = [4, NpointsX + Width / 2, 4, NpointsY + Height / 2]
            dict_result["2"][index].append(Rect)
            dict_result["3"][index].append(center)


            for numYp in range(YpIndex):
                MpointsX = NpointsX
                MpointsY = NpointsY+ (numYp+1) * YstepSize

                Rect = [2,MpointsX,MpointsY,Width,Height,Angle]
                center=[4,MpointsX+Width/2,4,MpointsY+Height/2]
                dict_result["2"][index].append(Rect)
                dict_result["3"][index].append(center)

            for numYn in range(YnIndex):
                MpointsX = NpointsX
                MpointsY = NpointsY - (numYn+1) * YstepSize

                Rect = [2,MpointsX,MpointsY,Width,Height,Angle]
                center=[4,MpointsX+Width/2,4,MpointsY+Height/2]
                dict_result["2"][index].append(Rect)
                dict_result["3"][index].append(center)
        #向
        for numXp in range(XnIndex):

            NpointsX = baseX-(numXp+1)*XstepSize
            NpointsY = baseY
            Rect = [2, NpointsX, NpointsY, Width, Height, Angle]
            center = [4, NpointsX + Width / 2, 4, NpointsY + Height / 2]
            dict_result["2"][index].append(Rect)
            dict_result["3"][index].append(center)

            for numYp in range(YpIndex):
                MpointsX = NpointsX
                MpointsY = NpointsY + (numYp+1) * YstepSize

                Rect = [2, MpointsX, MpointsY, Width, Height, Angle]
                center = [4, MpointsX + Width / 2, 4, MpointsY + Height / 2]
                dict_result["2"][index].append(Rect)
                dict_result["3"][index].append(center)

            for numYn in range(YnIndex):
                MpointsX = NpointsX
                MpointsY = NpointsY - (numYn+1) * YstepSize

                Rect = [2, MpointsX, MpointsY, Width, Height, Angle]
                center = [4, NpointsX + Width / 2, 4,MpointsY + Height / 2]
                dict_result["2"][index].append(Rect)
                dict_result["3"][index].append(center)


    return dict_result

if __name__ == "__main__":
    # 关键：XpIndex/XnIndex/YpIndex/YnIndex 必须传列表 []
    res= CreROI(
        [[[4,221,100]],[[4,230,100]]],  # 基准点
        0, 0,              # Xoffset Yoffset
        100, 100,          # 高 宽
        0,                 # 角度
        0,               # X正索引
        0,               # X负索引
        0,               # Y正索引
        1,               # Y负索引
        10, 10             # X/Y步长
    )
    print(res)
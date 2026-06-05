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

def DistanceP(ListImgs,Coor,ListPoints1,ListOffset1,ListOffset2,ListParm)-> dict:
    dict_result = {
        "0": 0,  # int
        "1": "ok",  # string
        "2": [],  # [[Rect]]
        "3": [],  # [[point2D]]
    }
    x = Coor[0][0][1]
    y = Coor[0][0][2]
    rad = math.radians(Coor[0][0][5])
    cos = math.cos(rad)
    sin = math.sin(rad)

    # 构造 2D 变换矩阵（图像/坐标变换通用）
    mat = np.array([
        [cos, -sin, x],
        [sin, cos, y],
        [0, 0, 1]
    ], dtype=np.float32)

    ListPoints2_new,ListPoints1_new = ListPoints1


    for point,ListPoints1 in enumerate(ListPoints1):
        p1 = np.array([point[1], point[2], 1.0])
        p2 = np.array([point[1], point[2], 1.0])
        # 坐标系转化
        p1_new = mat @ p1
        ListPoints2_new.append(p1_new)
        p2_new = mat @ p2
        ListPoints2_new.append(p2_new)

    for index, group in enumerate(ListImgs):
        print(index)
        if not group:
            continue



    return dict_result



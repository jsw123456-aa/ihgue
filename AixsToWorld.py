# -*- coding: UTF-8 -*-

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

def AixsToWorld(listRect,ListPoints)-> dict:
    dict_result = {
        "0": 0,  # int
        "1": "ok",  # string
        "2": [[]],  # [[point2D]]

    }

    for index,num in enumerate(ListPoints[0]):

            x = listRect[0][0][1]
            y = listRect[0][0][2]
            rad = math.radians(listRect[0][0][5])
            cos = math.cos(rad)
            sin = math.sin(rad)

            # 构造 2D 变换矩阵（图像/坐标变换通用）
            mat = np.array([
                [cos, -sin, x],
                [sin, cos, y],
                [0, 0, 1]
            ], dtype=np.float32)
            p = np.array([num[1], num[2], 1.0])
            # 矩阵乘法
            p_new = mat @ p

            # 返回 [x', y']

            dict_result["2"][0].append([4, p_new[0], p_new[1]]);

    return dict_result




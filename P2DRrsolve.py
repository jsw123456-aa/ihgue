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

def P2DRrsolve(listrect)-> dict:
    dict_result = {
        "0": 0,  # int
        "1": "ok",  # string
        "2": [[]],  # [[point2D]]
        "3": [[]],  # [[point2D]]

    }
    for index,num in enumerate(listrect[0]):

        X = num[1];
        Y = num[2];

        dict_result[str(index+2)][0].append([4,X,Y]);

    return dict_result



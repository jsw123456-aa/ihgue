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

def lines(listlins1,listlins2)-> dict:
    dict_result = {
        "0": 0,  # int
        "1": "ok",  # string
        "2": [[]],  # [[lines]]
    }

    dict_result["2"][0].append(listlins1[0][0])
    dict_result["2"][0].append(listlins2[0][0])

    return dict_result

if __name__ == '__main__':
    lines_data = [[[1, 895, 40.314331, 2835, 40.459874],
                  [1, 2, 40.314331, 2835, 40.459874]]]
    print(lines_data)
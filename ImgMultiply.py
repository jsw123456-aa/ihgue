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

# -*- coding: UTF-8 -*-
import cv2
import numpy as np

# 错误码定义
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


# -*- coding: UTF-8 -*-
import cv2
import numpy as np
import traceback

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


def ImgMultiply(listimg, k:int, b:float) -> dict:
    dict_result = {
        "0": 0,
        "1": "ok",
        "2": []
    }
    try:
        # 校验：列表非空、第一个元素为图像
        if not isinstance(listimg, list) or len(listimg) == 0:
            return _err_result_fun1(201, errinfo[201])
        for num in listimg:
            img = num  # 取列表里的图像数组
            if img is None:
                return _err_result_fun1(-1, "图像为空")

            f1 = img.astype(np.float32)

            for i in range(k):
                if abs(b) < 10e-7:
                    f1 = cv2.multiply(f1, f1, b)
                  #  dict_result["2"].append(f1)
                else:
                    f1 = cv2.multiply(f1, f1)
                    # 关键：平方后归一化，把值域 0~65025 压缩为 0~255
                    f1 = (f1 ) * b
                    f1=(f1/255)
                    f1 = np.clip(f1, 0, 255)

            dict_result["2"].append(f1)
            f1=cv2.convertScaleAbs(f1)



    except Exception as e:
        # 异常统一返回错误字典
        print("here")
        return _err_result_fun1(-1, f"运算异常：{str(e)}")
    return dict_result


#if __name__ == '__main__':
    img_path = "D:/SaveImage/2026_05_28/1.png"
    img = cv2.imread(img_path)
    # 按函数要求：包装成列表传入
    img_list = [img]

    res = ImgMultiply(img_list, 2, 5)
    proc_img = res["2"][0]

    cv2.imshow("dst", img)
    cv2.imshow("res", proc_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


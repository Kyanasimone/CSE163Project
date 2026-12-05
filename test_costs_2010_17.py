""" This file is to assess the data has been properly
manually cleaned for the cost of education in 2010-11
and 2017-18 datasets and yrs_cost function"""

import pandas as pd
import pytest

from Cost_living_nums.py import (
    yr_cost_seventeen,
    yr_cost_ten,
    college_cost_infla
)

def test_manual_2010():
    twentyten_csv = pd.read_csv("yrs2010-11.csv", header=[0,1])
    assert twentyten_csv.iloc[8, 1] == 14551
    assert twentyten_csv.iloc[3, 2] == 20114
    assert twentyten_csv.iloc[13, 3] == 2323
    assert twentyten_csv.iloc[17, 4] == 8543
    assert twentyten_csv.iloc[1, 0] == "4-year institutions"


def test_manual_2017():
    twentyseventeen_csv = pd.read_csv("yrs_cost_2017-18", header=[0,1]) 
    assert int(twentyseventeen_csv.iloc[7, 1]) == 18041
    assert int(twentyseventeen_csv.iloc[4, 2]) == 24320
    assert int(twentyseventeen_csv.iloc[12, 3]) == 23134
    assert int(twentyseventeen_csv.iloc[14, 4]) == 14169
    assert twentyseventeen_csv.iloc[3, 0] == "Average total cost, by living arrangement"

def test_yr_cost_2017():
    csv_2017 = pd.read_csv("yrs_cost_2017-18", header=[0,1])
    cost_dict = yr_cost_seventeen(csv_2017)
    assert cost_dict["twoyr_tuit"] == pytest.approx(9948.5)
    assert cost_dict["mean2"] == pytest.approx(20935.5833333333)
    assert cost_dict["fouryr_tuit"] == pytest.approx(19681.5)
    assert cost_dict["twoyr_other"] == pytest.approx(10987.0833333333)


def test_yr_cost_2010():
    csv_2010 = pd.read_csv("yrs2010-11.csv", header=[0,1])
    cost_dict = yr_cost_ten(csv_2010)
    assert cost_dict["twoyr_tuit"] == pytest.approx(9059)
    assert cost_dict["mean2"] == pytest.approx(18879.75)
    assert cost_dict["mean4"] == pytest.approx(26843.75)
    assert cost_dict["twoyr_other"] == pytest.approx(9820.75)


def difference_cost(col_per, infla_per):
    difference = col_per - infla_per
    return difference


def change_per_test():
    twentyten_csv = pd.read_csv("yrs2010-11.csv", header=[0,1])
    twentyseventeen_csv = pd.read_csv("yrs2017-18.csv", header=[0,1])
    seventeen_cost = yr_cost_seventeen(twentyseventeen_csv)
    # from main in other
    ten_cost = yr_cost_ten(twentyten_csv)
    seventeen_cost = yr_cost_seventeen(twentyseventeen_csv)
    ten_tuit_two = ten_cost["twoyr_tuit"]
    seventeen_tuit_two = seventeen_cost["twoyr_tuit"]
    ten_tuit_four = ten_cost["fouryr_tuit"]
    seventeen_tuit_four = seventeen_cost["fouryr_tuit"]
    ten_tuit_dict_two = college_cost_infla(ten_tuit_two, 2010)
    seventeen_tuit_dict_two = college_cost_infla(seventeen_tuit_two, 2017)
    ten_tuit_dict_4 = college_cost_infla(ten_tuit_four, 2010)
    seventeen_tuit_dict_4 = college_cost_infla(seventeen_tuit_four, 2017)
    dif_05_10_tuit2 = 100 * ((ten_tuit_dict_two[2010] -
                              ten_tuit_dict_two[2005])/ (ten_tuit_dict_two[2005]))
    dif_10_17_tuit2 = 100 * ((ten_tuit_dict_two[2017] - ten_tuit_dict_two[2010])/
                             (ten_tuit_dict_two[2010]))
    dif_05_17_tuit2 = 100 * ((seventeen_tuit_dict_two[2017]
                              - seventeen_tuit_dict_two[2005])/ (seventeen_tuit_dict_two[2005]))
    dif_05_10_tuit4 = 100 * ((ten_tuit_dict_4[2010] - ten_tuit_dict_4[2005])/ ((ten_tuit_dict_4[2005])))
    dif_10_17_tuit4 = 100 * ((ten_tuit_dict_4[2017] - ten_tuit_dict_4[2010])/ ((ten_tuit_dict_4[2010])))
    dif_05_17_tuit4 = 100 * ((seventeen_tuit_dict_4[2017] -
                              seventeen_tuit_dict_4[2005])/ (seventeen_tuit_dict_4[2005]))
    ave_cost_ten_two = ten_cost["mean2"]
    ave_cost_seventeen_two = seventeen_cost["mean2"]
    ave_cost_ten_four = ten_cost["mean4"]
    ave_cost_seventeen_four = seventeen_cost["mean4"]
    infla_ten_two = college_cost_infla(ave_cost_ten_two, 2010)
    infla_seventeen_two = college_cost_infla(ave_cost_seventeen_two, 2017)
    infla_ten_four = college_cost_infla(ave_cost_ten_four, 2010)
    infla_seventeen_four = college_cost_infla(ave_cost_seventeen_four, 2017)
    ten_other_two = ten_cost["twoyr_other"]
    seventeen_other_two = seventeen_cost["twoyr_other"]
    ten_other_four = ten_cost["fouryr_other"]
    seventeen_other_four = seventeen_cost["fouryr_other"]
    ten_other_dict_two = college_cost_infla(ten_other_two, 2010)
    seventeen_other_dict_two = college_cost_infla(seventeen_other_two, 2017)
    ten_other_dict_4 = college_cost_infla(ten_other_four, 2010)
    seventeen_other_dict_4 = college_cost_infla(seventeen_other_four, 2017)
    dif_05_10_ave2 = 100 * ((infla_ten_two[2010] - infla_ten_two[2005])/
                            ((infla_ten_two[2005])))
    dif_10_17_ave2 = 100 * ((infla_ten_two[2017] - infla_ten_two[2010])/
                            (infla_ten_two[2010]))
    dif_05_17_ave2 = 100 * ((infla_seventeen_two[2017] - infla_seventeen_two[2005])/
                            (infla_seventeen_two[2005]))
    dif_05_10_ave4 = 100 * ((infla_ten_four[2010] - infla_ten_four[2005])/
                            (infla_ten_four[2005]))
    dif_10_17_ave4 = 100 * ((infla_ten_four[2017] - infla_ten_four[2010])/
                            (infla_ten_four[2010]))
    dif_05_17_ave4 = 100 * ((infla_seventeen_four[2017] - infla_seventeen_four[2005])/
                            (infla_seventeen_four[2005]))
    dif_influ_05_10 = 10.44
    dif_influ_10_17 = 12.41
    dif_influ_05_17 = 20.32
    # two-year
    dif_2yr_5_10 = difference_cost(dif_05_10_ave2, dif_influ_05_10)
    dif_2yr_5_17 = difference_cost(dif_05_17_ave2, dif_influ_05_17)
    dif_2yr_10_17 = difference_cost(dif_10_17_ave2, dif_influ_10_17)
    # four yr
    dif_4yr_5_10 = difference_cost(dif_05_10_ave4, dif_influ_05_10)
    dif_4yr_5_17 = difference_cost(dif_05_17_ave4, dif_influ_05_17)
    dif_4yr_10_17 = difference_cost(dif_10_17_ave4, dif_influ_10_17)
    assert dif_2yr_5_10 != 0
    assert dif_2yr_5_17 != 0
    assert dif_2yr_10_17 != 0
    assert dif_4yr_5_10 != 0
    assert dif_4yr_5_17 != 0
    assert dif_4yr_10_17 != 0



def main():
    test_manual_2010()
    test_manual_2017()
    test_yr_cost_2017()
    test_yr_cost_2010()
    change_per_test()
    print("All tests passed!")


if __name__ == "__main__":
    main()

""" This file is to read the cost of living data we have."""
import pandas as pd
import matplotlib.pyplot as plt

twentyten_csv = pd.read_csv("yrs2010-11.csv", header=[0,1])
twentyseventeen_csv = pd.read_csv("yrs_cost_2017-18", header=[0,1])
twentyseventeen_csv = pd.read_csv("yrs2017-18.csv", header=[0, 1])
numeric_data = twentyseventeen_csv.iloc[:, 1:].apply(
    pd.to_numeric, errors="coerce")
twentyseventeen_csv = pd.concat(
    [twentyseventeen_csv.iloc[:, :1], numeric_data],
    axis=1)
# the seventeen and ten pages have different info because it is in
# the current dollars for 2010 which
# is 2013 september when it was published and doesn't have the same rows
def yr_cost_seventeen(datafile: pd.Series) -> pd.Series:
  # first want to be looking at the two yr stuff and
    # it doesn't have like a MultiIndex,
  # so just saying specific rows
  cost = {}
  cost_columns = datafile.columns[1:]
  twoyr_live_flt = datafile.iloc[11:14, 1:].astype(float)
  two_yr_live_desc = twoyr_live_flt.describe()
  cost["mean2"] = twoyr_live_flt.mean().mean()
  twoyr_tuit = datafile.iloc[14, 1:].astype(float)
  cost["twoyr_tuit"] = twoyr_tuit.mean()
  twoyr_other = cost["mean2"] - cost["twoyr_tuit"]
  cost["twoyr_other"] = twoyr_other
  # 4 yr time
  fouryr_live_flt = datafile.iloc[4:7, 1:].astype(float)
  four_yr_live_desc = fouryr_live_flt.describe()
  fouryr_tuit = datafile.iloc[7, 1:].astype(float)
  cost["mean4"] = fouryr_live_flt.mean().mean()
  cost["fouryr_tuit"] = fouryr_tuit.mean()
  fouryr_other = cost["mean4"] - cost["fouryr_tuit"]
  cost["fouryr_other"] = fouryr_other
  return cost


def yr_cost_ten(datafile: pd.Series) -> pd.Series:
  cost = {}
  cost_columns = datafile.columns[1:]
  twoyr_live_flt = datafile.loc[22:24, cost_columns]
  two_yr_live_desc = twoyr_live_flt.describe()
  cost["mean2"] = two_yr_live_desc.loc["mean"].mean()
  twoyr_tuit = datafile.loc[27, cost_columns].astype(float)
  cost["twoyr_tuit"] = twoyr_tuit.mean()
  twoyr_other = cost["mean2"] - cost["twoyr_tuit"]
  cost["twoyr_other"] = twoyr_other
  # 4 yr time
  fouryr_live_flt = datafile.loc[3:5, cost_columns]
  four_yr_live_desc = fouryr_live_flt.describe()
  cost["mean4"] = four_yr_live_desc.loc["mean"].mean()
  fouryr_tuit = datafile.loc[8, cost_columns].astype(float)
  cost["fouryr_tuit"] = fouryr_tuit.mean()
  fouryr_other = cost["mean4"] - cost["fouryr_tuit"]
  cost["fouryr_other"] = fouryr_other
  return cost


# visualisations
def college_cost_infla(cost: int, yr: int):
  # We can use this for both graphs
  # it will return a dictionary with the years compared costs
  yr_infla = {}
  if yr == 2010:
    # remember the dollars for the 2010 were given for in 2013 dollars
    # There was a price increase of 5.22% from 2013 to 2017
    cost2010_17 = cost * 1.0522
    yr_infla[2017] = int(cost2010_17)
    # The price increase was -16.16% also know as price decrease
    # from 2013 to 2005
    cost2005 = cost * 0.8384
    yr_infla[2005] = int(cost2005)
    # from 2013 to 2010 it was a decrease of 6.40%
    yr_infla[2010] = cost * 0.936
  if yr == 2017:
    # price change from 2017 to 2010 is decrease of 12.41% 
    cost2017_2010 = cost * 0.8759
    yr_infla[2010] = int(cost2017_2010)
    # The price increase was -20.32% also know as price decrease from 2017 to 2005
    cost2005 = cost * 0.7968
    yr_infla[2005] = int(cost2005)
    yr_infla[2017] = cost
  return yr_infla


def difference_cost(col_per, infla_per):
    difference = col_per - infla_per
    return difference


def main():
    twentyten_csv = pd.read_csv("yrs2010-11.csv", header=[0,1])
    twentyseventeen_csv = pd.read_csv("yrs2017-18.csv", header=[0,1])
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
    dif_05_10_tuit2 = 100 * ((ten_tuit_dict_two[2010] - ten_tuit_dict_two[2005])/ (ten_tuit_dict_two[2005]))
    dif_10_17_tuit2 = 100 * ((ten_tuit_dict_two[2017] - ten_tuit_dict_two[2010])/ (ten_tuit_dict_two[2010]))
    dif_05_17_tuit2 = 100 * ((seventeen_tuit_dict_two[2017] - seventeen_tuit_dict_two[2005])/ (seventeen_tuit_dict_two[2005]))
    dif_05_10_tuit4 = 100 * ((ten_tuit_dict_4[2010] - ten_tuit_dict_4[2005])/ ((ten_tuit_dict_4[2005])))
    dif_10_17_tuit4 = 100 * ((ten_tuit_dict_4[2017] - ten_tuit_dict_4[2010])/ ((ten_tuit_dict_4[2010])))
    dif_05_17_tuit4 = 100 * ((seventeen_tuit_dict_4[2017] - seventeen_tuit_dict_4[2005])/ (seventeen_tuit_dict_4[2005]))

    # for other
    ave_cost_ten_two = ten_cost["mean2"]
    ave_cost_seventeen_two = seventeen_cost["mean2"]
    ave_cost_ten_four = ten_cost["mean4"]
    ave_cost_seventeen_four = seventeen_cost["mean4"]
    # putting it with inflation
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
    
    dif_05_10_ave2 = 100 * ((infla_ten_two[2010] - infla_ten_two[2005])/ ((infla_ten_two[2005])))
    dif_10_17_ave2 = 100 * ((infla_ten_two[2017] - infla_ten_two[2010])/ (infla_ten_two[2010]))
    dif_05_17_ave2 = 100 * ((infla_seventeen_two[2017] - infla_seventeen_two[2005])/ (infla_seventeen_two[2005]))
    dif_05_10_ave4 = 100 * ((infla_ten_four[2010] - infla_ten_four[2005])/ (infla_ten_four[2005]))
    dif_10_17_ave4 = 100 * ((infla_ten_four[2017] - infla_ten_four[2010])/ (infla_ten_four[2010]))
    dif_05_17_ave4 = 100 * ((infla_seventeen_four[2017] - infla_seventeen_four[2005])/ (infla_seventeen_four[2005]))

    # we will also be having a third bar for each two year chunk for the inflation amounts 
    dif_influ_05_10 = 10.44
    dif_influ_10_17 = 12.41
    dif_influ_05_17 = 20.32

    # for results validity stuff
    # two-year
    dif_2yr_5_10 = difference_cost(dif_05_10_ave2, dif_influ_05_10)
    dif_2yr_5_17 = difference_cost(dif_05_17_ave2, dif_influ_05_17)
    dif_2yr_10_17 = difference_cost(dif_10_17_ave2, dif_influ_10_17)
    # four yr
    dif_4yr_5_10 = difference_cost(dif_05_10_ave4, dif_influ_05_10)
    dif_4yr_5_17 = difference_cost(dif_05_17_ave4, dif_influ_05_17)
    dif_4yr_10_17 = difference_cost(dif_10_17_ave4, dif_influ_10_17)
    print("For results validity for two years: 2005 to 2010",
         dif_2yr_5_10, ", 2005 to 2017", dif_2yr_5_17,
         ", and 2010 to 2017", dif_2yr_10_17)
    print("For results validity for four years: 2005 to 2010",
         dif_4yr_5_10, ", 2005 to 2017", dif_4yr_5_17,
         ", and 2010 to 2017", dif_4yr_10_17)

    # then going to make a big dictionary for two year results
    two_yr_results = {"2005-2010":{
      "Tuit": dif_05_10_tuit2,
      "Total": dif_05_10_ave2,
      "Infla": dif_influ_05_10},
                      "2005-2017": {
      "Tuit": dif_05_17_tuit2,
      "Total": dif_05_17_ave2,
      "Infla": dif_influ_05_17},
                      "2010-2017": {
      "Tuit": dif_10_17_tuit2,
      "Total": dif_10_17_ave2,
      "Infla": dif_influ_10_17}}

    fig, ax = plt.subplots(1, figsize=(10,5))
    pd.DataFrame(two_yr_results).plot(kind="bar", ax=ax)
    plt.xlabel("Time Period")
    plt.ylabel("Percent Different")
    plt.ylim(7.5, 27)
    plt.title("2-Year Instituition Costs Percent Difference")
    plt.legend()
    plt.savefig('TwoYrPercentDif.png')

    four_yr_results =  {"2005-2010":{
      "Tuit": dif_05_10_tuit4,
      "Total": dif_05_10_ave4,
      "Infla": dif_influ_05_10},
                      "2005-2017": {
      "Tuit": dif_05_17_tuit4,
      "Total": dif_05_17_ave4,
      "Infla": dif_influ_05_17},
                      "2010-2017": {
      "Tuit": dif_10_17_tuit4,
      "Total": dif_10_17_ave4,
      "Infla": dif_influ_10_17}}

    fig, ax = plt.subplots(1, figsize=(10, 5))
    pd.DataFrame(four_yr_results).plot(kind="bar", ax=ax)
    plt.xlabel("Time Period")
    plt.ylabel("Percent Different")
    plt.ylim(7.5, 27)
    plt.title("4-Year Instituition Costs Percent Difference")
    plt.legend()
    plt.savefig('FourYrPercentDif.png')

    # this is for the graph with the costs on average
    ten_cost = yr_cost_ten(twentyten_csv)
    seventeen_cost = yr_cost_seventeen(twentyseventeen_csv)
    # getting the averages into variables
    ave_cost_ten_two = ten_cost["mean2"]
    ave_cost_seventeen_two = seventeen_cost["mean2"]
    ave_cost_ten_four = ten_cost["mean4"]
    ave_cost_seventeen_four = seventeen_cost["mean4"]
    # putting it with inflation
    infla_ten_two = college_cost_infla(ave_cost_ten_two, 2010)
    infla_seventeen_two = college_cost_infla(ave_cost_seventeen_two, 2017)
    infla_ten_four = college_cost_infla(ave_cost_ten_four, 2010)
    infla_seventeen_four = college_cost_infla(ave_cost_seventeen_four, 2017)
    # now can get each point for line graph x= year and y = cost
    # have to make it a connected dictionary
    dic_ave_ten_two = {2005 : infla_ten_two[2005], 2010:
                       infla_ten_two[2010], 2017: infla_ten_two[2017]}
    dic_ave_seventeen_two = {2005 : infla_seventeen_two[2005], 2010:
                             infla_seventeen_two[2010], 2017:
                             infla_seventeen_two[2017]}
    dic_ave_ten_four = {2005 : infla_ten_four[2005], 2010:
                        infla_ten_four[2010], 2017: infla_ten_four[2017]}
    dic_ave_seventeen_four = {2005 : infla_seventeen_four[2005], 2010:
                              infla_seventeen_four[2010], 2017:
                              infla_seventeen_four[2017]}
  
    fig, ax = plt.subplots(1, figsize=(10,5))
    # then this is for all the axes
    ave_ten_two_x = list(dic_ave_ten_two.keys())
    ave_ten_two_y = list(dic_ave_ten_two.values())
    ave_seventeen_two_x = list(dic_ave_seventeen_two.keys())
    ave_seventeen_two_y = list(dic_ave_seventeen_two.values())
    ave_ten_four_x = list(dic_ave_ten_four.keys())
    ave_ten_four_y = list(dic_ave_ten_four.values())
    ave_seventeen_four_x = list(dic_ave_seventeen_four.keys())
    ave_seventeen_four_y = list(dic_ave_seventeen_four.values())
    years = [2005, 2010, 2017]

    ax.plot(ave_ten_two_x, ave_ten_two_y, marker="o", markersize=8,
        label="2-Year 2010")
    ax.plot(ave_seventeen_two_x, ave_seventeen_two_y, marker="o",
        markersize=8,label="2-Year 2017")
    ax.plot(ave_ten_four_x, ave_ten_four_y, marker="o", markersize=8,
        label="4-Year 2010")
    ax.plot(ave_seventeen_four_x, ave_seventeen_four_y, marker="o",
        markersize=8, label="4-Year 2017")

    plt.xlabel("Year")
    ax.set_xticks([2005, 2010, 2017])
    plt.ylabel("Cost")
    plt.title("Inflation of Each Years Cost")
    plt.legend()
    plt.savefig('InflationPerYear.png')


if __name__ == "__main__":
    main()

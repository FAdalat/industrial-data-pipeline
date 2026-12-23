import pandas as pd
df = pd.read_csv('data/raw/dataset.csv')

# Check for missing values
missing_values = df.isnull().sum()
missing_percentage = df.isnull().mean() * 100

# Check for duplicate rows
duplicates_ID = df.duplicated("Product ID").sum()
duplicates_udi = df.duplicated("UDI").sum()
duplicates = df.duplicated().sum()

# Check for invalid values in specific columns
check_type = (~df["Type"].isin(["L", "M", "H"])).sum()
check_air_temperature = df["Air temperature [K]"] <= 0
check_process_temperature = df["Process temperature [K]"] <= 0
check_rotational_speed = df["Rotational speed [rpm]"] <= 0
check_torque = df["Torque [Nm]"] < 0
check_tool_wear = df["Tool wear [min]"] < 0
check_machine_failure = (~df["Machine failure"].isin([0, 1])).sum()
check_TWF = (~df["TWF"].isin([0, 1])).sum()
check_HDF = (~df["HDF"].isin([0, 1])).sum()
check_PWF = (~df["PWF"].isin([0, 1])).sum()
check_OSF = (~df["OSF"].isin([0, 1])).sum()
check_RNF = (~df["RNF"].isin([0, 1])).sum()

# Check for outliers using the IQR method
q1_air = df["Air temperature [K]"].quantile(0.25)
q3_air = df["Air temperature [K]"].quantile(0.75)
IQR_air = q3_air - q1_air
Lower_bound_air = q1_air - 1.5 * IQR_air
Upper_bound_air = q3_air + 1.5 * IQR_air
check_air_temperature_outliers = ((df["Air temperature [K]"] < Lower_bound_air) | (df["Air temperature [K]"] > Upper_bound_air)).sum()

q1_process = df["Process temperature [K]"].quantile(0.25)
q3_process = df["Process temperature [K]"].quantile(0.75)
IQR_process = q3_process - q1_process
Lower_bound_process = q1_process - 1.5 * IQR_process
Upper_bound_process = q3_process + 1.5 * IQR_process
check_process_temperature_outliers = ((df["Process temperature [K]"] < Lower_bound_process) | (df["Process temperature [K]"] > Upper_bound_process)).sum()

q1_rotational = df["Rotational speed [rpm]"].quantile(0.25)
q3_rotational = df["Rotational speed [rpm]"].quantile(0.75)
IQR_rotational = q3_rotational - q1_rotational
Lower_bound_rotational = q1_rotational - 1.5 * IQR_rotational
Upper_bound_rotational = q3_rotational + 1.5 * IQR_rotational
check_rotational_speed_outliers = ((df["Rotational speed [rpm]"] < Lower_bound_rotational) | (df["Rotational speed [rpm]"] > Upper_bound_rotational)).sum()

q1_torque = df["Torque [Nm]"].quantile(0.25)
q3_torque = df["Torque [Nm]"].quantile(0.75)
IQR_torque = q3_torque - q1_torque
Lower_bound_torque = q1_torque - 1.5 * IQR_torque
Upper_bound_torque = q3_torque + 1.5 * IQR_torque
check_torque_outliers = ((df["Torque [Nm]"] < Lower_bound_torque) | (df["Torque [Nm]"] > Upper_bound_torque)).sum()

q1_tool_wear = df["Tool wear [min]"].quantile(0.25)
q3_tool_wear = df["Tool wear [min]"].quantile(0.75)
IQR_tool_wear = q3_tool_wear - q1_tool_wear
Lower_bound_tool_wear = q1_tool_wear - 1.5 * IQR_tool_wear
Upper_bound_tool_wear = q3_tool_wear + 1.5 * IQR_tool_wear
check_tool_wear_outliers = ((df["Tool wear [min]"] < Lower_bound_tool_wear) | (df["Tool wear [min]"] > Upper_bound_tool_wear)).sum()


max_speed = df["Rotational speed [rpm]"].max()
min_speed = df["Rotational speed [rpm]"].min()
outlier_speed = df[(df["Rotational speed [rpm]"] < Lower_bound_rotational) | (df["Rotational speed [rpm]"] > Upper_bound_rotational)]

max_torque = df["Torque [Nm]"].max()
min_torque = df["Torque [Nm]"].min()
outlier_torque = df[(df["Torque [Nm]"] < Lower_bound_torque) | (df["Torque [Nm]"] > Upper_bound_torque)]


speed_mask = (
    (df["Rotational speed [rpm]"] < Lower_bound_rotational) |
    (df["Rotational speed [rpm]"] > Upper_bound_rotational)
)

torque_mask = (
    (df["Torque [Nm]"] < Lower_bound_torque) |
    (df["Torque [Nm]"] > Upper_bound_torque)
)

speed_outliers = df[speed_mask]
torque_outliers = df[torque_mask]


combined_outliers = speed_mask | torque_mask


print("Missing values:")
print(missing_values)

print("\nMissing percentage:")
print(missing_percentage)

print("\nNumber of duplicate rows based on 'Product ID':")
print(duplicates_ID)

print("\nNumber of duplicate rows based on 'UDI':")
print(duplicates_udi)

print("\nTotal number of duplicate rows:")
print(duplicates)

print("\nCheck for invalid type values:")
print(check_type)

print("\nCheck for negative air temperature values:")
print(check_air_temperature.sum())

print("\nCheck for negative process temperature values:")
print(check_process_temperature.sum())

print("\nCheck for negative rotational speed values:")
print(check_rotational_speed.sum())

print("\nCheck for negative torque values:")
print(check_torque.sum())

print("\nCheck for negative tool wear values:")
print(check_tool_wear.sum())

print("\nCheck for invalid machine failure values:")
print(check_machine_failure.sum())

print("\nCheck for invalid TWF values:")
print(check_TWF.sum())

print("\nCheck for invalid HDF values:")
print(check_HDF.sum())

print("\nCheck for invalid PWF values:")
print(check_PWF.sum())

print("\nCheck for invalid OSF values:")
print(check_OSF.sum())

print("\nCheck for invalid RNF values:")
print(check_RNF.sum())

print("\nCheck for air temperature outliers:")
print(check_air_temperature_outliers)

print("\nCheck for process temperature outliers:")
print(check_process_temperature_outliers)

print("\nCheck for rotational speed outliers:")
print(check_rotational_speed_outliers)

print("\nCheck for torque outliers:")
print(check_torque_outliers)

print("\nCheck for tool wear outliers:")
print(check_tool_wear_outliers)

print("\nOutlier rotational speed values:")
print(outlier_speed)
print("\nMaximum rotational speed value:")
print(max_speed)
print("\nMinimum rotational speed value:")
print(min_speed)

print("\nValue counts of 'Machine failure' in outlier rotational speed values:")
print(outlier_speed["Machine failure"].value_counts())
print("\nFailure rate among outliers:")
print(outlier_speed["Machine failure"].mean() * 100)


print("\nOutlier torque values:")
print(outlier_torque)
print("\nMaximum torque value:")
print(max_torque)
print("\nMinimum torque value:")
print(min_torque)

print("\nValue counts of 'Machine failure' in outlier torque values:")
print(outlier_torque["Machine failure"].value_counts())
print("\nFailure rate among outliers:")
print(outlier_torque["Machine failure"].mean() * 100)

print("Unique outlier records:", combined_outliers.sum())

print("Records that are outliers in both columns:",
      (speed_mask & torque_mask).sum())

print("Machine failures among combined outliers:",
      df.loc[combined_outliers, "Machine failure"].sum())
# Appliances Energy Prediction

## Project Description
A simple regression project that predicts the energy consumption of household appliances (`Appliances`, in Wh) from indoor temperature/humidity sensors, outdoor weather data and lighting usage. A Linear Regression model is used.

## Dataset Information
- **File:** `energydata_complete.csv`
- **Size:** 19,735 rows × 29 columns (readings every 10 minutes)
- **Target:** `Appliances`
- **Features:** `lights`, indoor temperature `T1`–`T9`, indoor humidity `RH_1`–`RH_9`, outdoor data (`T_out`, `Press_mm_hg`, `RH_out`, `Windspeed`, `Visibility`, `Tdewpoint`), and two random variables `rv1`, `rv2`
- **Excluded from features:** `date` (raw timestamp, not transformed)
- Missing values: 0 | Duplicate rows: 0

## Libraries Used
pandas, numpy, matplotlib, seaborn, scikit-learn

## Summary of Implemented Tasks
- **Task A:** loaded the data; displayed head, shape, columns, dtypes, statistics; checked missing values/duplicates; explored the target.
- **Task B:**
  1. Duplicates: checked, 0 removed.
  2. Missing values: checked, none found, nothing to handle.
  3. Outliers: detected with IQR, shown with boxplots, treated by **capping** (not deleting). Limits come from the training set only. `lights` (mostly zeros) and the target were not capped.
  4. Encoding: no categorical columns (only `date`, which is excluded), so no encoding was needed.
  5. Feature selection: `X` = all columns except `Appliances` and `date`; `y` = `Appliances`.
  6. Scaling: `StandardScaler` fitted on the training set only.
  7. Imbalance: skipped (classification only).
- **Task C:** 80% train (15,788 rows) / 20% test (3,947 rows), `random_state=42`. The split is done before outlier treatment and scaling to avoid data leakage.
- **Task D & E:** Linear Regression trained, predictions on the test set, Actual vs Predicted plot.
- **Task F:** MAE, MSE, RMSE, R².
- **Task G:** target distribution, correlation heatmap, residual plot.

## Final Evaluation Metrics (test set, from the executed notebook)
| Metric | Value |
|---|---|
| MAE | 52.5773 |
| MSE | 8313.5603 |
| RMSE | 91.1787 |
| R² Score | 0.1692 |

**Note:** the R² is low. A simple linear model explains only ~17% of the variation in appliance energy use; the target is skewed with large peaks and is not strongly linearly related to the features.

## How to Run
Open `regression_project.ipynb` in Jupyter (keep it in the same folder as the CSV) and run all cells.

# Will Customers Come Back? — Online Retail ML

**Student name:** Mahmoud Sameer Alsqour  
**Student ID:** 202411682

Two supervised learning tasks using the supplied Online Retail dataset:

- Regression: predict each existing customer's gross purchase value (GBP) in the following three months.
- Classification: predict whether the customer returns for at least one valid purchase in the following three months.

The notebook includes RFM feature engineering, a chronological holdout, baseline models, loss functions, regression and classification metrics, visualizations, and limitations.

## Results on the later (September–November 2011) test period

| Regression metric | Linear regression | Mean baseline |
|---|---:|---:|
| MSE (GBP²) | 9,469,826.93 | 25,805,100 (approx.) |
| RMSE (GBP) | 3,077.31 | 5,079.87 |
| MAE (GBP) | 795.27 | 1,130.00 |
| R² | 0.630 | -0.007 |


| Classification metric | Logistic regression | Majority baseline |
|---|---:|---:|
| Accuracy | 61.24% | 68.17% |
| Precision | 79.26% | 68.17% |
| Recall | 58.43% | 100% |
| F1 | 0.673 | 0.811 |
| ROC-AUC | 0.689 | 0.500 |

The regression reduces RMSE by approximately 39.4% compared with the simple baseline. The logistic model has better ranking ability and precision than always predicting a returning customer, but worse accuracy, recall and F1 at the fixed 0.5 threshold. See the notebook for limitations and the confusion matrix.

## Files

- `Retail_Return_and_Spending.ipynb`: complete analysis and both models.
- `download_dataset.py`: retrieves the original UCI Online Retail workbook as `Online Retail.xlsx` if it is absent. You can also use the original workbook supplied with the project.
- Data source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail), 541,909 transaction records.
- `requirements.txt`: Python dependencies.


## Run locally with VS Code (not Colab)

1. Extract the ZIP and open the entire project folder using **File → Open Folder** in VS Code.
2. Install Python 3.11 or 3.12 and the Microsoft Python and Jupyter extensions in VS Code.
3. Open the VS Code terminal in the project folder and enter the following one at a time:

   ```powershell
   python -m venv .venv
   .venv\Scripts\python.exe -m pip install -r requirements.txt
   ```

   On macOS/Linux, replace the second command with:

   ```bash
   .venv/bin/python -m pip install -r requirements.txt
   ```

4. Open the notebook. Choose **Select Kernel → Python Environments → .venv**.
5. Select **Run All**; if the local workbook is missing, it will be downloaded from UCI. The first run requires internet access and reading the large spreadsheet may take a minute or more.
6. Verify the student name and ID fields. Review the actual outputs and practice explaining them in your own words.

## GitHub submission

1. Create a new repository on GitHub (use the instructor's visibility requirements).
2. The notebook, README, requirements and automatic dataset retrieval script are included here. Do not upload the `.venv` environment.
3. Confirm the notebook opens in GitHub and the outputs are visible.
4. Record the presentation in Microsoft Teams using VS Code on your local machine with the camera enabled.
5. Share the repository URL and the accessible Teams video URL with the instructor.

## Attribution

Data: UCI Machine Learning Repository, Online Retail, https://archive.ics.uci.edu/dataset/352/online+retail

Chen, D. (2015). Online Retail [Dataset]. DOI: https://doi.org/10.24432/C5BW33.

Adapted from the provided Customer Purchase Behavior ML project. Maintains the supplied dataset, while changing the classification objective, feature engineering, temporal evaluation, baseline comparison, metric analysis, and explanatory material. Review and credit the original project author as appropriate.

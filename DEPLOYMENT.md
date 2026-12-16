# Deployment | Streamlit Community Cloud

1. Push the new files to your **existing** repository: `Patriciomg1/airbnb-mexico-analytics-dashboard`.
2. Make sure the repository contains `app.py`, `requirements.txt`, `src/`, and `data/demo_listings.csv` in the paths shown in the README.
3. Go to https://share.streamlit.io/ and sign in with GitHub.
4. Choose **Create app** → **Deploy a public app from GitHub** (wording may differ).
5. Select repository `Patriciomg1/airbnb-mexico-analytics-dashboard`, branch `main`, entry-point file `app.py`.
6. Deploy and verify that the **Synthetic demo** option loads, that the four tabs work, and that the modeling tab can run its holdout evaluation.
7. Add the verified live link to your repository's **About** field, your GitHub profile README, your website and your CV when appropriate.

## Privacy / data considerations

- **The synthetic CSV is intended for public display.** It contains no real listing records.
- The pre-existing `mexico_limp.csv.zip` is already present in your public repository, but its provenance and redistribution rights have not been established. The default app does not read it. Review the original archive separately and, if you do not hold permission, remove it from public distribution after evaluating repository history and backups.
- Never upload sensitive client or internal company data to a public deployment. The dashboard's file uploader transfers content to the app host for processing.
- Streamlit's managed platform terms, service limits and configuration can change; verify its current conditions before deploying.

## Verification checklist

- [ ] Landing page loads using synthetic data
- [ ] City and room-type filters work
- [ ] Histograms and scatterplots render
- [ ] Data quality table renders
- [ ] Price modeling runs and displays holdout MAE, RMSE and R²
- [ ] No unknown original dataset is used as default
- [ ] GitHub `About` and README point to the deployed URL only after checking it

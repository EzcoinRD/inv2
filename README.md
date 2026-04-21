# EZ Coin Laundry Streamlit App Starter

This folder includes:
- `app.py` — starter Streamlit app
- `requirements.txt` — Python dependency list
- `EZ_Coin_Laundry_Product_Master_Template.xlsx` — populated starter product master

## Quick deploy to Streamlit Community Cloud
1. Create a GitHub repo.
2. Upload `app.py` and `requirements.txt`.
3. In Streamlit Community Cloud, create a new app from that repo.
4. Set the main file path to `app.py`.
5. Deploy.

## Local run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Default starter users
- admin / admin123
- editor / editor123
- viewer / viewer123

Change these right away before real use.

## Notes
- Biometric / Face ID is currently a placeholder UI option. True device biometrics depend on deployment and platform support.
- Receipt photos are saved in the local SQLite database created by the app.
- Product inventory uses unit-level inventory with optional units-per-case.
- Sales, bathroom entries, customer count entries, and closeout money-on-hand values are retained as incrementing historical records.

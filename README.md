## 📦 Data Version Control (DVC) Pipeline

This project uses DVC to maintain an auditable, reproducible data pipeline without clogging Git history with large binary tracking files.

### How to Reproduce the Data Pipeline
1. Ensure your virtual environment is active and project requirements are installed.
2. Pull the tracked data asset from the local external storage vault into your workspace:
   ```bash
   dvc pull
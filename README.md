# Challenge 2012 Dataset Audit

Du an nay tai lieu va kiem tra du lieu PhysioNet/CinC Challenge 2012. Du lieu raw va cac tep nhan hoa khong duoc luu tren Git; moi may clone phai tai du lieu va cai dat lai moi truong.

## Yeu cau

- Python 3.10 tro len
- Ket noi Internet

## Chay tren Windows hoac Linux/macOS

```bash
python -m venv .venv
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python src\data\download_challenge2012.py
python src\data\dataset_audit.py
```

Hoac chay mot lenh duy nhat:

```powershell
Set-ExecutionPolicy -Scope Process Bypass
.\setup.ps1
```

Linux/macOS:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/data/download_challenge2012.py
python src/data/dataset_audit.py
```

## Dau ra

- `reports/dataset_audit/dataset_audit.md`
- `reports/dataset_audit/dataset_overview.csv`
- `reports/dataset_audit/missingness.csv`
- `reports/dataset_audit/missingness_summary.csv`
- `reports/dataset_audit/mechvent_audit.csv`
- `reports/dataset_audit/dataset_errors.csv`

## Quy tac khoa hoc

- Khong thay Outcome.
- Khong suy dinh missing value thanh 0.
- Khong chay nhan khong hop le.
- Challenge 2012 chi la dataset audit kiem tra tinh kha thi, khong thay the MIMIC-IV.
